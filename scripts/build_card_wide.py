#!/usr/bin/env python3
"""Generate the phone in-chat article card (0.83 portrait, large type).

Canvas shape is dictated by the phone client, not by taste: the chat view paints
an inline image into a fixed portrait frame with `object-fit: cover`, and that
frame measures ~0.83 (width/height) on the phone. A 4:3 landscape card is
therefore cropped at both sides - headlines lose their first and last characters
- while a card at the frame's own ratio is shown whole. Hence 830x1000.

  * Phone shows the card at roughly 300-360 CSS px, about 0.40x of 830: every
    type size below is ~2.4x its on-device size, and nothing under 24 design px
    (10 device px) is legible there. The card carries a headline, one dek and a
    meta line - never a full introduction.
  * Text never sits on the artwork: the cover is its own band at the top and the
    panel is paper. Type over a photo is illegible at this size.
  * The dek is pinned above the meta line with `margin-top:auto`, so a long dek
    never pushes the footer out of the canvas.

Usage:
    python3 scripts/build_card_wide.py --file articles/<name>.md \
        [--quote TEXT | --dek TEXT] [--output <path>.html]

Then: python3 scripts/render_card_image.py <html> -o <png> --width 830 --scale 3 --selector .card
"""
import argparse
import base64
import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_card import ROOT, load_entry, parse_markdown, split_title, strip_md  # noqa: E402

W, H = 830, 1000
COVER_H = 470
# Panel geometry that does not scale with type: vertical padding and the meta
# footer. The footer stays at full size - it is the smallest type on the card
# already, and shrinking it would drop it below the phone legibility floor.
PAD_V = 32 + 28
META_H = 22 + 18 + 34  # margin-top + padding-top + one line of 26px meta text
INNER_W = W - 62 * 2
SLACK = 24  # worst-case line-count estimation is approximate; keep a margin

STYLE_TEMPLATE = """
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#efeade;font-family:Georgia,'Songti SC','Noto Serif CJK SC',serif;-webkit-font-smoothing:antialiased}}
.card{{width:{W}px;height:{H}px;overflow:hidden;background:#fbf8f0;color:#221f1a;
  border:1px solid #ded6c6;display:flex;flex-direction:column;position:relative}}
.cover{{position:relative;height:{cover_h}px;flex:none;overflow:hidden;background:#e4ddcd}}
.cover img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.spine{{position:absolute;left:0;top:0;bottom:0;width:8px;background:#a8622c}}
.panel{{flex:1;min-height:0;padding:32px 62px 28px;display:flex;flex-direction:column;min-height:0}}
.kicker{{flex:none;font-family:Helvetica,'PingFang SC',sans-serif;font-size:{kicker}px;letter-spacing:.14em;
  text-transform:uppercase;color:#a8622c}}
h1{{flex:none;margin-top:{h1_mt}px;font-size:{h1}px;line-height:1.24;font-weight:700;letter-spacing:-.015em;
  display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}}
.en{{flex:none;margin-top:{en_mt}px;font-size:{en}px;line-height:1.38;font-style:italic;color:#6d6558;
  display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}}
.dek{{flex:none;margin-top:auto;font-size:{dek}px;line-height:1.6;color:#332e26;border-left:5px solid #c98a52;
  padding-left:20px;display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden}}
.meta{{flex:none;margin-top:22px;padding-top:18px;border-top:1.5px solid #ded6c6;display:flex;
  align-items:baseline;gap:18px;font-family:Helvetica,'PingFang SC',sans-serif;font-size:26px;color:#6d6558}}
.meta .read{{margin-left:auto;color:#a8622c;font-weight:700}}
"""


def text_em(s: str) -> float:
    """Approximate typeset width in em: CJK/full-width glyphs ~1em, ASCII ~0.52em."""
    width = 0.0
    for ch in s:
        width += 1.0 if ord(ch) > 0x2E7F else 0.52
    return width


def est_lines(text: str, font_px: float, width_px: float, clamp: int) -> int:
    """Conservative line count: overestimates slightly, capped by the CSS clamp."""
    if not text.strip():
        return 0
    capacity = max(1.0, width_px / font_px)
    import math
    return max(1, min(clamp, math.ceil(text_em(text) / capacity)))


def measure(zh_title: str, en_title: str, dek: str, scale: float) -> float:
    """Panel content height in px at the given type scale, worst-case line estimates."""
    h1_fs, en_fs, dek_fs, kick_fs = 58 * scale, 27 * scale, 32 * scale, 26 * scale
    total = PAD_V + META_H
    total += kick_fs * 1.2  # kicker single line
    total += 16 * scale + est_lines(zh_title, h1_fs, INNER_W, 3) * h1_fs * 1.24
    if en_title.strip():
        total += 12 * scale + est_lines(en_title, en_fs, INNER_W, 2) * en_fs * 1.38
    # dek width is narrower: border 5px + padding-left 20px
    total += est_lines(dek, dek_fs, INNER_W - 25, 4) * dek_fs * 1.6
    return total


def fit_layout(zh_title: str, en_title: str, dek: str):
    """Pick the largest cover and largest type scale whose worst-case panel
    height fits the canvas. Clamped blocks can never exceed the estimate, so a
    fit here is a hard guarantee; render_card_image.py still verifies pixels."""
    covers = [470, 440, 410, 380, 350, 320, 290]
    scales = [1.0, 0.95, 0.9, 0.85, 0.8]
    for cover in covers:
        for scale in scales:
            if measure(zh_title, en_title, dek, scale) + SLACK <= H - cover:
                return cover, scale
    # Clamps cap every block, so this floor always fits; reaching it means the
    # article is beyond the design envelope and the render gate is the backstop.
    return 280, 0.78


def build_style(cover_h: int, scale: float) -> str:
    return STYLE_TEMPLATE.format(
        W=W, H=H, cover_h=cover_h,
        kicker=round(26 * scale, 1),
        h1=round(58 * scale, 1), h1_mt=round(16 * scale, 1),
        en=round(27 * scale, 1), en_mt=round(12 * scale, 1),
        dek=round(32 * scale, 1),
    )


def data_url(path: Path) -> str:
    mime = {'.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png',
            '.webp': 'image/webp'}.get(path.suffix.lower(), 'image/jpeg')
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def first_paragraph(zh_lines):
    for raw in zh_lines:
        line = raw.strip()
        if not line or line.startswith(('<!--', '![', '#', '>', '|', '-', '*')):
            continue
        text = strip_md(line)
        if len(text) >= 30:
            return text
    return ''


def whole_sentences(text: str, limit: int) -> str:
    """Keep whole sentences under `limit` chars - never cut mid-clause."""
    if len(text) <= limit:
        return text
    out, buf = '', ''
    for piece in text.replace('。', '。\x00').split('\x00'):
        if not piece:
            continue
        if len(out) + len(piece) > limit:
            break
        out += piece
        buf = piece
    if out:
        return out
    cut = text[:limit]
    idx = max(cut.rfind('，'), cut.rfind('；'), cut.rfind('。'))
    return (cut[:idx] + '…') if idx > 0 else cut + '…'


def build(args) -> Path:
    entry = load_entry(args.file)
    md_path = ROOT / entry['file']
    meta, zh_lines = parse_markdown(md_path.read_text(encoding='utf-8'))
    zh_title, en_title = split_title(meta['h1'] or entry.get('title', ''))

    if args.quote:
        dek = f'「{args.quote.strip()}」'
    elif args.dek:
        dek = args.dek.strip()
    else:
        dek = whole_sentences(first_paragraph(zh_lines) or entry.get('summary', ''), 60)

    img = ROOT / (entry.get('cover') or '').lstrip('/')
    bg = f'<img alt="" src="{data_url(img)}">' if img.is_file() else ''

    slug = Path(entry['file']).stem
    author = meta['author'] or entry.get('source_name', '')
    cover_h, scale = fit_layout(zh_title, en_title, dek)
    style = build_style(cover_h, scale)
    doc = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><title>{html.escape(zh_title)}</title>
<!-- layout: cover={cover_h}px scale={scale} (anti-crop auto-fit) -->
<style>{style}</style></head><body>
<div class="card">
  <div class="cover"><span class="spine"></span>{bg}</div>
  <div class="panel">
    <div class="kicker">{html.escape(entry.get('category', 'Halo Notes'))} · 导读</div>
    <h1>{html.escape(zh_title)}</h1>
    <p class="en">{html.escape(en_title)}</p>
    <p class="dek">{html.escape(dek)}</p>
    <div class="meta">
      <span>{html.escape(author)}</span>
      <span>{html.escape(meta['date'])}</span>
      <span class="read">阅读全文 ↗</span>
    </div>
  </div>
</div>
</body></html>
"""
    out = Path(args.output).expanduser() if args.output else (
        Path.home() / '.hermes/cache/scratch/halo-cards' / f'{slug}-card.html')
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding='utf-8')
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--file', required=True)
    ap.add_argument('--quote', default='', help='curated pull quote used as the dek')
    ap.add_argument('--dek', default='', help='curated Chinese dek (one or two sentences)')
    ap.add_argument('--output', default='')
    args = ap.parse_args()
    out = build(args)
    print(json.dumps({'output': str(out), 'bytes': out.stat().st_size}, ensure_ascii=False))


if __name__ == '__main__':
    main()
