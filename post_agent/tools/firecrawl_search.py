"""Firecrawl Search tools.

This module provides a wrapper around the Firecrawl SDK to fetch recent news
results for a given query. It also maintains a small, in-process URL-indexed
cache so that downstream agents (e.g., planner) can look up the original
Firecrawl item by URL without re-calling the network API.

Requirements:
- Environment variable `FIRECRAWL_API_KEY` must be set to a valid key.
- Python package `firecrawl-py` should be installed.

Notes:
- The tool intentionally returns a compact, prompt-friendly payload.
- Only the "news" source is queried and content is scraped as "markdown".
- With Firecrawl v2 Python SDK, `search` returns a `SearchData` model grouping
  results under `news/web/images`. Because we always request markdown scraping,
  we treat `news` items as Documents and extract core fields directly.
- A module-level cache keyed by URL stores the latest raw items. This enables
  planner or other steps to retrieve full fields (e.g., markdown) using just
  the URL, avoiding repeated API calls.
"""

from __future__ import annotations

import os
from collections import OrderedDict
from typing import Any, Dict, List, Optional

# ------------------------------ module cache ------------------------------
# A simple URL-indexed LRU cache for Firecrawl items. Each value is the raw
# item returned by Firecrawl (may include fields like title, url, description,
# snippet, date, markdown, links, metadata, etc.).
_URL_CACHE_MAX = 256
_FIRECRAWL_URL_CACHE: "OrderedDict[str, Dict[str, Any]]" = OrderedDict()


def _cache_put_url_item(item: Dict[str, Any]) -> None:
    """Insert/update a raw Firecrawl item in the URL cache.

    - Keeps most recently seen items at the end.
    - Caps the cache size to `_URL_CACHE_MAX` by evicting the oldest entry.
    """
    try:
        url = str((item.get("url") or "")).strip()
    except Exception:
        url = ""
    if not url:
        return
    try:
        # Move to end if exists; otherwise insert
        if url in _FIRECRAWL_URL_CACHE:
            _FIRECRAWL_URL_CACHE.move_to_end(url)
        _FIRECRAWL_URL_CACHE[url] = item
        # Enforce LRU capacity
        while len(_FIRECRAWL_URL_CACHE) > _URL_CACHE_MAX:
            _FIRECRAWL_URL_CACHE.popitem(last=False)
    except Exception:
        # Best-effort cache; never raise
        pass


def firecrawl_lookup_by_url(url: str) -> Dict[str, Any]:
    """Return the cached Firecrawl item for a URL if available.

    This function never performs network I/O. If the URL was previously
    returned by `firecrawl_news_search`, the full raw item (including optional
    fields like `markdown`) will be returned. Otherwise, an empty dict is
    returned.
    """
    try:
        key = str(url or "").strip()
        if not key:
            return {}
        item = _FIRECRAWL_URL_CACHE.get(key)
        return dict(item) if isinstance(item, dict) else {}
    except Exception:
        return {}


def firecrawl_news_search(
    query: str,
    timeout_ms: int = 15000,
) -> Dict[str, Any]:
    """Search news via Firecrawl SDK and return curated items.

    Parameters:
    - query: Search keywords in English; be concise and specific.
    - timeout_ms: Request timeout in milliseconds (default 15000).

    Returns a dict with key `firecrawl_news` containing a list of items.
    Each item includes: title, url, snippet (if present), and date (if present).
    """

    api_key = os.environ.get("FIRECRAWL_API_KEY")
    if not api_key:
        raise RuntimeError(
            "FIRECRAWL_API_KEY must be set to use the firecrawl_news_search tool."
        )

    try:
        # Prefer FirecrawlApp to allow passing timeout
        from firecrawl import FirecrawlApp  # type: ignore
        client = FirecrawlApp(api_key=api_key)
        result = client.search(
            query,
            sources=["news"],
            limit=10,
            timeout=int(timeout_ms),
            # Enable markdown content scraping per Firecrawl Search SDK docs
            scrape_options={"formats": ["markdown"]},
        )
    except ImportError as exc:
        raise RuntimeError(
            "firecrawl-py is not installed. Please add it to requirements and install."
        ) from exc

    # Read `news` list (expected when scraping markdown) and treat items as Documents.
    raw_news = getattr(result, "news", None)
    if not isinstance(raw_news, list):
        raise RuntimeError(
            "Unexpected Firecrawl SDK response. Expected `SearchData.news` list."
        )

    # Import v2 types for clarity and simpler access.
    try:
        from firecrawl.v2.types import Document as FC_Document  # type: ignore
    except Exception as exc:  # pragma: no cover
        raise RuntimeError("Firecrawl v2 types not available.") from exc

    items: List[Dict[str, Any]] = []
    for doc in raw_news:
        if not isinstance(doc, FC_Document):
            # Strict mode: skip non-Document items since we always scrape markdown
            continue

        # Extract core fields from Document + metadata
        md = getattr(doc, "metadata_typed", None)
        title = ""
        url = ""
        date = ""
        if md is not None:
            try:
                title = (getattr(md, "title", "") or "").strip()
                url = (
                    getattr(md, "source_url", None)
                    or getattr(md, "url", "")
                    or ""
                )
                url = str(url).strip()
                date = (getattr(md, "published_time", "") or "").strip()
            except Exception:
                pass

        snippet = ""
        try:
            snippet = (getattr(doc, "summary", "") or "").strip()
            if not snippet and md is not None:
                snippet = (getattr(md, "description", "") or "").strip()
        except Exception:
            pass

        if not title or not url:
            continue

        # Populate URL cache with a minimal raw view (also preserves markdown)
        raw_for_cache = {
            "title": title,
            "url": url,
            "snippet": snippet or None,
            "date": date or None,
            "markdown": getattr(doc, "markdown", None),
        }
        _cache_put_url_item(raw_for_cache)

        item: Dict[str, Any] = {"title": title, "url": url}
        if snippet:
            item["snippet"] = snippet
        if date:
            item["date"] = date
        items.append(item)

    return {"firecrawl_news": items}


__all__ = [
    "firecrawl_news_search",
    "firecrawl_lookup_by_url",
]
