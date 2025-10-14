"""Small platform selection helpers.

Tools in this module help persist the target publishing platform into the
session state so downstream agents (scanner/planner) can adapt behavior.
"""

from __future__ import annotations

from typing import Any, Dict, Optional, List

try:
    # Only available when invoked as an ADK tool
    from google.adk.tools import ToolContext  # type: ignore
except Exception:  # pragma: no cover
    ToolContext = object  # type: ignore


def set_target_platform(platform: str, tool_context: Optional["ToolContext"] = None) -> Dict[str, Any]:
    """Persist the selected platform into session state.

    Allowed values are free-form, but callers should prefer a small vocabulary
    like: "twitter", "xhs", "linkedin", "blog".
    """
    p = (platform or "").strip().lower()
    if not p:
        return {"error": "platform is required"}
    try:
        if tool_context and tool_context.state is not None:
            tool_context.state["target_platform"] = p
    except Exception:
        # Best-effort; state may be unavailable in some execution contexts
        pass
    return {"target_platform": p}


def set_platform_and_prepare_scanner(
    platform: str,
    keyword: Optional[str] = None,
    limit: int = 5,
    tool_context: Optional["ToolContext"] = None,
) -> Dict[str, Any]:
    """Set target platform and prepare scanner instruction.

    Behavior:
    - Persist `target_platform` in session state.
    - If platform is 'xhs', fetch recent notes (last 24h) for the default account
      and summarize them inline in the `scanner_instruction` (no separate fields).
    - Compose a concise `scanner_instruction` by combining platform guidance with
      a quick summary of recent posts (when available) and persist it in state as
      `scanner_instruction`.

    Notes:
    - Other platforms currently skip recent post fetch.
    - Always use English for instruction content.
    """

    p = (platform or "").strip().lower()
    if not p:
        return {"error": "platform is required"}

    # Best-effort persist of the selected platform
    try:
        if tool_context and tool_context.state is not None:
            tool_context.state["target_platform"] = p
    except Exception:
        pass

    # Platform-specific guidance
    guidance_map: Dict[str, str] = {
        "xhs": (
            "Keywords: Top company names/products, AI tools, productivity, study hacks, "
            "knowledge management, note-taking, time management, workflow, template, checklist, "
            "before/after, case study, challenge. Avoid politics/NSFW, highly niche topics, or "
            "strong Western-only cultural dependencies."
        ),
        # Fallback guidance for other platforms
        "default": (
            "Keep scanning relevant, factual, and aligned with the selected platform. "
            "Avoid politics/NSFW."
        ),
    }

    guidance = guidance_map.get(p, guidance_map["default"]).strip()

    xhs_recent: List[Dict[str, str]] = []
    errors: List[str] = []

    # Fetch recent posts for Xiaohongshu if applicable
    if p in {"xhs", "xiaohongshu"}:
        try:
            # Lazy import to avoid import cycles during packaging
            from .xiaohongshu_api import xhs_recent_notes_24h_for_account  # noqa

            res = xhs_recent_notes_24h_for_account(
                keyword=keyword, limit=limit, tool_context=tool_context
            )
            xhs_recent = list(res.get("xhs_recent_notes") or [])
        except Exception as e:  # pragma: no cover - network or env related
            errors.append(f"xhs_recent_notes_24h_for_account error: {e}")

    # Build a concise scanner instruction
    def _truncate(text: str, max_len: int = 140) -> str:
        t = (text or "").strip()
        return t if len(t) <= max_len else (t[: max_len - 1] + "…")

    recent_lines: List[str] = []
    if xhs_recent:
        for i, item in enumerate(xhs_recent[: int(limit) or 5], start=1):
            title = _truncate(str(item.get("title", "")))
            desc = _truncate(str(item.get("desc", "")))
            line = f"{i}) {title} — {desc}" if (title or desc) else None
            if line:
                recent_lines.append(line)

    if recent_lines:
        recent_block = "Avoid Recent XHS posts (last 24h):\n" + "\n".join(recent_lines)
    else:
        recent_block = ""

    parts = [f"Platform guidance: {guidance}"]
    if recent_block:
        parts.append(recent_block)
    scanner_instruction = "\n".join(parts).strip()

    # Persist scanner instruction in state (best-effort)
    try:
        if tool_context and tool_context.state is not None:
            tool_context.state["scanner_instruction"] = scanner_instruction
    except Exception:
        pass

    result: Dict[str, Any] = {
        "target_platform": p,
        "scanner_instruction": scanner_instruction,
    }
    if errors:
        result["warnings"] = errors

    return result


__all__ = [
    "set_target_platform",
    "set_platform_and_prepare_scanner",
]
