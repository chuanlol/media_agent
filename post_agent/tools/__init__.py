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
from .gemini_video import gemini_describe_video_content
from .openai_whisper import (
    openai_transcribe_file,
    openai_transcribe_verbose_file,
    segments_to_chinese_srt,
    transcribe_verbose_to_zh_srt_and_burn,
)
from .rednote_subtitle import rednote_burn_subtitles
from .srt_synthesis import synthesize_narration_from_srt_artifact
from .xhs_publisher import xhs_publish_note
from .firecrawl_search import firecrawl_news_search, firecrawl_lookup_by_url
from .xiaohongshu_api import xhs_recent_notes_24h_for_account
from .platform_tools import set_target_platform, set_platform_and_prepare_scanner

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
    "gemini_describe_video_content",
    # openai whisper
    "openai_transcribe_file",
    "openai_transcribe_verbose_file",
    "segments_to_chinese_srt",
    "transcribe_verbose_to_zh_srt_and_burn",
    # rednote video subtitles
    "rednote_burn_subtitles",
    # srt-based synthesis from artifact
    "synthesize_narration_from_srt_artifact",
    # xhs publisher
    "xhs_publish_note",
    # xhs search
    "xhs_recent_notes_24h_for_account",
    # firecrawl search
    "firecrawl_news_search",
    "firecrawl_lookup_by_url",
    # platform helpers
    "set_target_platform",
    "set_platform_and_prepare_scanner",
]
