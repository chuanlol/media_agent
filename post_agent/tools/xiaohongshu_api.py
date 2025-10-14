"""Xiaohongshu search tools.

References:
- See doc/api/xiaohongshu_search.md for API parameters and response shape.

Notes:
- We target a single account (by `red_id`) and return notes from the last 24 hours.
- The account `red_id` is not requested from end users; it is baked in via env var
  `XHS_DEFAULT_RED_ID` with a safe default of "790488722".
- Uses http.client in the style of the SDK example provided.
- We rely on `filter_note_time=Within one day` and do not re-check timestamps locally.
- Requires `XHS_SEARCH_API_KEY` to be set for the 302.ai API gateway.
"""

from __future__ import annotations

import json
import os
import urllib.parse
import urllib.error
import http.client
from typing import Any, Dict, List, Optional

try:
    # Optional import; only available when invoked as an ADK tool
    from google.adk.tools import ToolContext  # type: ignore
except Exception:  # pragma: no cover
    ToolContext = object  # type: ignore


XHS_SEARCH_HOST = "api.302.ai"
XHS_SEARCH_PATH = "/tools/xiaohongshu/app/search_notes"


def xhs_recent_notes_24h_for_account(
    keyword: Optional[str] = None,
    limit: int = 15,
    tool_context: Optional["ToolContext"] = None,
) -> Dict[str, Any]:
    """Fetch Xiaohongshu notes by account within the last 24 hours.

    Behavior:
    - Issues a single search request with fixed filters:
      filter_note_time = "Within one day", sort_type = "general".
    - Filters results by `note.user.red_id == XHS_DEFAULT_RED_ID`.
    - Returns a compact list of {title, desc} items.

    Env vars:
    - XHS_SEARCH_API_KEY: required Bearer token for the API gateway.
    - XHS_DEFAULT_RED_ID: optional, defaults to "790488722".
    - XHS_DEFAULT_KEYWORD: optional; used when `keyword` arg is None. Defaults to "ai".
    """

    api_key = os.environ.get("XHS_SEARCH_API_KEY")
    if not api_key:
        raise RuntimeError(
            "XHS_SEARCH_API_KEY must be set to use the xhs_recent_notes_24h_for_account tool."
        )

    red_id = os.environ.get("XHS_DEFAULT_RED_ID", "790488722").strip()
    kw = keyword if (keyword is not None and str(keyword).strip()) else os.environ.get("XHS_DEFAULT_KEYWORD", "ai")

    # Build request (SDK-style via http.client)
    params = {
        "keyword": str(kw),
        "sort_type": "general",
        "filter_note_time": "Within one day",
        "page": "1",
    }
    path = f"{XHS_SEARCH_PATH}?{urllib.parse.urlencode(params)}"
    conn = http.client.HTTPSConnection(XHS_SEARCH_HOST, timeout=15)
    headers = {"Authorization": f"Bearer {api_key}"}
    try:
        conn.request("GET", path, body=None, headers=headers)
        res = conn.getresponse()
        raw = res.read()
        if res.status >= 400:
            raise RuntimeError(
                f"xhs_recent_notes_24h_for_account failed with HTTP status {res.status}: {res.reason}"
            )
        payload = json.loads(raw.decode("utf-8")) if raw else {}
    finally:
        try:
            conn.close()
        except Exception:
            pass
    if not isinstance(payload, dict):
        raise RuntimeError("xhs_recent_notes_24h_for_account returned non-JSON response")

    data = (payload or {}).get("data", {})
    items = (data.get("data", {}) or {}).get("items", [])

    results: List[Dict[str, str]] = []

    for entry in items or []:
        note = entry.get("note") if isinstance(entry, dict) else None
        if not isinstance(note, dict):
            continue
        user = note.get("user") if isinstance(note.get("user"), dict) else {}
        if str(user.get("red_id", "")).strip() != red_id:
            continue

        title = str(note.get("title") or "").strip()
        desc = str(note.get("desc") or "").strip()
        if not title and not desc:
            continue
        results.append({"title": title, "desc": desc})

        if limit and len(results) >= int(limit):
            break

    return {"xhs_recent_notes": results}


__all__ = ["xhs_recent_notes_24h_for_account"]
