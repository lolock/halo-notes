#!/usr/bin/env python3
"""Extract and download animated media from an X Article fx.json snapshot."""

from __future__ import annotations

import argparse
import json
import os
import tempfile
import time
from pathlib import Path
from typing import Any, Iterable
from urllib.request import Request, urlopen

MEDIA_KINDS = {"ApiGif": "gif", "ApiVideo": "video"}
USER_AGENT = "Mozilla/5.0 (compatible; HaloNotesMedia/1.0)"


def _iter_media_entities(value: Any) -> Iterable[dict[str, Any]]:
    if isinstance(value, dict):
        entities = value.get("media_entities")
        if isinstance(entities, list):
            for entity in entities:
                if isinstance(entity, dict):
                    yield entity
        for key, child in value.items():
            if key != "media_entities":
                yield from _iter_media_entities(child)
    elif isinstance(value, list):
        for child in value:
            yield from _iter_media_entities(child)


def _bit_rate(variant: dict[str, Any]) -> int:
    try:
        return int(variant.get("bit_rate") or 0)
    except (TypeError, ValueError):
        return 0


def _pick_mp4_variant(variants: list[dict[str, Any]], max_bitrate: int = 0) -> dict[str, Any] | None:
    mp4s = [
        variant for variant in variants
        if str(variant.get("content_type", "")).lower() == "video/mp4"
        and isinstance(variant.get("url"), str) and variant["url"]
    ]
    if not mp4s:
        return None
    if max_bitrate:
        capped = [variant for variant in mp4s if _bit_rate(variant) <= max_bitrate]
        if capped:
            mp4s = capped
    return max(mp4s, key=_bit_rate)


def extract_media(fx: dict[str, Any], max_bitrate: int = 5_000_000) -> dict[str, dict[str, Any]]:
    """Return media keyed by media_id in source order.

    GIFs expose one MP4 variant and loop when rendered. Videos expose several
    variants; the highest one at or below max_bitrate is preferred, with a
    fallback to the highest available variant.
    """
    result: dict[str, dict[str, Any]] = {}
    for entity in _iter_media_entities(fx):
        info = entity.get("media_info")
        if not isinstance(info, dict):
            continue
        kind = MEDIA_KINDS.get(str(info.get("__typename", "")))
        if not kind:
            continue
        media_id = str(entity.get("media_id") or info.get("media_id") or entity.get("media_key") or "")
        if not media_id or media_id in result:
            continue
        variant = _pick_mp4_variant(info.get("variants") or [], max_bitrate=max_bitrate)
        if not variant:
            continue
        preview = info.get("preview_image") if isinstance(info.get("preview_image"), dict) else {}
        poster_url = preview.get("original_img_url") or info.get("media_url_https")
        duration = info.get("duration_millis", info.get("duration_ms"))
        try:
            duration_ms = int(duration) if duration is not None else None
        except (TypeError, ValueError):
            duration_ms = None
        result[media_id] = {
            "kind": kind,
            "mp4_url": variant["url"],
            "poster_url": poster_url,
            "duration_ms": duration_ms,
        }
    return result


def load_media(path: str | os.PathLike[str], max_bitrate: int = 5_000_000) -> dict[str, dict[str, Any]]:
    with open(path, encoding="utf-8") as handle:
        payload = json.load(handle)
    return extract_media(payload, max_bitrate=max_bitrate)


def media_filenames(media_id: str, index: int | None = None, prefix: str = "") -> tuple[str, str]:
    stem = f"{prefix}-{index}" if prefix and index is not None else media_id
    return f"{stem}.mp4", f"{stem}-poster.jpg"


def _download(url: str, destination: Path, timeout: float, attempts: int = 3) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    last_error: Exception | None = None
    for attempt in range(attempts):
        fd, temporary = tempfile.mkstemp(prefix=destination.name + ".", dir=destination.parent)
        os.close(fd)
        try:
            request = Request(url, headers={"User-Agent": USER_AGENT})
            with urlopen(request, timeout=timeout) as response, open(temporary, "wb") as handle:
                if getattr(response, "status", 200) != 200:
                    raise RuntimeError(f"HTTP {response.status} for {url}")
                while True:
                    chunk = response.read(1024 * 1024)
                    if not chunk:
                        break
                    handle.write(chunk)
                handle.flush()
                os.fsync(handle.fileno())
            if os.path.getsize(temporary) == 0:
                raise RuntimeError(f"empty download: {url}")
            os.replace(temporary, destination)
            return
        except Exception as error:
            last_error = error
            if attempt + 1 < attempts:
                time.sleep(attempt + 1)
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)
    raise RuntimeError(f"download failed: {url}: {last_error}")


def download_media(
    media: dict[str, Any],
    destination_dir: str | os.PathLike[str],
    media_id: str,
    *,
    index: int | None = None,
    prefix: str = "",
    timeout: float = 60,
    skip_existing: bool = False,
) -> dict[str, str | None]:
    directory = Path(destination_dir)
    directory.mkdir(parents=True, exist_ok=True)
    mp4_name, poster_name = media_filenames(media_id, index=index, prefix=prefix)
    mp4_path = directory / mp4_name
    poster_path = directory / poster_name
    if not (skip_existing and mp4_path.is_file() and mp4_path.stat().st_size):
        _download(str(media["mp4_url"]), mp4_path, timeout=timeout)
    if media.get("poster_url"):
        if not (skip_existing and poster_path.is_file() and poster_path.stat().st_size):
            _download(str(media["poster_url"]), poster_path, timeout=timeout)
    else:
        poster_path = None
    return {
        "mp4_path": str(mp4_path),
        "poster_path": str(poster_path) if poster_path else None,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fx_json", help="Path to the X Article fx.json file")
    parser.add_argument("--download-dir", help="Download MP4 and poster files into this directory")
    parser.add_argument("--prefix", default="", help="Use PREFIX-N.mp4 instead of media_id.mp4")
    parser.add_argument("--start-index", type=int, default=1, help="First index for --prefix (default: 1)")
    parser.add_argument("--max-mp4-bitrate", type=int, default=5_000_000,
                        help="Prefer the best MP4 at or below this bitrate (default: 5000000)")
    parser.add_argument("--timeout", type=float, default=60, help="Per-request timeout in seconds")
    parser.add_argument("--skip-existing", action="store_true", help="Keep non-empty local files")
    parser.add_argument("--output", help="Write JSON here instead of stdout")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    media = load_media(args.fx_json, max_bitrate=args.max_mp4_bitrate)
    if args.download_dir:
        for offset, (media_id, item) in enumerate(media.items()):
            paths = download_media(
                item,
                args.download_dir,
                media_id,
                index=args.start_index + offset,
                prefix=args.prefix,
                timeout=args.timeout,
                skip_existing=args.skip_existing,
            )
            item.update(paths)
    payload = json.dumps(media, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        Path(args.output).write_text(payload, encoding="utf-8")
    else:
        print(payload, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
