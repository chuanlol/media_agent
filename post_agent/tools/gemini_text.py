"""Gemini text helper functions (e.g., translation).

Provides a small utility to translate SRT subtitle content into Simplified Chinese
while preserving numbering and timestamps.
"""

from __future__ import annotations

from typing import Any

from google import genai

from ..config import config


def translate_srt_to_chinese(srt_text: str) -> str:
    """Translate SRT subtitle text into Simplified Chinese, preserving timing.

    The output is a valid SRT file content:
    - Keep numbering and timestamps unchanged
    - Replace only the subtitle text lines with natural Simplified Chinese
    - Maintain line breaks; avoid adding extra commentary or metadata
    """

    if not srt_text or not isinstance(srt_text, str):
        raise RuntimeError("translate_srt_to_chinese requires non-empty SRT text")

    prompt = (
        "You are given a subtitle file in SRT format. Translate all subtitle text into "
        "natural Simplified Chinese while preserving the SRT structure.\n\n"
        "Rules:\n"
        "- Keep numbering and timestamps exactly as-is.\n"
        "- Replace only the subtitle lines with Chinese.\n"
        "- Keep each subtitle concise and readable.\n"
        "- Do not add extra commentary. Output only valid SRT content.\n\n"
        "Input SRT follows:\n\n"
        f"{srt_text}"
    )

    client = genai.Client()
    model = getattr(config, "worker_model", "gemini-2.5-flash")
    resp = client.models.generate_content(model=model, contents=[prompt])
    text = getattr(resp, "text", "")
    return text.strip()

