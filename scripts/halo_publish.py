#!/usr/bin/env python3
"""Publish prepared bundles under a repository lock; verify Pages before completion."""
import argparse
import hashlib
import http.client
import time
import urllib.error
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from urllib.parse import quote, unquote
from halo_common import ROOT, STATE, atomic_json, locked, source_key, article_path, digest, local_targets

SITE = 'https://lolock.github.io/halo-notes/'

def run(*args):
    result = subprocess.run(args, cwd=ROOT, text=True, capture_output=True)
    if result.returncode:
        raise RuntimeError(' '.join(args) + '\n' + result.stdout + result.stderr)
    return result.stdout.strip()

def fetch(url):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                return r.read()
        except urllib.error.HTTPError:
            raise  # Missing/stale deployment remains a failed verification.
        except (OSError, http.client.HTTPException):
            if attempt == 2: raise
            time.sleep(attempt + 1)

def verify(files, site=SITE):
    site = site.rstrip('/') + '/'
    index = json.loads(fetch(site + 'articles.json'))
    # Compare the actual static HTML, not just the Markdown that generated it.
    # A private temporary build leaves the working tree and preview untouched.
    with tempfile.TemporaryDirectory(prefix='halo-verify-') as temporary:
        output = Path(temporary) / 'site'
        run('node', 'scripts/build_site.cjs', '--output', str(output), '--site-url', site)
        return verify_build(files, site, index, output)

def verify_build(files, site, index, output):
    expected_index = json.loads((output / 'articles.json').read_text())
    manifest = json.loads((output / 'article-build.json').read_text())
    checks = {}; articles = []
    for value in files:
        path = article_path(value)
        item = next((i for i in index if article_path(i['file']) == path), None)
        if item is None: raise ValueError('Not in Pages index: ' + path)
        expected = next(i for i in expected_index if article_path(i['file']) == path)
        if item != expected: raise ValueError('Pages metadata differs: ' + path)
        url = site + quote(path)
        md = fetch(url)
        if md != (ROOT / path).read_bytes(): raise ValueError('Pages content differs: ' + path)
        for target in local_targets(md.decode()):
            if (ROOT / target).is_file(): checks[target] = site + quote(target)
            else: raise ValueError('Local asset missing: ' + target)
        generated = manifest['articles'][path]
        html_path = output / unquote(generated['url'])
        html = fetch(site + generated['url'])
        if html != html_path.read_bytes(): raise ValueError('Pages article HTML differs: ' + path)
        articles.append({'file': path, 'source': item.get('source'), 'sha256': digest(ROOT / path),
                         'html_sha256': hashlib.sha256(html).hexdigest(), 'url': site + generated['url']})
    def check(pair):
        path, url = pair
        # GET checks exact content, including chunked servers with no Content-Length.
        if fetch(url) != (ROOT / path).read_bytes(): raise ValueError('Pages asset differs: ' + path)
        return path
    with ThreadPoolExecutor(max_workers=6) as pool:
        verified = list(pool.map(check, checks.items()))
    # Verify both static enhancement assets and the compatibility loader.
    for path in ('reader.html', 'article.html', 'static-articles.json', 'article-build.json',
                 'assets/reader.js', 'assets/reader.css', 'assets/editorial.css',
                 'assets/article-content.js', 'assets/bilingual.js',
                 'assets/vendor/marked.js', 'assets/vendor/purify.js'):
        if fetch(site + path) != (output / path).read_bytes(): raise ValueError('Reader deployment differs: ' + path)
    evidence = {'status': 'verified', 'verified_at': datetime.now(timezone.utc).isoformat(), 'commit': run('git', 'rev-parse', 'HEAD'), 'articles': articles, 'assets': verified}
    key = evidence['commit'][:12] + '-' + hashlib.sha256(json.dumps(sorted(files)).encode()).hexdigest()[:12]
    atomic_json(STATE / 'receipts' / (key + '.json'), evidence)
    for entry in articles:
        record = STATE / 'receipts' / ('publish-' + hashlib.sha256(source_key(entry['source']).encode()).hexdigest()[:16] + '.json')
        if record.exists():
            data = json.loads(record.read_text()); data.update(status='verified', verification=evidence)
            atomic_json(record, data)
    return evidence


def _pillow_available():
    try:
        import PIL  # noqa: F401
        from PIL import Image  # noqa: F401
        return True
    except ImportError:
        return False


def _snapshot_media_derivatives(root):
    snap = {}
    for subdir in ('articles/thumbs', 'articles/opt'):
        base = root / subdir
        if not base.exists():
            continue
        for p in base.rglob('*'):
            if p.is_file():
                st = p.stat()
                snap[p.relative_to(root)] = (st.st_mtime_ns, st.st_size)
    return snap


def generate_media_derivatives(root=None):
    """Run optimize_media.py to generate WebP cover/inline derivatives.

    Returns (created, modified) lists of repo-relative Path objects.
    Skips cleanly and returns ([], []) when Pillow is unavailable.
    """
    base = ROOT if root is None else Path(root).resolve()
    if not _pillow_available():
        return [], []
    before = _snapshot_media_derivatives(base)
    script = Path(__file__).resolve().parent / 'optimize_media.py'
    result = subprocess.run(
        [sys.executable, str(script), '--root', str(base)],
        cwd=base,
        text=True,
        capture_output=True,
    )
    after = _snapshot_media_derivatives(base)
    created = sorted(rel for rel in after if rel not in before)
    modified = sorted(rel for rel in after if rel in before and after[rel] != before[rel])
    if result.returncode != 0:
        combined = (result.stdout or '') + (result.stderr or '')
        if 'PIL' in combined or 'Pillow' in combined:
            for rel in created:
                target = base / rel
                if target.is_file():
                    target.unlink()
            return [], []
        for rel in created:
            target = base / rel
            if target.is_file():
                target.unlink()
        raise RuntimeError(f'{script} failed:\n{combined}')
    return created, modified

def publish(bundle):
    bundle = Path(bundle).resolve(); item = json.loads((bundle / 'entry.json').read_text())
    # Stamp the day the piece lands on the site: the catalog orders by this, so a
    # source written weeks ago still shows up on top the day it is published.
    item['published_at'] = datetime.now(timezone(timedelta(hours=8))).date().isoformat()
    path = article_path(item['file']); item['file'] = path
    # All article and asset output is prepared OUTSIDE the shared repo.
    allowed = []
    for p in bundle.rglob('*'):
        if not p.is_file() or p.name in ('entry.json', 'source.json', 'manifest.json'): continue
        rel = p.relative_to(bundle)
        if p.is_symlink() or (rel.as_posix() != path and not rel.as_posix().startswith('articles/assets/')):
            raise ValueError('Unexpected bundle path: ' + str(rel))
        allowed.append(rel)
    if Path(path) not in allowed: raise ValueError('Article missing in bundle')
    run('node', 'scripts/check_bilingual.cjs', '--bundle', str(bundle))
    manifest = {'source': item.get('source'), 'source_key': source_key(item.get('source')), 'status': 'draft', 'created_at': datetime.now(timezone.utc).isoformat(), 'files': {str(p): digest(bundle / p) for p in allowed}}
    if (bundle / 'source.json').exists(): manifest['source_sha256'] = digest(bundle / 'source.json')
    if (bundle / 'manifest.json').exists(): manifest['content_check'] = json.loads((bundle / 'manifest.json').read_text())
    receipt = STATE / 'receipts' / ('publish-' + hashlib.sha256(source_key(item.get('source')).encode()).hexdigest()[:16] + '.json')
    with locked(STATE / '.publish.lock'):
        if run('git', 'status', '--porcelain'): raise ValueError('Shared checkout has edits; keep bundle and retry after existing work completes')
        run('git', 'fetch', 'https://github.com/lolock/halo-notes.git', 'main')
        # ff-only preserves local commits; divergence needs deliberate reconciliation.
        run('git', 'merge', '--ff-only', 'FETCH_HEAD')
        items = json.loads((ROOT / 'articles.json').read_text())
        existing = next((i for i in items if source_key(i.get('source')) == source_key(item.get('source'))), None)
        if existing:
            raise ValueError('Source already exists: ' + existing['file'] + '; verify/reconcile instead of duplicating')
        for rel in allowed:
            target = ROOT / rel
            if target.exists(): raise ValueError('Would overwrite existing file: ' + str(rel))
        if receipt.exists():
            old = json.loads(receipt.read_text())
            manifest['previous_attempts'] = old.get('previous_attempts', []) + [{k: old.get(k) for k in ('status', 'commit', 'error', 'created_at')}]
        atomic_json(receipt, manifest)
        original_index = (ROOT / 'articles.json').read_bytes()
        for rel in allowed:
            target = ROOT / rel; target.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(bundle / rel, target)
        atomic_json(ROOT / 'articles.json', [item] + items)
        prepared_index = (ROOT / 'articles.json').read_bytes()
        try:
            run('python3', 'scripts/validate_articles.py', '--strict')
        except Exception as error:
            # Undo only our newly created, unchanged files. Never erase other edits.
            for rel in allowed:
                target = ROOT / rel
                if target.is_file() and digest(target) == manifest['files'][str(rel)]: target.unlink()
            if (ROOT / 'articles.json').read_bytes() == prepared_index:
                (ROOT / 'articles.json').write_bytes(original_index)
            manifest.update(status='validation_failed', error=str(error)); atomic_json(receipt, manifest)
            raise
        manifest['status'] = 'validated'; atomic_json(receipt, manifest)
        created_derivatives = []
        try:
            created_derivatives, modified_derivatives = generate_media_derivatives(ROOT)
            derivative_files = created_derivatives + modified_derivatives
            if derivative_files:
                manifest['derivatives'] = [p.as_posix() for p in derivative_files]
            run('git', 'add', '--', 'articles.json', *map(str, allowed), *map(str, derivative_files))
            run('git', 'commit', '-m', '发布文章：' + item['title'])
        except Exception as error:
            for rel in created_derivatives:
                target = ROOT / rel
                if target.is_file():
                    target.unlink()
            for rel in allowed:
                target = ROOT / rel
                if target.is_file() and digest(target) == manifest['files'][str(rel)]:
                    target.unlink()
            if (ROOT / 'articles.json').read_bytes() == prepared_index:
                (ROOT / 'articles.json').write_bytes(original_index)
            manifest.update(status='publish_failed', error=str(error)); atomic_json(receipt, manifest)
            raise
        manifest.update(status='committed', commit=run('git', 'rev-parse', 'HEAD')); atomic_json(receipt, manifest)
        run('git', 'push', 'https-push', 'HEAD:main')
        manifest['status'] = 'pushed'; atomic_json(receipt, manifest)
    print(json.dumps(manifest, ensure_ascii=False))
    print('After deployment: python3 scripts/halo_publish.py verify --file ' + repr(path))

def main():
    p = argparse.ArgumentParser(); sub = p.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('publish'); s.add_argument('--bundle', required=True)
    s = sub.add_parser('verify'); s.add_argument('--file', action='append', required=True)
    a = p.parse_args()
    if a.cmd == 'publish': publish(a.bundle)
    else: print(json.dumps(verify(a.file), ensure_ascii=False, indent=2))

if __name__ == '__main__':
    try: main()
    except Exception as e: print('Halo publish: ' + str(e), file=sys.stderr); sys.exit(1)
