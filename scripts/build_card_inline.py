#!/usr/bin/env python3
"""Generate the in-chat intro card: a fluid, magazine-style card designed for the
Hermes desktop `::preview{file=...}` frame (full column width, content-driven height).

Unlike scripts/build_card.py (a vertical web page published to card/), this card is a
horizontal card: cover on the left, editorial text on the right, stacking on narrow
widths. Images are inlined as base64 because the preview iframe runs in an opaque
origin where sibling asset paths do not resolve.

Usage:
    python3 scripts/build_card_inline.py --file articles/<name>.md \
        [--quote TEXT ...] [--intro TEXT] [--output <path>.html]

Default output: ~/.hermes/cache/scratch/halo-cards/<slug>.html
"""
import argparse
import base64
import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_card import (  # noqa: E402
    ROOT,
    load_entry,
    parse_markdown,
    pick_quotes,
    split_title,
    zh_blocks,
)

STYLE = """
body{color:var(--foreground,#23211c);font-family:var(--font-sans,ui-sans-serif,system-ui),'Songti SC','Noto Serif CJK SC',serif;line-height:1.6}
.card{border:1px solid var(--border,rgba(0,0,0,.12));border-radius:14px;overflow:hidden;background:var(--card,rgba(255,255,255,.02));display:grid;grid-template-columns:minmax(0,34%) minmax(0,66%);max-width:100%}
.cover{position:relative;margin:0;border-right:1px solid var(--border,rgba(0,0,0,.12));background:var(--muted,rgba(0,0,0,.04));min-height:100%}
.cover img{display:block;width:100%;height:100%;object-fit:cover;position:absolute;inset:0}
.body{padding:22px 26px 20px;display:flex;flex-direction:column;gap:10px;min-width:0}
.kicker{font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:var(--accent,#8c5a2b);font-family:var(--font-sans,inherit)}
h1{font-size:clamp(19px,2.4vw,25px);line-height:1.28;font-weight:650;letter-spacing:-.01em;margin:0}
.sub{font-size:13px;font-style:italic;color:var(--muted-foreground,rgba(0,0,0,.55));line-height:1.45;margin:0}
.intro{font-size:14px;line-height:1.72;margin:2px 0 0;color:var(--foreground,#23211c);opacity:.92}
.intro p{margin:0 0 .7em;text-indent:2em}
.intro p:first-child{text-indent:0}
.quote{margin:6px 0 2px;padding-left:14px;border-left:2px solid var(--accent,#8c5a2b);font-size:14px;line-height:1.6;font-style:italic;color:var(--muted-foreground,rgba(0,0,0,.62))}
.meta{margin-top:auto;padding-top:14px;border-top:1px solid var(--border,rgba(0,0,0,.1));display:flex;flex-wrap:wrap;gap:4px 18px;font-size:12px;color:var(--muted-foreground,rgba(0,0,0,.55));align-items:center;font-family:var(--font-sans,inherit)}
.meta a{color:inherit;text-decoration:none;border-bottom:1px solid transparent}
.meta a:hover{color:var(--accent,#8c5a2b);border-bottom-color:currentColor}
.read{margin-left:auto;color:var(--accent,#8c5a2b)!important;font-weight:600;border-bottom:1px solid currentColor!important}
@media (max-width:680px){.card{grid-template-columns:1fr}.cover{border-right:0;border-bottom:1px solid var(--border,rgba(0,0,0,.12));aspect-ratio:16/9}.cover img{position:static;height:100%}.body{padding:18px}}
"""


def data_url(path: Path) -> str:
    mime = {'.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png',
            '.webp': 'image/webp', '.gif': 'image/gif'}.get(path.suffix.lower(), 'image/jpeg')
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def cover_path(entry: dict) -> Path | None:
    cover = entry.get('cover') or ''
    if not cover:
        return None
    p = ROOT / cover.lstrip('/')
    return p if p.is_file() else None


def build(args) -> Path:
    entry = load_entry(args.file)
    md_path = ROOT / entry['file']
    meta, zh_lines = parse_markdown(md_path.read_text(encoding='utf-8'))

    zh_title, en_title = split_title(meta['h1'] or entry.get('title', ''))
    blocks = zh_blocks(zh_lines)
    intro = args.intro.strip() if args.intro else (blocks[0] if blocks else entry.get('summary', ''))
    quotes = args.quote or pick_quotes([b for b in blocks if b != intro], limit=1)
    slug = Path(entry['file']).stem
    reader = f"https://lolock.github.io/halo-notes/read/{html.escape(Path(entry['file']).name.replace('.md', '.html'))}"

    img = cover_path(entry)
    cover_html = f'<img alt="封面题图" src="{data_url(img)}">' if img else ''

    quotes_html = ''
    if quotes:
        q = ' '.join(html.escape(x) for x in quotes[:1])
        quotes_html = f'<blockquote class="quote">「{q}」</blockquote>'

    source = meta['source']
    source_html = (f'<a href="{html.escape(source)}">原文</a>' if source.startswith('http') else '')

    doc = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(zh_title)}</title>
<style>{STYLE}</style></head>
<body>
<article class="card">
  <figure class="cover">{cover_html}</figure>
  <div class="body">
    <div class="kicker">{html.escape(entry.get('category', 'Halo Notes'))}</div>
    <h1>{html.escape(zh_title)}</h1>
    <p class="sub">{html.escape(en_title)}</p>
    <div class="intro"><p>{html.escape(intro)}</p></div>
    {quotes_html}
    <div class="meta">
      <span>{html.escape(meta['author'] or entry.get('source_name', ''))}</span>
      <span>{html.escape(meta['date'])}</span>
      {source_html}
      <a class="read" href="{reader}">阅读全文 ↗</a>
    </div>
  </div>
</article>
</body></html>
"""

    out = Path(args.output).expanduser() if args.output else (
        Path.home() / '.hermes/cache/scratch/halo-cards' / f'{slug}.html')
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding='utf-8')
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--file', required=True, help='articles/<name>.md (or name.md)')
    ap.add_argument('--quote', action='append', default=[], help='curated pull quote (repeatable)')
    ap.add_argument('--intro', default='', help='curated Chinese intro paragraph')
    ap.add_argument('--output', default='', help='output html path')
    args = ap.parse_args()
    out = build(args)
    print(json.dumps({'output': str(out), 'bytes': out.stat().st_size}, ensure_ascii=False))


if __name__ == '__main__':
    main()
