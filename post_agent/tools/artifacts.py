"""Shared helpers for saving artifacts from tools.

These functions centralize saving bytes/files into ADK artifacts and optionally
cleaning up temporary files. Tools can import and reuse them to keep logic DRY.
"""

from __future__ import annotations

from typing import Optional

try:
    # Only available in ADK execution
    from google.adk.tools import ToolContext  # type: ignore
    import google.genai.types as genai_types  # type: ignore
except Exception:  # pragma: no cover
    ToolContext = object  # type: ignore
    genai_types = None  # type: ignore

import os


async def save_bytes_artifact(
    tool_context: "ToolContext",
    filename: str,
    data: bytes,
    mime_type: str,
) -> int:
    """Save raw bytes as an artifact and return the artifact version."""
    if genai_types is None:
        raise RuntimeError("save_bytes_artifact requires ADK ToolContext")
    part = genai_types.Part(
        inline_data=genai_types.Blob(
            mime_type=mime_type,
            data=data,
        )
    )
    version = await tool_context.save_artifact(filename, part)  
    return int(version)


async def save_file_as_artifact(
    tool_context: "ToolContext",
    filename: str,
    src_path: str,
    mime_type: str,
    *,
    delete_after: bool = True,
) -> int:
    """Save a local file as an artifact, optionally deleting it afterwards.

    Intended for temporary outputs produced by ffmpeg or other tools.
    """
    if not os.path.exists(src_path):
        raise FileNotFoundError(src_path)
    with open(src_path, "rb") as f:
        data = f.read()
    version = await save_bytes_artifact(tool_context, filename, data, mime_type)
    if delete_after:
        try:
            os.remove(src_path)
        except Exception:
            pass
    return int(version)

