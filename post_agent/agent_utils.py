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
        try:
            keys = ",".join(sorted(tool_response.keys())) if isinstance(tool_response, dict) else ""
            logger.info("Planning context captured (keys=%s)", keys)
        except Exception:
            pass
    except Exception:
        # Best-effort; if state is unavailable, proceed without raising.
        pass

    # Prevent default summarization/display of the tool output.
    try:
        tool_context.actions.skip_summarization = True  
    except Exception:
        pass

    # Auto-transfer to the creator once planning context is ready.
    try:
        tool_context.actions.transfer_to_agent = "post_creator"  
        try:
            logger.info("Auto-transfer to agent scheduled: %s", "post_creator")
        except Exception:
            pass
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

        # Adopt a single contract: the model outputs JSON with a `post_md` field.
        # We accept either raw top-level JSON or a fenced ```json code block.
        import json as _json
        import re as _re

        def _extract_json_payload(text: str) -> Optional[dict]:
            if not text:
                return None
            # First try top-level JSON
            try:
                obj = _json.loads(text)
                if isinstance(obj, dict):
                    return obj
            except Exception:
                pass
            # Then try the first fenced JSON block
            pattern = _re.compile(r"```(?:json|application/json)?\s*(.*?)```",
                                  _re.IGNORECASE | _re.DOTALL)
            m = pattern.search(text)
            if m:
                body = m.group(1).strip()
                try:
                    obj = _json.loads(body)
                    if isinstance(obj, dict):
                        return obj
                except Exception:
                    return None
            return None

        def _get_post_md(obj: dict) -> Optional[str]:
            if not isinstance(obj, dict):
                return None
            val = obj.get("post_md") or obj.get("post")
            return val if isinstance(val, str) else None

        def _is_valid_markdown(md: str) -> bool:
            if not md:
                return False
            for ln in md.splitlines():
                if ln.strip():
                    return ln.lstrip().startswith("# ")
            return False

        payload = _extract_json_payload(full_text)
        markdown = _get_post_md(payload) if payload else None
        if not markdown or not _is_valid_markdown(markdown):
            try:
                logger.info("Draft not saved: missing/invalid JSON payload or H1 title")
            except Exception:
                pass
            return None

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
            logger.info(
                "Draft artifact saved: %s (version=%s, bytes=%d)",
                "post.md",
                str(version),
                len(markdown.encode("utf-8")),
            )
        except Exception:
            pass

        # Replace the model's JSON output with a human-friendly preview while
        # keeping the artifact as the single source of truth for downstream tools.
        try:
            def _truncate(s: str, limit: int = 8000) -> str:
                if len(s) <= limit:
                    return s
                return s[:limit] + "\n\n… [preview truncated]"

            preview = (
                f"Saved draft to artifact 'post.md' (version: {version}).\n"
                f"Preview below; use assembler/publisher to proceed.\n\n"
                f"{_truncate(markdown)}"
            )
            return LlmResponse(
                content=types.Content(
                    role="model", parts=[types.Part.from_text(preview)]
                )
            )
        except Exception:
            # If preview construction fails, fall back to preserving original output
            return None
    except Exception:
        logger.exception("Failed to save draft artifact 'post.md'")
        return None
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

    # Read planning_context from mapping-like state (prefer get, fallback to indexing)
    ctx = None
    try:
        st = tool_context.state  # type: ignore[attr-defined]
        if st is not None:
            try:
                ctx = st.get("planning_context")  # type: ignore[attr-defined]
            except Exception:
                try:
                    ctx = st["planning_context"]  # type: ignore[index]
                except Exception:
                    ctx = None
    except Exception:
        ctx = None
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
        # Minimal SRT normalization: only pad missing hours and unify ms separator.
        # Keeps implementation simple since LLMs usually output correct SRT.
        import re

        _TS_MMSS = re.compile(r"^\s*(\d{1,2}):(\d{2})[\.,](\d{1,3})\s*$")
        _TS_HHMMSS = re.compile(r"^\s*(\d{1,2}):(\d{2}):(\d{2})[\.,](\d{1,3})\s*$")

        def _norm_token(tok: str) -> str:
            tok = (tok or "").strip()
            # Unify common punctuation and ms separator
            tok = tok.replace("，", ",").replace("：", ":").replace("．", ".").replace("。", ".")
            tok = tok.replace(".", ",")
            m = _TS_HHMMSS.match(tok)
            if m:
                h, mi, s, ms = m.groups()
                return f"{int(h):02d}:{int(mi):02d}:{int(s):02d},{int((ms + '000')[:3]):03d}"
            m = _TS_MMSS.match(tok)
            if m:
                mi, s, ms = m.groups()
                return f"00:{int(mi):02d}:{int(s):02d},{int((ms + '000')[:3]):03d}"
            return tok

        def _normalize_srt(text: str) -> tuple[str, bool]:
            if not text:
                return text, False
            changed = False
            lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
            out: list[str] = []
            for raw in lines:
                if "-->" not in raw:
                    out.append(raw)
                    continue
                try:
                    left, right = raw.split("-->", 1)
                except ValueError:
                    out.append(raw)
                    continue
                nl = _norm_token(left.strip())
                nr = _norm_token(right.strip())
                if nl != left.strip() or nr != right.strip():
                    out.append(f"{nl} --> {nr}")
                    changed = True
                else:
                    out.append(raw)
            return "\n".join(out), changed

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
        # Normalize timestamps minimally (pad missing hours; unify ms comma)
        normalized_text, changed = _normalize_srt(srt_text)
        payload_bytes = (normalized_text if changed else srt_text).encode("utf-8")

        part = types.Part(
            inline_data=types.Blob(
                mime_type="application/x-subrip; charset=utf-8",
                data=payload_bytes,
            )
        )
        await callback_context.save_artifact(filename="subtitle_zh.srt", artifact=part)
        try:
            logger.info(
                "SRT artifact saved: %s (bytes=%d, normalized=%s)",
                "subtitle_zh.srt",
                len(payload_bytes),
                str(payload_bytes != srt_text.encode("utf-8")),
            )
        except Exception:
            pass
    except Exception:
        logger.exception("Failed to save SRT artifact 'subtitle_zh.srt'")
        return None
    return None


    # Note: Removed fallback loader to enforce description-first flow.


# ensure_target_platform_before_callback was removed; platform selection is handled by agents/tools.
