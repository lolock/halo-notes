#!/usr/bin/env python3
"""Localize external body images in articles/*.md to articles/assets/<slug>/ext-NNN.<ext>."""

from __future__ import annotations

import argparse
import concurrent.futures
import glob
import hashlib
import html
import io
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from PIL import Image

REPO_ROOT = Path(__file__).resolve().parent.parent
ARTICLES_DIR = REPO_ROOT / "articles"
ASSETS_DIR = ARTICLES_DIR / "assets"
EXCEPTIONS_PATH = REPO_ROOT / "docs" / "external-image-exceptions.json"

USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/125.0.0.0 Safari/537.36"
)

MD_IMG_RE = re.compile(
    r'(!\[[^\]]*\]\()((?:[^)\s(]|\([^)\s]*\))+)((?:\s+"[^"]*")?\))'
)
HTML_IMG_RE = re.compile(
    r'(<img\b[^>]*?\bsrc=)(["\'])([^"\']+)\2',
    re.IGNORECASE,
)
EXISTING_ASSET_DIR_RE = re.compile(
    r'(?:/halo-notes/)?articles/assets/([A-Za-z0-9][A-Za-z0-9._-]{0,80})/'
)

FORMAT_TO_EXT = {
    "JPEG": "jpg",
    "JPG": "jpg",
    "PNG": "png",
    "WEBP": "webp",
    "GIF": "gif",
    "BMP": "bmp",
    "TIFF": "tiff",
    "AVIF": "avif",
    "ICO": "ico",
}


def is_external_url(url: str) -> bool:
    return url.startswith(("http://", "https://", "//"))


def derive_safe_slug(md_path: Path, text: str) -> str:
    for m in EXISTING_ASSET_DIR_RE.finditer(text):
        candidate = m.group(1)
        if candidate != "covers":
            return candidate
    digest = hashlib.sha256(md_path.name.encode("utf-8")).hexdigest()[:12]
    return f"ext-{digest}"


def split_by_fences(text: str) -> List[Tuple[bool, str]]:
    """Split text into chunks of (is_code_fence, content), preserving exact newlines."""
    lines = text.splitlines(keepends=True)
    chunks: List[Tuple[bool, str]] = []
    in_fence = False
    buf: List[str] = []

    for line in lines:
        if re.match(r"^\s*```", line):
            if not in_fence:
                if buf:
                    chunks.append((False, "".join(buf)))
                    buf = []
                in_fence = True
                buf.append(line)
            else:
                buf.append(line)
                chunks.append((True, "".join(buf)))
                buf = []
                in_fence = False
        else:
            buf.append(line)

    if buf:
        chunks.append((in_fence, "".join(buf)))
    return chunks


def extract_external_urls(text: str) -> List[str]:
    """Return ordered deduplicated list of raw external image URLs outside fenced code blocks."""
    seen = set()
    ordered: List[str] = []
    for is_fence, chunk in split_by_fences(text):
        if is_fence:
            continue
        matches: List[Tuple[int, str]] = []
        for m in MD_IMG_RE.finditer(chunk):
            url = m.group(2)
            if is_external_url(url):
                matches.append((m.start(), url))
        for m in HTML_IMG_RE.finditer(chunk):
            url = m.group(3)
            if is_external_url(url):
                matches.append((m.start(), url))
        matches.sort(key=lambda x: x[0])
        for _, url in matches:
            if url not in seen:
                seen.add(url)
                ordered.append(url)
    return ordered


def normalize_fetch_url(raw_url: str) -> str:
    url = html.unescape(raw_url.strip())
    if url.startswith("//"):
        url = "https:" + url
    return url


def referer_for_host(host: str) -> Optional[str]:
    host_l = host.lower()
    if host_l == "mmbiz.qpic.cn" or host_l.endswith(".qpic.cn"):
        return "https://mp.weixin.qq.com/"
    if host_l == "xqimg.imedao.com" or host_l.endswith(".imedao.com"):
        return "https://xueqiu.com/"
    return None


def detect_valid_image(data: bytes) -> Tuple[Optional[str], Optional[str]]:
    """Return (ext, None) if valid image, else (None, reason)."""
    if not data:
        return None, "Empty response body"

    head = data[:1024].lstrip()
    head_lower = head.lower()
    if (
        (head_lower.startswith(b"<svg") or (head_lower.startswith(b"<?xml") and b"<svg" in head_lower))
        and b"<html" not in head_lower
        and b"<!doctype html" not in head_lower
    ):
        return "svg", None

    try:
        with Image.open(io.BytesIO(data)) as img:
            fmt = (img.format or "").upper()
            img.verify()
        ext = FORMAT_TO_EXT.get(fmt)
        if not ext:
            return None, f"Unsupported image format: {fmt or 'unknown'}"
        return ext, None
    except Exception as exc:
        if b"<html" in head_lower or b"<!doctype html" in head_lower:
            return None, "Non-image HTML response"
        return None, f"Invalid image data: {type(exc).__name__}: {exc}"


def download_and_validate(raw_url: str, retries: int = 3, timeout: int = 20) -> Tuple[Optional[bytes], Optional[str], Optional[str]]:
    """Return (data, ext, error_reason)."""
    fetch_url = normalize_fetch_url(raw_url)
    parsed = urllib.parse.urlsplit(fetch_url)
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8",
    }
    ref = referer_for_host(parsed.hostname or "")
    if ref:
        headers["Referer"] = ref

    last_err = "Unknown error"
    for attempt in range(1, retries + 1):
        req = urllib.request.Request(fetch_url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                status = getattr(resp, "status", 200)
                if status >= 400:
                    last_err = f"HTTP {status}"
                    if status in (404, 410):
                        return None, None, last_err
                    continue
                data = resp.read()
        except urllib.error.HTTPError as e:
            last_err = f"HTTP {e.code}"
            if e.code in (404, 410):
                return None, None, last_err
            if attempt < retries:
                time.sleep(1.0 * attempt)
            continue
        except Exception as e:
            last_err = f"{type(e).__name__}: {e}"
            if attempt < retries:
                time.sleep(1.0 * attempt)
            continue

        ext, err = detect_valid_image(data)
        if ext:
            return data, ext, None
        last_err = err or "Invalid image"
        if "HTML response" in last_err:
            return None, None, last_err
        if attempt < retries:
            time.sleep(1.0 * attempt)

    return None, None, last_err


def rewrite_markdown(text: str, replacements: Dict[str, str]) -> str:
    if not replacements:
        return text
    out_chunks: List[str] = []
    for is_fence, chunk in split_by_fences(text):
        if is_fence:
            out_chunks.append(chunk)
            continue

        def md_repl(m: re.Match) -> str:
            url = m.group(2)
            new_url = replacements.get(url)
            if new_url is None:
                return m.group(0)
            return f"{m.group(1)}{new_url}{m.group(3)}"

        def html_repl(m: re.Match) -> str:
            url = m.group(3)
            new_url = replacements.get(url)
            if new_url is None:
                return m.group(0)
            return f"{m.group(1)}{m.group(2)}{new_url}{m.group(2)}"

        chunk = MD_IMG_RE.sub(md_repl, chunk)
        chunk = HTML_IMG_RE.sub(html_repl, chunk)
        out_chunks.append(chunk)
    return "".join(out_chunks)


def process_all(workers: int = 8) -> int:
    md_files = sorted(Path(p) for p in glob.glob(str(ARTICLES_DIR / "*.md")))

    article_texts: Dict[str, str] = {}
    tasks: List[Tuple[str, str, int, str]] = []

    for md_path in md_files:
        text = md_path.read_text(encoding="utf-8")
        urls = extract_external_urls(text)
        if not urls:
            continue
        rel_md = md_path.relative_to(REPO_ROOT).as_posix()
        slug = derive_safe_slug(md_path, text)
        article_texts[rel_md] = text
        existing_nums = [
            int(m.group(1))
            for f in ((ASSETS_DIR / slug).glob("ext-*.*") if (ASSETS_DIR / slug).exists() else [])
            for m in [re.match(r"^ext-(\d+)\.", f.name)]
            if m
        ]
        start_idx = (max(existing_nums) + 1) if existing_nums else 1
        for idx, raw_url in enumerate(urls, start=start_idx):
            tasks.append((rel_md, slug, idx, raw_url))

    total_urls = len(tasks)
    print(f"Found {total_urls} external image URLs across {len(article_texts)} articles.", flush=True)

    replacements_by_article: Dict[str, Dict[str, str]] = {k: {} for k in article_texts}
    exceptions: Dict[str, List[Dict[str, str]]] = {}
    downloaded_count = 0
    failed_count = 0
    total_bytes = 0

    def worker(task: Tuple[str, str, int, str]):
        rel_md, slug, idx, raw_url = task
        data, ext, err = download_and_validate(raw_url)
        return rel_md, slug, idx, raw_url, data, ext, err

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        for rel_md, slug, idx, raw_url, data, ext, err in ex.map(worker, tasks):
            if data is not None and ext is not None:
                target_dir = ASSETS_DIR / slug
                target_dir.mkdir(parents=True, exist_ok=True)
                filename = f"ext-{idx:03d}.{ext}"
                target_file = target_dir / filename
                target_file.write_bytes(data)
                rel_asset = target_file.relative_to(REPO_ROOT).as_posix()
                replacements_by_article[rel_md][raw_url] = rel_asset
                downloaded_count += 1
                total_bytes += len(data)
            else:
                failed_count += 1
                exceptions.setdefault(rel_md, []).append(
                    {"url": raw_url, "reason": err or "Unknown error"}
                )
                print(f"  [FAIL] {rel_md} :: {raw_url} ({err})", flush=True)

    modified_files = 0
    for rel_md, orig_text in article_texts.items():
        repls = replacements_by_article[rel_md]
        if not repls:
            continue
        new_text = rewrite_markdown(orig_text, repls)
        if new_text != orig_text:
            (REPO_ROOT / rel_md).write_text(new_text, encoding="utf-8")
            modified_files += 1

    EXCEPTIONS_PATH.parent.mkdir(parents=True, exist_ok=True)
    EXCEPTIONS_PATH.write_text(
        json.dumps(exceptions, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(
        f"Done: total={total_urls}, downloaded={downloaded_count}, "
        f"failed={failed_count}, modified_articles={modified_files}, "
        f"downloaded_mb={total_bytes / (1024 * 1024):.2f}",
        flush=True,
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Localize external body images in articles/*.md")
    parser.add_argument("--workers", type=int, default=8, help="Concurrent download workers (default: 8)")
    args = parser.parse_args()
    return process_all(workers=args.workers)


if __name__ == "__main__":
    sys.exit(main())
