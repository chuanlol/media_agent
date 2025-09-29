"""Video subtitle burn-in utilities using ffmpeg.

Given a local video path and SRT text, write the SRT to disk and render
hard subtitles at the bottom of the video frame.
"""

from __future__ import annotations

import logging
import os
import subprocess
from typing import Any, Optional

logger = logging.getLogger(__name__)


def _have_ffmpeg() -> bool:
    try:
        subprocess.run(["ffmpeg", "-version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
        return True
    except FileNotFoundError:
        return False


def _safe_out_path(input_video: str, suffix: str = "_zh.mp4") -> str:
    base, _ = os.path.splitext(input_video)
    candidate = base + suffix
    if not os.path.exists(candidate):
        return candidate
    i = 1
    while True:
        p = f"{base}{suffix}.{i}"
        if not os.path.exists(p):
            return p
        i += 1


def _hex_to_ass(color_hex: str) -> str:
    # Convert '#RRGGBB' -> '&H00BBGGRR' (ASS BGR with AA prefix 00 for opaque)
    h = (color_hex or "").lstrip("#").strip()
    if len(h) != 6:
        h = "FFFFFF"
    r = h[0:2]
    g = h[2:4]
    b = h[4:6]
    return f"&H00{b}{g}{r}"


def _build_force_style(
    *,
    font_name: str,
    font_size: int,
    color: str,
    outline: int,
    outline_color: str,
    shadow: int,
    alignment: int,
    margin_v: int,
) -> str:
    primary = _hex_to_ass(color)
    ocolor = _hex_to_ass(outline_color)
    return (
        f"FontName={font_name},FontSize={font_size},PrimaryColour={primary},"
        f"Outline={outline},OutlineColour={ocolor},Shadow={shadow},Alignment={alignment},MarginV={margin_v}"
    )


def _prepare_subs_filter_and_srt(
    video_path: str,
    srt_text: str,
    *,
    dest_dir: Optional[str],
    font_name: str,
    font_size: int,
    color: str,
    outline: int,
    outline_color: str,
    shadow: int,
    margin_v: int,
    alignment: int,
    fonts_dir: Optional[str],
) -> tuple[str, str, str]:
    """Write SRT to disk and build the subtitles filter.

    Returns (vf_full, srt_path, vdir).
    """
    vdir = dest_dir or os.path.dirname(video_path) or "."
    os.makedirs(vdir, exist_ok=True)

    srt_path = os.path.join(vdir, "subtitle_zh.srt")
    with open(srt_path, "w", encoding="utf-8") as f:
        f.write(srt_text)

    escaped_srt = srt_path.replace("\\", "\\\\").replace(":", "\\:")
    force_style = _build_force_style(
        font_name=font_name,
        font_size=font_size,
        color=color,
        outline=outline,
        outline_color=outline_color,
        shadow=shadow,
        alignment=alignment,
        margin_v=margin_v,
    )
    vf = f"subtitles={escaped_srt}:force_style='{force_style}'"
    if fonts_dir:
        safe_fonts_dir = fonts_dir.replace("\\", "\\\\").replace(":", "\\:")
        vf = f"{vf}:fontsdir='{safe_fonts_dir}'"

    return vf, srt_path, vdir


def burn_subtitles_on_video(
    video_path: str,
    srt_text: str,
    *,
    dest_dir: Optional[str] = None,
    font_name: str = "Noto Sans CJK SC",
    font_size: int = 28,
    color: str = "#FFFFFF",
    outline: int = 2,
    outline_color: str = "#000000",
    shadow: int = 0,
    margin_v: int = 30,
    alignment: int = 2,
    fonts_dir: Optional[str] = None,
) -> dict[str, Any]:
    """Burn SRT subtitles onto a video using ffmpeg's subtitles filter.

    Style controls (libass force_style):
    - font_name, font_size
    - color (primary) and outline_color as hex '#RRGGBB'
    - outline (border width), shadow, alignment (2=center bottom), margin_v (px)
    - fonts_dir: optional directory for custom fonts discovery

    Returns: {"output_path", "srt_path"}
    Raises RuntimeError if ffmpeg is not available or processing fails.
    """
    if not os.path.exists(video_path):
        raise RuntimeError(f"video not found: {video_path}")
    if not _have_ffmpeg():
        raise RuntimeError("ffmpeg is not available on PATH")

    # Write SRT and build filter via shared helper
    vf_full, srt_path, vdir = _prepare_subs_filter_and_srt(
        video_path,
        srt_text,
        dest_dir=dest_dir,
        font_name=font_name,
        font_size=font_size,
        color=color,
        outline=outline,
        outline_color=outline_color,
        shadow=shadow,
        margin_v=margin_v,
        alignment=alignment,
        fonts_dir=fonts_dir,
    )

    # Prepare output path
    output_path = _safe_out_path(os.path.join(vdir, os.path.basename(video_path)))

    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        video_path,
        "-vf",
        vf_full,
        "-c:a",
        "copy",
        output_path,
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    try:
        logger.info("字幕烧录完成：%s", output_path)
    except Exception:
        pass
    return {"output_path": output_path, "srt_path": srt_path}
