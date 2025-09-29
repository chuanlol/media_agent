"""Gemini multimodal helper for image understanding."""

from __future__ import annotations

import logging
import mimetypes
import urllib.request
from typing import Any, Optional

from google import genai
from google.genai import types as genai_types

from ..config import config

logger = logging.getLogger(__name__)

def _infer_mime_from_url(url: str) -> str:
    mime, _ = mimetypes.guess_type(url)
    # Most Twitter images are PNG/JPEG; default sensibly if unknown.
    return mime or "image/jpeg"


def gemini_describe_images(
    urls: list[str],
    question: Optional[str] = None,
    model: Optional[str] = None,
    max_images: int = 4,
) -> dict[str, Any]:
    """Use Gemini to understand images and return concise descriptions.

    Args:
      urls: List of HTTP(S) image URLs.
      question: Optional instruction for the model.
      model: Optional model name; defaults to config.worker_model.
      max_images: Safety cap on the number of images to fetch and include.
    """

    if not urls or not isinstance(urls, list):
        raise RuntimeError("gemini_describe_images requires a non-empty list of URLs")

    used_model = model or getattr(config, "worker_model", "gemini-2.5-flash")
    client = genai.Client()

    if question is None:
        # Default English prompt; enforce language below.
        prompt = (
            "Analyze these images to better understand the original tweet.\n"
            "- For each image, write 1–2 concise sentences capturing the core visual content (no fluff).\n"
            "- If any on-image text is visible, summarize only the key information (do not transcribe verbatim).\n"
            "- Conclude with a brief synthesis of common themes/scenes and notable details.\n"
            "- Keep the output compact and usable as background context for writing."
        )
    else:
        prompt = question

    # Let the model decide language based on on-image text; English fallback.
    prompt = (
        f"{prompt}\nRespond in the dominant language detected from any on-image text; "
        "if unclear, respond in English."
    )

    contents: list[Any] = [prompt]
    used_urls: list[str] = []
    skipped_urls: list[str] = []

    cap = max(1, int(max_images))
    for url in urls[:cap]:
        try:
            req = urllib.request.Request(
                url,
                headers={
                    # Some CDNs require a UA; keep it generic.
                    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/122.0 Safari/537.36",
                },
                method="GET",
            )
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = resp.read()
                mime = resp.headers.get_content_type() or _infer_mime_from_url(url)
        except Exception:
            skipped_urls.append(url)
            continue

        try:
            part = genai_types.Part.from_bytes(data=data, mime_type=mime)
        except Exception:
            skipped_urls.append(url)
            continue

        contents.append(part)
        used_urls.append(url)

    if not used_urls:
        raise RuntimeError("gemini_describe_images could not download any provided images")

    try:
        response = client.models.generate_content(model=used_model, contents=contents)
        text = getattr(response, "text", None) or ""
    except Exception as exc:
        raise RuntimeError(f"gemini_describe_images failed: {exc}")

    result = {
        "image_descriptions_text": text.strip(),
        "processed_image_count": len(used_urls),
        "used_model": used_model,
        "used_urls": used_urls,
        "skipped_urls": skipped_urls + urls[cap:],
    }

    try:
        logger.info(
            "图片内容解析成功：处理 %d 张图片（模型：%s）",
            result["processed_image_count"],
            used_model,
        )
    except Exception:
        pass

    return result
