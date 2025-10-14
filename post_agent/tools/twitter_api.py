"""Twitter search and fetch tools.

Docs: see doc/api/twitter_search
"""

from __future__ import annotations

import logging
import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Optional
import datetime as _dt

from .twitter_utils import _extract_author, _extract_media, _extract_urls, _extract_videos
from .twitter_media import download_twitter_media, twitter_collect_media_urls
from .gemini_image import gemini_describe_images
from .openai_whisper import (
    openai_transcribe_verbose_file,
    extract_audio_from_video,
)
from .gemini_video import gemini_describe_video_content
from google.genai import types as genai_types

try:
    # Optional import; only available when invoked as an ADK tool
    from google.adk.tools import ToolContext  # type: ignore
except Exception:  # pragma: no cover
    ToolContext = object  # type: ignore


TWITTER_SEARCH_ENDPOINT = "https://api.302.ai/tools/twitter/web/fetch_search_timeline"
_DEFAULT_SEARCH_TYPE = "Top"

# Module-local cache of the most recent raw timeline map (tweet_id -> raw entry)
_LATEST_TIMELINE_RAW_BY_ID: dict[str, Any] = {}

logger = logging.getLogger(__name__)


def twitter_search(
    keyword: str,
    cursor: Optional[str] = None,
    within_24h: bool = False,
    min_likes: Optional[int] = None,
) -> dict[str, Any]:
    """Return high-signal tweets for the supplied keyword(English).

    Only English or Chinese tweets are returned. If `min_likes` is provided,
    we filter by aggregated favorites strictly greater than that threshold
    (main tweet + first-level quoted tweet when present). If `min_likes` is
    omitted, no likes-based filtering is applied. Use `within_24h=True` for
    a recent-only slice.
    The aggregator adds the primary tweet's favorites to the first-level quoted
    tweet's favorites when present. Tool output is trimmed to keep the agent
    prompt focused on content that is likely to matter.
    """

    api_key = os.environ.get("TWITTER_SEARCH_API_KEY")
    if not api_key:
        raise RuntimeError(
            "TWITTER_SEARCH_API_KEY must be set to use the twitter_search tool."
        )

    query_params: dict[str, str] = {
        "keyword": keyword,
        "search_type": _DEFAULT_SEARCH_TYPE,
    }
    if cursor:
        query_params["cursor"] = cursor

    endpoint = os.environ.get("TWITTER_SEARCH_ENDPOINT", TWITTER_SEARCH_ENDPOINT)
    request_url = f"{endpoint}?{urllib.parse.urlencode(query_params)}"
    request = urllib.request.Request(
        request_url,
        headers={"Authorization": f"Bearer {api_key}"},
        method="GET",
    )
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise RuntimeError(
            f"twitter_search failed with HTTP status {exc.code}: {exc.reason}"
        ) from exc
    except urllib.error.URLError:
        raise RuntimeError("twitter_search could not connect to the Twitter API proxy")
    except json.JSONDecodeError as exc:
        raise RuntimeError("twitter_search returned malformed JSON") from exc

    data = payload.get("data", {})
    raw_timeline = data.get("timeline", [])
    filtered_timeline = _filter_tweets(raw_timeline, min_likes=min_likes)

    if within_24h:
        cutoff = _dt.datetime.now(_dt.timezone.utc) - _dt.timedelta(hours=24)

        def _parse_created_at(s: Any) -> Optional[_dt.datetime]:
            if not isinstance(s, str) or not s.strip():
                return None
            # Typical Twitter format: 'Tue Sep 16 07:02:28 +0000 2025'
            for fmt in ("%a %b %d %H:%M:%S %z %Y",):
                try:
                    return _dt.datetime.strptime(s, fmt)
                except Exception:
                    continue
            return None

        filtered_timeline = [
            entry
            for entry in filtered_timeline
            if (parsed := _parse_created_at(entry.get("created_at"))) is not None and parsed >= cutoff
        ]

    # Build a minimal raw map keyed by tweet_id for exact lookups later (e.g., Rednote).
    def _minify_raw(entry: dict[str, Any]) -> dict[str, Any]:
        keep_keys = (
            "tweet_id",
            "text",
            "lang",
            "created_at",
            "entities",
            "media",
            "user_info",
            "favorites",
            "bookmarks",
            "retweets",
            "replies",
            "quotes",
            "quoted",
        )
        return {k: entry.get(k) for k in keep_keys if k in entry}

    raw_by_id: dict[str, Any] = {}
    for item in raw_timeline or []:
        try:
            tid = str(item.get("tweet_id") or item.get("id_str") or "").strip()
        except Exception:
            tid = ""
        if not tid:
            continue
        raw_by_id[tid] = _minify_raw(item)

    # Update module-local cache for convenience tool usage (best-effort)
    # Accumulate across searches instead of overwriting, so users can
    # prepare tweets by id after multiple queries in one session.
    try:
        global _LATEST_TIMELINE_RAW_BY_ID
        _LATEST_TIMELINE_RAW_BY_ID.update(raw_by_id)
    except Exception:
        pass

    result: dict[str, Any] = {
        "twitter_timeline": filtered_timeline,
    }
    if data.get("next_cursor"):
        result["twitter_next_cursor"] = data["next_cursor"]
    if data.get("prev_cursor"):
        result["twitter_prev_cursor"] = data["prev_cursor"]
    try:
        logger.info(
            "推文搜索整理完成：%d 条（keyword=\"%s\"）",
            len(filtered_timeline),
            keyword,
        )
    except Exception:
        pass
    return result


async def twitter_fetch_context(tweet_id: str, tool_context: Optional["ToolContext"] = None) -> dict[str, Any]:
    """Fetch minimal, high‑value context for a tweet.

    - Input: `tweet_id` (string, int, or a full tweet URL). If a URL is
      provided, the function extracts the numeric ID.
    - Lookup: Uses the most recent `_LATEST_TIMELINE_RAW_BY_ID` map populated
      by `twitter_search` to get the exact raw tweet struct.
    - Output: Returns minimal, prompt-friendly fields plus local media info.
      Also best-effort image descriptions and video transcript if available.
    """

    # ----------------------- small helpers and constants -----------------------
    NSP_MEAN_REJECT = 0.6
    NSP_GE05_RATIO_REJECT = 0.7
    TRANSCRIPT_MIN_COVERAGE = 0.15
    SPARSE_LINE_LIMIT = 2
    SPARSE_CHAR_LIMIT = 40
    VIDEO_SKIP_MIME_PREFIX = "application/"
    VIDEO_SKIP_SUFFIXES = (".m3u8",)

    def _parse_tweet_id(id_or_url: str) -> str:
        """Extract numeric tweet id from a plain id or URL."""
        s = str(id_or_url or "").strip()
        if "/status/" in s:
            try:
                s = s.split("/status/")[-1].split("?")[0]
            except Exception:
                pass
        digits = "".join(ch for ch in s if ch.isdigit()) or s
        return digits

    def _lookup_raw_by_id(tid: str) -> dict[str, Any]:
        """Return the raw timeline entry from the module-local cache."""
        entry = (
            _LATEST_TIMELINE_RAW_BY_ID.get(tid)
            if isinstance(_LATEST_TIMELINE_RAW_BY_ID, dict)
            else None
        )
        if not isinstance(entry, dict):
            raise RuntimeError(
                "twitter_fetch_context could not locate raw tweet by id. "
                "Run twitter_search first, then pass the selected tweet ID."
            )
        return entry

    def _curate_entry_min(entry: dict[str, Any]) -> dict[str, Any]:
        """Minimal curation for a single entry (no favorites threshold)."""
        slug = str(entry.get("tweet_id") or entry.get("id_str") or "").strip()
        curated: dict[str, Any] = {
            "tweet_id": slug,
            "text": (entry.get("text") or "").strip(),
            "lang": entry.get("lang") or "",
        }
        created_at = entry.get("created_at")
        if created_at:
            curated["created_at"] = created_at
        for metric in ("favorites", "bookmarks", "retweets", "replies", "quotes"):
            if entry.get(metric) is not None:
                curated[metric] = entry[metric]
        urls = _extract_urls(entry)
        if urls:
            curated["urls"] = urls
        media_previews = _extract_media(entry)
        if media_previews:
            curated["media_previews"] = media_previews
        videos = _extract_videos(entry)
        if videos:
            curated["videos"] = videos
        author = _extract_author(entry.get("user_info"))
        if author:
            curated["author"] = author
        quoted = entry.get("quoted")
        if isinstance(quoted, dict):
            curated["quoted"] = {
                "tweet_id": str(quoted.get("tweet_id", "")),
                "text": (quoted.get("text") or "").strip(),
                "favorites": quoted.get("favorites") or 0,
            }
        return curated

    def _choose_media_entry(entry: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
        """Pick base entry for media: prefer main; fallback to quoted/retweeted if they carry videos."""
        base = entry
        meta: dict[str, Any] = {}
        try:
            if not _extract_videos(entry):
                quoted_entry: Optional[dict[str, Any]] = None
                retweeted_entry: Optional[dict[str, Any]] = None

                q = entry.get("quoted") if isinstance(entry, dict) else None
                if isinstance(q, dict):
                    qid = str(q.get("tweet_id") or q.get("id_str") or "").strip()
                    if qid and isinstance(_LATEST_TIMELINE_RAW_BY_ID.get(qid), dict):
                        quoted_entry = _LATEST_TIMELINE_RAW_BY_ID[qid]
                    elif q.get("entities") or q.get("media"):
                        quoted_entry = q

                rt = entry.get("retweeted_status") if isinstance(entry, dict) else None
                if isinstance(rt, dict):
                    rid = str(rt.get("tweet_id") or rt.get("id_str") or "").strip()
                    if rid and isinstance(_LATEST_TIMELINE_RAW_BY_ID.get(rid), dict):
                        retweeted_entry = _LATEST_TIMELINE_RAW_BY_ID[rid]
                    elif rt.get("entities") or rt.get("media"):
                        retweeted_entry = rt

                if quoted_entry and _extract_videos(quoted_entry):
                    base = quoted_entry
                    meta["used_quoted_media"] = True
                    try:
                        qid = str(
                            quoted_entry.get("tweet_id")
                            or quoted_entry.get("id_str")
                            or ""
                        ).strip()
                        if qid:
                            meta["used_quoted_tweet_id"] = qid
                    except Exception:
                        pass
                elif retweeted_entry and _extract_videos(retweeted_entry):
                    base = retweeted_entry
                    meta["used_quoted_media"] = True
                    try:
                        rid = str(
                            retweeted_entry.get("tweet_id")
                            or retweeted_entry.get("id_str")
                            or ""
                        ).strip()
                        if rid:
                            meta["used_quoted_tweet_id"] = rid
                    except Exception:
                        pass
        except Exception:
            pass
        return base, meta

    def _first_real_video_path(local_media: dict[str, Any]) -> Optional[str]:
        videos = (local_media or {}).get("videos") or []
        for v in videos:
            vpath = (v.get("path") or "").strip()
            mime = (v.get("mime_type") or "").lower()
            if not vpath:
                continue
            if mime.startswith(VIDEO_SKIP_MIME_PREFIX):
                continue
            low = vpath.lower()
            if any(low.endswith(suf) for suf in VIDEO_SKIP_SUFFIXES):
                continue
            return vpath
        return None

    def _transcript_from_verbose_json(vj: dict[str, Any]) -> tuple[str, dict[str, float]]:
        """Return (plain_text, metrics) from Whisper verbose JSON-like dict."""
        segs = list((vj or {}).get("segments") or []) if isinstance(vj, dict) else []
        if segs:
            plain = "\n".join(((s.get("text") or "").strip()) for s in segs if isinstance(s, dict))
        else:
            plain = (vj.get("text") or "") if isinstance(vj, dict) else ""

        nsp: list[float] = []
        for s in segs:
            try:
                if isinstance(s, dict) and s.get("no_speech_prob") is not None:
                    nsp.append(float(s.get("no_speech_prob")))
            except Exception:
                continue
        n = len(nsp) or 1
        nsp_mean = (sum(nsp) / n) if nsp else 1.0
        nsp_ge05_ratio = (sum(1 for x in nsp if x >= 0.5) / n) if nsp else 1.0
        speechy_count = sum(1 for x in nsp if x < 0.5)
        coverage_ratio = (speechy_count / len(nsp)) if nsp else 0.0
        metrics = {
            "no_speech_prob_mean": float(nsp_mean),
            "no_speech_prob_ge05_ratio": float(nsp_ge05_ratio),
            "coverage_ratio": float(coverage_ratio),
        }
        return plain, metrics

    def _is_sparse_transcript(text: str, metrics: dict[str, float]) -> bool:
        try:
            cov = float(metrics.get("coverage_ratio") or 0.0)
            nsp_mean = float(metrics.get("no_speech_prob_mean") or 0.0)
            if cov < TRANSCRIPT_MIN_COVERAGE or nsp_mean > NSP_MEAN_REJECT:
                return True
        except Exception:
            pass
        if not text:
            return True
        lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
        total_chars = sum(len(x) for x in lines) if lines else len(text)
        return (len(lines) <= SPARSE_LINE_LIMIT) or (total_chars < SPARSE_CHAR_LIMIT)

    # ------------------------------- main logic -------------------------------

    tid = _parse_tweet_id(tweet_id)
    entry = _lookup_raw_by_id(tid)

    curated = _curate_entry_min(entry)
    tid = str(curated.get("tweet_id") or entry.get("tweet_id") or "").strip()
    screen_name = ((entry.get("user_info") or {}).get("screen_name") or "").strip()
    tweet_url = f"https://x.com/{screen_name}/status/{tid}" if (screen_name and tid) else ""

    # Core identifiers for downstream agents, plus the tweet text itself so it
    # is available in planning_context for drafting.
    result: dict[str, Any] = {
        "twitter_tweet_id": tid,
        "twitter_tweet_url": tweet_url,
        "twitter_tweet_text": (curated.get("text") or ""),
    }

    base_for_media, media_meta = _choose_media_entry(entry)

    # Download media best-effort
    try:
        media_dl = download_twitter_media(base_for_media)
        result["twitter_local_media"] = media_dl
        # do not expose quoted/retweeted selection details in result to keep it minimal
    except Exception:
        pass

    # Image understanding for image-only tweets
    try:
        has_video = bool(_extract_videos(entry) or _extract_videos(base_for_media))
        if not has_video:
            previews = (curated.get("media_previews") or []) if isinstance(curated, dict) else []
            image_urls: list[str] = [u for u in previews if isinstance(u, str)] if previews else []
            if not image_urls:
                image_urls = twitter_collect_media_urls(entry).get("image_urls", [])
            if image_urls:
                img_desc = gemini_describe_images(image_urls)
                result["twitter_image_descriptions"] = img_desc.get("image_descriptions_text", "")
                try:
                    desc_len = len((result.get("twitter_image_descriptions") or ""))
                    logger.info("Image descriptions generated (chars=%d)", desc_len)
                except Exception:
                    pass
    except Exception:
        pass

    # Transcribe video if available; cache verbose JSON next to media file
    transcript_metrics: dict[str, float] = {}
    whisper_attempted = False
    whisper_accepted = False
    try:
        media = result.get("twitter_local_media") or {}
        first_real_video = _first_real_video_path(media)
        if first_real_video:
            whisper_attempted = True
            vbase, _ = os.path.splitext(first_real_video)
            vj_out = f"{vbase}.verbose.json"

            vj = None
            try:
                if os.path.exists(vj_out) and os.path.getsize(vj_out) > 0:
                    with open(vj_out, "r", encoding="utf-8", errors="ignore") as f:
                        vj = json.load(f)
            except Exception:
                vj = None

            if not (isinstance(vj, dict) and (vj.get("segments") or vj.get("text"))):
                in_path = extract_audio_from_video(first_real_video) or first_real_video
                vj = openai_transcribe_verbose_file(in_path)
                try:
                    with open(vj_out, "w", encoding="utf-8") as f:
                        json.dump(vj, f, ensure_ascii=False)
                except Exception:
                    pass

            plain, metrics = _transcript_from_verbose_json(vj or {})
            transcript_metrics = metrics

            reject = (
                metrics["no_speech_prob_mean"] > NSP_MEAN_REJECT
                or metrics["no_speech_prob_ge05_ratio"] >= NSP_GE05_RATIO_REJECT
            )
            if plain.strip() and not reject:
                result["twitter_video_transcript_text"] = plain
                whisper_accepted = True
                try:
                    logger.info(
                        "Whisper transcript accepted (chars=%d, nsp_mean=%.3f, ge05_ratio=%.3f)",
                        len(plain),
                        float(metrics.get("no_speech_prob_mean", 0.0)),
                        float(metrics.get("no_speech_prob_ge05_ratio", 0.0)),
                    )
                except Exception:
                    pass
            else:
                # Expose failure/rejection so downstream can react explicitly
                try:
                    if not plain.strip():
                        result["twitter_transcript_error"] = "EMPTY_TRANSCRIPT"
                    elif reject:
                        result["twitter_transcript_error"] = "REJECTED_BY_THRESHOLDS"
                except Exception:
                    pass
            # do not expose metrics inline; keep minimal besides error signal
        else:
            # No suitable local video (likely only m3u8/application/* variants); surface a reason
            try:
                logger.info(
                    "Skipping Whisper transcription: no suitable local video file found"
                )
            except Exception:
                pass
            # Expose explicit reason so we don't silently fall back
            result["twitter_transcript_error"] = "NO_LOCAL_VIDEO"
    except Exception as e:
        # Log and pass a minimal error back for LLMs to react
        try:
            logger.warning("Whisper transcription failed: %s", str(e), exc_info=True)
        except Exception:
            pass
        # Expose Whisper failure so the caller can decide next steps
        result["twitter_transcript_error"] = f"WHISPER_FAILED: {e.__class__.__name__}"

    # For sparse/no-speech videos, generate a Chinese video content description via Gemini
    try:
        media = result.get("twitter_local_media") or {}
        vpath = _first_real_video_path(media)
        # Only trigger Gemini fallback when Whisper succeeded but transcript is sparse.
        if vpath and whisper_accepted:
            tr_text = (result.get("twitter_video_transcript_text") or "").strip()
            if _is_sparse_transcript(tr_text, transcript_metrics):
                ctx_text = (curated.get("text") or "") if isinstance(curated, dict) else ""
                desc = gemini_describe_video_content(vpath, context_text=ctx_text)
                description_text = (desc.get("description_text") or "").strip() if isinstance(desc, dict) else ""
                if description_text:
                    # Save description as an artifact when running under ADK tools
                    if tool_context is not None:
                        try:
                            part = genai_types.Part(
                                inline_data=genai_types.Blob(
                                    mime_type="text/plain; charset=utf-8",
                                    data=description_text.encode("utf-8"),
                                )
                            )
                            await tool_context.save_artifact("video_content_description", part)
                            
                            result["video_content_description"] = description_text
                            result["has_video_content_description_artifact"] = True
                        except Exception:
                            pass
                    # Provide fields for downstream SRT generation and drafting
                    result["video_content_description"] = description_text
                    # Keep transcript-only workflows unchanged for speechy videos; for sparse/no-speech,
                    # do not forcefully override transcript pipelines beyond providing description fields.
                    # If downstream expects a transcript-like text, they can read `video_content_description`.
                    try:
                        logger.info(
                            "Generated video content description (chars=%d, artifact=%s)",
                            len(description_text),
                            "yes" if result.get("has_video_content_description_artifact") else "no",
                        )
                    except Exception:
                        pass
    except Exception as e:
        # Log and surface the fallback failure as well
        try:
            logger.warning("Gemini video description failed: %s", str(e), exc_info=True)
        except Exception:
            pass
        result["video_description_error"] = (
            f"Gemini video description failed: {e.__class__.__name__}: {e}"
        )

    # Summary log
    try:
        media = result.get("twitter_local_media") or {}
        imgs = len(media.get("images") or [])
        vids = len(media.get("videos") or [])
        has_tr = bool(result.get("twitter_video_transcript_text"))
        logger.info(
            "Tweet context prepared: images=%d, videos=%d, transcript=%s",
            imgs,
            vids,
            "yes" if has_tr else "no",
        )
    except Exception:
        pass

    return result


def _filter_tweets(
    timeline: list[dict[str, Any]],
    min_likes: Optional[int] = None,
) -> list[dict[str, Any]]:
    """Filter timeline entries for relevance and strip noisy fields."""

    filtered: list[dict[str, Any]] = []
    seen: set[str] = set()
    for entry in timeline:
        lang = (entry.get("lang") or "").lower()
        if lang and lang not in {"en", "zh"}:
            continue

        primary_favorites = entry.get("favorites") or 0
        quoted = entry.get("quoted")
        quoted_favorites = 0
        if isinstance(quoted, dict):
            quoted_favorites = quoted.get("favorites") or 0

        aggregated_favorites = primary_favorites + quoted_favorites
        # Apply likes threshold only when explicitly provided
        if min_likes is not None:
            try:
                threshold = int(min_likes)
            except Exception:
                threshold = 0
            if aggregated_favorites <= threshold:
                continue

        tweet_id = entry.get("tweet_id")
        if not tweet_id:
            continue

        slug = str(tweet_id)
        if slug in seen:
            continue
        seen.add(slug)

        curated: dict[str, Any] = {
            "tweet_id": slug,
            "text": (entry.get("text") or "").strip(),
            "favorites": aggregated_favorites,
            "lang": entry.get("lang", "en"),
        }

        created_at = entry.get("created_at")
        if created_at:
            curated["created_at"] = created_at

        for metric in ("bookmarks", "retweets", "replies", "quotes"):
            if entry.get(metric) is not None:
                curated[metric] = entry[metric]

        urls = _extract_urls(entry)
        if urls:
            curated["urls"] = urls

        media_previews = _extract_media(entry)
        if media_previews:
            curated["media_previews"] = media_previews

        videos = _extract_videos(entry)
        if videos:
            curated["videos"] = videos

        author = _extract_author(entry.get("user_info"))
        if author:
            curated["author"] = author

        if isinstance(quoted, dict):
            curated["quoted"] = {
                "tweet_id": str(quoted.get("tweet_id", "")),
                "text": (quoted.get("text") or "").strip(),
                "favorites": quoted_favorites,
            }

        filtered.append(curated)

    return filtered
