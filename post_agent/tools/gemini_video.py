"""Gemini helper for understanding videos and generating Chinese SRT narration.

This tool takes a local video file and optional context text (e.g., the
original tweet text) and asks Gemini to produce a concise Chinese SRT
that narrates key visual events. The SRT is saved to disk.
"""

from __future__ import annotations

import logging
import mimetypes
import os
from typing import Any, Optional

from google import genai
from google.genai import types as genai_types

from ..config import config

logger = logging.getLogger(__name__)


def _guess_mime(path: str) -> str:
    mime, _ = mimetypes.guess_type(path)
    return mime or "video/mp4"


def gemini_narrate_video_to_zh_srt(
    video_path: str,
    *,
    context_text: Optional[str] = None,
    model: Optional[str] = None,
    inline_threshold_mb: int = 20,
    fps: Optional[int] = None,
    output_path: Optional[str] = None,
    persist: bool = True,
) -> dict[str, Any]:
    """Generate a Chinese narration SRT describing the video content.

    Saves the SRT to `output_path` (default: `<video_dir>/subtitle_zh.srt`).

    Args:
      video_path: Local path to the video file.
      context_text: Optional tweet text or background context.
      model: Optional Gemini model; defaults to `config.worker_model`.
      inline_threshold_mb: If file size <= this threshold, send inline; else upload.
      fps: Optional sampling fps hint via VideoMetadata.
      output_path: Optional custom output path for the SRT.

    Returns:
      {"srt_text": str, "srt_path": str, "used_model": str, "input_video": str}
    """

    if not os.path.exists(video_path):
        raise FileNotFoundError(video_path)

    used_model = model or getattr(config, "worker_model", "gemini-2.5-flash")
    client = genai.Client()

    # Resolve output (used only when persist=True)
    out_path = output_path or os.path.join(os.path.dirname(video_path) or ".", "subtitle_zh.srt")
    if persist:
        try:
            if os.path.exists(out_path) and os.path.getsize(out_path) > 0:
                with open(out_path, "r", encoding="utf-8", errors="ignore") as f:
                    cached = f.read().strip()
                if cached:
                    return {
                        "srt_text": cached,
                        "srt_path": out_path,
                        "used_model": used_model,
                        "input_video": video_path,
                        "cached": True,
                    }
        except Exception:
            # best-effort; proceed to regenerate on cache read errors
            pass

    # Build contents: prefer inline for small files; otherwise upload and reference.
    mime = _guess_mime(video_path)
    parts: list[Any] = []
    try:
        size_bytes = os.path.getsize(video_path)
    except OSError:
        size_bytes = 0

    threshold = max(1, int(inline_threshold_mb)) * 1024 * 1024
    try:
        if size_bytes and size_bytes <= threshold:
            with open(video_path, "rb") as vf:
                data = vf.read()
            kwargs = {"data": data, "mime_type": mime}
            # Optional fps hint
            if fps is not None:
                kwargs["video_metadata"] = genai_types.VideoMetadata(fps=int(fps))
            parts.append(genai_types.Part(inline_data=genai_types.Blob(**kwargs)))
        else:
            uploaded = client.files.upload(file=video_path)
            parts.append(uploaded)
    except Exception as exc:
        raise RuntimeError(f"Failed to prepare video for Gemini: {exc}")

    # Compose prompt in English; require output as Chinese SRT narration.
    ctx = (context_text or "").strip()
    prompt = (
        "You will watch a video. Produce a concise narration subtitle file in SRT format.\n"
        "Voice & perspective:\n"
        "- Use the voice of an independent AI tech blogger: introduce, comment, or offer brief opinions.\n"
        "- DO NOT speak as the creator/owner of the video or any featured product.\n"
        "- DO NOT USE words like maybe, seems, 似乎，像是. Always be affirmative.\n"
        "Content guidelines:\n"
        "- Keep it factual and measured; avoid marketing language and calls to action.\n"
        "Style & format:\n"
        "- Write subtitles in Simplified Chinese, natural native spoken style, 1–2 short sentences per caption.\n"
        "- voice speed around 4 Chinese characters per second\n"
        "- Output standard SRT text only — no extra comments or Markdown.\n"
    )
    if ctx:
        prompt += f"\nOptional context for reference: {ctx}\n"

    contents: list[Any] = []
    contents.extend(parts)
    contents.append(prompt)

    try:
        resp = client.models.generate_content(model=used_model, contents=contents)
        text = getattr(resp, "text", None) or ""
    except Exception as exc:
        raise RuntimeError(f"Gemini video narration request failed: {exc}")

    srt_text = (text or "").strip()
    if not srt_text:
        raise RuntimeError("Gemini returned empty narration text")

    # Persist SRT for downstream use when requested
    if persist:
        try:
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(srt_text)
        except Exception as exc:
            raise RuntimeError(f"Failed to write SRT to {out_path}: {exc}")

        try:
            logger.info("生成中文解说字幕：%s（模型：%s）", out_path, used_model)
        except Exception:
            pass

    return {
        "srt_text": srt_text,
        "srt_path": out_path if persist else None,
        "used_model": used_model,
        "input_video": video_path,
    }
