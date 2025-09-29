from __future__ import annotations

import io
import logging
import os
import re
import subprocess
import tempfile
from typing import Any, Optional, List, Tuple
import string
import json
import wave
import contextlib

logger = logging.getLogger(__name__)


def _have_ffmpeg() -> bool:
    try:
        subprocess.run(["ffmpeg", "-version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
        return True
    except FileNotFoundError:
        return False


def _cosyvoice_synthesize(text: str, *, voice: str, model: str, api_key: str, speech_rate: Optional[float] = None) -> str:
    """Synthesize WAV bytes via DashScope CosyVoice and write to a temp file.

    - Uses 24kHz mono PCM16 output for downstream concatenation.
    - Returns the local path to the synthesized WAV file.
    """
    try:
        import dashscope  # type: ignore
        from dashscope.audio.tts_v2 import SpeechSynthesizer, AudioFormat  # type: ignore
    except Exception as e:
        raise RuntimeError("dashscope SDK is required. Install with: pip install dashscope") from e

    try:
        dashscope.api_key = api_key  # type: ignore[attr-defined]
    except Exception:
        pass
    try:
        dashscope.base_http_api_url = "https://dashscope.aliyuncs.com/api/v1"  # China region
    except Exception:
        pass

    kwargs = {
        "model": model,
        "voice": voice,
        "format": AudioFormat.WAV_24000HZ_MONO_16BIT,
    }
    if speech_rate is not None:
        try:
            kwargs["speech_rate"] = float(speech_rate)
        except Exception:
            pass
    syn = SpeechSynthesizer(**kwargs)
    audio_bytes: bytes = syn.call(text)
    fd, path = tempfile.mkstemp(prefix="cosyvoice_tts_", suffix=".wav")
    with io.FileIO(fd, mode="wb") as f:
        f.write(audio_bytes)
    return path


def _concat_wavs(paths: list[str]) -> str:
    if not _have_ffmpeg():
        raise RuntimeError("ffmpeg is required to concat audio segments")
    paths = [p for p in paths if os.path.exists(p)]
    if not paths:
        raise RuntimeError("no audio chunks to concat")
    if len(paths) == 1:
        return paths[0]
    listfile = tempfile.NamedTemporaryFile("w", delete=False, suffix=".txt")
    try:
        for p in paths:
            ap = os.path.abspath(p)
            # Escape single quotes for ffmpeg concat listfile format
            apq = ap.replace("'", "'\\''")
            listfile.write(f"file '{apq}'\n")
        listfile.flush()
        # Use a unique output path per call to avoid races under concurrency.
        fd, out_path = tempfile.mkstemp(prefix="cosyvoice_tts_concat_", suffix=".wav")
        os.close(fd)
        # Re-encode to a uniform WAV format to avoid concat failures when inputs
        # have minor header/codec differences. This prevents ffmpeg exit 254.
        cmd = [
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", listfile.name,
            "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", out_path
        ]
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    finally:
        try:
            listfile.close()
        except Exception:
            pass
        try:
            os.unlink(listfile.name)
        except Exception:
            pass
    return out_path


# -----------------------
# Simple aligned synthesis
# -----------------------

_TS_RE = re.compile(r"^(\d{2}):(\d{2}):(\d{2}),(\d{3})\s+-->\s+(\d{2}):(\d{2}):(\d{2}),(\d{3})")


def _hms_to_ms(h: str, m: str, s: str, ms: str) -> int:
    return (int(h) * 3600 + int(m) * 60 + int(s)) * 1000 + int(ms)


def _parse_srt_entries(srt_text: str) -> list[Tuple[int, int, str]]:
    """Parse SRT into a list of (start_ms, end_ms, text) entries.

    - Ignores blank lines and numeric indices.
    - Collapses multiline subtitle text into a single line per entry.
    """
    entries: list[Tuple[int, int, str]] = []
    lines = srt_text.splitlines()
    i = 0
    n = len(lines)
    while i < n:
        # skip blank or index line
        if not lines[i].strip():
            i += 1
            continue
        if lines[i].strip().isdigit():
            i += 1
        if i >= n:
            break
        m = _TS_RE.match(lines[i].strip())
        if not m:
            # not a timestamp line; skip
            i += 1
            continue
        start_ms = _hms_to_ms(m.group(1), m.group(2), m.group(3), m.group(4))
        end_ms = _hms_to_ms(m.group(5), m.group(6), m.group(7), m.group(8))
        i += 1
        text_lines: list[str] = []
        while i < n and lines[i].strip():
            text_lines.append(lines[i].strip())
            i += 1
        text = " ".join(text_lines).strip()
        if text:
            entries.append((start_ms, end_ms, text))
    return entries

def _gen_silence_wav(duration_sec: float, sample_rate: int = 24000) -> str:
    if duration_sec <= 0:
        # create minimal 10ms silence to keep concat stable
        duration_sec = 0.01
    frames = int(duration_sec * sample_rate)
    fd, path = tempfile.mkstemp(prefix="silence_", suffix=".wav")
    os.close(fd)
    with contextlib.ExitStack() as stack:
        wf = stack.enter_context(wave.open(path, "wb"))
        wf.setnchannels(1)
        wf.setsampwidth(2)  # 16-bit PCM
        wf.setframerate(sample_rate)
        wf.writeframes(b"\x00\x00" * frames)
    return path


def _probe_duration_seconds(path: str) -> float:
    try:
        import subprocess
        cmd = [
            "ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", path
        ]
        out = subprocess.check_output(cmd, stderr=subprocess.DEVNULL)
        info = json.loads(out.decode("utf-8", errors="ignore"))
        dur = info.get("format", {}).get("duration")
        if dur:
            return float(dur)
        mx = 0.0
        for st in info.get("streams", []) or []:
            d = st.get("duration")
            if d:
                mx = max(mx, float(d))
        return mx
    except Exception:
        return 0.0


def fit_audio_to_video(audio_path: str, video_path: str) -> str:
    """Pad or trim WAV to match video duration (within 50ms).

    Returns path to adjusted audio (may be the same as input).
    """
    vdur = _probe_duration_seconds(video_path)
    adur = _probe_duration_seconds(audio_path)
    if vdur <= 0 or adur <= 0:
        return audio_path
    diff = vdur - adur
    if abs(diff) <= 0.05:
        return audio_path
    if diff > 0:
        # pad tail with silence
        pad_wav = _gen_silence_wav(diff, sample_rate=24000)
        try:
            return _concat_wavs([audio_path, pad_wav])
        finally:
            try:
                if os.path.exists(pad_wav):
                    os.remove(pad_wav)
            except Exception:
                pass
    # trim to video duration
    out_trim = os.path.join(os.path.dirname(audio_path) or ".", "narration_zh_fit.wav")
    import subprocess as _sp
    cmd = [
        "ffmpeg", "-y", "-i", audio_path, "-t", f"{vdur:.3f}", "-ar", "24000", "-ac", "1", out_trim
    ]
    _sp.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    return out_trim
