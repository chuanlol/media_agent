from __future__ import annotations

import os
import logging
import subprocess
import tempfile
from typing import Any, Optional, List, Tuple
from .artifacts import save_file_as_artifact

try:
    # Optional import; only available when invoked as an ADK tool
    from google.adk.tools import ToolContext  # type: ignore
except Exception:  # pragma: no cover
    ToolContext = object  # type: ignore

from . import cosyvoice_tts as _cosy

logger = logging.getLogger(__name__)


def _safe_out_video_path(input_video: str, suffix: str = "_narration_zh.mp4") -> str:
    """Return a safe output path by adding suffix before extension.

    If the candidate exists, append an incrementing numeric extension.
    """
    base, _ext = os.path.splitext(input_video)
    candidate = base + suffix
    if not os.path.exists(candidate):
        return candidate
    i = 1
    while True:
        p = f"{base}{suffix}.{i}"
        if not os.path.exists(p):
            return p
        i += 1


def _replace_video_audio(video_path: str, audio_path: str, out_path: Optional[str] = None) -> str:
    """Replace the video's audio track with the given WAV, copying video.

    - By default, writes the output MP4 next to the input video using a safe suffix.
    - Returns the output video path.
    """
    if not os.path.exists(video_path):
        raise RuntimeError(f"video not found: {video_path}")
    if not os.path.exists(audio_path):
        raise RuntimeError(f"audio not found: {audio_path}")
    if out_path is None:
        out_path = _safe_out_video_path(video_path)
    try:
        os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    except Exception:
        pass
    try:
        logger.info("Replacing video audio: src_video=%s audio=%s out=%s", video_path, audio_path, out_path)
    except Exception:
        pass
    cmd = [
        "ffmpeg", "-y",
        "-i", video_path,
        "-i", audio_path,
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-c:v", "copy",
        "-c:a", "aac",
        "-shortest",
        out_path,
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    try:
        logger.info("Narrated video written: %s", out_path)
    except Exception:
        pass
    return out_path


def _time_stretch_wav(in_path: str, factor: float) -> str:
    """Time-stretch a WAV using ffmpeg atempo within 0.5–2.0 per pass.

    For our use case we clamp factor to [0.8, 1.2] before calling this.
    Returns the path to the stretched file (temp).
    """
    factor = max(0.5, min(2.0, float(factor)))
    out_path = os.path.join(tempfile.gettempdir(), next(tempfile._get_candidate_names()) + "_stretch.wav")
    cmd = [
        "ffmpeg", "-y", "-i", in_path, "-filter:a", f"atempo={factor:.6f}", "-ar", "24000", "-ac", "1", out_path
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    return out_path


def _synthesize_from_srt_text(video_path: str, srt_text: str, *, voice: Optional[str] = None) -> dict[str, Any]:
    """Core synthesis using provided SRT text. Shared by both entry points.

    Implementation notes:
    - Do NOT adjust CosyVoice speech_rate.
    - When a segment exceeds its window, first borrow from adjacent gaps, then apply atempo up to 1.2x.
    - Never trim TTS content; return a structured error if >1.2x is required.
    """
    if not video_path or not os.path.exists(video_path):
        raise RuntimeError("video_path is required and must exist")
    if not (srt_text or "").strip():
        raise RuntimeError("SRT text is empty")

    entries: List[Tuple[int, int, str]] = _cosy._parse_srt_entries(srt_text)
    if not entries:
        raise RuntimeError("No valid entries parsed from SRT artifact")

    api_key = os.environ.get("DASHSCOPE_API_KEY")
    if not api_key:
        raise RuntimeError("DASHSCOPE_API_KEY must be set for CosyVoice TTS")

    voice_id = voice or os.environ.get("COSYVOICE_VOICE") or "longxiaoxia_v2"
    tts_model = "cosyvoice-v2"

    parts: list[str] = []

    # Prepare initial pending gap (leading silence before first entry)
    first_start_ms = entries[0][0]
    pending_gap_ms = max(0, first_start_ms)

    tmp_for_cleanup: list[str] = []
    try:
        for idx, (start_ms, end_ms, text) in enumerate(entries):
            # Compute window and available adjacent gaps
            window_sec = max((end_ms - start_ms) / 1000.0, 0.05)
            before_gap_sec = max(0.0, pending_gap_ms / 1000.0)
            next_gap_ms = 0
            if idx + 1 < len(entries):
                next_start_ms = entries[idx + 1][0]
                next_gap_ms = max(0, next_start_ms - end_ms)
            after_gap_sec = max(0.0, next_gap_ms / 1000.0)

            # Synthesize without explicit speech_rate
            seg_path = _cosy._cosyvoice_synthesize(
                text, voice=voice_id, model=tts_model, api_key=api_key, speech_rate=None
            )
            seg_dur = _cosy._probe_duration_seconds(seg_path)
            working = seg_path
            tmp_for_cleanup.append(seg_path)

            if seg_dur <= window_sec + 1e-3:
                # Emit previous gap (no borrowing needed)
                if before_gap_sec > 0:
                    _sil = _cosy._gen_silence_wav(before_gap_sec)
                    parts.append(_sil)
                    tmp_for_cleanup.append(_sil)
                # Center-pad inside window
                pad = max(window_sec - seg_dur, 0.0)
                left = pad / 2.0
                right = pad - left
                if left > 0:
                    _sil_l = _cosy._gen_silence_wav(left)
                    parts.append(_sil_l)
                    tmp_for_cleanup.append(_sil_l)
                parts.append(working)
                if right > 0:
                    _sil_r = _cosy._gen_silence_wav(right)
                    parts.append(_sil_r)
                    tmp_for_cleanup.append(_sil_r)
                # Next pending gap is the original after-gap
                pending_gap_ms = next_gap_ms
            else:
                # Need more time: try borrowing from adjacent gaps first
                extra_needed = seg_dur - window_sec
                # Split borrow half/half where possible
                borrow_before = min(before_gap_sec, extra_needed / 2.0)
                remaining = extra_needed - borrow_before
                borrow_after = min(after_gap_sec, remaining)
                eff_window = window_sec + borrow_before + borrow_after

                if seg_dur > eff_window + 1e-3:
                    # Not enough silence; accelerate only (no trim)
                    factor_needed = seg_dur / max(eff_window, 1e-3)
                    if factor_needed > 1.2 + 1e-3:
                        # Respect the upper bound; return structured error with exact SRT index
                        return {
                            "success": False,
                            "error": "SEGMENT_ATEMPO_LIMIT",
                            "message": f"Segment requires atempo {factor_needed:.2f} (>1.2). Adjust SRT timings.",
                            "srt_index": idx + 1,
                            "segment_text": text,
                            "seg_duration_sec": float(seg_dur),
                            "window_sec": float(window_sec),
                            "borrow_before_sec": float(borrow_before),
                            "borrow_after_sec": float(borrow_after),
                            "effective_window_sec": float(eff_window),
                            "video_path": video_path,
                        }
                    # Apply acceleration
                    stretched = _time_stretch_wav(working, factor_needed)
                    tmp_for_cleanup.append(stretched)
                    working = stretched
                    seg_dur = _cosy._probe_duration_seconds(working)
                    # After acceleration, it must fit
                    # Emit (before_gap - borrow_before) as actual silence
                    remain_before = max(before_gap_sec - borrow_before, 0.0)
                    if remain_before > 0:
                        _sil_rb = _cosy._gen_silence_wav(remain_before)
                        parts.append(_sil_rb)
                        tmp_for_cleanup.append(_sil_rb)
                    # No interior padding needed when longer originally
                    parts.append(working)
                    # Reduce next gap by borrow_after
                    pending_gap_ms = max(0, next_gap_ms - int(round(borrow_after * 1000)))
                else:
                    # Fits after borrowing without acceleration
                    remain_before = max(before_gap_sec - borrow_before, 0.0)
                    if remain_before > 0:
                        _sil_rb2 = _cosy._gen_silence_wav(remain_before)
                        parts.append(_sil_rb2)
                        tmp_for_cleanup.append(_sil_rb2)
                    parts.append(working)
                    pending_gap_ms = max(0, next_gap_ms - int(round(borrow_after * 1000)))

        merged = _cosy._concat_wavs(parts)
        # Normalize format and write to a temporary location to avoid persisting locally
        tmpdir = tempfile.mkdtemp(prefix="cosy_narr_")
        out_path = os.path.join(tmpdir, "narration_zh.wav")
        if merged != out_path:
            cmd = [
                "ffmpeg", "-y", "-i", merged, "-ar", "24000", "-ac", "1", out_path
            ]
            subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
            # Cleanup intermediate merged file
            try:
                if merged and os.path.exists(merged):
                    os.remove(merged)
            except Exception:
                pass

        # Check durations before any adjustment: return error if audio > video
        try:
            vdur = _cosy._probe_duration_seconds(video_path)
            adur = _cosy._probe_duration_seconds(out_path)
        except Exception:
            vdur, adur = 0.0, 0.0
        if vdur > 0 and adur > vdur + 0.05:
            try:
                logger.warning(
                    "Narration audio longer than video: audio=%.3fs video=%.3fs (path=%s)",
                    float(adur), float(vdur), out_path,
                )
            except Exception:
                pass
            return {
                "success": False,
                "error": "AUDIO_LONGER_THAN_VIDEO",
                "message": f"Narration audio {adur:.3f}s exceeds video {vdur:.3f}s. Adjust SRT timings.",
                "audio_duration_sec": float(adur),
                "video_duration_sec": float(vdur),
                "video_path": video_path,
            }

        # Optionally fit to video length to avoid trailing mismatch
        out_path = _cosy.fit_audio_to_video(out_path, video_path)
        try:
            dur = _cosy._probe_duration_seconds(out_path)
            logger.info("Narration WAV synthesized: %s (duration=%.3fs, segments=%d)", out_path, float(dur), len(entries))
        except Exception:
            pass

        return {"audio_path": out_path, "video_path": video_path}
    finally:
        # best-effort cleanup for tmp synth/stretch/trim artifacts (silences are auto temp files too)
        try:
            for p in tmp_for_cleanup:
                if p and os.path.exists(p):
                    os.remove(p)
        except Exception:
            pass


async def synthesize_narration_from_srt_artifact(
    video_path: str,
    *,
    voice: Optional[str] = None,
    tool_context: ToolContext | None = None,
) -> dict[str, Any]:
    """Synthesize narration WAV from the 'subtitle_zh.srt' artifact and replace video audio.

    Behavior matches _synthesize_from_srt_text. Writes `narration_zh.wav` next
    to the video, then replaces the video's audio track with this narration.
    Saves the final narrated video as an Artifact when tool_context is present.
    Returns {"audio_path", "video_path", "output_video_path", "artifact_filename"?, "artifact_version"?}.
    """
    # Load SRT from artifact (ADK environment)
    srt_text: Optional[str] = None
    if tool_context is not None:
        try:
            part = await tool_context.load_artifact("subtitle_zh.srt")  
            if part and getattr(part, "inline_data", None) and getattr(part.inline_data, "data", None):
                raw = part.inline_data.data
                srt_text = raw.decode("utf-8", errors="ignore") if isinstance(raw, (bytes, bytearray)) else str(raw)
        except Exception:
            srt_text = None
    if not srt_text:
        raise RuntimeError("'subtitle_zh.srt' artifact not found. Run srt_generator first.")

    # 1) Synthesize the aligned narration WAV
    result = _synthesize_from_srt_text(video_path, srt_text, voice=voice)
    if isinstance(result, dict) and result.get("success") is False:
        # Propagate synthesis error (e.g., audio longer than video, atempo limit)
        return result
    audio_path = result.get("audio_path") if isinstance(result, dict) else None
    if not audio_path or not os.path.exists(audio_path):
        return result

    # 2) Replace the video's audio track with the synthesized narration
    try:
        safe_out = _safe_out_video_path(video_path)
        output_video_path = _replace_video_audio(video_path, audio_path, out_path=safe_out)
    except Exception as e:
        # If replacement fails, still return the audio for manual handling
        try:
            logger.exception("Failed to replace video audio: %s", str(e))
        except Exception:
            pass
        return {
            **result,
            "success": False,
            "error": "AUDIO_REPLACE_FAILED",
            "message": str(e),
        }

    out: dict[str, Any] = {**result, "output_video_path": output_video_path}

    # 3) Persist the final video to artifacts (ADK environment) with unified name, then clean up
    if tool_context is not None:
        try:
            version = await save_file_as_artifact(
                tool_context,
                filename="video_zh.mp4",
                src_path=output_video_path,
                mime_type="video/mp4",
                delete_after=False,
            )
            out["artifact_filename"] = "video_zh.mp4"
            out["artifact_version"] = version
            try:
                logger.info(
                    "Narrated video artifact saved: filename=%s version=%s path=%s",
                    "video_zh.mp4",
                    str(version),
                    output_video_path,
                )
            except Exception:
                pass
        except Exception:
            # Best-effort artifact persistence; keep primary output on disk
            pass

    return out
