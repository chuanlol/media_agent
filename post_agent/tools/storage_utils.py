"""Local storage and download helpers shared by tools.

Additions:
- `find_existing_downloaded_file(url, dest_dir)`: best-effort lookup for a
  previously downloaded file based on the URL-derived basename. It prefers
  an exact match like `<stem>.<ext>` and otherwise picks the first
  `<stem>-N.<ext>` style file in the destination directory.
"""

from __future__ import annotations

import logging
import hashlib
import mimetypes
import os
import urllib.parse
import urllib.request
from typing import Any, Optional


_DEFAULT_STORAGE_ROOT = "storage"

logger = logging.getLogger(__name__)


def _ensure_dir(path: str) -> str:
    os.makedirs(path, exist_ok=True)
    return path


def _storage_root() -> str:
    return _ensure_dir(_DEFAULT_STORAGE_ROOT)


def _safe_basename_from_url(url: str) -> str:
    try:
        parsed = urllib.parse.urlparse(url)
        name = os.path.basename(parsed.path)
        if not name:
            raise ValueError("empty path")
        return name
    except Exception:
        # Fallback to hash-based name
        h = hashlib.sha1(url.encode("utf-8")).hexdigest()[:12]
        return f"file_{h}"


_MIME_EXT_MAP = {
    "image/jpeg": ".jpg",
    "image/jpg": ".jpg",
    "image/png": ".png",
    "image/webp": ".webp",
    "image/gif": ".gif",
    "video/mp4": ".mp4",
    "video/quicktime": ".mov",
    "application/x-mpegURL": ".m3u8",
    "application/vnd.apple.mpegurl": ".m3u8",
}


def _ext_from_mime(mime: str, url: str) -> str:
    mime = (mime or "").lower()
    if mime in _MIME_EXT_MAP:
        return _MIME_EXT_MAP[mime]
    # Fall back to URL-based extension
    ext = os.path.splitext(_safe_basename_from_url(url))[1]
    if ext:
        return ext
    guessed, _ = mimetypes.guess_type(url)
    if guessed and guessed in _MIME_EXT_MAP:
        return _MIME_EXT_MAP[guessed]
    return ""


def _unique_path(dirpath: str, basename: str) -> str:
    stem, ext = os.path.splitext(basename)
    candidate = os.path.join(dirpath, basename)
    if not os.path.exists(candidate):
        return candidate
    i = 1
    while True:
        candidate = os.path.join(dirpath, f"{stem}-{i}{ext}")
        if not os.path.exists(candidate):
            return candidate
        i += 1


def _match_stem_and_suffix(name: str, stem: str) -> bool:
    """Return True if a filename matches `<stem>.*` or `<stem>-<n>.*`.

    This is used to locate previously downloaded files when we do not want
    to redownload the same URL again. It does not validate the extension.
    """
    if not name or not stem:
        return False
    if name.startswith(stem + "."):
        return True
    if name.startswith(stem + "-"):
        # ensure a numeric suffix pattern like `<stem>-1.ext`
        rest = name[len(stem) + 1 :]
        # rest should contain digits then a dot
        i = 0
        while i < len(rest) and rest[i].isdigit():
            i += 1
        return i > 0 and i < len(rest) and rest[i] == "."
    return False


def find_existing_downloaded_file(url: str, dest_dir: str) -> Optional[str]:
    """Best-effort locate a previously downloaded file for `url` in `dest_dir`.

    The heuristic uses the URL path's basename (without extension) as the stem,
    and searches for either `<stem>.<ext>` or `<stem>-<n>.<ext>` files. Returns
    the first match in lexical order (which typically prefers the base file
    before numbered variants). Returns None when no candidate is found.
    """
    try:
        os.makedirs(dest_dir, exist_ok=True)
        base = _safe_basename_from_url(url)
        stem, _ = os.path.splitext(base)
        candidates = [
            f for f in sorted(os.listdir(dest_dir)) if _match_stem_and_suffix(f, stem)
        ]
        if candidates:
            return os.path.join(dest_dir, candidates[0])
        return None
    except Exception:
        return None


def download_file(
    url: str,
    *,
    dest_dir: Optional[str] = None,
    filename: Optional[str] = None,
    timeout: int = 60,
) -> dict[str, Any]:
    """Download a remote file to local storage and return metadata.

    Returns: {"path", "filename", "mime_type", "size_bytes", "url"}
    """
    dest_dir = dest_dir or _storage_root()
    _ensure_dir(dest_dir)

    # If filename not provided, derive from URL; we'll finalize after mime detection
    base_candidate = filename or _safe_basename_from_url(url)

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

    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            mime = resp.headers.get_content_type() or ""
            ext = _ext_from_mime(mime, url)
            if ext and not base_candidate.lower().endswith(ext.lower()):
                base_candidate = os.path.splitext(base_candidate)[0] + ext
            path = _unique_path(dest_dir, base_candidate)
            size = 0
            with open(path, "wb") as f:
                while True:
                    chunk = resp.read(1024 * 64)
                    if not chunk:
                        break
                    f.write(chunk)
                    size += len(chunk)
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"download_file HTTP {exc.code}: {exc.reason} for {url}")
    except urllib.error.URLError as exc:
        raise RuntimeError(f"download_file connection error for {url}: {exc.reason}")

    meta = {
        "path": path,
        "filename": os.path.basename(path),
        "mime_type": mime or mimetypes.guess_type(path)[0] or "",
        "size_bytes": size,
        "url": url,
    }

    try:
        logger.info(
            "下载成功：%s -> %s (%s, %d 字节)",
            url,
            path,
            meta["mime_type"],
            meta["size_bytes"],
        )
    except Exception:
        # Logging issues should not affect flow
        pass

    return meta
