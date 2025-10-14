from __future__ import annotations

import re
from typing import Any, Optional

from google.adk.agents import Agent, LoopAgent
from google.adk.tools import FunctionTool
from google.adk.tools.tool_context import ToolContext

from ..config import config
from ..agent_utils import save_srt_as_artifact_after_model_callback


def _parse_last_end_ms_from_srt(text: str) -> Optional[int]:
    """Return the last cue end timestamp in milliseconds from SRT-like text.

    Looks for lines with the pattern 'HH:MM:SS,mmm --> HH:MM:SS,mmm' and returns
    the maximum right-side timestamp in milliseconds. Returns None if not found.
    """
    if not text:
        return None
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    ts = re.compile(r"(\d{2}):(\d{2}):(\d{2}),(\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2}),(\d{3})")
    last_ms: Optional[int] = None
    for line in text.split("\n"):
        m = ts.search(line)
        if not m:
            continue
        h2, m2, s2, ms2 = int(m.group(5)), int(m.group(6)), int(m.group(7)), int(m.group(8))
        end_ms = ((h2 * 3600) + (m2 * 60) + s2) * 1000 + ms2
        if last_ms is None or end_ms > last_ms:
            last_ms = end_ms
    return last_ms


async def exit_tool(
    srt_text: str,
    *,
    tool_context: ToolContext | None = None,
) -> dict[str, Any]:
    """Exit tool: validate speaking rate and tail, then escalate.

    - Inputs: `srt_text` (the SRT the agent just produced).
    - Loads the 'video_content_description' (prefer artifact; fallback to planning_context) and
      extracts its last end timestamp similarly.
    - Validates speaking rate: average ≤ 4.05 chars/sec and per-cue peak ≤ 6.05.
    - If speaking rate passes AND `srt_end_ms` < `desc_end_ms`, sets `tool_context.actions.escalate = True` to terminate
      the LoopAgent. Otherwise returns a minimal ok/error indicator for another iteration.
    """
    srt_text = (srt_text or "").strip()
    if not srt_text:
        return {"ok": False, "error": "EMPTY_SRT"}

    # Speaking-rate validation (no metrics; simple pass/fail)
    def _weighted_char_count(s: str) -> float:
        total = 0.0
        for ch in s:
            if (("\u3400" <= ch <= "\u4DBF") or ("\u4E00" <= ch <= "\u9FFF") or ("\uF900" <= ch <= "\uFAFF")):
                total += 1.0
            elif (("0" <= ch <= "9") or ("A" <= ch <= "Z") or ("a" <= ch <= "z")):
                total += 0.5
        return total

    def _parse_cues(s: str) -> list[tuple[int, int, str]]:
        s = s.replace("\r\n", "\n").replace("\r", "\n")
        ts = re.compile(r"(\d{2}):(\d{2}):(\d{2}),(\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2}),(\d{3})")
        lines = s.split("\n")
        cues: list[tuple[int, int, str]] = []
        i = 0
        while i < len(lines):
            m = ts.search(lines[i])
            if not m:
                i += 1
                continue
            h1, mi1, s1, ms1 = int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4))
            h2, mi2, s2, ms2 = int(m.group(5)), int(m.group(6)), int(m.group(7)), int(m.group(8))
            start_ms = ((h1 * 3600) + (mi1 * 60) + s1) * 1000 + ms1
            end_ms = ((h2 * 3600) + (mi2 * 60) + s2) * 1000 + ms2
            j = i + 1
            buf: list[str] = []
            while j < len(lines):
                if not lines[j].strip():
                    break
                if ts.search(lines[j]):
                    break
                buf.append(lines[j])
                j += 1
            cues.append((start_ms, end_ms, "\n".join(buf)))
            i = j + 1
        return cues

    def _rates_ok(s: str) -> bool:
        cues = _parse_cues(s)
        if not cues:
            return False
        total_dur_ms = 0
        total_weight = 0.0
        max_rate = 0.0
        for (st, en, txt) in cues:
            dur_ms = max(0, en - st)
            if dur_ms <= 0:
                return False
            w = _weighted_char_count(txt)
            rate = w / max(dur_ms / 1000.0, 0.001)
            if rate > max_rate:
                max_rate = rate
            total_dur_ms += dur_ms
            total_weight += w
        if total_dur_ms <= 0:
            return False
        avg_rate = total_weight / (total_dur_ms / 1000.0)
        return (avg_rate <= 4.05) and (max_rate <= 6.05)

    if not _rates_ok(srt_text):
        return {"ok": False, "error": "RATE_VIOLATION"}

    # Derive SRT tail
    srt_end_ms = _parse_last_end_ms_from_srt(srt_text)
    if srt_end_ms is None:
        return {"ok": False, "error": "NO_TIMESTAMPS_IN_SRT"}

    # Load description SRT-like text
    desc_text: Optional[str] = None
    if tool_context is not None:
        try:
            part = await tool_context.load_artifact("video_content_description")
            if part and getattr(part, "inline_data", None) and getattr(part.inline_data, "data", None):
                raw = part.inline_data.data
                desc_text = raw.decode("utf-8", errors="ignore") if isinstance(raw, (bytes, bytearray)) else str(raw)
        except Exception:
            desc_text = None
        if not desc_text:
            try:
                st = tool_context.state  # type: ignore[attr-defined]
                pc = None
                if st is not None:
                    try:
                        pc = st.get("planning_context")  # type: ignore[attr-defined]
                    except Exception:
                        try:
                            pc = st["planning_context"]  # type: ignore[index]
                        except Exception:
                            pc = None
                if isinstance(pc, dict):
                    d = pc.get("video_content_description")
                    if isinstance(d, str) and d.strip():
                        desc_text = d
            except Exception:
                desc_text = None

    desc_end_ms = _parse_last_end_ms_from_srt(desc_text or "") if desc_text else None
    if desc_end_ms is None:
        return {"ok": False, "error": "MISSING_DESCRIPTION_OR_TIMESTAMPS"}

    ok = srt_end_ms < desc_end_ms
    # Signal termination only when the predicate is satisfied
    if ok and tool_context is not None:
        try:
            tool_context.actions.escalate = True
        except Exception:
            # Best-effort escalate; still return ok=True
            pass
    if ok:
        return {"ok": True}
    else:
        return {"ok": False, "error": "TAIL_NOT_LT_DESCRIPTION"}


# SRT Generator LoopAgent: iteratively generates narration SRT and exits when
# the produced SRT's last timestamp is strictly less than the description's last timestamp.
_srt_sub_agent = Agent(
    model=config.critic_model,
    name="srt_generator_worker",
    description="Generates Chinese narration SRT for a video.",
    instruction="""
    You are an independent AI tech blogger. Generate a fresh, well-formed narration SRT in Simplified Chinese for the following video post.
    {post}

    IMPORTANT:
    - Use video_content_description only as a visual reference. Rewite it as an independent AI tech blogger

    Requirements:
    - Output language: Simplified Chinese, natural spoken style.
    - Speaking rate: approximately 4 Chinese characters per second.
      • Count Chinese chars as 1; ASCII letters/digits as 0.5; ignore punctuation/spaces.
      • Do not exceed this rate. Prefer to extend cue durations rather than compress text.
    - Voice & perspective: independent AI tech blogger. Be factual, calm, and affirmative; no hype, no calls to action.
    - Captioning style: one sentence per cue; split English tokens (e.g., "Chat GPT").
    - Timing & format: start from 00:00:01 and ensure strictly monotonic timestamps without negatives.
      • Use standard SubRip timestamps exactly as: HH:MM:SS,mmm --> HH:MM:SS,mmm
    - Do not increase the final end timestamp;
    Output format: Standard SRT text only (no commentary, no code fences, no Markdown).

    After you output the SRT text, you MUST call the tool `exit_tool(srt_text)` with the exact SRT you produced.
    - If the tool returns ok=true, it will exit the loop.
    - If ok=false (e.g., last SRT end >= description end), refine the SRT so the last end becomes strictly smaller and try again on the next iteration.
    """,
    tools=[FunctionTool(exit_tool)],
    # Persist the model's SRT as an artifact for downstream tools
    after_model_callback=save_srt_as_artifact_after_model_callback,
    output_key="srt_text",
)

srt_generator = LoopAgent(
    name="srt_generator",
    sub_agents=[_srt_sub_agent],
    max_iterations=3,
)

__all__ = ["srt_generator", "exit_tool"]
