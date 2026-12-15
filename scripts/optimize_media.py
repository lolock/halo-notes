#!/usr/bin/env python3
"""Generate WebP cover thumbnails and optimized inline images for Halo Notes.

Deterministic path contract:
For any repo-relative local image path `rel`:
  sub = rel[len("articles/"):] if rel.startswith("articles/") else rel
  sub_webp = str(PurePosixPath(sub).with_suffix(".webp"))
  Cover thumbnail: articles/thumbs/{sub_webp}
  Inline optimized: articles/opt/{sub_webp}

Originals in `articles/assets/` and `visuals/` are never modified.
"""

from __future__ import annotations

import argparse
import io
import json
import os
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Iterable, Optional
from urllib.parse import unquote

try:
    from PIL import Image, ImageOps, ImageSequence
except ImportError:
    Image = ImageOps = ImageSequence = None

REPO_ROOT = Path(__file__).resolve().parent.parent

COVER_MAX_WIDTH = 480
COVER_QUALITY = 78
INLINE_MAX_WIDTH = 1440
INLINE_QUALITY = 80
WEBP_METHOD = 6
INLINE_MIN_BYTES = 60 * 1024  # 60 KB
INLINE_MIN_SAVINGS_RATIO = 0.15  # keep only if >= 15% smaller
INLINE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif"}
COVER_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".tiff"}

MD_IMAGE_RE = re.compile(
    r"!\[[^\]]*\]\(([^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\)"
    r"|<img\b[^>]*\bsrc=[\"']([^\"']+)[\"']",
    re.IGNORECASE,
)


@dataclass
class CategoryStats:
    total_candidates: int = 0
    generated: int = 0
    skipped_uptodate: int = 0
    skipped_savings: int = 0
    missing_or_invalid: int = 0
    original_bytes: int = 0
    output_bytes: int = 0
    kept_original_bytes: int = 0
    kept_count: int = 0
    stale_or_missing: list[str] = field(default_factory=list)


def normalize_repo_rel_path(raw: str, *, from_articles_md: bool = False) -> Optional[str]:
    """Normalize a raw image reference to a POSIX repo-relative path, or None if external."""
    if not raw:
        return None
    s = raw.strip()
    if not s or s.startswith(("http://", "https://", "data:", "//", "#")):
        return None

    # Strip query string and fragment
    s = s.split("?", 1)[0].split("#", 1)[0]
    s = unquote(s).strip()
    if not s:
        return None

    # Strip optional /halo-notes/ or halo-notes/ prefix
    if s.startswith("/halo-notes/"):
        s = s[len("/halo-notes/") :]
    elif s.startswith("halo-notes/"):
        s = s[len("halo-notes/") :]

    if s.startswith("/"):
        s = s.lstrip("/")

    if from_articles_md:
        if s.startswith("../"):
            # Relative from articles/*.md to repo root
            s = s[3:]
        elif s.startswith("./"):
            s = s[2:]
            if s.startswith("assets/"):
                s = "articles/" + s
        elif s.startswith("assets/"):
            s = "articles/" + s
    else:
        if s.startswith("./"):
            s = s[2:]

    # Collapse any .. or . segments cleanly without touching filesystem
    parts: list[str] = []
    for part in PurePosixPath(s).parts:
        if part in ("", "."):
            continue
        if part == "..":
            if parts:
                parts.pop()
            else:
                return None
        else:
            parts.append(part)

    if not parts:
        return None
    return "/".join(parts)


def sub_webp_path(rel: str) -> str:
    """Compute sub_webp according to the deterministic path contract."""
    sub = rel[len("articles/") :] if rel.startswith("articles/") else rel
    return str(PurePosixPath(sub).with_suffix(".webp"))


def cover_thumb_rel(rel: str) -> str:
    return f"articles/thumbs/{sub_webp_path(rel)}"


def inline_opt_rel(rel: str) -> str:
    return f"articles/opt/{sub_webp_path(rel)}"


def load_articles_json(root: Path) -> list[dict]:
    articles_json = root / "articles.json"
    if not articles_json.exists():
        return []
    data = json.loads(articles_json.read_text(encoding="utf-8"))
    if isinstance(data, list):
        return data
    if isinstance(data, dict) and isinstance(data.get("articles"), list):
        return data["articles"]
    return []


def collect_cover_paths(root: Path) -> list[str]:
    """Collect unique, sorted repo-relative cover paths from articles.json."""
    found: set[str] = set()
    for item in load_articles_json(root):
        if not isinstance(item, dict):
            continue
        cover = item.get("cover")
        if not isinstance(cover, str):
            continue
        rel = normalize_repo_rel_path(cover, from_articles_md=False)
        if not rel:
            continue
        p = root / rel
        if p.is_file() and not p.is_symlink() and p.suffix.lower() in COVER_EXTENSIONS:
            found.add(rel)
    return sorted(found)


def collect_inline_paths(root: Path) -> list[str]:
    """Collect unique, sorted repo-relative inline image paths referenced by articles/*.md and articles.json."""
    found: set[str] = set()

    # 1. Scan articles/*.md
    articles_dir = root / "articles"
    if articles_dir.is_dir():
        for md_path in sorted(articles_dir.glob("*.md")):
            text = md_path.read_text(encoding="utf-8", errors="replace")
            for m in MD_IMAGE_RE.finditer(text):
                raw = m.group(1) or m.group(2)
                rel = normalize_repo_rel_path(raw, from_articles_md=True)
                if rel and (rel.startswith("articles/assets/") or rel.startswith("visuals/")):
                    found.add(rel)

    # 2. Scan articles.json for any image references in string fields
    for item in load_articles_json(root):
        if not isinstance(item, dict):
            continue
        for key in ("cover", "image", "hero", "thumbnail"):
            val = item.get(key)
            if isinstance(val, str):
                rel = normalize_repo_rel_path(val, from_articles_md=False)
                if rel and (rel.startswith("articles/assets/") or rel.startswith("visuals/")):
                    found.add(rel)

    # Filter to existing regular files > 60 KB with supported extensions
    eligible: list[str] = []
    for rel in sorted(found):
        p = root / rel
        if not p.is_file() or p.is_symlink():
            continue
        if p.suffix.lower() not in INLINE_EXTENSIONS:
            continue
        if p.stat().st_size > INLINE_MIN_BYTES:
            eligible.append(rel)
    return eligible


def _prepare_frame(img: Image.Image, max_width: int) -> Image.Image:
    """Apply EXIF transpose, convert mode appropriately, and resize if wider than max_width."""
    img = ImageOps.exif_transpose(img)
    has_alpha = img.mode in ("RGBA", "LA") or (
        img.mode == "P" and "transparency" in img.info
    )
    target_mode = "RGBA" if has_alpha else "RGB"
    if img.mode != target_mode:
        img = img.convert(target_mode)

    w, h = img.size
    if w > max_width and max_width > 0:
        new_h = max(1, round(h * (max_width / w)))
        img = img.resize((max_width, new_h), Image.Resampling.LANCZOS)
    return img


def encode_webp_bytes(src_path: Path, max_width: int, quality: int) -> bytes:
    """Encode an image (static or animated) to WebP bytes in memory."""
    buf = io.BytesIO()
    with Image.open(src_path) as img:
        is_animated = getattr(img, "is_animated", False) and getattr(img, "n_frames", 1) > 1
        if is_animated:
            frames: list[Image.Image] = []
            durations: list[int] = []
            loop = img.info.get("loop", 0)
            for frame in ImageSequence.Iterator(img):
                rgba = frame.convert("RGBA")
                w, h = rgba.size
                if w > max_width and max_width > 0:
                    new_h = max(1, round(h * (max_width / w)))
                    rgba = rgba.resize((max_width, new_h), Image.Resampling.LANCZOS)
                frames.append(rgba)
                durations.append(int(frame.info.get("duration", img.info.get("duration", 100))))
            frames[0].save(
                buf,
                format="WEBP",
                save_all=True,
                append_images=frames[1:],
                duration=durations,
                loop=loop,
                quality=quality,
                method=4,
            )
        else:
            prepared = _prepare_frame(img, max_width)
            prepared.save(
                buf,
                format="WEBP",
                quality=quality,
                method=WEBP_METHOD,
            )
    return buf.getvalue()


def _is_uptodate(src: Path, dst: Path) -> bool:
    if not dst.is_file() or dst.is_symlink():
        return False
    return dst.stat().st_mtime >= src.stat().st_mtime


def _write_atomic(dst: Path, data: bytes) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_suffix(dst.suffix + ".tmp")
    tmp.write_bytes(data)
    os.replace(tmp, dst)


def process_covers(
    root: Path,
    *,
    force: bool = False,
    check: bool = False,
) -> CategoryStats:
    stats = CategoryStats()
    covers = collect_cover_paths(root)
    stats.total_candidates = len(covers)

    for rel in covers:
        src = root / rel
        dst = root / cover_thumb_rel(rel)
        orig_size = src.stat().st_size
        stats.original_bytes += orig_size

        if not force and _is_uptodate(src, dst):
            stats.skipped_uptodate += 1
            out_size = dst.stat().st_size
            stats.output_bytes += out_size
            stats.kept_original_bytes += orig_size
            stats.kept_count += 1
            continue

        if check:
            stats.stale_or_missing.append(cover_thumb_rel(rel))
            continue

        try:
            data = encode_webp_bytes(src, COVER_MAX_WIDTH, COVER_QUALITY)
        except Exception as exc:
            stats.missing_or_invalid += 1
            print(f"[warn] cover failed: {rel}: {exc}", file=sys.stderr)
            continue

        _write_atomic(dst, data)
        stats.generated += 1
        stats.output_bytes += len(data)
        stats.kept_original_bytes += orig_size
        stats.kept_count += 1

    return stats


def process_inline(
    root: Path,
    *,
    force: bool = False,
    check: bool = False,
) -> CategoryStats:
    stats = CategoryStats()
    inlines = collect_inline_paths(root)
    stats.total_candidates = len(inlines)

    for rel in inlines:
        src = root / rel
        dst = root / inline_opt_rel(rel)
        orig_size = src.stat().st_size
        stats.original_bytes += orig_size

        if not force and _is_uptodate(src, dst):
            out_size = dst.stat().st_size
            if out_size <= orig_size * (1.0 - INLINE_MIN_SAVINGS_RATIO):
                stats.skipped_uptodate += 1
                stats.output_bytes += out_size
                stats.kept_original_bytes += orig_size
                stats.kept_count += 1
                continue

        if check:
            if not dst.is_file():
                try:
                    data = encode_webp_bytes(src, INLINE_MAX_WIDTH, INLINE_QUALITY)
                    if len(data) <= orig_size * (1.0 - INLINE_MIN_SAVINGS_RATIO):
                        stats.stale_or_missing.append(inline_opt_rel(rel))
                    else:
                        stats.skipped_savings += 1
                except Exception:
                    stats.missing_or_invalid += 1
            else:
                stats.stale_or_missing.append(inline_opt_rel(rel))
            continue

        try:
            data = encode_webp_bytes(src, INLINE_MAX_WIDTH, INLINE_QUALITY)
        except Exception as exc:
            stats.missing_or_invalid += 1
            print(f"[warn] inline failed: {rel}: {exc}", file=sys.stderr)
            continue

        if len(data) <= orig_size * (1.0 - INLINE_MIN_SAVINGS_RATIO):
            _write_atomic(dst, data)
            stats.generated += 1
            stats.output_bytes += len(data)
            stats.kept_original_bytes += orig_size
            stats.kept_count += 1
        else:
            if dst.exists() and not dst.is_symlink():
                dst.unlink()
            stats.skipped_savings += 1

    return stats


def format_bytes(n: int) -> str:
    if n < 1024:
        return f"{n} B"
    if n < 1024 * 1024:
        return f"{n / 1024:.1f} KB"
    return f"{n / (1024 * 1024):.2f} MB"


def print_stats(cover_stats: CategoryStats, inline_stats: CategoryStats) -> None:
    def _line(label: str, st: CategoryStats) -> str:
        saved = st.kept_original_bytes - st.output_bytes
        pct = (saved / st.kept_original_bytes * 100.0) if st.kept_original_bytes else 0.0
        return (
            f"{label}: candidates={st.total_candidates}, kept={st.kept_count}, "
            f"generated={st.generated}, uptodate={st.skipped_uptodate}, "
            f"skipped_savings={st.skipped_savings}, errors={st.missing_or_invalid} | "
            f"orig={st.kept_original_bytes} B ({format_bytes(st.kept_original_bytes)}) -> "
            f"webp={st.output_bytes} B ({format_bytes(st.output_bytes)}) | "
            f"saved={saved} B ({format_bytes(saved)}, {pct:.1f}%)"
        )

    print(_line("Covers (thumbs)", cover_stats))
    print(_line("Inline (opt)", inline_stats))


def main(argv: Optional[Iterable[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Optimize Halo Notes media to WebP.")
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="Repository root path")
    parser.add_argument("--force", action="store_true", help="Regenerate all outputs even if up-to-date")
    parser.add_argument("--check", action="store_true", help="Check if all expected outputs are up-to-date")
    parser.add_argument("--stats", action="store_true", help="Print detailed byte/file statistics")
    args = parser.parse_args(list(argv) if argv is not None else None)

    root = args.root.resolve()
    cover_stats = process_covers(root, force=args.force, check=args.check)
    inline_stats = process_inline(root, force=args.force, check=args.check)

    if args.stats or not args.check:
        print_stats(cover_stats, inline_stats)

    if args.check:
        missing = cover_stats.stale_or_missing + inline_stats.stale_or_missing
        if missing:
            print(f"[check] {len(missing)} stale or missing outputs:", file=sys.stderr)
            for m in missing[:20]:
                print(f"  - {m}", file=sys.stderr)
            return 1
        print("[check] All media outputs are up-to-date.")
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
