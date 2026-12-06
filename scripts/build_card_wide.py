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

STYLE = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#efeade;font-family:Georgia,'Songti SC','Noto Serif CJK SC',serif;-webkit-font-smoothing:antialiased}}
.card{{width:{W}px;height:{H}px;overflow:hidden;background:#fbf8f0;color:#221f1a;
  border:1px solid #ded6c6;display:flex;flex-direction:column;position:relative}}
.cover{{position:relative;height:{COVER_H}px;flex:none;overflow:hidden;background:#e4ddcd}}
.cover img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.spine{{position:absolute;left:0;top:0;bottom:0;width:8px;background:#a8622c}}
.panel{{flex:1;min-height:0;padding:32px 62px 28px;display:flex;flex-direction:column;min-height:0}}
.kicker{{flex:none;font-family:Helvetica,'PingFang SC',sans-serif;font-size:26px;letter-spacing:.14em;
  text-transform:uppercase;color:#a8622c}}
h1{{flex:none;margin-top:16px;font-size:58px;line-height:1.24;font-weight:700;letter-spacing:-.015em;
  display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}}
.en{{flex:none;margin-top:12px;font-size:27px;line-height:1.38;font-style:italic;color:#6d6558;
  display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}}
.dek{{flex:none;margin-top:auto;font-size:32px;line-height:1.6;color:#332e26;border-left:5px solid #c98a52;
  padding-left:20px;display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden}}
.meta{{flex:none;margin-top:22px;padding-top:18px;border-top:1.5px solid #ded6c6;display:flex;
  align-items:baseline;gap:18px;font-family:Helvetica,'PingFang SC',sans-serif;font-size:26px;color:#6d6558}}
.meta .read{{margin-left:auto;color:#a8622c;font-weight:700}}
"""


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
    doc = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><title>{html.escape(zh_title)}</title>
<style>{STYLE}</style></head><body>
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
