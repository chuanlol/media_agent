
from __future__ import annotations

import logging
import os
import subprocess
from typing import Any, Optional

from .openai_whisper import transcribe_verbose_to_zh_srt_and_burn
from .srt_synthesis import synthesize_narration_from_srt_file
from . import cosyvoice_tts as _cosy

logger = logging.getLogger(__name__)


def rednote_burn_subtitles(video_path: str) -> dict[str, Any]:
    """Burn Simplified Chinese subtitles for a given local video file.

    This helper is for cases where the caller already has a local video path
    (e.g., from post_planner's `twitter_local_media`), and does not need to
    fetch/prepare tweet metadata.

    Returns: {"video_path", "srt_text", "srt_path", "output_path"}
    """
    if not video_path or not os.path.exists(video_path):
        raise RuntimeError("video_path is required and must exist")
    if video_path.lower().endswith(".m3u8"):
        raise RuntimeError("HLS playlist (.m3u8) is not supported for burning")

    try:
        logger.info("开始生成中文字幕并烧录：%s", video_path)
    except Exception:
        pass

    res = transcribe_verbose_to_zh_srt_and_burn(
        video_path,
        merge_short=True,
        max_seg_duration=0.6,
        max_gap=0.2,
        font_size=28,
        color="#FFFFFF",
        outline=2,
        outline_color="#000000",
        shadow=0,
        margin_v=30,
        alignment=2,
    )
    out = {
        "video_path": video_path,
        "srt_text": res.get("srt_text") if isinstance(res, dict) else None,
        "srt_path": res.get("srt_path") if isinstance(res, dict) else None,
        "output_path": res.get("output_path") if isinstance(res, dict) else None,
    }
    try:
        logger.info(
            "字幕生成完成：SRT=%s，输出视频=%s",
            out.get("srt_path") or "<memory>",
            out.get("output_path") or "<none>",
        )
    except Exception:
        pass
    return out