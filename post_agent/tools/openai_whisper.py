"""OpenAI Whisper transcription helper.

This module uses the official OpenAI Python SDK to call the Audio Transcriptions
API. It supports:

- Transcribing audio files (e.g., mp3, m4a, wav).
- Transcribing video files directly (e.g., mp4) or extracting audio first if
  `ffmpeg` is available on the system PATH.

Environment variables:
- `OPENAI_API_KEY` (required): API key for OpenAI.

Notes on model and language:
- The transcription model is fixed to "whisper-1" in this project (no runtime parameter).
- No `language` hint is sent; Whisper auto‑detects the spoken language by default.
"""

from __future__ import annotations

import logging
import json
import os
import subprocess
from typing import Any, Optional


_DEFAULT_MAX_BYTES = 24 * 1024 * 1024  # 24 MB safety cap

logger = logging.getLogger(__name__)

# (no longer needed) MIME detection was only used for the old HTTP path.


def _have_ffmpeg() -> bool:
    try:
        subprocess.run([
            "ffmpeg",
            "-version",
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
        return True
    except FileNotFoundError:
        return False


def extract_audio_from_video(video_path: str, *, output_ext: str = ".mp3") -> Optional[str]:
    """Extract audio track from a video file using ffmpeg.

    Returns the path to the extracted audio file on success; None if extraction fails
    or ffmpeg is not available.
    """
    if not os.path.exists(video_path):
        return None
    if not _have_ffmpeg():
        return None

    base, _ = os.path.splitext(video_path)
    out_path = base + output_ext
    # Conservative default extraction (mono 16k, 64k mp3) to keep size reasonable
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        video_path,
        "-vn",  # no video
        "-ac",
        "1",
        "-ar",
        "16000",
        "-c:a",
        "libmp3lame",
        "-b:a",
        "64k",
        out_path,
    ]
    try:
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        if os.path.exists(out_path):
            try:
                logger.info("音频提取成功：%s -> %s", video_path, out_path)
            except Exception:
                pass
            return out_path
        return None
    except Exception:
        return None


def _max_upload_bytes() -> int:
    try:
        env_val = os.environ.get("OPENAI_TRANSCRIBE_MAX_BYTES")
        if env_val:
            return int(env_val)
    except Exception:
        pass
    return _DEFAULT_MAX_BYTES


def _file_size(path: str) -> int:
    try:
        return os.path.getsize(path)
    except OSError:
        return 0


def _unique_variant_path(src: str, suffix: str) -> str:
    base, _ = os.path.splitext(src)
    candidate = f"{base}{suffix}"
    if not os.path.exists(candidate):
        return candidate
    i = 1
    while True:
        candidate = f"{base}{suffix}.{i}"
        if not os.path.exists(candidate):
            return candidate
        i += 1


def _ffmpeg_transcode(
    in_path: str,
    *,
    codec: str,
    bitrate_kbps: int,
    ext: str,
    ar: int = 16000,
    ac: int = 1,
    extra: Optional[list[str]] = None,
) -> Optional[str]:
    if not _have_ffmpeg() or not os.path.exists(in_path):
        return None
    out_path = _unique_variant_path(in_path, f"-{codec}{bitrate_kbps}k{ext}")
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        in_path,
        "-vn",
        "-ac",
        str(ac),
        "-ar",
        str(ar),
        "-c:a",
        codec,
        "-b:a",
        f"{bitrate_kbps}k",
    ]
    if extra:
        cmd += extra
    cmd.append(out_path)
    try:
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        if os.path.exists(out_path):
            try:
                logger.info(
                    "音频转码完成：%s -> %s (%s %dkbps)",
                    in_path,
                    out_path,
                    codec,
                    bitrate_kbps,
                )
            except Exception:
                pass
            return out_path
        return None
    except Exception:
        return None


def _ensure_under_size_limit(path: str) -> str:
    """Return a path to a file <= max bytes, with aggressive re-encode steps if needed.

    Policy (no splitting):
      - If over limit and ffmpeg is available, try multiple MP3 re-encodes, progressively lower bitrates.
      - Sequence: 64k → 48k → 40k → 32k → 24k → 16k (mono, 16 kHz).
      - If still over limit, one last attempt at 16k bitrate with 8 kHz sample rate.
      - If all attempts fail or still exceed the limit, return the smallest successful candidate; otherwise the original path.
    """
    limit = _max_upload_bytes()
    if _file_size(path) <= limit:
        return path
    if not _have_ffmpeg():
        return path

    attempts: list[tuple[int, int]] = [
        (64, 16000),
        (48, 16000),
        (40, 16000),
        (32, 16000),
        (24, 16000),
        (16, 16000),
        (16, 8000),   # last resort: lower sample rate
    ]

    best_path = path
    best_size = _file_size(path)

    for br, ar in attempts:
        try:
            cand = _ffmpeg_transcode(path, codec="libmp3lame", bitrate_kbps=br, ext=".mp3", ar=ar, ac=1)
        except Exception:
            cand = None
        if not cand or not os.path.exists(cand):
            continue
        size = _file_size(cand)
        # track smallest candidate regardless
        if size and size < best_size:
            best_path, best_size = cand, size
        if size <= limit:
            try:
                logger.info(
                    "文件过大，已多级降码用于上传：%s -> %s (%dkbps, %dHz, <= %d 字节)",
                    path,
                    cand,
                    br,
                    ar,
                    limit,
                )
            except Exception:
                pass
            return cand

    # No candidate met the cap; return the smallest one we produced (or original)
    try:
        if best_path != path:
            logger.info(
                "文件仍超出上限，使用最小候选：%s（%d 字节）",
                best_path,
                best_size,
            )
    except Exception:
        pass
    return best_path


def openai_transcribe_file(
    file_path: str,
    *,
    response_format: Optional[str] = None,
    timeout: int = 180,
) -> dict[str, Any]:
    """Transcribe an audio or video file using OpenAI's Audio Transcriptions API (SDK only).

    - Uses the official `openai` Python SDK (no HTTP fallback).
    - Keeps `whisper-1` to support response formats like `srt` and `verbose_json`.

    Args:
      file_path: Path to a local audio/video file.
      timeout: Request timeout seconds for the SDK client.

    Returns: {"text": str, ...raw response fields }
    """
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY must be set to use openai_transcribe_file")

    if not os.path.exists(file_path):
        raise FileNotFoundError(file_path)

    # Model is fixed to Whisper v1 for consistency across the project and to enable
    # response_format options like srt/verbose_json used elsewhere in the pipeline.
    used_model = "whisper-1"

    # Ensure file does not exceed upload size; shrink if needed (best-effort)
    upload_path = _ensure_under_size_limit(file_path)

    try:
        from openai import OpenAI  # type: ignore
    except ImportError as e:
        raise RuntimeError(
            "openai SDK is required. Install with: pip install openai"
        ) from e

    client = OpenAI(timeout=timeout)
    with open(upload_path, "rb") as f:
        if response_format:
            resp = client.audio.transcriptions.create(
                model=used_model,
                file=f,
                response_format=response_format,
            )
        else:
            resp = client.audio.transcriptions.create(
                model=used_model,
                file=f,
            )

    # Normalize outputs to the historical structure used by the project
    if response_format and response_format.lower() in {"text", "srt", "vtt"}:
        # For these formats the SDK returns a plain string. Fall back to .text when available.
        text_value = resp if isinstance(resp, str) else getattr(resp, "text", "")
        data: dict[str, Any] = {"text": text_value or ""}
    else:
        # verbose_json/json should be structured; attempt to convert to a dict
        if hasattr(resp, "model_dump"):
            data = getattr(resp, "model_dump")()
        elif hasattr(resp, "to_dict"):
            data = getattr(resp, "to_dict")()
        elif isinstance(resp, dict):
            data = resp  # type: ignore[assignment]
        else:
            # Last resort: keep text only
            data = {"text": getattr(resp, "text", "")}

    if not isinstance(data, dict) or "text" not in data:
        # Keep compatibility expectation: must provide at least text
        raise RuntimeError("openai_transcribe_file: unexpected SDK response structure")

    try:
        text_len = len((data.get("text") or ""))
        logger.info(
            "音频转写成功（SDK）：%s（模型：%s，文本长度：%d）",
            upload_path,
            used_model,
            text_len,
        )
    except Exception:
        pass
    return data


def openai_transcribe_verbose_file(
    file_path: str,
    *,
    timeout: int = 240,
) -> dict[str, Any]:
    """Transcribe with response_format='verbose_json' to obtain segments with timestamps.

    Returns the parsed JSON including `segments`.
    """
    return openai_transcribe_file(
        file_path,
        response_format="verbose_json",
        timeout=timeout,
    )


def _format_ts(seconds: float) -> str:
    ms_total = int(round(seconds * 1000.0))
    h = ms_total // 3_600_000
    rem = ms_total % 3_600_000
    m = rem // 60_000
    rem = rem % 60_000
    s = rem // 1000
    ms = rem % 1000
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def _merge_short_segments(
    segments: list[dict[str, Any]],
    *,
    max_seg_duration: float = 0.6,
    max_gap: float = 0.2,
) -> list[dict[str, Any]]:
    """Optionally merge adjacent short segments.

    - Merge when current and next segments are "short" and close in time.
    - Update end time to the end of the last merged segment.
    - Concatenate text with a single space (will be translated later).
    """
    if not segments:
        return []
    out: list[dict[str, Any]] = []
    buf = None

    def seg_dur(seg: dict[str, Any]) -> float:
        try:
            return float(seg.get("end", 0)) - float(seg.get("start", 0))
        except Exception:
            return 0.0

    for i, seg in enumerate(segments):
        s = float(seg.get("start", 0.0))
        e = float(seg.get("end", 0.0))
        t = (seg.get("text") or "").strip()
        if buf is None:
            buf = {"start": s, "end": e, "text": t}
            continue

        # compute gap from buf to seg
        gap = s - float(buf["end"])
        if seg_dur({"start": buf["start"], "end": buf["end"]}) <= max_seg_duration \
           and seg_dur(seg) <= max_seg_duration and gap <= max_gap:
            # merge
            buf["end"] = e
            if t:
                if buf["text"]:
                    buf["text"] = (buf["text"] + " " + t).strip()
                else:
                    buf["text"] = t
        else:
            out.append(buf)
            buf = {"start": s, "end": e, "text": t}

    if buf is not None:
        out.append(buf)
    return out


def _normalize_cn_line(s: str) -> str:
    # Remove extra spaces, trim, collapse whitespace
    s = (s or "").replace("\u3000", " ").strip()
    # Collapse multiple spaces in Chinese text
    while "  " in s:
        s = s.replace("  " , " ")
    return s


def _batch_translate_to_chinese(texts: list[str]) -> list[str]:
    """Translate short subtitle lines into native, idiomatic Simplified Chinese.

    Uses Gemini. Preserves order and returns one Chinese string per input line.
    Cleans fillers/extra spaces per prompt rules, aiming to avoid translationese.
    """
    if not texts:
        return []
    try:
        from google import genai
        from ..config import config
    except Exception as e:
        raise RuntimeError(
            "Gemini client not available for translation; set up google.genai"
        ) from e

    client = genai.Client()
    model = getattr(config, "worker_model", "gemini-2.5-flash")

    out: list[str] = [""] * len(texts)

    # Chunk to avoid overly long prompts
    chunk_size = 80
    for i in range(0, len(texts), chunk_size):
        chunk = texts[i:i + chunk_size]
        # Format as JSON array to force structure
        lines_payload = json.dumps(chunk, ensure_ascii=False)
        prompt = (
            "You are a native Chinese subtitle translator. Translate the following short "
            "subtitle segments into idiomatic Mainland Simplified Chinese.\n"
            "Rules:\n"
            "- Output a JSON array of strings, one-to-one with the input order.\n"
            "- Keep timing alignment implied by segment order; DO NOT add or remove entries.\n"
            "- Normalize and clean verbal fillers (e.g., 'uh', 'um', 'you know'), and remove extra spaces.\n"
            "- Ensure consistent terminology and proper nouns across the chunk.\n"
            "- Use natural, concise Chinese phrasing suitable for subtitles.\n"
            "- Avoid translationese; prefer idiomatic, spoken Chinese; rephrase or reorder for fluency if needed.\n"
            "- Use Chinese punctuation where appropriate; no extra commentary. OUTPUT ONLY the JSON array.\n\n"
            f"Input lines (JSON array):\n{lines_payload}"
        )
        resp = client.models.generate_content(model=model, contents=[prompt])
        text = (getattr(resp, "text", "") or "").strip()
        # Try to locate JSON array
        start = text.find("[")
        end = text.rfind("]")
        segment_translations: list[str]
        if start != -1 and end != -1 and end > start:
            try:
                segment_translations = json.loads(text[start:end+1])
            except Exception:
                # Fallback: split by newlines 1:1 if the model returned lines
                segment_translations = [ln.strip() for ln in text.splitlines() if ln.strip()]
        else:
            segment_translations = [ln.strip() for ln in text.splitlines() if ln.strip()]

        # Ensure length match; if shorter, pad with originals; if longer, trim
        fixed: list[str] = []
        for j in range(len(chunk)):
            cn = segment_translations[j] if j < len(segment_translations) else chunk[j]
            fixed.append(_normalize_cn_line(cn))
        out[i:i+len(chunk)] = fixed

    return out


def segments_to_chinese_srt(
    segments: list[dict[str, Any]],
    *,
    merge_short: bool = False,
    max_seg_duration: float = 0.6,
    max_gap: float = 0.2,
) -> str:
    """Translate verbose_json segments to Chinese and emit SRT.

    - Preserves each segment's start/end timestamps exactly.
    - Optional: merges adjacent short segments before translation and updates end time accordingly.
    - Each subtitle is a single line (no multi-line wrapping) for strict alignment.
    """
    if not segments:
        return ""

    work = [
        {"start": float(s.get("start", 0.0)), "end": float(s.get("end", 0.0)), "text": (s.get("text") or "").strip()}
        for s in segments
    ]
    if merge_short:
        work = _merge_short_segments(work, max_seg_duration=max_seg_duration, max_gap=max_gap)

    # Translate in batch
    texts = [w.get("text", "") for w in work]
    zh = _batch_translate_to_chinese(texts)

    # Build SRT
    lines: list[str] = []
    for idx, (seg, cn) in enumerate(zip(work, zh), start=1):
        s = _format_ts(seg["start"])  # strict: keep start/end unchanged
        e = _format_ts(seg["end"])    
        cn_line = _normalize_cn_line(cn)
        # single line per cue
        lines.append(str(idx))
        lines.append(f"{s} --> {e}")
        lines.append(cn_line)
        lines.append("")
    return "\n".join(lines).strip() + "\n"


def transcribe_verbose_to_zh_srt_and_burn(
    media_path: str,
    *,
    timeout: int = 240,
    merge_short: bool = False,
    max_seg_duration: float = 0.6,
    max_gap: float = 0.2,
    # styling
    font_name: str = "Noto Sans CJK SC",
    font_size: int = 28,
    color: str = "#FFFFFF",
    outline: int = 2,
    outline_color: str = "#000000",
    shadow: int = 0,
    margin_v: int = 30,
    alignment: int = 2,
    fonts_dir: Optional[str] = None,
) -> dict[str, Any]:
    """End-to-end: verbose_json -> Chinese SRT -> burn into original video.

    - Extract audio when possible for video inputs.
    - Strict timing: preserve start/end per (possibly merged) segment; translation never shifts times.
    - Produces UTF-8 SRT and burns it with controllable style.

    Returns: {"srt_text", "srt_path", "output_path"}
    """
    # 0) If a prior Chinese SRT and/or output video already exist, reuse them.
    try:
        vdir = os.path.dirname(media_path) or "."
        vbase, _ = os.path.splitext(os.path.join(vdir, os.path.basename(media_path)))
        expected_srt = os.path.join(vdir, "subtitle_zh.srt")
        expected_out = f"{vbase}_zh.mp4"

        if os.path.exists(expected_srt) and os.path.getsize(expected_srt) > 0:
            with open(expected_srt, "r", encoding="utf-8", errors="ignore") as f:
                cached_srt = f.read().strip()
            if cached_srt:
                # If also the burned video exists, return immediately
                if os.path.exists(expected_out) and os.path.getsize(expected_out) > 0:
                    return {"srt_text": cached_srt, "srt_path": expected_srt, "output_path": expected_out}
                # Otherwise, proceed to burn using the cached SRT
                from .video_subtitle import burn_subtitles_on_video
                burn_res = burn_subtitles_on_video(
                    media_path,
                    cached_srt,
                    font_name=font_name,
                    font_size=font_size,
                    color=color,
                    outline=outline,
                    outline_color=outline_color,
                    shadow=shadow,
                    margin_v=margin_v,
                    alignment=alignment,
                    fonts_dir=fonts_dir,
                )
                return {
                    "srt_text": cached_srt,
                    "srt_path": burn_res.get("srt_path") if isinstance(burn_res, dict) else expected_srt,
                    "output_path": burn_res.get("output_path") if isinstance(burn_res, dict) else None,
                }
    except Exception:
        # cache check is best-effort; continue with fresh pipeline on errors
        pass

    # 1) Transcribe with segments (reuse cached verbose_json when available)
    path_to_use = media_path
    audio_path = extract_audio_from_video(media_path)
    if audio_path and os.path.exists(audio_path):
        path_to_use = audio_path

    # Attempt to reuse cached verbose_json next to the video
    vdir2 = os.path.dirname(media_path) or "."
    vbase2, _ = os.path.splitext(os.path.join(vdir2, os.path.basename(media_path)))
    vj_cache_path = f"{vbase2}.verbose.json"
    vj = None
    try:
        if os.path.exists(vj_cache_path) and os.path.getsize(vj_cache_path) > 0:
            with open(vj_cache_path, "r", encoding="utf-8", errors="ignore") as f:
                vj = json.load(f)
    except Exception:
        vj = None

    if not (isinstance(vj, dict) and (vj.get("segments") or vj.get("text"))):
        vj = openai_transcribe_verbose_file(
            path_to_use,
            timeout=timeout,
        )
        try:
            with open(vj_cache_path, "w", encoding="utf-8") as f:
                json.dump(vj, f, ensure_ascii=False)
        except Exception:
            pass
    segs = list(vj.get("segments") or [])
    if not segs:
        raise RuntimeError("No segments returned from verbose_json transcription")

    # 2) Translate and build SRT
    srt_text = segments_to_chinese_srt(
        segs,
        merge_short=merge_short,
        max_seg_duration=max_seg_duration,
        max_gap=max_gap,
    )

    # 3) Burn into the original media (prefer original video if exists)
    from .video_subtitle import burn_subtitles_on_video
    # Choose a video path: if original is audio-only, raise
    if not os.path.exists(media_path):
        raise RuntimeError(f"media not found: {media_path}")

    result = burn_subtitles_on_video(
        media_path,
        srt_text,
        font_name=font_name,
        font_size=font_size,
        color=color,
        outline=outline,
        outline_color=outline_color,
        shadow=shadow,
        margin_v=margin_v,
        alignment=alignment,
        fonts_dir=fonts_dir,
    )
    out_path = result.get("output_path") if isinstance(result, dict) else None
    srt_path = result.get("srt_path") if isinstance(result, dict) else None
    return {"srt_text": srt_text, "srt_path": srt_path, "output_path": out_path}
