#!/usr/bin/env python3
"""Restore animated X Article media as local <video> elements in published Markdown."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

from render_xarticle_media import download_media, load_media

SOURCE_MARKER = "<!-- bilingual:section -->"
SOURCE_END = "<!-- /bilingual:section -->"
ZH_MARKER = "<!-- lang:zh -->"
EN_MARKER = "<!-- lang:en -->"


def _media_blocks(fx: dict[str, Any]) -> dict[str, int]:
    article = fx.get("tweet", {}).get("article", {})
    content = article.get("content", {})
    entities = content.get("entityMap") or []
    if isinstance(entities, dict):
        entities = [{"key": key, "value": value} for key, value in entities.items()]
    entity_map = {str(entity.get("key")): entity.get("value", {}) for entity in entities}
    result: dict[str, int] = {}
    for block_index, block in enumerate(content.get("blocks") or []):
        for entity_range in block.get("entityRanges") or []:
            entity = entity_map.get(str(entity_range.get("key")), {})
            if entity.get("type") != "MEDIA":
                continue
            for media_item in entity.get("data", {}).get("mediaItems", []):
                media_id = media_item.get("mediaId")
                if media_id:
                    result.setdefault(str(media_id), block_index)
    return result


def _preceding_text(fx: dict[str, Any], block_index: int) -> str:
    blocks = fx.get("tweet", {}).get("article", {}).get("content", {}).get("blocks") or []
    for candidate in reversed(blocks[:block_index]):
        text = str(candidate.get("text", "")).strip()
        if text:
            return text
    return ""


def _find_article(repo: Path, slug: str) -> Path:
    marker = f"/status/{slug}"
    for path in sorted((repo / "articles").glob("*.md")):
        head = "\n".join(path.read_text(encoding="utf-8").splitlines()[:12])
        if marker in head or slug in head:
            return path
    fallback = repo / "articles" / f"{slug}.md"
    if fallback.is_file():
        return fallback
    raise FileNotFoundError(f"no Markdown article references {slug}")


def _video_tag(slug: str, index: int, media: dict[str, Any]) -> str:
    base = f"/halo-notes/articles/assets/{slug}/vid-{index}"
    poster = f' poster="{base}-poster.jpg"' if media.get("poster_path") else ""
    if media["kind"] == "gif":
        attributes = "loop autoplay muted playsinline"
    else:
        attributes = 'controls preload="metadata" playsinline'
    return f'<video src="{base}.mp4"{poster} {attributes}></video>'


def _replace_existing_pairs(markdown: str, slug: str, items: list[dict[str, Any]]) -> tuple[str, int]:
    lines = markdown.splitlines(keepends=True)
    output: list[str] = []
    media_index = 0
    line_index = 0
    replaced = 0
    while line_index < len(lines):
        line = lines[line_index]
        if "![" in line and slug in line and media_index < len(items):
            marker_index = None
            for probe in range(line_index, min(line_index + 6, len(lines))):
                if "打开原文" in lines[probe] and ".mp4" in lines[probe]:
                    marker_index = probe
                    break
            if marker_index is not None:
                item = items[media_index]
                output.append(_video_tag(slug, media_index + 1, item) + "\n")
                output.extend(lines[line_index + 1:marker_index])
                line_index = marker_index + 1
                media_index += 1
                replaced += 1
                continue
        output.append(line)
        line_index += 1
    return "".join(output), replaced


def _line_matches_source(line: str, source: str) -> bool:
    normalized_line = re.sub(r"\s+", " ", line).strip()
    normalized_source = re.sub(r"\s+", " ", source).strip()
    if not normalized_source:
        return False
    return normalized_line.startswith(normalized_source[:100]) or normalized_source[:100] in normalized_line


def _insert_after_source_anchor(markdown: str, source: str, tag: str) -> tuple[str, bool]:
    lines = markdown.splitlines(keepends=True)
    line_index = next((index for index, line in enumerate(lines) if _line_matches_source(line, source)), None)
    if line_index is None:
        return markdown, False

    line_offset = sum(len(line) for line in lines[:line_index])
    section_start = markdown.rfind(SOURCE_MARKER, 0, line_offset)
    section_end = markdown.find(SOURCE_END, line_offset)
    if section_start < 0 or section_end < 0:
        insert_at = line_offset + len(lines[line_index])
        return markdown[:insert_at] + "\n" + tag + "\n" + markdown[insert_at:], True

    zh_marker = markdown.find(EN_MARKER, section_start, section_end)
    if zh_marker < 0:
        insert_at = section_end
        return markdown[:insert_at] + tag + "\n\n" + markdown[insert_at:], True

    insertions = sorted({zh_marker, section_end}, reverse=True)
    updated = markdown
    for insert_at in insertions:
        updated = updated[:insert_at] + tag + "\n\n" + updated[insert_at:]
    return updated, True


def _write_article(path: Path, markdown: str) -> None:
    path.write_text(markdown, encoding="utf-8", newline="\n")


def process_source(
    fx_path: Path,
    repo: Path,
    *,
    dry_run: bool,
    max_bitrate: int,
) -> dict[str, Any]:
    slug = fx_path.parent.name
    media = load_media(fx_path, max_bitrate=max_bitrate)
    if not media:
        return {"slug": slug, "skipped": "no ApiGif/ApiVideo media"}
    article_path = _find_article(repo, slug)
    with fx_path.open(encoding="utf-8") as handle:
        fx = json.load(handle)
    blocks = _media_blocks(fx)
    items: list[dict[str, Any]] = []
    for index, (media_id, item) in enumerate(media.items(), start=1):
        value = dict(item)
        value["media_id"] = media_id
        value["block_index"] = blocks.get(media_id)
        items.append(value)

    if not dry_run:
        asset_dir = repo / "articles" / "assets" / slug
        for index, item in enumerate(items, start=1):
            item.update(download_media(item, asset_dir, item["media_id"], index=index, prefix="vid"))

    markdown = article_path.read_text(encoding="utf-8")
    markdown, replaced = _replace_existing_pairs(markdown, slug, items)
    inserted = []
    for index, item in enumerate(items[replaced:], start=replaced + 1):
        if item.get("block_index") is None:
            continue
        source = _preceding_text(fx, int(item["block_index"]))
        tag = _video_tag(slug, index, item)
        markdown, changed = _insert_after_source_anchor(markdown, source, tag)
        if changed:
            inserted.append(index)

    if not dry_run and markdown != article_path.read_text(encoding="utf-8"):
        _write_article(article_path, markdown)
    return {
        "slug": slug,
        "article": str(article_path.relative_to(repo)),
        "media": len(items),
        "replaced_pairs": replaced,
        "inserted": inserted,
        "dry_run": dry_run,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources-dir", default=str(Path.home() / ".hermes/state/halos_publish_queue/drafts/_sources"))
    parser.add_argument("--repo-root", default=str(Path(__file__).resolve().parents[1]))
    parser.add_argument("--only", action="append", default=[], help="Limit to one or more x-<status> directories")
    parser.add_argument("--max-mp4-bitrate", type=int, default=5_000_000)
    parser.add_argument("--dry-run", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    sources = Path(args.sources_dir)
    repo = Path(args.repo_root).resolve()
    selected = set(args.only)
    reports = []
    for fx_path in sorted(sources.glob("*/fx.json")):
        if selected and fx_path.parent.name not in selected:
            continue
        report = process_source(fx_path, repo, dry_run=args.dry_run, max_bitrate=args.max_mp4_bitrate)
        if report.get("skipped"):
            continue
        reports.append(report)
    print(json.dumps(reports, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
