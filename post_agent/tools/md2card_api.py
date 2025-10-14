"""md2card API client.

Docs: see doc/api/md2card

Enhancements (ADK integration):
- When invoked as an ADK tool (with a ToolContext), card images are fetched
  in-memory and saved directly as Artifacts; no local files are written. Images
  are named sequentially by response order: `1.png`, `2.png`, ... (extension
  inferred from content-type or URL; default `.png`).
  The tool's response for each image includes: `filename` (artifact filename),
  `mime_type`, `size_bytes`, and `artifact_version`.
- The full md2card JSON result is also saved as an artifact named
  "md2card_cards.json" (versioned). The response includes top-level fields:
  `artifact_filename` and `artifact_version` for the JSON payload.
"""

from __future__ import annotations

import json
import json as _json
import logging
import os
import ssl
import mimetypes
import urllib.parse
import urllib.request
from typing import Any, Optional

logger = logging.getLogger(__name__)


def _md2card_base_url() -> str:
    # Default to the public cloud endpoint if not overridden.
    base = (
        os.environ.get("MD2CARD_BASE")
        or os.environ.get("MD2CARD_BASE_URL")
        or "https://md2card.cn"
    )
    return base.rstrip("/")


def _md2card_api_key() -> str:
    api_key = os.environ.get("MD2CARD_API_KEY")
    if not api_key:
        raise RuntimeError(
            "MD2CARD_API_KEY must be set to call the md2card API."
        )
    return api_key


from google.genai import types as genai_types

try:
    # Optional import; only needed when run via ADK tools
    from google.adk.tools import ToolContext  # type: ignore
except Exception:  # pragma: no cover - runtime guard for non-ADK contexts
    ToolContext = object  # type: ignore

# No local storage usage for card images; artifacts are saved from in-memory bytes.


async def md2card_generate(
    markdown: str = "",
    theme: Optional[str] = None,
    split_mode: str = "autoSplit",
    theme_mode: Optional[str] = None,
    over_hidden_mode: Optional[bool] = None,
    timeout: int = 65,
    tool_context: Optional["ToolContext"] = None,
) -> dict[str, Any]:
    """Call the md2card `/api/generate` endpoint and return its JSON.

    Environment variables:
      - MD2CARD_API_KEY (required)
      - MD2CARD_BASE or MD2CARD_BASE_URL (optional; default "https://md2card.cn")

    Card size is fixed to 540x720 (width x height) and is not configurable via
    function parameters.

    Returns a dict shaped like GenerateResponse: {"images": [{"url", "fileName"}, ...]}
    Additional fields such as `cost`, `success`, `previewUrl` may also be present.
    """

    # Prefer the Artifact content over any provided markdown when running in ADK.
    # Rationale: Keeps a single source of truth for drafting and avoids LLMs
    # accidentally bypassing the saved post.md. Only fall back to the provided
    # markdown when the artifact is unavailable.
    if tool_context is not None:
        try:
            part = await tool_context.load_artifact("post.md")
            if part and getattr(part, "inline_data", None) and getattr(part.inline_data, "data", None):
                raw = part.inline_data.data
                artifact_md = (
                    raw.decode("utf-8", errors="ignore")
                    if isinstance(raw, (bytes, bytearray))
                    else str(raw)
                )
                if artifact_md and artifact_md.strip():
                    if markdown and str(markdown).strip():
                        try:
                            logger.info(
                                "md2card_generate: using 'post.md' artifact and ignoring provided markdown"
                            )
                        except Exception:
                            pass
                    markdown = artifact_md
        except Exception:
            # Best-effort; fall back to normal error handling below
            pass

    if not markdown or not str(markdown).strip():
        raise RuntimeError(
            "md2card_generate: no markdown provided and 'post.md' artifact not found"
        )

    base = _md2card_base_url()
    api_key = _md2card_api_key()

    payload: dict[str, Any] = {
        "markdown": markdown,
        # Fixed size per product requirement; do not expose as arguments.
        "width": 540,
        "height": 720,
        "splitMode": split_mode,
    }
    if theme:
        payload["theme"] = theme
    if theme_mode is not None:
        payload["themeMode"] = theme_mode
    if over_hidden_mode is not None:
        payload["overHiddenMode"] = over_hidden_mode

    data = _json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        f"{base}/api/generate",
        data=data,
        headers={
            "x-api-key": api_key,
            "Content-Type": "application/json",
        },
        method="POST",
    )
    # Respect environments that require custom SSL contexts; fall back to default
    context = None
    try:
        context = ssl.create_default_context()
    except Exception:
        context = None

    try:
        with urllib.request.urlopen(req, timeout=timeout, context=context) as resp:
            raw = resp.read().decode("utf-8")
            parsed = json.loads(raw)
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="ignore") if hasattr(exc, "read") else exc.reason
        raise RuntimeError(
            f"md2card_generate failed with HTTP {exc.code}: {detail}"
        ) from exc
    except urllib.error.URLError as exc:
        raise RuntimeError("md2card_generate could not reach the md2card server") from exc
    except json.JSONDecodeError as exc:
        raise RuntimeError("md2card_generate returned malformed JSON") from exc

    if not isinstance(parsed, dict) or "images" not in parsed:
        raise RuntimeError("md2card_generate response missing 'images' field")
    try:
        imgs = parsed.get("images") or []
        logger.info("Card images generated: %d", len(imgs) if isinstance(imgs, list) else 0)
    except Exception:
        imgs = []

    # If running within an ADK Tool context, persist images as artifacts only (no local files)
    if tool_context is not None and isinstance(imgs, list):
        enhanced_images: list[dict[str, Any]] = []
        for idx, item in enumerate(imgs, start=1):
            if not isinstance(item, dict):
                continue
            url = str(item.get("url") or "").strip()
            if not url:
                enhanced_images.append(item)
                continue

            # Fetch image bytes from URL
            try:
                req = urllib.request.Request(
                    url,
                    headers={
                        "User-Agent": (
                            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                            "(KHTML, like Gecko) Chrome/122.0 Safari/537.36"
                        )
                    },
                    method="GET",
                )
                with urllib.request.urlopen(req, timeout=timeout) as r:
                    mime = r.headers.get_content_type() or "image/png"
                    data = r.read()
            except Exception as e:
                # Preserve original fields and attach error for visibility
                item_copy = dict(item)
                item_copy["download_error"] = str(e)
                enhanced_images.append(item_copy)
                continue

            # Determine filename by order, preserving a sensible extension
            path_name = os.path.basename(urllib.parse.urlparse(url).path)
            url_ext = os.path.splitext(path_name)[1]
            guess_ext = mimetypes.guess_extension(mime or "") or ""
            ext = (url_ext or guess_ext or ".png").lower()
            artifact_filename = f"{idx}{ext}"

            # Save as ADK artifact
            artifact_version = None
            try:
                # Prefer helper when available; fall back to constructing inline_data
                part: genai_types.Part
                try:
                    part = genai_types.Part.from_bytes(
                        data=data, mime_type=mime or "image/png"
                    )
                except Exception:
                    part = genai_types.Part(
                        inline_data=genai_types.Blob(
                            data=data,
                            mime_type=mime or "image/png",
                        )
                    )
                artifact_version = await tool_context.save_artifact(  
                    artifact_filename, part
                )
            except Exception:
                logger.exception("Failed to save card image as Artifact: %s", artifact_filename)

            # Merge fields back into the image item
            merged = dict(item)
            merged.update(
                {
                    "filename": artifact_filename,
                    "mime_type": mime or "image/png",
                    "size_bytes": len(data),
                }
            )
            if artifact_version is not None:
                merged["artifact_version"] = artifact_version
            enhanced_images.append(merged)

        parsed["images"] = enhanced_images

        # Persist the overall JSON payload as a versioned artifact for downstream use
        try:
            payload_bytes = json.dumps(parsed, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
            try:
                json_part = genai_types.Part.from_bytes(
                    data=payload_bytes, mime_type="application/json; charset=utf-8"
                )
            except Exception:
                json_part = genai_types.Part(
                    inline_data=genai_types.Blob(
                        data=payload_bytes,
                        mime_type="application/json; charset=utf-8",
                    )
                )
            json_filename = "md2card_cards.json"
            json_version = await tool_context.save_artifact(  
                json_filename, json_part
            )
            parsed["artifact_filename"] = json_filename
            parsed["artifact_version"] = json_version
        except Exception:
            # Best-effort; image artifacts remain the primary output
            logger.exception("Failed to save md2card JSON result as artifact")

    return parsed
