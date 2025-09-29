"""Twitter media helpers: collect URLs and download media locally."""

from __future__ import annotations

import logging
import os
from typing import Any, Optional

from .twitter_utils import _extract_media, _extract_videos
import mimetypes

from .storage_utils import (
    _ensure_dir,
    _storage_root,
    download_file,
    find_existing_downloaded_file,
    _safe_basename_from_url,
)

logger = logging.getLogger(__name__)

def twitter_collect_media_urls(entry: dict[str, Any]) -> dict[str, Any]:
    """Collect image and video URLs from a raw Twitter entry object.

    Returns:
      {
        "image_urls": [str, ...],
        "video_variants": [ {"url": str, "content_type": str, "bitrate": int?}, ... ]
      }
    """
    image_urls: list[str] = _extract_media(entry)
    video_variants: list[dict[str, Any]] = []
    for v in _extract_videos(entry):
        for variant in v.get("variants", []):
            video_variants.append(variant)
    return {"image_urls": image_urls, "video_variants": video_variants}


def download_twitter_media(
    tweet_raw: dict[str, Any],
    *,
    subdir: Optional[str] = None,
    download_all_variants: bool = False,
    timeout: int = 90,
) -> dict[str, Any]:
    """Download all media (images and videos) from a raw tweet JSON to storage/.

    Args:
      tweet_raw: Raw tweet object as returned by the twitter_search API.
      subdir: Optional subdirectory under storage/ (default: twitter/<tweet_id>).
      download_all_variants: If True, download all video variants; otherwise pick a best
        single variant (highest bitrate MP4 preferred; else first available).
      timeout: Per-request timeout seconds.

    Returns:
      {
        "images": [{"url", "path", "mime_type", "size_bytes"}, ...],
        "videos": [{"url", "path", "mime_type", "size_bytes", "bitrate"?}, ...],
        "skipped": [{"url", "reason"}, ...],
        "storage_dir": "storage/..."
      }
    """
    tweet_id = str(tweet_raw.get("tweet_id") or tweet_raw.get("id_str") or "unknown")
    base_dir = _storage_root()
    use_dir = subdir or os.path.join("twitter", tweet_id)
    dest_dir = _ensure_dir(os.path.join(base_dir, use_dir))

    collected = twitter_collect_media_urls(tweet_raw)
    image_urls = list(dict.fromkeys(collected.get("image_urls") or []))  # dedupe
    variants = collected.get("video_variants") or []

    images: list[dict[str, Any]] = []
    videos: list[dict[str, Any]] = []
    skipped: list[dict[str, str]] = []

    # Download images (skip if found locally)
    for url in image_urls:
        try:
            existing = find_existing_downloaded_file(url, dest_dir)
            if existing and os.path.exists(existing):
                images.append({
                    "path": existing,
                    "filename": os.path.basename(existing),
                    "mime_type": mimetypes.guess_type(existing)[0] or "",
                    "size_bytes": os.path.getsize(existing),
                    "url": url,
                })
                continue
            meta = download_file(url, dest_dir=dest_dir, timeout=timeout)
            images.append(meta)
        except Exception as exc:
            skipped.append({"url": url, "reason": str(exc)})

    # Decide which video variants to download
    to_download: list[dict[str, Any]] = []
    if download_all_variants:
        to_download = variants
    else:
        # Prefer highest-bitrate MP4, else first available
        mp4s = [v for v in variants if (v.get("content_type") or "").startswith("video/")]
        if mp4s:
            mp4s_sorted = sorted(
                mp4s,
                key=lambda v: int(v.get("bitrate", 0) or 0),
                reverse=True,
            )
            to_download = [mp4s_sorted[0]]
        elif variants:
            to_download = [variants[0]]

    # Download videos (including m3u8 playlists as files if present; skip if found locally)
    for v in to_download:
        vurl = v.get("url")
        if not vurl:
            continue
        try:
            # Prefer matching files with the same extension as the variant URL
            existing = None
            base = _safe_basename_from_url(vurl)
            stem, ext = os.path.splitext(base)
            if ext:
                exact = os.path.join(dest_dir, stem + ext)
                if os.path.exists(exact):
                    existing = exact
                else:
                    # Look for numbered variants like <stem>-N<ext>
                    for name in sorted(os.listdir(dest_dir)):
                        if name.startswith(stem + "-") and name.endswith(ext):
                            existing = os.path.join(dest_dir, name)
                            break

            # No generic stem-based fallback here to avoid mismatching audio files.

            if existing and os.path.exists(existing):
                meta = {
                    "path": existing,
                    "filename": os.path.basename(existing),
                    "mime_type": mimetypes.guess_type(existing)[0] or "",
                    "size_bytes": os.path.getsize(existing),
                    "url": vurl,
                }
            else:
                meta = download_file(vurl, dest_dir=dest_dir, timeout=timeout)
            if "bitrate" in v and v["bitrate"] is not None:
                meta["bitrate"] = v["bitrate"]
            videos.append(meta)
        except Exception as exc:
            skipped.append({"url": vurl, "reason": str(exc)})

    result = {
        "images": images,
        "videos": videos,
        "skipped": skipped,
        "storage_dir": dest_dir,
    }

    try:
        logger.info(
            "媒体下载完成：图片 %d 张，视频 %d 个（目录：%s）",
            len(images),
            len(videos),
            dest_dir,
        )
    except Exception:
        pass

    return result
