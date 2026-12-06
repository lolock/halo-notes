#!/usr/bin/env python3
"""Generate a Kami-style static intro card page (card/<slug>.html) for a published article.

Usage:
    python3 scripts/build_card.py --file articles/x-<id>.md [--quote TEXT ...] [--output card/<slug>.html]

Reads metadata from articles.json + the article Markdown. Self-contained HTML,
no JS, paper-feel editorial layout. Paths are relative to card/ (covers: ../,
read link: ../read/<name>.html). Cards land in PUBLIC_DIRS of build_site.cjs and
deploy with the rest of the site.
"""
import argparse
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_entry(file_arg: str) -> dict:
    index = json.loads((ROOT / 'articles.json').read_text(encoding='utf-8'))
    file_norm = file_arg if file_arg.startswith('articles/') else 'articles/' + file_arg
    for item in index:
        if item.get('file') == file_norm:
            return item
    raise SystemExit(f'not in articles.json: {file_norm}')


def parse_markdown(text: str):
    lines = text.splitlines()
    meta = {'h1': '', 'source': '', 'author': '', 'date': ''}
    zh_lines = []
    in_zh = False
    for line in lines:
        if not meta['h1'] and line.startswith('# '):
            meta['h1'] = line[2:].strip()
        elif line.startswith('- 原始链接：'):
            meta['source'] = line.split('：', 1)[1].strip()
        elif line.startswith('- 作者：'):
            meta['author'] = line.split('：', 1)[1].strip()
        elif line.startswith('- 发布时间：'):
            meta['date'] = line.split('：', 1)[1].strip()
        if '<!-- lang:zh -->' in line:
            in_zh = True
            continue
        if '<!-- lang:en -->' in line or '<!-- /bilingual:section -->' in line:
            in_zh = False
            continue
        if in_zh:
            zh_lines.append(line)
    return meta, zh_lines


def strip_md(s: str) -> str:
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
    s = re.sub(r'[*_`>#]', '', s)
    return re.sub(r'\s+', ' ', s).strip()


def zh_blocks(zh_lines):
    """Paragraphs and list items from the zh columns, as clean text."""
    blocks = []
    for raw in zh_lines:
        line = raw.strip()
        if not line or line.startswith('<!--') or line.startswith('!['):
            continue
        if line.startswith('## '):
            continue
        line = re.sub(r'^[-*]\s+', '', line)
        line = strip_md(line).strip('「» 　')
        if line:
            blocks.append(line)
    return blocks


def pick_quotes(blocks, limit=2):
    """Short standalone punchy lines work as pull quotes. Declarative transitional
    prose (以下就是…, 本文将…) reads as filler, not a quote."""
    filler = re.compile(r'^(以下|本文|在这篇|接下来|首先|然后|最后|总之)')
    quotes, seen = [], set()
    for b in blocks:
        n = len(b)
        if (3 <= n <= 30 and not b.endswith(('：', ':', '？', '?')) and 'http' not in b
                and not filler.match(b) and b not in seen):
            quotes.append(b)
            seen.add(b)
        if len(quotes) >= limit:
            break
    return quotes


def split_title(h1: str):
    if ' / ' in h1:
        zh, en = h1.split(' / ', 1)
        return zh.strip(), en.strip()
    return h1.strip(), ''


STYLE = """
:root{--paper:#f7f4ed;--ink:#23211c;--ink-soft:#57534a;--ink-faint:#8a857a;--rule:#ddd6c8;--accent:#8c5a2b;--card:#fffdf8}
*{margin:0;padding:0;box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{background:var(--paper);color:var(--ink);font-family:Georgia,'Times New Roman','Songti SC','Noto Serif CJK SC','Source Han Serif SC',serif;line-height:1.75;padding:0 20px 96px}
body::before{content:'';position:fixed;inset:0;pointer-events:none;background:radial-gradient(ellipse at 30% 0%,rgba(255,255,255,.55),transparent 60%)}
.sheet{max-width:680px;margin:0 auto}
.masthead{display:flex;justify-content:space-between;align-items:baseline;padding:26px 2px 18px;border-bottom:1px solid var(--ink);font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-soft)}
.masthead .brand{font-weight:bold;color:var(--ink);text-decoration:none}
.masthead .brand:hover{color:var(--accent)}
.cover{margin:44px 0 0;background:var(--card);padding:10px;border:1px solid var(--rule);box-shadow:0 1px 2px rgba(35,33,28,.06),0 12px 32px rgba(35,33,28,.08)}
.cover img{display:block;width:100%;height:auto}
.cover figcaption{padding:10px 4px 4px;font-size:12px;color:var(--ink-faint);font-style:italic}
.kicker{margin-top:44px;text-align:center;font-size:12px;letter-spacing:.3em;color:var(--accent);text-transform:uppercase}
h1{margin-top:14px;text-align:center;font-size:clamp(26px,5vw,38px);line-height:1.3;font-weight:bold;letter-spacing:.01em}
.subtitle{margin-top:10px;text-align:center;font-size:clamp(15px,2.6vw,18px);font-style:italic;color:var(--ink-soft);line-height:1.5}
.rule{display:flex;align-items:center;justify-content:center;gap:14px;margin:30px 0;color:var(--ink-faint)}
.rule::before,.rule::after{content:'';width:64px;border-top:1px solid var(--rule)}
.guide{font-size:16.5px;text-align:justify;text-justify:inter-ideograph}
.guide p{margin:0 0 1.1em;text-indent:2em}
.guide p:first-child{text-indent:0}
.guide p:first-child::first-letter{font-size:2.6em;float:left;line-height:1;padding:4px 10px 0 0;color:var(--accent);font-weight:bold}
.pull{margin:34px auto;padding:0 8px;text-align:center;max-width:34em}
.pull p{font-size:clamp(19px,3.6vw,23px);line-height:1.7;font-style:italic;color:var(--ink)}
.pull p::before{content:'「';color:var(--accent)}
.pull p::after{content:'」';color:var(--accent)}
.pull p + p{margin-top:14px}
.meta{margin-top:38px;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule);padding:14px 4px;display:flex;flex-wrap:wrap;gap:6px 26px;font-size:13px;color:var(--ink-soft)}
.meta dt{color:var(--ink-faint);letter-spacing:.08em;font-size:11px;text-transform:uppercase}
.meta dd{margin-left:6px;display:inline}
.meta div{display:flex;align-items:baseline}
.meta a{color:inherit;text-decoration-color:var(--rule);text-underline-offset:3px}
.meta a:hover{color:var(--accent)}
.cta{margin-top:46px;text-align:center}
.cta a{display:inline-block;padding:15px 44px;border:1px solid var(--ink);color:var(--ink);text-decoration:none;font-size:16px;letter-spacing:.22em;background:var(--card);transition:all .25s ease;box-shadow:3px 3px 0 var(--rule)}
.cta a:hover{background:var(--ink);color:var(--paper);box-shadow:3px 3px 0 var(--accent)}
.cta .hint{margin-top:12px;font-size:12px;color:var(--ink-faint)}
.colophon{margin-top:64px;text-align:center;font-size:12px;color:var(--ink-faint);letter-spacing:.1em}
@media (max-width:560px){body{padding:0 16px 72px}.guide{font-size:16px;text-align:left}.cover{padding:6px}.meta{gap:4px 16px}}
"""


def build_html(entry, meta, guide_html, quotes):
    zh_title, en_title = split_title(entry.get('title') or meta['h1'])
    file_base = Path(entry['file']).stem
    cover = entry.get('cover') or ''
    cover_html = ''
    if cover:
        cover_rel = '../' + cover
        cover_html = (f'<figure class="cover"><img src="{html.escape(cover_rel)}" alt="封面题图 / cover" loading="lazy">'
                      f'</figure>')
    quotes_html = ''
    if quotes:
        inner = ''.join(f'<p>{html.escape(q)}</p>' for q in quotes)
        quotes_html = f'<div class="pull">{inner}</div>'
    author = html.escape(entry.get('source_name') or meta['author'])
    date = html.escape(entry.get('date') or meta['date'])
    source = entry.get('source') or meta['source']
    source_link = (f'<a href="{html.escape(source)}" rel="noopener noreferrer">原文 ↗</a>') if source else ''
    read_href = '../read/' + file_base + '.html'
    en_part = f'<p class="subtitle">{html.escape(en_title)}</p>' if en_title else ''
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(zh_title)} · Halo Notes</title>
<meta name="description" content="{html.escape((entry.get('summary') or '')[:150])}">
<style>{STYLE}</style>
</head>
<body>
<div class="sheet">
<header class="masthead"><a class="brand" href="../index.html">Halo Notes</a><span>文章卡片 · Article Card</span></header>
{cover_html}
<p class="kicker">{html.escape(entry.get('category') or '文章')}</p>
<h1>{html.escape(zh_title)}</h1>
{en_part}
<div class="rule">◆</div>
<div class="guide">{guide_html}</div>
{quotes_html}
<dl class="meta">
<div><dt>作者</dt><dd>{author}</dd></div>
<div><dt>日期</dt><dd>{date}</dd></div>
<div><dt>来源</dt><dd>{source_link}</dd></div>
</dl>
<div class="cta">
<a href="{html.escape(read_href)}">阅读全文</a>
<p class="hint">中英对照全文 · full bilingual text</p>
</div>
<footer class="colophon">Halo Notes — 纸上留白，字里有光</footer>
</div>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--file', required=True, help='articles/<name>.md')
    ap.add_argument('--quote', action='append', default=[], help='curated pull quote (repeatable, max 2 used)')
    ap.add_argument('--intro', default=None, help='curated Chinese intro paragraph (default: articles.json summary)')
    ap.add_argument('--output', default=None)
    args = ap.parse_args()

    entry = load_entry(args.file)
    md_path = ROOT / entry['file']
    meta, zh_lines = parse_markdown(md_path.read_text(encoding='utf-8'))
    blocks = zh_blocks(zh_lines)

    intro = args.intro or entry.get('summary') or ''
    if not intro and blocks:
        intro = ''.join(blocks[:2])[:220]
    guide_html = f'<p>{html.escape(intro)}</p>' if intro else ''

    quotes = [q.strip() for q in args.quote if q.strip()][:2] or pick_quotes(blocks)

    out = Path(args.output) if args.output else ROOT / 'card' / (Path(entry['file']).stem + '.html')
    out.parent.mkdir(parents=True, exist_ok=True)
    page = build_html(entry, meta, guide_html, quotes)
    out.write_text(page, encoding='utf-8')
    print(f'card written: {out}')
    print(f'quotes: {quotes}')


if __name__ == '__main__':
    sys.exit(main())
