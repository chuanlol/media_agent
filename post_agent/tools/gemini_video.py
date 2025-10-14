"""Gemini video description helper.

Produces a concise Chinese description of the video's visual content for
downstream SRT generation. Prompts and comments are in English.
"""

from __future__ import annotations

import logging
import os
from typing import Any, Optional
import mimetypes
import tempfile
import subprocess

from google.genai import types as genai_types

from google import genai

logger = logging.getLogger(__name__)


def gemini_describe_video_content(
    video_path: str,
    *,
    context_text: Optional[str] = None,
) -> dict[str, Any]:
    """Generate a Chinese narration SRT that describes the visual content.

    Returns: {"description_text": str, "used_model": str, "input_video": str}
      - description_text now contains Standard SRT text in Simplified Chinese.
    """
    if not os.path.exists(video_path):
        raise FileNotFoundError(video_path)

    # Use a fixed Pro model for higher quality understanding.
    used_model = "gemini-2.5-pro"
    client = genai.Client()

    # Build contents without relying on the Files API (works across providers).
    # Prefer inline bytes for small files (< ~18MB). For larger files, sample frames.
    max_inline_bytes = 18 * 1024 * 1024  # headroom under the 20MB guidance
    file_size = os.path.getsize(video_path)

    parts: list[genai_types.Part] = []
    mime, _ = mimetypes.guess_type(video_path)
    if not mime:
        mime = "video/mp4"

    if file_size <= max_inline_bytes:
        # Inline the video directly
        try:
            with open(video_path, "rb") as f:
                data = f.read()
            parts.append(genai_types.Part.from_bytes(data=data, mime_type=mime))
        except Exception as exc:
            raise RuntimeError(f"Failed to read video bytes: {exc}")
    else:
        # Sample representative frames using ffmpeg to avoid large uploads
        frames = _sample_video_frames(video_path, max_frames=12)
        if not frames:
            raise RuntimeError("Failed to sample frames from large video for Gemini input")
        for b in frames:
            parts.append(genai_types.Part.from_bytes(data=b, mime_type="image/jpeg"))

    # Compose prompt in English; require output as Chinese SRT (plain text).
    ctx = (context_text or "").strip()
    prompt = (
        "You will be given a video.\n"
        "Produce a well-formed narration SRT in Simplified Chinese that describes the visual content only.\n\n"
        "Requirements:\n"
        "- Output format: Standard SRT only (no Markdown, no code fences, no extra commentary).\n"
        "- Timestamps: HH:MM:SS,mmm -> HH:MM:SS,mmm; start near 00:00:00,000; ensure strictly increasing and non-overlapping.\n"
        "- Duration: typically 2–5 seconds per cue; adjust naturally to the scene pace.\n"
        "- Language & tone: Simplified Chinese, objective, concise, affirmative.\n"
        "- Do not transcribe audio speech; focus on visuals.\n"
    )
    if ctx:
        prompt += (
            "\nOptional context:\n"
            f"{ctx}\n"
        )

    contents: list[Any] = [*parts, prompt]

    try:
        resp = client.models.generate_content(model=used_model, contents=contents)
        text = getattr(resp, "text", None) or ""
    except Exception as exc:
        raise RuntimeError(f"Gemini video description request failed: {exc}")

    description_text = (text or "").strip()
    if not description_text:
        raise RuntimeError("Gemini returned empty description text")

    try:
        logger.info("Generated video content description (model=%s)", used_model)
    except Exception:
        pass
    return {"description_text": description_text, "used_model": used_model, "input_video": video_path}


def _sample_video_frames(video_path: str, *, max_frames: int = 12) -> list[bytes]:
    """Extract up to `max_frames` JPEG frames uniformly across the video.

    Uses ffmpeg if available; falls back to the first frame only via ffmpeg if
    uniform sampling fails. Returns a list of JPEG byte arrays.
    """
    if max_frames <= 0:
        max_frames = 1

    # Prefer uniform sampling across duration using fps filter if possible.
    # We do this in a temp directory and read back the bytes.
    tmpdir = tempfile.mkdtemp(prefix="gemini_frames_")
    pattern = os.path.join(tmpdir, "frame_%03d.jpg")

    def _run_ffmpeg(cmd: list[str]) -> bool:
        try:
            subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
            return True
        except Exception:
            return False

    # Try to get duration to compute fps ≈ max_frames / duration
    duration = _probe_duration_seconds(video_path)
    if duration > 0:
        fps = max(0.5, min(2.0, max_frames / max(duration, 1.0)))
        cmd = [
            "ffmpeg", "-y", "-i", video_path,
            "-vf", f"fps={fps:.3f}",
            "-frames:v", str(max_frames),
            pattern,
        ]
        ok = _run_ffmpeg(cmd)
    else:
        # No duration info: sample first N frames at 1 fps
        cmd = [
            "ffmpeg", "-y", "-i", video_path,
            "-vf", "fps=1",
            "-frames:v", str(max_frames),
            pattern,
        ]
        ok = _run_ffmpeg(cmd)

    if not ok:
        # Fallback: try extracting just the first frame
        single = os.path.join(tmpdir, "frame_001.jpg")
        cmd = ["ffmpeg", "-y", "-i", video_path, "-frames:v", "1", single]
        if not _run_ffmpeg(cmd):
            return []

    # Collect frames (sorted) and read bytes
    frames: list[bytes] = []
    try:
        files = sorted([f for f in os.listdir(tmpdir) if f.lower().endswith(".jpg")])
        for name in files[:max_frames]:
            p = os.path.join(tmpdir, name)
            try:
                with open(p, "rb") as fp:
                    frames.append(fp.read())
            except Exception:
                continue
    finally:
        # Best-effort cleanup
        try:
            for f in os.listdir(tmpdir):
                try:
                    os.remove(os.path.join(tmpdir, f))
                except Exception:
                    pass
            os.rmdir(tmpdir)
        except Exception:
            pass

    return frames


def _probe_duration_seconds(path: str) -> float:
    """Return media duration in seconds using ffprobe, or 0.0 on failure."""
    try:
        cmd = [
            "ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", path
        ]
        out = subprocess.check_output(cmd, stderr=subprocess.DEVNULL)
        import json as _json
        info = _json.loads(out.decode("utf-8", errors="ignore"))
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
