#!/usr/bin/env python3
"""Generate the phone-first in-chat article card (4:3, cover on top, paper panel below).

Why this shape:
  * Chat clients paint an inline image at
    ``width = min(frameHeight * ratio, maxWidth, 100%)``. A portrait card
    (ratio ~0.73) therefore renders at roughly half the column width, while a
    ratio above ~0.95 spans the full message column. 4:3 (1.333) fills it.
  * A phone message column is ~390 CSS px, so the card is authored at 2x that
    (780x585): every type size is exactly twice its on-device size. Anything
    under ~20 design px (10 device px) is unreadable there, so the card carries
    a headline, one dek and a meta line - never a full introduction.
  * Text never sits on the artwork. A photographic cover with type over it is
    illegible at phone size and collides with whatever the illustration already
    says; a solid paper panel keeps contrast at 100%.

Usage:
    python3 scripts/build_card_wide.py --file articles/<name>.md \
        [--quote TEXT | --dek TEXT] [--output <path>.html]

Then: python3 scripts/render_card_image.py <html> -o <png> --width 780 --scale 2 --selector .card
"""
import argparse
import base64
import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_card import ROOT, load_entry, parse_markdown, split_title, strip_md  # noqa: E402

W, H = 780, 585
COVER_H = 220

STYLE = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#efeade;font-family:Georgia,'Songti SC','Noto Serif CJK SC',serif;-webkit-font-smoothing:antialiased}}
.card{{width:{W}px;height:{H}px;overflow:hidden;background:#fbf8f0;color:#221f1a;
  border:1px solid #ded6c6;display:flex;flex-direction:column;position:relative}}
.cover{{position:relative;height:{COVER_H}px;flex:none;overflow:hidden;background:#e4ddcd}}
.cover img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.strip{{position:absolute;left:0;top:0;bottom:0;width:6px;background:#a8622c}}
.panel{{flex:1;padding:20px 30px 20px;display:flex;flex-direction:column;min-height:0}}
.kicker{{flex:none;font-family:Helvetica,'PingFang SC',sans-serif;font-size:19px;letter-spacing:.2em;
  text-transform:uppercase;color:#a8622c}}
h1{{flex:none;margin-top:10px;font-size:40px;line-height:1.28;font-weight:700;letter-spacing:-.01em;
  display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}}
.en{{flex:none;margin-top:8px;font-size:20px;line-height:1.4;font-style:italic;color:#6d6558;
  display:-webkit-box;-webkit-line-clamp:1;-webkit-box-orient:vertical;overflow:hidden}}
.dek{{flex:none;margin-top:auto;font-size:28px;line-height:1.5;color:#3a352c;border-left:3px solid #c98a52;
  padding-left:15px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}}
.meta{{flex:none;margin-top:12px;padding-top:12px;border-top:1px solid #ded6c6;display:flex;align-items:baseline;
  gap:16px;font-family:Helvetica,'PingFang SC',sans-serif;font-size:20px;color:#6d6558}}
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
        dek = whole_sentences(first_paragraph(zh_lines) or entry.get('summary', ''), 48)

    img = ROOT / (entry.get('cover') or '').lstrip('/')
    bg = f'<img alt="" src="{data_url(img)}">' if img.is_file() else ''

    slug = Path(entry['file']).stem
    author = meta['author'] or entry.get('source_name', '')
    doc = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><title>{html.escape(zh_title)}</title>
<style>{STYLE}</style></head><body>
<div class="card">
  <div class="cover"><span class="strip"></span>{bg}</div>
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
