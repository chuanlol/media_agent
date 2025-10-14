"""XHS (Xiaohongshu) publisher tool.

This tool shells out to the local TypeScript publisher under `xhs-auto-publisher/`
to publish a note with optional images or a video. Title is extracted from the
first H1 in `post.md` (fallback: first 40 chars of body); content is always
loaded from the saved draft artifact `post.md`.

Behavior (minimal integration):
- When invoked from ADK, the tool discovers assets from artifacts and planning
  context created earlier in the pipeline:
  • Video: if an artifact "video_zh.mp4" exists, it is used.
  • Images: include original Twitter images from `planning_context.twitter_local_media.images`
    first, then load md2card card images by reading `md2card_cards.json` and its
    referenced image artifacts; md2card images are placed AFTER Twitter images.
- Title and content: the tool loads `post.md` artifact and extracts the first
  H1 (`# Heading`) as the title and uses the full markdown as content. If no H1
  exists, the title is the first 40 chars of the body.

Requirements:
- Node.js and npm available on PATH.
- Dependencies installed in `xhs-auto-publisher` (run `npm install` once).

Optional scheduling:
- Pass `schedule_at` as a string formatted "YYYY-MM-DD HH:mm" (local time) to
  schedule the post on XHS. The underlying TS script fills the datetime field
  directly without fallbacks. If omitted, the note is published immediately.

Returns a dict with `success` (bool), `method` ("video"|"image"|"text"),
`used_paths` (list[str]), and a short `log_tail` for quick diagnostics.
"""

from __future__ import annotations

import os
import json
import subprocess
import tempfile
from typing import Any, Optional, List, Tuple
import re

try:
    # Optional import; available when invoked as an ADK tool
    from google.adk.tools import ToolContext  # type: ignore
except Exception:  # pragma: no cover
    ToolContext = object  # type: ignore


# No explicit Node/npm pre-checks; subprocess will surface errors clearly.


async def _load_artifact_bytes(tool_context: Optional["ToolContext"], filename: str) -> Optional[bytes]:
    if tool_context is None:
        return None
    try:
        part = await tool_context.load_artifact(filename)  
        if part and getattr(part, "inline_data", None) and getattr(part.inline_data, "data", None):
            raw = part.inline_data.data
            return raw if isinstance(raw, (bytes, bytearray)) else bytes(str(raw), "utf-8")
    except Exception:
        return None
    return None


async def _load_post_markdown(tool_context: Optional["ToolContext"]) -> Optional[str]:
    data = await _load_artifact_bytes(tool_context, "post.md")
    if not data:
        return None
    try:
        return data.decode("utf-8", errors="ignore")
    except Exception:
        return str(data)


def _extract_title_and_body(md: str) -> Tuple[str, str]:
    """Extract (title, content) from Markdown.

    - Title: first H1 line ("# "), else first 40 chars of the first non-empty line.
    - Content: the full markdown as-is.
    """
    title = ""
    lines = (md or "").splitlines()
    for line in lines:
        s = line.strip()
        if s.startswith("# "):
            title = s[2:].strip()
            break
        if s.startswith("#\t"):
            title = s[2:].strip()
            break
    if not title:
        # Fallback: first non-empty line (truncate)
        for line in lines:
            s = line.strip()
            if s:
                title = s[:40]
                break
    title = title or "Untitled"
    return title, md


async def _discover_assets(tool_context: Optional["ToolContext"]) -> Tuple[List[str], Optional[str]]:
    """Return (image_paths, video_path) from artifacts when available.

    - Writes image artifacts to a temp directory and returns local file paths.
    - Uses "video_zh.mp4" artifact when present.
    - Additionally, include original Twitter images from planning_context (if any),
      and place them BEFORE md2card images in the returned list.
    """
    images: List[str] = []
    video: Optional[str] = None

    # Prefer a video if it exists
    data = await _load_artifact_bytes(tool_context, "video_zh.mp4")
    if data:
        temp_dir = tempfile.mkdtemp(prefix="xhs_pub_")
        vpath = os.path.join(temp_dir, "video_zh.mp4")
        with open(vpath, "wb") as f:
            f.write(data)
        video = vpath
        return images, video

    # Include original Twitter images from planning_context first (if available)
    try:
        if tool_context is not None:
            state = None
            try:
                state = tool_context.state  # type: ignore[attr-defined]
            except Exception:
                state = None
            pc = None
            if state is not None:
                try:
                    pc = state.get("planning_context")  # type: ignore[attr-defined]
                except Exception:
                    try:
                        pc = state["planning_context"]  # type: ignore[index]
                    except Exception:
                        pc = None
            if isinstance(pc, dict):
                media = pc.get("twitter_local_media") or {}
                if isinstance(media, dict):
                    # Accept both list and dict-of-index images structures
                    raw_imgs = media.get("images") or []
                    tw_imgs: list[dict] = []
                    if isinstance(raw_imgs, list):
                        tw_imgs = [x for x in raw_imgs if isinstance(x, dict)]
                    elif isinstance(raw_imgs, dict):
                        # Some callers may serialize a list as an index-keyed dict; preserve order if possible
                        try:
                            keys = sorted(raw_imgs.keys(), key=lambda k: int(str(k)))
                        except Exception:
                            keys = list(raw_imgs.keys())
                        for k in keys:
                            v = raw_imgs.get(k)
                            if isinstance(v, dict):
                                tw_imgs.append(v)

                    seen: set[str] = set()
                    # Resolve relative paths against the repo root
                    repo_root = os.path.abspath(
                        os.path.join(os.path.dirname(__file__), os.pardir, os.pardir)
                    )
                    for item in tw_imgs:
                        p = str(item.get("path") or "").strip()
                        if not p:
                            continue
                        # Always resolve relative storage/* paths from the repo root
                        ap = p if os.path.isabs(p) else os.path.abspath(os.path.join(repo_root, p))
                        if os.path.exists(ap) and ap not in seen:
                            images.append(ap)
                            seen.add(ap)
    except Exception:
        # Best-effort: absence or parsing errors of planning_context should not fail discovery
        pass

    # Otherwise, try md2card image artifacts
    meta_bytes = await _load_artifact_bytes(tool_context, "md2card_cards.json")
    if meta_bytes:
        try:
            meta = json.loads(meta_bytes.decode("utf-8", errors="ignore"))
            items = meta.get("images") if isinstance(meta, dict) else None
            if isinstance(items, list):
                temp_dir = tempfile.mkdtemp(prefix="xhs_pub_")
                for item in items:
                    if not isinstance(item, dict):
                        continue
                    fn = str(item.get("filename") or "").strip()
                    if not fn:
                        continue
                    img_bytes = await _load_artifact_bytes(tool_context, fn)
                    if not img_bytes:
                        continue
                    # Preserve extension if available
                    ext = os.path.splitext(fn)[1] or ".png"
                    ipath = os.path.join(temp_dir, f"{len(images)+1}{ext}")
                    with open(ipath, "wb") as f:
                        f.write(img_bytes)
                    images.append(ipath)
        except Exception:
            # Ignore meta parse errors
            pass
    return images, video


# Note: No explicit image/video path resolution helper is needed when the tool
# relies solely on auto-discovery from artifacts and planning_context.


def _build_cli_args(
    *,
    title: str,
    content: str,
    video_path: Optional[str],
    image_paths: List[str],
    headless: bool,
    schedule_at: Optional[str] = None,
) -> List[str]:
    args: List[str] = [
        "npm",
        "run",
        "publish",
        "--",
        "--title",
        title,
        "--content",
        content,
        "--headless",
        "true" if headless else "false",
    ]
    if video_path:
        args += ["--video", video_path]
    if image_paths:
        # When multiple, prefer --images=comma,separated to avoid shell splitting
        args += ["--images", ",".join(image_paths)]
    if schedule_at:
        args += ["--schedule", schedule_at]
    return args


def _inline_cleanup(text: str, *, collect_hashtags: Optional[set] = None) -> str:
    """Cleanup inline markdown markers for plain-text output.

    - Remove image syntax entirely.
    - Convert links [text](url) -> text (drop URL).
    - Remove bold/italic/strike markers and backticks.
    - Remove simple HTML tags.
    - Remove bare URLs.
    - Optionally collect and remove inline hashtags (e.g., #话题) so they can be
      appended at the end of the content.
    """
    s = text
    # Remove images entirely
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
    # Convert links to their anchor text
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    # Remove inline code/backticks
    s = s.replace("`", "")
    # Remove bold/italic/underline/strike markers
    for marker in ("***", "**", "__", "*", "~~"):
        s = s.replace(marker, "")
    # Remove simple HTML tags
    s = re.sub(r"<[^>\n]+>", "", s)
    # Remove bare URLs
    s = re.sub(r"https?://\S+", "", s)
    # Collect and remove hashtags (not headings; headings handled as blocks)
    if collect_hashtags is not None:
        def _collect(m: re.Match) -> str:
            tag = m.group(0).strip()
            collect_hashtags.add(tag)
            return ""

        # Match hashtags not preceded by word or another '#'
        s = re.sub(r"(?<![\w#])#[\w\-\u4e00-\u9fff]+", _collect, s)
    # Normalize inner whitespace a bit
    s = re.sub(r"[ \t]{2,}", " ", s)
    return s.strip()


def _is_table_separator(line: str) -> bool:
    # Simplistic detection for markdown table separator line
    t = line.strip()
    if "|" not in t:
        return False
    t = t.strip("|").strip()
    return bool(re.fullmatch(r"[:\-\|\s]+", t))


def _split_md_table_row(line: str) -> list[str]:
    parts = [p.strip() for p in line.strip().strip("|").split("|")]
    return parts


def _remove_first_h1(lines: list[str]) -> list[str]:
    """Remove the first H1 ("# ") line and immediate following blank lines."""
    out: list[str] = []
    removed = False
    i = 0
    while i < len(lines):
        s = lines[i]
        st = s.lstrip()
        if not removed and (st.startswith("# ") or st.startswith("#\t")):
            removed = True
            i += 1
            # Skip immediate blank lines after H1
            while i < len(lines) and lines[i].strip() == "":
                i += 1
            continue
        out.append(s)
        i += 1
    return out


def _markdown_to_xhs_text(md: str, *, drop_first_h1: bool = True) -> tuple[str, set[str]]:
    """Convert Markdown to plain text tailored for XHS video note text area.

    Returns (text, hashtags_set) where hashtags_set contains collected inline topics
    like #话题 that are removed from the main body and can be appended at the end.
    """
    lines = (md or "").splitlines()
    if drop_first_h1:
        lines = _remove_first_h1(lines)

    out: list[str] = []
    hashtags: set[str] = set()

    i = 0
    in_code_fence = False
    # Process blocks
    while i < len(lines):
        raw = lines[i]
        s = raw.rstrip("\n")
        st = s.strip()

        # Handle fenced code blocks
        if not in_code_fence and re.match(r"^\s*```", st):
            in_code_fence = True
            i += 1
            # Ensure blank line before code block
            if out and out[-1].strip() != "":
                out.append("")
            # Collect code lines until closing fence
            code_lines: list[str] = []
            while i < len(lines):
                ln = lines[i].rstrip("\n")
                if re.match(r"^\s*```", ln.strip()):
                    in_code_fence = False
                    i += 1
                    break
                code_lines.append(ln.rstrip())
                i += 1
            # Emit code block (indented)
            for cl in code_lines:
                out.append("  " + cl)
            out.append("")
            continue
        if in_code_fence:
            # Should not reach here due to above loop, but guard anyway
            i += 1
            continue

        # Horizontal rule
        if re.fullmatch(r"\s*(\*\s*){3,}|\s*(-\s*){3,}|\s*_\s*_\s*_\s*", st):
            if out and out[-1].strip() != "":
                out.append("")
            out.append("———")
            out.append("")
            i += 1
            continue

        # Headings (H2-H6): remove leading #'s and keep text, ensure one blank line after
        m_h = re.match(r"^\s*(#{2,6})\s+(.*)$", s)
        if m_h:
            heading_text = _inline_cleanup(m_h.group(2), collect_hashtags=hashtags)
            # Ensure separation from previous block
            if out and out[-1].strip() != "":
                out.append("")
            out.append(heading_text)
            out.append("")
            i += 1
            continue

        # Blockquote: collect contiguous '>' lines
        if re.match(r"^\s*>\s?", s):
            quote_lines: list[str] = []
            while i < len(lines) and re.match(r"^\s*>\s?", lines[i]):
                q = re.sub(r"^\s*>\s?", "", lines[i]).rstrip("\n")
                quote_lines.append(_inline_cleanup(q, collect_hashtags=hashtags))
                i += 1
            if out and out[-1].strip() != "":
                out.append("")
            if quote_lines:
                out.append("引用：" + (quote_lines[0] or "").strip())
                for extra in quote_lines[1:]:
                    out.append(extra)
            out.append("")
            continue

        # Tables: header | separator | rows
        if "|" in s and (i + 1) < len(lines) and _is_table_separator(lines[i + 1]):
            headers = _split_md_table_row(s)
            i += 2  # skip header and separator
            table_rows: list[list[str]] = []
            while i < len(lines):
                row_line = lines[i]
                if "|" not in row_line:
                    break
                table_rows.append(_split_md_table_row(row_line))
                i += 1
            # Emit table as key: value; value
            if out and out[-1].strip() != "":
                out.append("")
            for row in table_rows:
                pairs = []
                for idx, cell in enumerate(row):
                    key = headers[idx] if idx < len(headers) else f"Col{idx+1}"
                    val = _inline_cleanup(cell, collect_hashtags=hashtags)
                    if key:
                        pairs.append(f"{key}：{val}" if val else f"{key}")
                if pairs:
                    out.append("；".join(pairs))
            out.append("")
            continue

        # Task list items
        m_task = re.match(r"^(\s*)[-+*]\s*\[( |x|X)\]\s+(.*)$", s)
        if m_task:
            indent = len(m_task.group(1) or "")
            checked = m_task.group(2).lower() == "x"
            body = _inline_cleanup(m_task.group(3), collect_hashtags=hashtags)
            # Normalize indent: 2 spaces per level
            level = indent // 2
            pad = " " * (level * 2)
            # Ensure separation for list blocks
            if out and out[-1].strip() != "" and (not out[-1].lstrip().startswith("• ") and not out[-1].lstrip().startswith("☑ ") and not out[-1].lstrip().startswith("☐ ")):
                out.append("")
            prefix = "☑ " if checked else "☐ "
            out.append(f"{pad}• {prefix}{body}")
            i += 1
            continue

        # Unordered list items
        m_ul = re.match(r"^(\s*)[-+*]\s+(.*)$", s)
        if m_ul:
            indent = len(m_ul.group(1) or "")
            body = _inline_cleanup(m_ul.group(2), collect_hashtags=hashtags)
            level = indent // 2
            pad = " " * (level * 2)
            if out and out[-1].strip() != "" and not out[-1].lstrip().startswith("• "):
                out.append("")
            out.append(f"{pad}• {body}")
            i += 1
            continue

        # Ordered list items
        m_ol = re.match(r"^(\s*)(?:\(?([0-9]+)\)?[\.|)]\s+)(.*)$", s)
        if m_ol:
            indent = len(m_ol.group(1) or "")
            num = m_ol.group(2)
            body = _inline_cleanup(m_ol.group(3), collect_hashtags=hashtags)
            level = indent // 2
            pad = " " * (level * 2)
            if out and out[-1].strip() != "" and not re.match(r"^[ \t]*[0-9]+\) ", out[-1]):
                out.append("")
            out.append(f"{pad}{num}) {body}")
            i += 1
            continue

        # Blank line
        if st == "":
            out.append("")
            i += 1
            continue

        # Plain paragraph line
        cleaned = _inline_cleanup(s, collect_hashtags=hashtags)
        if out and out[-1].strip() != "" and (
            out[-1].lstrip().startswith("• ")
            or out[-1].lstrip().startswith("☑ ")
            or out[-1].lstrip().startswith("☐ ")
            or re.match(r"^[ \t]*[0-9]+\) ", out[-1])
        ):
            out.append("")
        out.append(cleaned)
        i += 1

    # Collapse multiple blank lines to a single blank line
    compact: list[str] = []
    for ln in out:
        if ln.strip() == "":
            if compact and compact[-1].strip() == "":
                continue
            compact.append("")
        else:
            compact.append(ln.rstrip())

    # Trim leading/trailing blanks
    while compact and compact[0].strip() == "":
        compact.pop(0)
    while compact and compact[-1].strip() == "":
        compact.pop()

    return "\n".join(compact), hashtags


def _compose_with_hashtags_and_limit(
    body_text: str,
    hashtags: set[str],
    *,
    max_len: int = 1000,
    ellipsis: str = "...",
) -> str:
    """Compose final content with hashtags and enforce character limit.

    Counts all characters including spaces and newlines. Appends an ellipsis when
    the body is truncated. Hashtags are placed at the end separated by two newlines.
    """
    tags_line = " ".join(sorted(hashtags)) if hashtags else ""
    tail = ("\n\n" + tags_line) if tags_line else ""

    # Fast path: within limit
    full = (body_text or "").rstrip()
    if len(full) + len(tail) <= max_len:
        return full + tail

    # If no body, try to fit hashtags only
    if not full:
        if len(tail) <= max_len:
            return tail
        # Tail too long: trim tags_line only
        return tags_line[:max_len]

    # Need to truncate body. Reserve space for tail and ellipsis
    budget = max_len - len(tail) - len(ellipsis)
    if budget <= 0:
        # No room for body once hashtags exist; prefer showing hashtags only
        if len(tail) <= max_len:
            return tail
        return tags_line[:max_len]

    slice_ = full[:budget]
    # Find a natural break before the budget: newline / sentence end / comma / space
    break_chars = "\n。！？.!?，, "
    cut = None
    for idx in range(len(slice_) - 1, -1, -1):
        if slice_[idx] in break_chars:
            cut = idx + 1
            break
    if cut is None or cut < max(1, budget // 2):
        # If break very early or not found, hard cut at budget
        cut = budget
    head = slice_[:cut].rstrip()
    return head + ellipsis + tail


async def xhs_publish_note(
    *,
    headless: bool = True,
    schedule_at: Optional[str] = None,
    tool_context: Optional["ToolContext"] = None,
) -> dict[str, Any]:
    """Publish a note to Xiaohongshu using the local TS publisher.

    Parameters:
    - schedule_at: Optional. Local time string formatted "YYYY-MM-DD HH:mm". If provided,
      the underlying script switches to scheduled publish and fills the datetime input
      directly (no fallback logic). If omitted, publishes immediately.
    - headless: Whether to run Chromium headless (default True).

    Returns dict with keys: success, method, used_paths, log_tail.
    """
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir, os.pardir))
    xhs_dir = os.path.join(repo_root, "xhs-auto-publisher")

    # Load markdown content (always from post.md); title is derived from it
    md = await _load_post_markdown(tool_context)
    if not md:
        return {
            "success": False,
            "error": "CONTENT_MISSING",
            "message": "'post.md' artifact not found.",
        }
    auto_title, auto_body = _extract_title_and_body(md)
    title = auto_title
    content = auto_body

    # Discover assets from artifacts/planning context only (no explicit params)
    images, video = await _discover_assets(tool_context)

    # Normalize to absolute paths so the TS script (cwd=xhs_dir) resolves correctly
    def _abs(p: Optional[str]) -> Optional[str]:
        if not p:
            return p
        return p if os.path.isabs(p) else os.path.abspath(p)

    video = _abs(video)
    images = [os.path.abspath(p) if not os.path.isabs(p) else p for p in images]

    # Error when no media is available
    if not video and not images:
        return {
            "success": False,
            "error": "NO_MEDIA",
            "message": "No media assets found. Run post_planner to download originals or run md2card_generate to create images.",
            "used_paths": [],
        }

    method = "text"
    if video:
        method = "video"
        images = []  # ignore images when video is present
    elif images:
        method = "image"

    # Convert markdown content to XHS-friendly plain text for video and image notes
    if method in ("video", "image"):
        # Clean title (remove inline markdown and hashtags); collect hashtags from title as well
        title_hashtags: set[str] = set()
        cleaned_title = _inline_cleanup(str(title), collect_hashtags=title_hashtags)
        # Convert body markdown (drop first H1 from body to avoid duplication)
        body_text, body_hashtags = _markdown_to_xhs_text(str(content), drop_first_h1=True)
        # Merge hashtags from title and body
        all_hashtags: set[str] = set()
        all_hashtags.update(title_hashtags)
        all_hashtags.update(body_hashtags)
        # Compose final content with safe 1000-char limit, counting spaces/newlines
        final_content = _compose_with_hashtags_and_limit(body_text, all_hashtags, max_len=1000, ellipsis="...")
        title = cleaned_title
        content = final_content

    # Ensure all provided paths exist
    for p in images:
        if not os.path.exists(p):
            return {"success": False, "error": "FILE_NOT_FOUND", "message": f"Image not found: {p}"}
    if video and not os.path.exists(video):
        return {"success": False, "error": "FILE_NOT_FOUND", "message": f"Video not found: {video}"}

    # Build and run CLI
    args = _build_cli_args(
        title=str(title),
        content=str(content),
        video_path=video,
        image_paths=images,
        headless=headless,
        schedule_at=schedule_at,
    )

    used_paths = ([video] if video else []) + images

    try:
        proc = subprocess.run(
            args,
            cwd=xhs_dir,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            check=False,
        )
        out = proc.stdout or ""
    except FileNotFoundError as e:
        # npm not found (or node missing so npm cannot run)
        return {"success": False, "error": "NPM_NOT_FOUND", "message": str(e), "used_paths": used_paths}
    except Exception as e:
        return {"success": False, "error": "RUN_FAILED", "message": str(e), "used_paths": used_paths}

    # Determine success from explicit sentinel or exit code 0
    success = ("NOTE_PUBLISH_SUCCESS" in out) or (proc.returncode == 0)
    # Keep a short tail for UI
    lines = [ln for ln in out.splitlines() if ln.strip()]
    tail = "\n".join(lines[-30:])
    return {
        "success": bool(success),
        "method": method,
        "used_paths": used_paths,
        "log_tail": tail,
        "exit_code": int(proc.returncode),
    }


__all__ = ["xhs_publish_note"]
