#!/usr/bin/env python3
"""Validate Halo Notes content/index consistency.

Checks:
- JSON schema/basic fields
- Date/quality validity
- File existence and duplicate files/titles
- Markdown file presence vs index consistency
- Basic markdown header format (required metadata block)
- Local markdown image paths resolve under the GitHub Pages site root
- U+FFFD replacement character scan

Usage:
  python scripts/validate_articles.py [--strict] [--json PATH]
"""

from __future__ import annotations

import argparse
import json
import re
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Set, Tuple
from halo_common import source_key, article_path, local_targets

ROOT = Path(__file__).resolve().parents[1]
ARTICLES_DIR = ROOT / "articles"
DEFAULT_JSON = ROOT / "articles.json"

REQUIRED_JSON_KEYS = {"title", "file", "date", "published_at", "source", "summary", "quality", "cover", "category"}
REQUIRED_HEADER_MARKERS = ["- 原始链接：", "- 作者：", "- 发布时间："]
MARKDOWN_IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")
EXTERNAL_MD_IMAGE_RE = re.compile(
    r"!\[[^\]]*\]\(\s*(?:<([^>]+)>|([^)\s]+))(?:\s+[\"'][^\"']*[\"'])?\s*\)"
)
EXTERNAL_HTML_IMG_RE = re.compile(
    r"<img\b[^>]*?\bsrc\s*=\s*(?:\"([^\"]+)\"|'([^']+)')" ,
    re.IGNORECASE,
)
FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
# Redacted-template placeholder leak, e.g. {{PERSON_ab12cd34}}: the templating
# layer substitutes these per session; a leftover means raw agent context
# slipped into published content. Lowercase hex tail distinguishes them from
# legitimate template usage like {{TITLE}} or {{DATE}}.
PLACEHOLDER_RE = re.compile(r"\{\{[A-Z][A-Z0-9_]*_[a-z0-9]{6,}\}\}")


def scan_outside_fences(text: str):
    """Yield non-fenced lines. Code blocks are exempt: sample payloads and
    prompt fragments inside fenced examples are content, not leaks."""
    in_fence = False
    fence_char = ""
    fence_len = 0
    for line in text.splitlines():
        fence_match = FENCE_RE.match(line)
        if fence_match:
            marker = fence_match.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
                continue
            elif marker[0] == fence_char and len(marker) >= fence_len and not line[fence_match.end():].strip():
                in_fence = False
                fence_char = ""
                fence_len = 0
                continue
        if in_fence:
            continue
        yield line


def find_placeholders(text: str) -> List[str]:
    hits: List[str] = []
    for line in scan_outside_fences(text):
        hits.extend(PLACEHOLDER_RE.findall(line))
    return hits


def load_placeholder_exceptions(root: Path | None = None) -> Dict[str, Set[str]]:
    """Load optional docs/placeholder-leak-exceptions.json.

    The gate blocks NEW leaks. Tokens already printed in articles published
    before the gate existed cannot be edited away (published content is
    immutable), so they are registered here as acknowledged grandfathered
    exceptions - each entry must name the exact tokens so any NEW token in
    the same file still fails validation.
    """
    base = ROOT if root is None else root
    exc_path = base / "docs" / "placeholder-leak-exceptions.json"
    if not exc_path.is_file():
        return {}
    raw = json.loads(exc_path.read_text(encoding="utf-8"))
    result: Dict[str, Set[str]] = {}
    if isinstance(raw, dict):
        for rel_path, entries in raw.items():
            tokens: Set[str] = set()
            if isinstance(entries, dict):
                entries = entries.get("tokens", [])
            if isinstance(entries, list):
                tokens = {str(t) for t in entries}
            result[normalize_file_path(str(rel_path))] = tokens
    return result


def _is_remote_url(url: str) -> bool:
    lower = url.strip().lower()
    return lower.startswith(("http://", "https://", "//"))


def find_external_body_images(text: str) -> List[str]:
    """Scan Markdown outside fenced code blocks for remote image URLs."""
    urls: List[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0

    for line in text.splitlines():
        fence_match = FENCE_RE.match(line)
        if fence_match:
            marker = fence_match.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
                continue
            elif marker[0] == fence_char and len(marker) >= fence_len and not line[fence_match.end():].strip():
                in_fence = False
                fence_char = ""
                fence_len = 0
                continue
        if in_fence:
            continue

        for m in EXTERNAL_MD_IMAGE_RE.finditer(line):
            url = (m.group(1) or m.group(2) or "").strip()
            if _is_remote_url(url):
                urls.append(url)
        for m in EXTERNAL_HTML_IMG_RE.finditer(line):
            url = (m.group(1) or m.group(2) or "").strip()
            if _is_remote_url(url):
                urls.append(url)

    return urls


def load_external_image_exceptions(root: Path | None = None) -> Dict[str, Set[str]]:
    """Load optional docs/external-image-exceptions.json."""
    base = ROOT if root is None else root
    exc_path = base / "docs" / "external-image-exceptions.json"
    if not exc_path.is_file():
        return {}
    raw = json.loads(exc_path.read_text(encoding="utf-8"))
    result: Dict[str, Set[str]] = {}
    if isinstance(raw, dict):
        for rel_path, entries in raw.items():
            if not isinstance(entries, list):
                continue
            allowed: Set[str] = set()
            for entry in entries:
                if isinstance(entry, dict) and entry.get("url"):
                    allowed.add(str(entry["url"]).strip())
            key = normalize_file_path(str(rel_path))
            result[key] = allowed
    return result


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate Halo Notes data and markdown files")
    parser.add_argument("--json", dest="json_path", default=str(DEFAULT_JSON), help="Path to articles.json")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as errors")
    return parser.parse_args()


def normalize_file_path(file_value: str) -> str:
    value = (file_value or "").strip()
    if value.startswith("articles/"):
        return value
    return f"articles/{value}" if value else value


def is_valid_date(value: str) -> bool:
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return True
    except Exception:
        return False


def check_json_items(items: List[Dict]) -> Tuple[List[str], List[str]]:
    errors: List[str] = []
    warnings: List[str] = []

    seen_files: Dict[str, int] = {}
    seen_titles: Dict[str, int] = {}
    valid_qualities = {"S", "A", "B"}

    seen_sources = {}
    for i, item in enumerate(items):
        if not isinstance(item, dict):
            errors.append(f"[{i}]: item must be an object")
            continue
        for key in REQUIRED_JSON_KEYS:
            if key in item and not isinstance(item[key], str):
                errors.append(f"[{i}]: {key} must be a string")
        if any(key in item and not isinstance(item[key], str) for key in REQUIRED_JSON_KEYS):
            continue
        if 'tags' in item and (not isinstance(item['tags'], list) or not all(isinstance(t, str) for t in item['tags'])):
            errors.append(f"[{i}]: tags must be a list of strings")
        try:
            article_path(item.get('file', ''))
        except ValueError as exc:
            errors.append(str(exc)); continue
        source = source_key(item.get('source'))
        if source.startswith('https://') and source in seen_sources:
            errors.append(f"duplicate source: {source}")
        seen_sources[source] = i
        prefix = f"[{i}] {item.get('title', 'UNKNOWN')}"

        missing = REQUIRED_JSON_KEYS - set(item.keys())
        if missing:
            errors.append(f"{prefix}: missing keys: {sorted(missing)}")
            continue

        for key in REQUIRED_JSON_KEYS:
            if not str(item[key]).strip():
                # cover can be intentionally empty for text-only/无封面文章
                if key != "cover":
                    warnings.append(f"{prefix}: empty field '{key}'")

        if not is_valid_date(str(item.get("date", ""))):
            errors.append(f"{prefix}: invalid date '{item.get('date')}', expected YYYY-MM-DD")

        # The catalog orders by published_at (the day the piece landed here), so a
        # missing one silently files a new article under its original date.
        if not is_valid_date(str(item.get("published_at", ""))):
            errors.append(f"{prefix}: invalid published_at '{item.get('published_at')}', expected YYYY-MM-DD")

        quality = str(item.get("quality", "")).strip()
        if quality not in valid_qualities:
            errors.append(f"{prefix}: invalid quality '{quality}'")

        # The catalog renders `cover` directly. A repo-relative path must exist,
        # otherwise the home page shows a blank card that the article page (whose
        # body images are already local) hides. Off-site covers are rejected
        # outright: those hosts go unreachable and expire, and the fix is to
        # download the image, not to depend on it.
        cover = str(item.get("cover", "")).strip()
        if cover:
            if cover.startswith(("http://", "https://")):
                errors.append(
                    f"{prefix}: cover must be a repo path, not a remote URL: {cover}")
            elif not (ROOT / cover.lstrip("/")).is_file():
                errors.append(f"{prefix}: cover file not found: {cover}")

        for key, value in item.items():
            strings = [value] if isinstance(value, str) else \
                [v for v in value if isinstance(v, str)] if isinstance(value, list) else []
            leaks = sorted({hit for s in strings for hit in PLACEHOLDER_RE.findall(s)})
            if leaks:
                errors.append(f"{prefix}: redacted placeholder leak in '{key}': {leaks}")

        normalized = normalize_file_path(item.get("file", ""))
        seen_files[normalized] = seen_files.get(normalized, 0) + 1
        seen_titles[str(item.get("title", "")).strip()] = seen_titles.get(str(item.get("title", "")).strip(), 0) + 1

        md_path = ROOT / normalized
        if normalized and not md_path.exists():
            errors.append(f"{prefix}: referenced file not found: {normalized}")

    for name, count in seen_files.items():
        if count > 1:
            errors.append(f"duplicate file in json: {name} (count={count})")

    for name, count in seen_titles.items():
        if count > 1:
            warnings.append(f"duplicate title in json: {name} (count={count})")

    return errors, warnings


def find_markdown_header_issues() -> Tuple[List[str], List[str]]:
    errors: List[str] = []
    warnings: List[str] = []
    external_exceptions = load_external_image_exceptions(ROOT)
    placeholder_exceptions = load_placeholder_exceptions(ROOT)

    for md_path in sorted(ARTICLES_DIR.glob("*.md")):
        rel = md_path.relative_to(ROOT).as_posix()
        try:
            text = md_path.read_text(encoding="utf-8")
        except Exception as exc:
            errors.append(f"{rel}: cannot read utf-8 ({exc})")
            continue

        if "\ufffd" in text:
            warnings.append(f"{rel}: contains Unicode replacement chars (U+FFFD)")

        leaks = find_placeholders(text)
        grandfathered = placeholder_exceptions.get(rel, set())
        new_leaks = sorted({t for t in leaks if t not in grandfathered})
        unknown_exceptions = sorted(grandfathered - set(leaks))
        if new_leaks:
            errors.append(f"{rel}: redacted placeholder leak in markdown: {new_leaks}")
        for token in unknown_exceptions:
            warnings.append(f"{rel}: placeholder exception no longer present: {token} (prune docs/placeholder-leak-exceptions.json)")

        try:
            for target in local_targets(text):
                if not (ROOT / target).is_file():
                    errors.append(f"{rel}: local resource not found: {target}")
        except ValueError as exc:
            errors.append(f"{rel}: {exc}")

        allowed_external = external_exceptions.get(rel, set())
        for url in find_external_body_images(text):
            if url not in allowed_external:
                errors.append(f"{rel}: body image must be local, not a remote URL: {url}")

        lines = text.splitlines()
        if not lines:
            warnings.append(f"{rel}: empty file")
            continue

        if not lines[0].startswith("# "):
            warnings.append(f"{rel}: first line is not title '# ...'")
            continue

        # required frontmatter-like block before the first ---,
        # e.g.
        # # Title
        # - 原始链接：...
        # - 作者：...
        # - 发布时间：...
        # ---
        if "---" not in lines:
            warnings.append(f"{rel}: missing separator '---' between header and body")
            continue

        sep_index = lines.index("---")
        meta_block = "\n".join(lines[1:sep_index])
        for marker in REQUIRED_HEADER_MARKERS:
            if marker not in meta_block:
                warnings.append(f"{rel}: header missing '{marker}'")

        # optional X Article marker, only required for twitter source in some workflows
        if "- X Article" not in meta_block and "twitter.com" in text:
            warnings.append(f"{rel}: twitter article may need '- X Article：' field")

    return errors, warnings


def check_index_consistency(json_files: List[str]) -> Tuple[List[str], List[str]]:
    errors: List[str] = []
    warnings: List[str] = []

    json_set = {normalize_file_path(f) for f in json_files}
    # ensure same prefix style when comparing
    md_set_prefixed = {normalize_file_path(p) for p in (p.relative_to(ROOT).as_posix() for p in sorted(ARTICLES_DIR.glob("*.md")))}

    missing = sorted(json_set - md_set_prefixed)
    exceptions_path = ROOT / 'docs/unlisted-articles.json'
    exceptions = json.loads(exceptions_path.read_text()) if exceptions_path.exists() else {}
    for path, info in exceptions.items():
        if path not in md_set_prefixed or path in json_set or not info.get('reason') or info.get('replaced_by') not in json_set:
            errors.append(f"invalid unlisted article record: {path}")
    extra = sorted(md_set_prefixed - json_set - set(exceptions))

    if missing:
        errors.extend([f"articles.json references missing markdown file: {p}" for p in missing])
    if extra:
        warnings.extend([f"markdown exists but not listed in articles.json: {p}" for p in extra])

    return errors, warnings


def format_report(tag: str, issues: List[str]) -> None:
    if not issues:
        print(f"[OK] {tag}: 0")
        return
    print(f"[{ 'WARN' if tag == 'warnings' else 'ERR' }] {tag}: {len(issues)}")
    for item in issues:
        print(f" - {item}")


def main() -> int:
    args = parse_args()

    json_path = Path(args.json_path)
    if not json_path.exists():
        print(f"[ERR] json file not found: {json_path}")
        return 2

    try:
        items = json.loads(json_path.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"[ERR] fail to parse json: {exc}")
        return 2

    if not isinstance(items, list):
        print("[ERR] articles.json must be a list")
        return 2

    e1, w1 = check_json_items(items)
    e2, w2 = find_markdown_header_issues()
    e3, w3 = check_index_consistency([str(i.get("file", "")) for i in items if isinstance(i, dict)])

    errors = e1 + e2 + e3
    warnings = w1 + w2 + w3

    print("\nHalo Notes Validation Report")
    print(f"JSON items: {len(items)}")
    print(f"Markdown files: {sum(1 for _ in ARTICLES_DIR.glob('*.md'))}")

    format_report("errors", errors)
    format_report("warnings", warnings)

    if errors:
        print("\nValidation failed: errors found")
        return 1

    if warnings and args.strict:
        print("\nValidation failed: strict mode and warnings found")
        return 1

    if warnings:
        print("\nValidation passed with warnings")
    else:
        print("\nValidation passed")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
