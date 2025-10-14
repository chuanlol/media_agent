
from __future__ import annotations

import logging
import os
import subprocess
import shutil
from typing import Any, Optional
from .artifacts import save_bytes_artifact, save_file_as_artifact
try:
    from google.adk.tools import ToolContext  # type: ignore
except Exception:  # pragma: no cover
    ToolContext = object  # type: ignore

from .openai_whisper import openai_transcribe_verbose_file, segments_to_chinese_srt
from .storage_utils import _storage_root, _ensure_dir

logger = logging.getLogger(__name__)


async def rednote_burn_subtitles(
    video_path: str,
    *,
    tool_context: Optional["ToolContext"] = None,
) -> dict[str, Any]:
    """Transcribe to Chinese SRT and burn it into the video, ADK-native.

    This tool uses a temporary directory for intermediate files and saves final
    outputs as artifacts (no persistent local files):
    - subtitle_zh.srt (SRT bytes)
    - video_zh.mp4 (burned video)
    """
    if not video_path or not os.path.exists(video_path):
        raise RuntimeError("video_path is required and must exist")
    if video_path.lower().endswith(".m3u8"):
        raise RuntimeError("HLS playlist (.m3u8) is not supported for burning")
    if tool_context is None:
        raise RuntimeError("ADK ToolContext is required for rednote_burn_subtitles")

    # ADK path: generate SRT and burn into a temp directory; then save as artifacts
    try:
        vj = openai_transcribe_verbose_file(video_path)
        segs = list((vj or {}).get("segments") or [])
        if not segs:
            raise RuntimeError("No segments returned from verbose_json transcription")
        srt_text = segments_to_chinese_srt(
            segs, merge_short=True, max_seg_duration=0.6, max_gap=0.2
        )
    except Exception as e:
        return {
            "video_path": video_path,
            "success": False,
            "error": "TRANSCRIBE_FAILED",
            "message": str(e),
        }

    # Burn subtitles using a temporary directory; we will then persist to storage
    # alongside the source only when the source is already under storage/.
    from .video_subtitle import burn_subtitles_on_video, _safe_out_path
    import tempfile
    temp_dir = tempfile.mkdtemp(prefix="xhs_burn_")
    try:
        burn_res = burn_subtitles_on_video(
            video_path,
            srt_text,
            dest_dir=temp_dir,
            font_size=28,
            color="#FFFFFF",
            outline=2,
            outline_color="#000000",
            shadow=0,
            margin_v=30,
            alignment=2,
        )
        output_path = burn_res.get("output_path") if isinstance(burn_res, dict) else None
        if not output_path or not os.path.exists(output_path):
            return {"video_path": video_path, "success": False, "error": "BURN_FAILED"}

        # Also persist the burned video to storage/ for local reuse (only if the
        # source video resides under storage/). No cross-copy into storage otherwise.
        storage_path: str | None = None
        try:
            storage_root = os.path.abspath(_storage_root())
            src_dir = os.path.abspath(os.path.dirname(video_path))
            # If source is under storage/, save next to it; otherwise skip local copy
            if os.path.commonpath([src_dir, storage_root]) == storage_root:
                target_dir = src_dir
                _ensure_dir(target_dir)
                # Reuse naming convention: <basename>_zh.mp4 with automatic de-dup
                target_path = _safe_out_path(os.path.join(target_dir, os.path.basename(video_path)))
                shutil.copy2(output_path, target_path)
                storage_path = target_path
        except Exception:
            # Best-effort storage persistence; continue even if copy fails
            storage_path = None

        # Save SRT and video as artifacts with unified names
        srt_version = await save_bytes_artifact(
            tool_context,
            filename="subtitle_zh.srt",
            data=srt_text.encode("utf-8"),
            mime_type="application/x-subrip; charset=utf-8",
        )
        vid_version = await save_file_as_artifact(
            tool_context,
            filename="video_zh.mp4",
            src_path=output_path,
            mime_type="video/mp4",
            delete_after=True,
        )

        out = {
            "video_path": video_path,
            "srt_text": srt_text,
            "srt_path": None,
            "output_path": None,
            "storage_path": storage_path,
            "video_artifact_filename": "video_zh.mp4",
            "video_artifact_version": vid_version,
            "srt_artifact_filename": "subtitle_zh.srt",
            "srt_artifact_version": srt_version,
            "success": True,
        }
        return out
    finally:
        # Best-effort cleanup of temporary outputs
        try:
            for fn in os.listdir(temp_dir):
                fp = os.path.join(temp_dir, fn)
                try:
                    os.remove(fp)
                except Exception:
                    pass
            os.rmdir(temp_dir)
        except Exception:
            pass
    # Unreachable
