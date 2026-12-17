'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const crypto = require('node:crypto');
const {JSDOM} = require('jsdom');
const {buildSite, renderArticle, readImageDimensions, normalizeSource, articleUrl, fromArticlePage, OUTPUT_MARKER} = require('../scripts/build_site.cjs');
const ROOT = path.resolve(__dirname, '..');
const temp = fs.mkdtempSync(path.join(os.tmpdir(), 'halo-static-tests-'));
const template = fs.readFileSync(path.join(ROOT, 'reader.html'), 'utf8');
const digest = value => crypto.createHash('sha256').update(value).digest('hex');
let assertions = 0;
function check(condition, message) { assert.ok(condition, message); assertions++; }

try {
  const markdown = `# 中文标题 / English title

- 原始链接：https://example.com/source
- 作者：作者名称

---

## 一节 / First section

<!-- bilingual:section -->
<!-- lang:zh -->
这是完整的中文段落，保留特殊字符 & 和 **加粗内容**。

- 中文条目一
- 中文条目二
<!-- lang:en -->
This is the complete English paragraph, with **bold text**.

- English entry one
- English entry two
<!-- /bilingual:section -->

### Code example

\`\`\`js
const message = "<script> & 中文";
\`\`\`

![封面](/halo-notes/articles/assets/cover.jpg)
[相对资源](articles/assets/data.txt)
[保留锚点](#sec-0)
[恶意协议](javascript:alert(1))
<img src="data:image/svg+xml,bad" onerror="alert(1)">
<script>window.articleExecuted = true</script>
<iframe src="https://example.com/embed"></iframe>
<video src="/halo-notes/articles/assets/demo.mp4" poster="/halo-notes/articles/assets/demo.jpg" loop autoplay muted playsinline controls preload="metadata"></video>
<video src="javascript:alert(1)" poster="javascript:alert(2)"></video>
<div style="display:none" id="content">普通文本</div>
`;
  const metadata = {summary: '摘要 "quoted" <script>bad()</script> & 内容', cover: '/halo-notes/articles/assets/cover.jpg'};
  const page = renderArticle({template, markdown, metadata, file: 'articles/中文 & spaces.md', siteUrl: 'https://example.com/notes/'});
  const dom = new JSDOM(page.html, {url: 'https://example.com/notes/' + page.url});
  const doc = dom.window.document, content = doc.getElementById('content');
  check(content.dataset.rendered === 'true', 'static body is marked as complete');
  check(doc.title === '中文标题 / English title - Halo Notes', 'body h1 owns document title');
  check(doc.querySelector('meta[name="description"]').content === metadata.summary, 'metadata survives HTML escaping');
  check(doc.querySelector('meta[property="og:image"]').content === 'https://example.com/notes/articles/assets/cover.jpg', 'cover uses deployment base');
  check(doc.querySelector('link[rel="canonical"]').href === 'https://example.com/notes/read/%E4%B8%AD%E6%96%87%20%26%20spaces.html', 'canonical encodes filename');
  check(!content.querySelector('.bilingual-group, .bilingual-section, .bilingual-column'), 'bilingual wrappers are flattened into one column');
  check(content.querySelector('.heading-translation') === null, 'heading translations are dropped');
  check(content.querySelector('.source-details summary').textContent === '来源信息', 'source disclosure works without JS');
  check(content.textContent.includes('这是完整的中文段落，保留特殊字符 & 和 加粗内容。'), 'Chinese paragraph is preserved');
  check(content.textContent.includes('中文条目一') && content.textContent.includes('中文条目二'), 'Chinese list items are preserved');
  check(!content.textContent.includes('This is the complete English paragraph'), 'English paragraph is dropped');
  check(!content.textContent.includes('English entry one'), 'English list items are dropped');
  check(content.querySelector('h2').textContent === '一节', 'bilingual heading keeps its Chinese title');
  check(content.querySelector('pre code').textContent === 'const message = "<script> & 中文";\n', 'code is preserved literally');
  check(content.querySelector('img[alt="封面"]').getAttribute('src') === '../articles/assets/cover.jpg', 'Pages-root image becomes portable');
  const video = content.querySelector('video');
  check(video.getAttribute('src') === '../articles/assets/demo.mp4', 'Pages-root video becomes portable');
  check(video.getAttribute('poster') === '../articles/assets/demo.jpg', 'Pages-root poster becomes portable');
  check(['loop', 'autoplay', 'muted', 'playsinline', 'controls'].every(name => video.hasAttribute(name)), 'video playback attributes survive');
  check(video.getAttribute('preload') === 'metadata', 'video preload hint survives');
  check(content.querySelectorAll('video').length === 1, 'unsafe video URLs are removed');
  check([...content.querySelectorAll('a')].find(a => a.textContent === '相对资源').getAttribute('href') === '../articles/assets/data.txt', 'legacy-root relative links survive');
  check([...content.querySelectorAll('a')].find(a => a.textContent === '保留锚点').getAttribute('href') === '#sec-0', 'fragment remains article-local');
  check(!content.querySelector('script,iframe,[style],[onerror],[href^="javascript:"],[src^="data:"],[poster^="javascript:"]'), 'unsafe markup and URLs are removed');
  check(content.querySelector('#user-content-content'), 'article IDs cannot clobber reader controls');
  check([...doc.querySelectorAll('script[src]')].every(s => /\/reader\.js\?/.test(s.src)), 'static runtime needs only reader enhancement');
  check(!doc.getElementById('tocLinks') && !doc.getElementById('sideToc'), 'no directory is shipped');
  check(!doc.querySelector('.progress') && doc.getElementById('topbar'), 'reader ships no pinned progress line');
  check(content.querySelector('h2').id === 'sec-0' && content.querySelector('h3').id === 'sec-1', 'legacy section anchors remain stable');
  dom.window.close();

  const fallback = renderArticle({template, markdown: 'Only a paragraph without headings.', metadata: {title: 'Index title'}, file: 'fallback.md', siteUrl: 'http://localhost:8000/'});
  const fallbackDom = new JSDOM(fallback.html);
  check(fallbackDom.window.document.title === 'Index title - Halo Notes', 'index title is fallback');
  check(fallbackDom.window.document.querySelector('meta[name="description"]').content === 'Only a paragraph without headings.', 'description falls back to body');
  check(!fallbackDom.window.document.querySelector('meta[property="og:image"]'), 'no image metadata is fabricated');
  check(!fallbackDom.window.document.getElementById('sideToc'), 'heading-free article ships no directory at all');
  fallbackDom.window.close();
  check(fromArticlePage('/halo-notes/articles/a.png', 'http://localhost:8000/') === '../articles/a.png', 'root hosting keeps old Markdown images portable');
  check(fromArticlePage('https://example.com/a.png', 'http://localhost/') === 'https://example.com/a.png', 'external images unchanged');
  check(fromArticlePage('../outside.png', 'https://example.com/notes/') === '/outside.png', 'relative links outside the site retain their original destination');
  check(fromArticlePage('/outside.png', 'https://example.com/notes/') === '/outside.png', 'unrelated origin-root links retain their original destination');
  check(articleUrl('articles/100% #?.md') === 'read/100%25%20%23%3F.html', 'reserved filename characters are encoded');
  for (const invalid of ['../secret.md', 'articles/../../secret.md', 'articles/a/b.md', 'articles\\bad.md', 'articles/a\0.md']) {
    assert.throws(() => normalizeSource(invalid), /invalid article/); assertions++;
  }
  assert.throws(() => renderArticle({template, markdown: '', file: 'ok.md', siteUrl: 'javascript:bad'}), /site URL/); assertions++;

  // Real corpus: every published and retained historical Markdown gets a page.
  const output = path.join(temp, 'site');
  const built = buildSite({output});
  const sourceFiles = fs.readdirSync(path.join(ROOT, 'articles')).filter(name => name.endsWith('.md'));
  check(built.count === sourceFiles.length, 'all Markdown files, including historical files, are generated');
  const index = JSON.parse(fs.readFileSync(path.join(output, 'articles.json'), 'utf8'));
  check(index.every(item => item.url === built.manifest[normalizeSource(item.file)]), 'homepage index points to generated pages');
  const sourceIndex = JSON.parse(fs.readFileSync(path.join(ROOT, 'articles.json'), 'utf8'));
  for (const source of sourceIndex.filter(item => typeof item.cover === 'string')) {
    const generated = index.find(item => item.file === source.file);
    if (source.cover.startsWith('/halo-notes/')) {
      check(generated.cover === source.cover.slice('/halo-notes/'.length), 'legacy homepage cover is relative to the site root');
    } else if (/^(?:https?:)?\/\//.test(source.cover)) {
      check(generated.cover === source.cover, 'external homepage cover remains unchanged');
    } else {
      // A repo-relative cover must survive as-is AND resolve to a shipped file:
      // the catalog renders it directly, so a wrong path is a blank card.
      check(generated.cover === source.cover, 'repo-relative homepage cover is kept');
      check(fs.existsSync(path.join(output, source.cover)), 'repo-relative homepage cover is published');
    }
  }
  check(!['scripts', 'tests', 'docs', 'node_modules', '.git', 'package-lock.json', 'design'].some(name => fs.existsSync(path.join(output, name))), 'private and build inputs are not published');
  for (const [file, record] of Object.entries(built.build.articles)) {
    const html = fs.readFileSync(path.join(output, decodeURIComponent(record.url)), 'utf8');
    check(record.source_sha256 === digest(fs.readFileSync(path.join(ROOT, file))), file + ': source digest');
    check(record.html_sha256 === digest(html), file + ': output digest');
    check(html.includes('data-rendered="true"'), file + ': article delivered statically');
  }

  // A tiny fixture verifies deterministic replacement and protects arbitrary output.
  const fixture = path.join(temp, 'fixture'); fs.mkdirSync(fixture);
  for (const relative of ['index.html', 'reader.html', 'article.html', 'manifest.webmanifest', '.nojekyll', 'package-lock.json', 'scripts/build_site.cjs',
    'assets/article-content.js', 'assets/bilingual.js', 'assets/vendor/marked.js', 'assets/vendor/purify.js']) {
    fs.mkdirSync(path.dirname(path.join(fixture, relative)), {recursive: true});
    fs.copyFileSync(path.join(ROOT, relative), path.join(fixture, relative));
  }
  fs.mkdirSync(path.join(fixture, 'articles')); fs.mkdirSync(path.join(fixture, 'visuals'));
  fs.writeFileSync(path.join(fixture, 'articles/sample.md'), '# Sample\n\n## Section\n\nBody.\n');
  fs.writeFileSync(path.join(fixture, 'articles.json'), JSON.stringify([{file: 'articles/sample.md', title: 'Sample', summary: 'Summary', cover: '/halo-notes/articles/assets/cover.jpg'}]));
  const tiny = buildSite({root: fixture});
  const firstHtml = fs.readFileSync(path.join(tiny.output, 'read/sample.html'), 'utf8');
  const firstBuild = fs.readFileSync(path.join(tiny.output, 'article-build.json'), 'utf8');
  buildSite({root: fixture});
  check(fs.readFileSync(path.join(tiny.output, 'read/sample.html'), 'utf8') === firstHtml, 'article build is deterministic');
  check(fs.readFileSync(path.join(tiny.output, 'article-build.json'), 'utf8') === firstBuild, 'manifest is deterministic');
  buildSite({root: fixture, siteUrl: 'https://example.org/notes/'});
  const catalogCover = JSON.parse(fs.readFileSync(path.join(tiny.output, 'articles.json'), 'utf8'))[0].cover;
  check(new URL(catalogCover, 'https://example.org/notes/').href === 'https://example.org/notes/articles/assets/cover.jpg', 'catalog cover works under a custom prefix');
  check(new URL(catalogCover, 'http://localhost:8000/').href === 'http://localhost:8000/articles/assets/cover.jpg', 'catalog cover works in the documented local root preview');
  fs.writeFileSync(path.join(fixture, 'articles/sample.md'), '# Sample\n\nChanged.\n');
  buildSite({root: fixture});
  check(fs.readFileSync(path.join(tiny.output, 'read/sample.html'), 'utf8').includes('Changed.'), 'managed output can be rebuilt');
  assert.throws(() => buildSite({root: fixture, output: fixture}), /repository/); assertions++;
  assert.throws(() => buildSite({root: fixture, output: path.join(fixture, 'articles')}), /must be _site/); assertions++;
  const occupied = path.join(temp, 'occupied'); fs.mkdirSync(occupied); fs.writeFileSync(path.join(occupied, 'keep.txt'), 'user work');
  assert.throws(() => buildSite({root: fixture, output: occupied}), /refusing to replace/); assertions++;
  check(fs.readFileSync(path.join(occupied, 'keep.txt'), 'utf8') === 'user work', 'unmanaged output is untouched');
  fs.symlinkSync(occupied, path.join(temp, 'output-link'));
  assert.throws(() => buildSite({root: fixture, output: path.join(temp, 'output-link')}), /symlink/); assertions++;
  fs.symlinkSync(path.join(occupied, 'keep.txt'), path.join(fixture, 'assets/private.txt'));
  assert.throws(() => buildSite({root: fixture}), /symlink/); assertions++;
  check(fs.existsSync(path.join(tiny.output, OUTPUT_MARKER)), 'failed build preserves previous generated site');


  // Phase 2: image dimensions, <picture> WebP opt, SSR index.html, catalog-version.json, sw.js stamping, determinism
  {
    const mediaDir = path.join(temp, 'media-fixture');
    fs.mkdirSync(mediaDir, {recursive: true});
    // Minimal valid PNG (320x240)
    const pngBuf = Buffer.alloc(24);
    Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]).copy(pngBuf, 0);
    pngBuf.writeUInt32BE(320, 16); pngBuf.writeUInt32BE(240, 20);
    const pngPath = path.join(mediaDir, 'test.png');
    fs.writeFileSync(pngPath, pngBuf);
    assert.deepStrictEqual(readImageDimensions(pngPath), {width: 320, height: 240}); assertions++;

    // Minimal valid GIF89a (120x80)
    const gifBuf = Buffer.alloc(10);
    gifBuf.write('GIF89a', 0, 'ascii');
    gifBuf.writeUInt16LE(120, 6); gifBuf.writeUInt16LE(80, 8);
    const gifPath = path.join(mediaDir, 'test.gif');
    fs.writeFileSync(gifPath, gifBuf);
    assert.deepStrictEqual(readImageDimensions(gifPath), {width: 120, height: 80}); assertions++;

    // Minimal valid JPEG SOF0 (640x480)
    const jpgBuf = Buffer.from([0xff, 0xd8, 0xff, 0xc0, 0x00, 0x0b, 0x08, 0x01, 0xe0, 0x02, 0x80, 0x01, 0x01, 0x11, 0x00, 0xff, 0xd9]);
    const jpgPath = path.join(mediaDir, 'test.jpg');
    fs.writeFileSync(jpgPath, jpgBuf);
    assert.deepStrictEqual(readImageDimensions(jpgPath), {width: 640, height: 480}); assertions++;

    // Minimal valid WebP VP8X (800x600)
    const webpBuf = Buffer.alloc(30);
    webpBuf.write('RIFF', 0, 'ascii'); webpBuf.write('WEBP', 8, 'ascii'); webpBuf.write('VP8X', 12, 'ascii');
    webpBuf.writeUIntLE(799, 24, 3); webpBuf.writeUIntLE(599, 27, 3);
    const webpPath = path.join(mediaDir, 'test.webp');
    fs.writeFileSync(webpPath, webpBuf);
    assert.deepStrictEqual(readImageDimensions(webpPath), {width: 800, height: 600}); assertions++;
    check(readImageDimensions(path.join(mediaDir, 'missing.png')) === null, 'missing image returns null');

    // Fixture with local images, opt WebP, thumb WebP, and sw.js template
    const ssrFix = path.join(temp, 'ssr-fixture');
    fs.mkdirSync(ssrFix, {recursive: true});
    for (const relative of ['index.html', 'reader.html', 'article.html', 'manifest.webmanifest', '.nojekyll', 'package-lock.json', 'scripts/build_site.cjs',
      'assets/article-content.js', 'assets/bilingual.js', 'assets/vendor/marked.js', 'assets/vendor/purify.js']) {
      fs.mkdirSync(path.dirname(path.join(ssrFix, relative)), {recursive: true});
      fs.copyFileSync(path.join(ROOT, relative), path.join(ssrFix, relative));
    }
    fs.mkdirSync(path.join(ssrFix, 'articles/assets/demo'), {recursive: true});
    fs.mkdirSync(path.join(ssrFix, 'articles/opt/assets/demo'), {recursive: true});
    fs.mkdirSync(path.join(ssrFix, 'articles/thumbs/assets/demo'), {recursive: true});
    fs.writeFileSync(path.join(ssrFix, 'articles/assets/demo/hero.jpg'), jpgBuf);
    fs.writeFileSync(path.join(ssrFix, 'articles/assets/demo/second.png'), pngBuf);
    fs.writeFileSync(path.join(ssrFix, 'articles/opt/assets/demo/hero.webp'), webpBuf);
    fs.writeFileSync(path.join(ssrFix, 'articles/thumbs/assets/demo/hero.webp'), webpBuf);
    fs.writeFileSync(path.join(ssrFix, 'articles/first.md'), '# First Article\n\n![Hero](articles/assets/demo/hero.jpg)\n\n![Second](articles/assets/demo/second.png)\n\n![Third](articles/assets/demo/second.png)\n\n![Fourth](articles/assets/demo/second.png)\n');
    fs.writeFileSync(path.join(ssrFix, 'articles/older.md'), '# Older Article\n\nBody text.\n');
    fs.writeFileSync(path.join(ssrFix, 'articles.json'), JSON.stringify([
      {file: 'articles/older.md', title: 'Older Article', category: '技术', date: '2026-01-01', summary: 'Older'},
      {file: 'articles/first.md', title: 'First Article', category: '设计', published_at: '2026-12-15', date: '2026-12-14', summary: 'Newest', cover: 'articles/assets/demo/hero.jpg'}
    ]));
    fs.copyFileSync(path.join(ROOT, 'sw.js'), path.join(ssrFix, 'sw.js'));

    const run1 = buildSite({root: ssrFix});
    const out1 = run1.output;
    const firstPageHtml = fs.readFileSync(path.join(out1, 'read/first.html'), 'utf8');
    const firstDom = new JSDOM(firstPageHtml);
    const firstImgs = [...firstDom.window.document.querySelectorAll('#content img')];
    check(firstImgs.length === 4, 'all four inline images rendered');
    check(firstImgs[0].getAttribute('width') === '640' && firstImgs[0].getAttribute('height') === '480', 'first image has width/height');
    check(firstImgs[0].getAttribute('decoding') === 'async', 'first image has decoding=async');
    check(firstImgs[0].getAttribute('fetchpriority') === 'high' && !firstImgs[0].hasAttribute('loading'), 'first image has fetchpriority=high without loading=lazy');
    check(firstImgs[0].parentElement.tagName === 'PICTURE', 'first image wrapped in <picture> when opt WebP exists');
    check(firstImgs[0].parentElement.querySelector('source[type="image/webp"]')?.getAttribute('srcset') === '../articles/opt/assets/demo/hero.webp', 'picture source points to opt WebP');
    check(firstImgs[0].getAttribute('src') === '../articles/assets/demo/hero.jpg', 'img src stays original fallback');
    check(firstImgs[1].getAttribute('width') === '320' && firstImgs[1].getAttribute('height') === '240', 'second image has width/height');
    check(!firstImgs[1].hasAttribute('loading') && !firstImgs[2].hasAttribute('loading'), 'top-3 images omit loading=lazy');
    check(firstImgs[3].getAttribute('loading') === 'lazy', 'fourth image (idx >= 3) has loading=lazy');
    check(firstImgs[1].parentElement.tagName !== 'PICTURE', 'second image without opt WebP is not wrapped in <picture>');
    firstDom.window.close();

    // Check catalog-version.json & enriched articles.json
    const catVer = JSON.parse(fs.readFileSync(path.join(out1, 'catalog-version.json'), 'utf8'));
    const artJsonRaw = fs.readFileSync(path.join(out1, 'articles.json'), 'utf8');
    check(catVer.v === digest(artJsonRaw).slice(0, 16) && catVer.count === 2, 'catalog-version.json matches articles.json sha256 and count');
    const artList = JSON.parse(artJsonRaw);
    const enrichedFirst = artList.find(a => a.file === 'articles/first.md');
    check(enrichedFirst.cover === 'articles/assets/demo/hero.jpg', 'cover stays repo-relative original');
    check(enrichedFirst.thumb === 'articles/thumbs/assets/demo/hero.webp' && enrichedFirst.tw === 800 && enrichedFirst.th === 600, 'thumb and tw/th populated');

    // Check SSR index.html
    const ssrIndexHtml1 = fs.readFileSync(path.join(out1, 'index.html'), 'utf8');
    const idxDom = new JSDOM(ssrIndexHtml1);
    const idxDoc = idxDom.window.document;
    const bootEl = idxDoc.getElementById('halo-boot');
    check(bootEl && bootEl.dataset.version === catVer.v, '#halo-boot present with catalog version');
    const bootData = JSON.parse(bootEl.textContent);
    check(bootData.length === 2 && bootData[0].file === 'articles/first.md', '#halo-boot sorted newest first');
    check(idxDoc.querySelector('#main article.lead') && idxDoc.querySelectorAll('#main article.story').length === 1, '#main pre-rendered .lead and .story cards');
    check(idxDoc.querySelector('#stage-content')?.dataset.ssrFile === 'articles/first.md', '#stage-content has data-ssr-file for newest article');
    check(idxDoc.querySelector('.home-shell')?.dataset.hasArticle === 'true', '.home-shell has data-has-article=true');
    check(idxDoc.querySelector('#stage-content img')?.getAttribute('src') === './articles/assets/demo/hero.jpg', '#stage-content rewrote ../ URLs to ./');
    check(idxDoc.querySelector('#stage-content source[type="image/webp"]')?.getAttribute('srcset') === './articles/opt/assets/demo/hero.webp', '#stage-content rewrote source[srcset] to ./');
    check(idxDoc.querySelector('link[rel="preload"][as="fetch"][href="./articles.json"]'), 'preload articles.json injected');
    check(idxDoc.querySelector('link[rel="preload"][as="image"][fetchpriority="high"]'), 'preload hero image injected');
    idxDom.window.close();

    // Check deterministic sw.js stamping
    const sw1 = fs.readFileSync(path.join(out1, 'sw.js'), 'utf8');
    check(!sw1.includes('__HALO_BUILD_HASH__') && !sw1.includes('__HALO_PRECACHE__'), 'sw.js placeholders replaced');
    check(sw1.includes('./index.html') && sw1.includes('./assets/home.js?v='), 'sw.js precache includes index and versioned assets');
    check(sw1.includes('halo-pages-v3'), 'sw.js uses stable halo-pages-v3 cache name');
    check(sw1.includes('ignoreVary: true'), 'sw.js uses ignoreVary: true for Safari Vary compatibility');
    check(sw1.includes('MAX_MEDIA_ENTRIES = 500') && sw1.includes('articles\\/(?:thumbs|opt|assets)|visuals'), 'sw.js caches local articles/assets and visuals images with 500 cap');

    // Second run determinism
    buildSite({root: ssrFix});
    check(fs.readFileSync(path.join(out1, 'index.html'), 'utf8') === ssrIndexHtml1, 'SSR index.html is deterministic');
    check(fs.readFileSync(path.join(out1, 'sw.js'), 'utf8') === sw1, 'stamped sw.js is deterministic');
    check(fs.readFileSync(path.join(out1, 'catalog-version.json'), 'utf8') === JSON.stringify(catVer) + '\n', 'catalog-version.json is deterministic');
  }

  console.log(`Static delivery checks passed: ${assertions} assertions, ${built.count} articles.`);
} finally { fs.rmSync(temp, {recursive: true, force: true}); }
