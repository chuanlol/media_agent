"""Utility tools exposed to the post agent (package namespace).

This package splits the former monolithic `tools.py` into focused modules,
while preserving the original public API via re-exports.
"""

from .twitter_api import (
    twitter_search,
    twitter_fetch_context,
)
from .twitter_media import twitter_collect_media_urls, download_twitter_media
from .md2card_api import md2card_generate
from .gemini_image import gemini_describe_images
from .gemini_video import gemini_narrate_video_to_zh_srt
from .openai_whisper import (
    openai_transcribe_file,
    openai_transcribe_verbose_file,
    segments_to_chinese_srt,
    transcribe_verbose_to_zh_srt_and_burn,
)
from .rednote_subtitle import rednote_burn_subtitles
from .srt_synthesis import synthesize_narration_from_srt_artifact, synthesize_narration_from_srt_file

__all__ = [
    # twitter
    "twitter_search",
    "twitter_fetch_context",
    # media helpers
    "twitter_collect_media_urls",
    "download_twitter_media",
    # md2card
    "md2card_generate",
    # gemini
    "gemini_describe_images",
    "gemini_narrate_video_to_zh_srt",
    # openai whisper
    "openai_transcribe_file",
    "openai_transcribe_verbose_file",
    "segments_to_chinese_srt",
    "transcribe_verbose_to_zh_srt_and_burn",
    # rednote video subtitles
    "rednote_burn_subtitles",
    # srt-based synthesis from artifact
    "synthesize_narration_from_srt_artifact",
    # srt-based synthesis from local file
    "synthesize_narration_from_srt_file",
]
