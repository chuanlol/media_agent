"""Shared extraction helpers for Twitter payloads.

These functions operate on the raw tweet JSON as returned by the API
documented in doc/api/twitter_search.
"""

from __future__ import annotations

from typing import Any


def _extract_urls(entry: dict[str, Any]) -> list[str]:
    urls: list[str] = []
    entities = entry.get("entities") or {}
    for url in entities.get("urls", []):
        expanded = url.get("expanded_url")
        if expanded:
            urls.append(expanded)
    return urls


def _extract_media(entry: dict[str, Any]) -> list[str]:
    previews: list[str] = []
    entities = entry.get("entities") or {}
    for media in entities.get("media", []):
        media_url = media.get("media_url_https") or media.get("url")
        if media_url:
            previews.append(media_url)

    media_section = entry.get("media") or {}
    for assets in media_section.values():
        if isinstance(assets, list):
            for item in assets:
                media_url = item.get("media_url_https") or item.get("url")
                if media_url:
                    previews.append(media_url)
    return previews


def _extract_author(user_info: Any) -> dict[str, Any]:
    if not isinstance(user_info, dict):
        return {}

    fields = {
        "name": user_info.get("name"),
        "screen_name": user_info.get("screen_name"),
        "followers_count": user_info.get("followers_count"),
        "verified": user_info.get("verified"),
    }
    return {key: value for key, value in fields.items() if value is not None}


def _extract_videos(entry: dict[str, Any]) -> list[dict[str, Any]]:
    videos: list[dict[str, Any]] = []
    seen_ids: set[str] = set()

    def handle(media: Any) -> None:
        if not isinstance(media, dict):
            return

        media_type = media.get("type")
        if media_type and media_type.lower() != "video":
            return

        video_info = media.get("video_info") if isinstance(media.get("video_info"), dict) else None
        variants_source = media.get("variants")
        if video_info and isinstance(video_info.get("variants"), list):
            variants_source = video_info.get("variants")

        variants: list[dict[str, Any]] = []
        for variant in variants_source or []:
            if not isinstance(variant, dict):
                continue
            url = variant.get("url")
            content_type = variant.get("content_type")
            if not url or not content_type:
                continue
            normalized: dict[str, Any] = {"url": url, "content_type": content_type}
            if variant.get("bitrate") is not None:
                normalized["bitrate"] = variant["bitrate"]
            variants.append(normalized)

        if not variants:
            return

        video_id = media.get("id") or media.get("id_str") or media.get("media_key")
        if video_id:
            video_id = str(video_id)
            if video_id in seen_ids:
                return
            seen_ids.add(video_id)

        aspect_ratio = None
        duration = None
        if video_info:
            aspect_ratio = video_info.get("aspect_ratio")
            duration = video_info.get("duration_millis")
        else:
            aspect_ratio = media.get("aspect_ratio")
            duration = media.get("duration")

        video_entry: dict[str, Any] = {"variants": variants}

        if video_id:
            video_entry["id"] = video_id

        if aspect_ratio:
            video_entry["aspect_ratio"] = aspect_ratio

        if duration is not None:
            try:
                video_entry["duration_millis"] = int(duration)
            except (TypeError, ValueError):
                pass

        thumbnail = media.get("media_url_https") or media.get("media_url")
        if thumbnail:
            video_entry["thumbnail"] = thumbnail

        videos.append(video_entry)

    for media in (entry.get("entities") or {}).get("media", []):
        handle(media)

    media_section = entry.get("media") or {}
    for assets in media_section.values():
        if isinstance(assets, list):
            for media in assets:
                handle(media)

    return videos

