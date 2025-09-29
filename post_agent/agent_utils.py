"""Project-level agent utilities.

Small callback helpers used across agents (UI suppression, tool/state wiring).
"""

from __future__ import annotations

from typing import Any, Dict, Optional
import logging
import os
 

from google.genai import types
from google.adk.models import LlmResponse
from google.adk.agents.callback_context import CallbackContext
from google.adk.tools import BaseTool
from google.adk.tools import ToolContext

logger = logging.getLogger(__name__)

async def suppress_output_callback(
    callback_context: CallbackContext,  # noqa: ARG001
) -> Optional[types.Content]:
    """A no-op after-agent callback that suppresses additional output.

    Returning None and not mutating state/artifacts means no extra event will be
    emitted by the framework after the agent finishes. This is useful when the
    agent's output is only meant to update state for downstream steps.
    """
    return None


async def capture_planning_context_callback(
    tool: BaseTool,  # noqa: ARG001
    args: Dict[str, Any],  # noqa: ARG001
    tool_context: ToolContext,
    tool_response: Dict[str, Any],
) -> Dict[str, Any]:
    """Capture the tool's raw result into session state and skip UI summarization.

    - Writes the full tool_response to `tool_context.state["planning_context"]`.
    - Requests the framework to skip summarization so nothing is emitted to UI.
    - Returns the original tool_response unchanged for framework bookkeeping.
    """
    try:
        tool_context.state["planning_context"] = tool_response
    except Exception:
        # Best-effort; if state is unavailable, proceed without raising.
        pass

    # Prevent default summarization/display of the tool output.
    try:
        tool_context.actions.skip_summarization = True  # type: ignore[attr-defined]
    except Exception:
        pass

    # Auto-transfer to the creator once planning context is ready.
    try:
        tool_context.actions.transfer_to_agent = "post_creator"  # type: ignore[attr-defined]
    except Exception:
        pass

    return tool_response


async def save_draft_as_artifact_after_model_callback(
    callback_context: CallbackContext,
    llm_response: LlmResponse,
) -> Optional[LlmResponse]:
    """Persist the writer's Markdown output as an ADK artifact.

    - Uses fixed filename: 'post.md'.
    - MIME type: text/markdown.
    - Records filename and version in session state for downstream usage.
    - Returns None to preserve the original model response (so content still echoes).
    """
    try:
        content = llm_response.content
        parts = content.parts if content and getattr(content, "parts", None) else []
        texts: list[str] = []
        for p in parts or []:
            txt = getattr(p, "text", None)
            if isinstance(txt, str) and txt:
                texts.append(txt)
        full_text = "\n\n".join(texts).strip()
        def _extract_post_body(text: str) -> str:
            if not text:
                return ""
            lines = text.splitlines()
            begin_idx = None
            for i, line in enumerate(lines):
                if line.strip().upper() == "=== POST:BEGIN ===":
                    begin_idx = i + 1
                    break
            if begin_idx is not None:
                end_idx = None
                for j in range(begin_idx, len(lines)):
                    if lines[j].strip().upper() == "=== POST:END ===":
                        end_idx = j
                        break
                segment = "\n".join(lines[begin_idx:end_idx]).strip()
                return segment

            blocks: list[tuple[str, str]] = []
            i = 0
            while i < len(lines):
                line = lines[i]
                if line.startswith("```"):
                    info = line[3:].strip().lower()
                    i += 1
                    buf: list[str] = []
                    while i < len(lines) and not lines[i].startswith("```"):
                        buf.append(lines[i])
                        i += 1
                    content = "\n".join(buf).strip()
                    blocks.append((info, content))
                    if i < len(lines) and lines[i].startswith("```"):
                        i += 1
                    continue
                i += 1
            preferred = [b for (info, b) in blocks if info in {"markdown", "md", "gfm"}]
            if preferred:
                return max(preferred, key=len)
            if blocks:
                return max((b for (_info, b) in blocks), key=len)
            return text.strip()

        markdown = _extract_post_body(full_text)
        if not markdown:
            return None

        # Build a Part with inline_data to support environments where Part.from_data
        # is unavailable in the installed google.genai library.
        artifact_part = types.Part(
            inline_data=types.Blob(
                mime_type="text/markdown; charset=utf-8",
                data=markdown.encode("utf-8"),
            )
        )
        version = await callback_context.save_artifact(
            filename="post.md", artifact=artifact_part
        )
        try:
            callback_context.state["draft_filename"] = "post.md"
            callback_context.state["draft_version"] = version
        except Exception:
            pass
    except Exception:
        # Best-effort persistence; do not impact user-visible response.
        logger.exception("Failed to save draft artifact 'post.md'")
        return None
    # Do not modify the LLM output; keep the event clean
    return None



def ensure_rednote_video_args(
    tool: BaseTool,
    args: Dict[str, Any],
    tool_context: ToolContext,
) -> Optional[Dict[str, Any]]:
    """Minimal arg guard for media tools.

    - For Rednote video tools: validate/resolve `video_path` from planning context.
    """
    name = getattr(tool, "name", "") or ""

    if name not in {"rednote_burn_subtitles", "synthesize_narration_from_srt_artifact"}:
        return None

    ctx = (getattr(tool_context, "state", {}) or {}).get("planning_context")
    if not isinstance(ctx, dict) or not ctx:
        return {"result": "缺少规划上下文（planning_context）。请先运行 post_planner。"}

    # Validate/resolve video_path
    vp = str(args.get("video_path") or "").strip()
    invalid = (
        not vp
        or "state[" in vp
        or "planning_context" in vp
        or vp.startswith("http://")
        or vp.startswith("https://")
        or vp.lower().endswith(".m3u8")
        or not os.path.exists(vp)
    )
    if invalid:
        videos = (((ctx.get("twitter_local_media") or {}).get("videos")) or [])
        picked = None
        for v in videos:
            p = str((v.get("path") or "")).strip()
            m = str((v.get("mime_type") or "")).lower()
            if p and os.path.exists(p) and not p.lower().endswith(".m3u8") and not m.startswith("application/"):
                picked = p
                break
        if not picked:
            return {"result": "未找到可用的本地视频文件。请先运行 post_planner 以下载媒体。"}
        args["video_path"] = picked

    # No SRT path auto-fill anymore; SRT is stored as artifact.

    return None


async def load_srt_artifact_before_optimize_callback(
    callback_context: CallbackContext,
) -> Optional[types.Content]:
    """Load existing 'subtitle_zh.srt' artifact into state.

    - Sets state["existing_srt_text"] when artifact is available.
    - Provides no user-visible message on success.
    """
    # Load SRT artifact (best-effort)
    try:
        part = await callback_context.load_artifact(filename="subtitle_zh.srt")
        if part and getattr(part, "inline_data", None) and getattr(part.inline_data, "data", None):
            raw = part.inline_data.data
            srt_text = raw.decode("utf-8", errors="ignore") if isinstance(raw, (bytes, bytearray)) else str(raw)
            callback_context.state["existing_srt_text"] = srt_text
    except Exception:
        pass

    return None


async def save_srt_as_artifact_after_model_callback(
    callback_context: CallbackContext,
    llm_response: LlmResponse,
) -> Optional[LlmResponse]:
    """Extract SRT from the model output and save it as 'subtitle_zh.srt' Artifact.

    - MIME type: application/x-subrip; charset=utf-8
    - Overwrites the latest version.
    - Returns None to keep the original model event clean.
    """
    try:
        content = llm_response.content
        parts = content.parts if content and getattr(content, "parts", None) else []
        texts: list[str] = []
        for p in parts or []:
            txt = getattr(p, "text", None)
            if isinstance(txt, str) and txt:
                texts.append(txt)
        srt_text = "\n\n".join(texts).strip()
        if not srt_text:
            return None

        part = types.Part(
            inline_data=types.Blob(
                mime_type="application/x-subrip; charset=utf-8",
                data=srt_text.encode("utf-8"),
            )
        )
        await callback_context.save_artifact(filename="subtitle_zh.srt", artifact=part)
    except Exception:
        logger.exception("Failed to save SRT artifact 'subtitle_zh.srt'")
        return None
    return None
