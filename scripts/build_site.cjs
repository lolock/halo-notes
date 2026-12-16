#!/usr/bin/env node
/* Build complete article documents with no network access or script execution. */
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const {JSDOM} = require('jsdom');
const marked = require('../assets/vendor/marked.js');
const createPurify = require('../assets/vendor/purify.js');
const bilingual = require('../assets/bilingual.js');
const article = require('../assets/article-content.js');

const ROOT = path.resolve(__dirname, '..');
const DEFAULT_SITE_URL = 'https://lolock.github.io/halo-notes/';
const OUTPUT_MARKER = '.halo-static-output';
const MARKER_CONTENT = 'Halo Notes generated site v1\n';
const PUBLIC_FILES = ['index.html', 'reader.html', 'article.html', 'manifest.webmanifest', '.nojekyll'];
const PUBLIC_DIRS = ['articles', 'assets', 'visuals', 'card'];
const RENDER_INPUTS = ['scripts/build_site.cjs', 'package-lock.json', 'reader.html', 'assets/article-content.js',
  'assets/bilingual.js', 'assets/vendor/marked.js', 'assets/vendor/purify.js'];
const sha256 = value => crypto.createHash('sha256').update(value).digest('hex');
const encodedPath = value => value.split('/').map(encodeURIComponent).join('/');
const escHtml = s => String(s || '').replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
const dimCache = new Map();

function decodeRelPath(rel) {
  try {
    return rel.split('/').map(decodeURIComponent).join('/');
  } catch {
    return rel;
  }
}

function mediaSubWebp(rel) {
  const sub = rel.startsWith('articles/') ? rel.slice('articles/'.length) : rel;
  return sub.replace(/\.[^./]+$/, '.webp');
}

function thumbCandidate(rel) {
  return 'articles/thumbs/' + mediaSubWebp(rel);
}

function optCandidate(rel) {
  return 'articles/opt/' + mediaSubWebp(rel);
}

function resolveLocalFile(root, rel) {
  if (!rel || /^(?:[a-z][a-z\d+.-]*:|\/\/|\/)/i.test(rel)) return null;
  const clean = decodeRelPath(rel.split(/[?#]/)[0]);
  if (!clean || clean.includes('..') || clean.includes('\0')) return null;
  const realRoot = path.resolve(root);
  const abs = path.resolve(realRoot, clean);
  if (!abs.startsWith(realRoot + path.sep)) return null;
  try {
    if (!fs.existsSync(abs) || !fs.statSync(abs).isFile()) return null;
    return {abs, rel: clean};
  } catch {
    return null;
  }
}

function parseImageDimensions(buf) {
  if (!buf || buf.length < 10) return null;
  // PNG IHDR
  if (buf.length >= 24 && buf[0] === 0x89 && buf[1] === 0x50 && buf[2] === 0x4e && buf[3] === 0x47
    && buf[4] === 0x0d && buf[5] === 0x0a && buf[6] === 0x1a && buf[7] === 0x0a) {
    const width = buf.readUInt32BE(16);
    const height = buf.readUInt32BE(20);
    return width > 0 && height > 0 ? {width, height} : null;
  }
  // GIF87a / GIF89a
  if (buf.length >= 10) {
    const sig = buf.toString('ascii', 0, 6);
    if (sig === 'GIF87a' || sig === 'GIF89a') {
      const width = buf.readUInt16LE(6);
      const height = buf.readUInt16LE(8);
      return width > 0 && height > 0 ? {width, height} : null;
    }
  }
  // WebP (RIFF....WEBP)
  if (buf.length >= 30 && buf.toString('ascii', 0, 4) === 'RIFF' && buf.toString('ascii', 8, 12) === 'WEBP') {
    const chunk = buf.toString('ascii', 12, 16);
    if (chunk === 'VP8 ' && buf[23] === 0x9d && buf[24] === 0x01 && buf[25] === 0x2a) {
      const width = buf.readUInt16LE(26) & 0x3fff;
      const height = buf.readUInt16LE(28) & 0x3fff;
      return width > 0 && height > 0 ? {width, height} : null;
    }
    if (chunk === 'VP8L' && buf[20] === 0x2f) {
      const bits = buf.readUInt32LE(21);
      const width = (bits & 0x3fff) + 1;
      const height = ((bits >> 14) & 0x3fff) + 1;
      return width > 0 && height > 0 ? {width, height} : null;
    }
    if (chunk === 'VP8X') {
      const width = buf.readUIntLE(24, 3) + 1;
      const height = buf.readUIntLE(27, 3) + 1;
      return width > 0 && height > 0 ? {width, height} : null;
    }
  }
  // JPEG SOF0 / SOF1 / SOF2
  if (buf.length >= 4 && buf[0] === 0xff && buf[1] === 0xd8) {
    let offset = 2;
    while (offset + 4 < buf.length) {
      if (buf[offset] !== 0xff) break;
      while (offset < buf.length && buf[offset] === 0xff) offset++;
      if (offset >= buf.length) break;
      const marker = buf[offset++];
      if (marker === 0xd9 || marker === 0xda) break;
      if ((marker >= 0xd0 && marker <= 0xd8) || marker === 0x01) continue;
      if (offset + 2 > buf.length) break;
      const len = buf.readUInt16BE(offset);
      if (len < 2 || offset + len > buf.length) break;
      if (marker === 0xc0 || marker === 0xc1 || marker === 0xc2) {
        if (offset + 7 <= buf.length) {
          const height = buf.readUInt16BE(offset + 3);
          const width = buf.readUInt16BE(offset + 5);
          return width > 0 && height > 0 ? {width, height} : null;
        }
        break;
      }
      offset += len;
    }
  }
  return null;
}

function readImageDimensions(absPath) {
  if (!absPath || typeof absPath !== 'string') return null;
  if (dimCache.has(absPath)) return dimCache.get(absPath);
  let dims = null;
  try {
    const buf = fs.readFileSync(absPath);
    dims = parseImageDimensions(buf);
  } catch {
    dims = null;
  }
  dimCache.set(absPath, dims);
  return dims;
}

function normalizeSiteUrl(value) {
  const url = new URL(value);
  if (!['http:', 'https:'].includes(url.protocol) || url.username || url.password || url.search || url.hash) {
    throw new Error('site URL must be an HTTP(S) base URL without credentials, query or fragment');
  }
  if (!url.pathname.endsWith('/')) url.pathname += '/';
  return url.href;
}

function normalizeSource(value) {
  if (typeof value !== 'string') throw new Error('article file must be a string');
  const file = value.startsWith('articles/') ? value : 'articles/' + value;
  if (!/^articles\/[^/\\\x00-\x1f]+\.md$/.test(file) || file.includes('..')) throw new Error('invalid article file: ' + value);
  return file;
}

function articleUrl(file) {
  return encodedPath('read/' + path.posix.basename(normalizeSource(file), '.md') + '.html');
}

// Markdown paths historically resolve at the reader shell, in the site root.
// Keep that meaning while allowing a generated site at / or a Pages prefix.
function fromArticlePage(value, siteUrl) {
  if (!value || value.startsWith('#') || /^(?:[a-z][a-z\d+.-]*:|\/\/)/i.test(value)) return value;
  let local = value;
  const base = new URL(siteUrl);
  const prefixes = [...new Set([base.pathname, new URL(DEFAULT_SITE_URL).pathname])]
    .filter(prefix => prefix !== '/').sort((a, b) => b.length - a.length);
  const prefix = prefixes.find(candidate => local.startsWith(candidate));
  if (prefix) local = local.slice(prefix.length);
  const url = new URL(local, base);
  if (url.origin !== base.origin) return url.href;
  if (!url.pathname.startsWith(base.pathname)) return url.pathname + url.search + url.hash;
  return '../' + url.pathname.slice(base.pathname.length) + url.search + url.hash;
}

function descriptionFor(el, metadata) {
  if (typeof metadata.summary === 'string' && metadata.summary.trim()) return metadata.summary.trim();
  const paragraphs = [...el.querySelectorAll('p')].filter(node => !node.closest('.source-details'));
  const text = paragraphs.map(node => node.textContent).join(' ').replace(/\s+/g, ' ').trim()
    || el.textContent.replace(/\s+/g, ' ').trim();
  return Array.from(text).slice(0, 180).join('');
}

function renderArticle({template, markdown, metadata = {}, file, siteUrl = DEFAULT_SITE_URL, root = ROOT}) {
  siteUrl = normalizeSiteUrl(siteUrl);
  file = normalizeSource(file);
  root = path.resolve(root);
  // JSDOM defaults deliberately do not run scripts or fetch resources.
  const dom = new JSDOM(template, {url: new URL('reader.html', siteUrl).href});
  try {
    const doc = dom.window.document;
    const el = doc.getElementById('content');
    if (!el) throw new Error('reader template is missing the content element');
    const reading = article.render(el, markdown, {marked, purify: createPurify(dom.window), bilingual});
    el.dataset.rendered = 'true';
    const title = reading.title || metadata.title || path.posix.basename(file, '.md');
    const description = descriptionFor(el, metadata);
    const url = articleUrl(file), canonical = new URL(url, siteUrl).href;
    doc.title = title + ' - Halo Notes';

    // Only the shared reader enhancement runs on generated articles.
    for (const script of doc.querySelectorAll('script[src]')) {
      if (!/\/reader\.js(?:\?|$)/.test(script.getAttribute('src'))) script.remove();
    }
    doc.querySelectorAll('[href],[src],[poster]').forEach(node => {
      for (const key of ['href', 'src', 'poster']) {
        if (node.hasAttribute(key)) node.setAttribute(key, fromArticlePage(node.getAttribute(key), siteUrl));
      }
    });

    // Enhance images inside #content: dimensions, decoding, priority/lazy, inline WebP <picture>
    const imgs = [...el.querySelectorAll('img')];
    imgs.forEach((img, idx) => {
      img.setAttribute('decoding', 'async');
      if (idx === 0) {
        img.setAttribute('fetchpriority', 'high');
        img.removeAttribute('loading');
      } else if (idx < 3) {
        img.removeAttribute('loading');
      } else {
        img.setAttribute('loading', 'lazy');
      }
      const rawSrc = img.getAttribute('src') || '';
      if (rawSrc.startsWith('../')) {
        const local = resolveLocalFile(root, rawSrc.slice(3));
        if (local) {
          const dims = readImageDimensions(local.abs);
          if (dims) {
            img.setAttribute('width', String(dims.width));
            img.setAttribute('height', String(dims.height));
          }
          const optRel = optCandidate(local.rel);
          if (fs.existsSync(path.join(root, optRel)) && img.parentElement && img.parentElement.tagName !== 'PICTURE') {
            const picture = doc.createElement('picture');
            const source = doc.createElement('source');
            source.setAttribute('type', 'image/webp');
            source.setAttribute('srcset', fromArticlePage(optRel, siteUrl));
            img.parentElement.insertBefore(picture, img);
            picture.append(source, img);
          }
        }
      }
    });

    doc.querySelectorAll('meta[name="description"],meta[property^="og:"],link[rel="canonical"]').forEach(node => node.remove());
    const canonicalLink = doc.createElement('link'); canonicalLink.rel = 'canonical'; canonicalLink.href = canonical;
    doc.head.append(canonicalLink);
    const meta = (key, content, property = false) => {
      const node = doc.createElement('meta');
      node.setAttribute(property ? 'property' : 'name', key); node.content = content; doc.head.append(node);
    };
    meta('description', description);
    for (const [key, value] of Object.entries({title, description, url: canonical, type: 'article', site_name: 'Halo Notes'})) meta('og:' + key, value, true);
    if (typeof metadata.cover === 'string' && metadata.cover.trim()) {
      const cover = fromArticlePage(metadata.cover.trim(), siteUrl);
      const absolute = new URL(cover, canonical);
      if (['http:', 'https:'].includes(absolute.protocol)) meta('og:image', absolute.href, true);
    }
    return {html: dom.serialize() + '\n', url, title, description, contentHtml: el.innerHTML};
  } finally { dom.window.close(); }
}

function ssrMediaHref(value) {
  if (!value || typeof value !== 'string') return '';
  if (/^(?:https?:|\/\/)/i.test(value)) return value;
  return './' + encodedPath(decodeRelPath(value.replace(/^\.\//, '')));
}

function ssrArticleHref(a) {
  const file = String(a.file || '').replace(/^articles\//, '');
  const generated = 'read/' + encodeURIComponent(file.replace(/\.md$/, '')) + '.html';
  return a.url === generated ? './' + generated : './reader.html?file=' + encodeURIComponent(a.file);
}

function rewriteStageUrls(container) {
  const rewriteVal = raw => (raw && raw.startsWith('../') ? './' + raw.slice(3) : raw);
  container.querySelectorAll('img[src]').forEach(el => {
    const v = el.getAttribute('src');
    if (v && v.startsWith('../')) el.setAttribute('src', rewriteVal(v));
  });
  container.querySelectorAll('source[srcset]').forEach(el => {
    const v = el.getAttribute('srcset');
    if (v && v.startsWith('../')) el.setAttribute('srcset', rewriteVal(v));
  });
  container.querySelectorAll('a[href]').forEach(el => {
    const v = el.getAttribute('href');
    if (v && v.startsWith('../')) el.setAttribute('href', rewriteVal(v));
  });
  container.querySelectorAll('video[src]').forEach(el => {
    const v = el.getAttribute('src');
    if (v && v.startsWith('../')) el.setAttribute('src', rewriteVal(v));
  });
  container.querySelectorAll('video[poster]').forEach(el => {
    const v = el.getAttribute('poster');
    if (v && v.startsWith('../')) el.setAttribute('poster', rewriteVal(v));
  });
}

function renderSsrIndex({indexHtml, sortedIndex, contentHtmlByFile, catalogVersion, siteUrl}) {
  const dom = new JSDOM(indexHtml, {url: new URL('index.html', siteUrl).href});
  try {
    const doc = dom.window.document;
    // Preload articles.json
    const fetchPreload = doc.createElement('link');
    fetchPreload.setAttribute('rel', 'preload');
    fetchPreload.setAttribute('as', 'fetch');
    fetchPreload.setAttribute('href', './articles.json');
    fetchPreload.setAttribute('crossorigin', '');
    doc.head.append(fetchPreload);

    const shownDate = a => a.published_at || a.date || '';
    const homeTitle = a => escHtml(String(a.title || '').split(' / ')[0]);
    const metaHtml = a => '<div class="eyebrow"><span>' + escHtml(a.category || '未分类') + '</span><time>' + escHtml(shownDate(a)) + '</time></div>';
    const figureHtml = (a, lead) => {
      const media = a.thumb || a.cover;
      if (!media) return '';
      const href = ssrMediaHref(media);
      if (!href) return '';
      const dims = (a.tw && a.th) ? ' width="' + a.tw + '" height="' + a.th + '"' : '';
      const prio = lead ? ' fetchpriority="high"' : ' loading="lazy"';
      return '<figure class="' + (lead ? 'lead-media' : 'thumb') + '">'
        + '<a href="' + escHtml(ssrArticleHref(a)) + '" aria-label="' + homeTitle(a) + '" tabindex="-1">'
        + '<img src="' + escHtml(href) + '" alt=""' + dims + ' decoding="async"' + prio + '></a></figure>';
    };

    if (sortedIndex.length > 0) {
      const first = sortedIndex[0];
      const firstMedia = first.thumb || first.cover || '';
      if (firstMedia) {
        const imgPreload = doc.createElement('link');
        imgPreload.setAttribute('rel', 'preload');
        imgPreload.setAttribute('as', 'image');
        imgPreload.setAttribute('href', ssrMediaHref(firstMedia));
        imgPreload.setAttribute('fetchpriority', 'high');
        doc.head.append(imgPreload);
      }

      // Populate #topics
      const topicsEl = doc.getElementById('topics');
      if (topicsEl) {
        const categories = ['全部', ...new Set(sortedIndex.map(a => a.category || '未分类'))];
        topicsEl.replaceChildren();
        for (const c of categories) {
          const b = doc.createElement('button');
          b.dataset.cat = c;
          b.textContent = c;
          b.setAttribute('aria-pressed', String(c === '全部'));
          topicsEl.append(b);
        }
      }

      // Populate #main with first 24 articles
      const mainEl = doc.getElementById('main');
      if (mainEl) {
        const batch = sortedIndex.slice(0, 24);
        const lead = batch[0];
        const rest = batch.slice(1);
        mainEl.innerHTML = '<article class="lead">'
          + figureHtml(lead, true)
          + '<div class="lead-copy">' + metaHtml(lead)
          + '<h1><a class="story-title" href="' + escHtml(ssrArticleHref(lead)) + '">' + homeTitle(lead) + '</a></h1>'
          + '<p class="deck">' + escHtml(lead.summary) + '</p></div></article>'
          + '<section class="feed" aria-label="更多文章">'
          + rest.map(a => '<article class="story">'
            + '<div class="story-main"><div class="story-copy">' + metaHtml(a)
            + '<h2><a class="story-title" href="' + escHtml(ssrArticleHref(a)) + '">' + homeTitle(a) + '</a></h2>'
            + '<p class="deck">' + escHtml(a.summary) + '</p></div>'
            + figureHtml(a, false) + '</div></article>').join('')
          + '</section>';
      }

      // Populate #stage-content with #1 newest article
      const stageContent = doc.getElementById('stage-content');
      const homeShell = doc.querySelector('.home-shell');
      const firstFile = normalizeSource(first.file);
      const firstContent = contentHtmlByFile.get(firstFile);
      if (stageContent && typeof firstContent === 'string') {
        stageContent.innerHTML = firstContent;
        rewriteStageUrls(stageContent);
        stageContent.dataset.ssrFile = first.file;
        if (homeShell) homeShell.dataset.hasArticle = 'true';
      }
    }

    // Embed #halo-boot right before home.js
    const bootScript = doc.createElement('script');
    bootScript.id = 'halo-boot';
    bootScript.type = 'application/json';
    bootScript.dataset.version = catalogVersion;
    bootScript.textContent = JSON.stringify(sortedIndex.slice(0, 30)).replace(/</g, '\\u003c');
    const homeScript = [...doc.querySelectorAll('script[src]')].find(s => /home\.js(?:\?|$)/.test(s.getAttribute('src') || ''));
    if (homeScript && homeScript.parentNode) homeScript.parentNode.insertBefore(bootScript, homeScript);
    else doc.body.append(bootScript);

    return dom.serialize() + '\n';
  } finally {
    dom.window.close();
  }
}

function collectVersionedAssets(root) {
  const assets = new Set();
  for (const htmlFile of ['index.html', 'reader.html']) {
    const abs = path.join(root, htmlFile);
    if (!fs.existsSync(abs)) continue;
    const text = fs.readFileSync(abs, 'utf8');
    const re = /(?:\.\/)?(assets\/[^"'\s]+\.(?:css|js)\?v=[^"'\s]+)/g;
    let match;
    while ((match = re.exec(text)) !== null) {
      assets.add('./' + match[1]);
    }
  }
  return [...assets].sort();
}

function copyPublic(source, target) {
  const stat = fs.lstatSync(source);
  if (stat.isSymbolicLink()) throw new Error('public source must not be a symlink: ' + source);
  if (stat.isDirectory()) {
    fs.mkdirSync(target, {recursive: true});
    for (const name of fs.readdirSync(source).sort()) {
      if (!name.startsWith('.')) copyPublic(path.join(source, name), path.join(target, name));
    }
  } else if (stat.isFile()) fs.copyFileSync(source, target);
  else throw new Error('public source must be a regular file: ' + source);
}

function realCandidate(value) {
  let parent = value;
  const tail = [];
  while (!fs.existsSync(parent)) { tail.unshift(path.basename(parent)); parent = path.dirname(parent); }
  return path.join(fs.realpathSync(parent), ...tail);
}

function checkOutput(root, output) {
  if (fs.existsSync(output) && fs.lstatSync(output).isSymbolicLink()) throw new Error('output must not be a symlink');
  const realRoot = fs.realpathSync(root), realOutput = realCandidate(output);
  if (realOutput === realRoot || realRoot.startsWith(realOutput + path.sep) || realOutput === path.parse(realOutput).root) {
    throw new Error('output must not replace the repository or its parents');
  }
  if (realOutput.startsWith(realRoot + path.sep) && realOutput !== path.join(realRoot, '_site')) {
    throw new Error('inside the repository, generated output must be _site');
  }
  if (fs.existsSync(output)) {
    if (!fs.statSync(output).isDirectory()) throw new Error('output must be a directory');
    if (fs.readdirSync(output).length && (!fs.existsSync(path.join(output, OUTPUT_MARKER))
      || fs.readFileSync(path.join(output, OUTPUT_MARKER), 'utf8') !== MARKER_CONTENT)) {
      throw new Error('refusing to replace nonempty output without the Halo generated-site marker');
    }
  }
}

function buildSite({root = ROOT, output = path.join(root, '_site'), siteUrl = DEFAULT_SITE_URL} = {}) {
  root = path.resolve(root); output = path.resolve(output); siteUrl = normalizeSiteUrl(siteUrl);
  checkOutput(root, output);
  dimCache.clear();
  if (!fs.lstatSync(path.join(root, 'articles.json')).isFile()) throw new Error('articles.json must be a regular file');
  const index = JSON.parse(fs.readFileSync(path.join(root, 'articles.json'), 'utf8'));
  if (!Array.isArray(index)) throw new Error('articles.json must be an array');
  const byFile = new Map();
  for (const metadata of index) {
    const file = normalizeSource(metadata.file);
    if (byFile.has(file)) throw new Error('duplicate article file: ' + file);
    byFile.set(file, metadata);
  }
  const files = fs.readdirSync(path.join(root, 'articles')).filter(name => name.endsWith('.md')).sort()
    .map(name => normalizeSource('articles/' + name));
  for (const file of byFile.keys()) if (!files.includes(file)) throw new Error('missing Markdown: ' + file);
  const template = fs.readFileSync(path.join(root, 'reader.html'), 'utf8');
  const manifest = Object.create(null);
  const contentHtmlByFile = new Map();
  const rendererHash = crypto.createHash('sha256');
  for (const input of RENDER_INPUTS) rendererHash.update(input + '\0').update(fs.readFileSync(path.join(root, input))).update('\0');
  const build = {version: 1, site_url: siteUrl, renderer_sha256: rendererHash.digest('hex'), articles: Object.create(null)};
  fs.mkdirSync(path.dirname(output), {recursive: true});
  const staging = fs.mkdtempSync(path.join(path.dirname(output), '.halo-site-build-'));
  try {
    for (const file of PUBLIC_FILES) copyPublic(path.join(root, file), path.join(staging, file));
    for (const dir of PUBLIC_DIRS) {
      const source = path.join(root, dir);
      // card/ is optional: intro cards appear only for articles that generated one.
      if (fs.existsSync(source)) copyPublic(source, path.join(staging, dir));
    }
    fs.mkdirSync(path.join(staging, 'read'));
    for (const file of files) {
      const markdown = fs.readFileSync(path.join(root, file), 'utf8');
      const page = renderArticle({template, markdown, metadata: byFile.get(file), file, siteUrl, root});
      fs.writeFileSync(path.join(staging, 'read', path.posix.basename(file, '.md') + '.html'), page.html);
      manifest[file] = page.url;
      contentHtmlByFile.set(file, page.contentHtml);
      build.articles[file] = {url: page.url, source_sha256: sha256(markdown), html_sha256: sha256(page.html)};
    }

    const publishedIndex = index.map(metadata => {
      const published = {...metadata, url: manifest[normalizeSource(metadata.file)]};
      // The catalog is served at the site root, unlike articles in read/.
      // Normalize legacy Pages-prefixed covers for root and custom-prefix hosts.
      if (typeof metadata.cover === 'string') published.cover = fromArticlePage(metadata.cover, siteUrl).replace(/^\.\.\//, '');
      if (typeof published.cover === 'string' && published.cover && !/^(?:[a-z][a-z\d+.-]*:|\/\/|\/)/i.test(published.cover)) {
        const decodedCover = decodeRelPath(published.cover.split(/[?#]/)[0]);
        const tRel = thumbCandidate(decodedCover);
        const tAbs = path.join(root, tRel);
        if (fs.existsSync(tAbs) && fs.statSync(tAbs).isFile()) {
          published.thumb = tRel;
          const dims = readImageDimensions(tAbs);
          if (dims) { published.tw = dims.width; published.th = dims.height; }
        } else {
          const localCover = resolveLocalFile(root, published.cover);
          if (localCover) {
            const dims = readImageDimensions(localCover.abs);
            if (dims) { published.tw = dims.width; published.th = dims.height; }
          }
        }
      }
      return published;
    });

    const articlesJsonText = JSON.stringify(publishedIndex) + '\n';
    fs.writeFileSync(path.join(staging, 'articles.json'), articlesJsonText);
    fs.writeFileSync(path.join(staging, 'static-articles.json'), JSON.stringify(manifest) + '\n');
    fs.writeFileSync(path.join(staging, 'article-build.json'), JSON.stringify(build, null, 2) + '\n');

    const catalogVersion = sha256(articlesJsonText).slice(0, 16);
    fs.writeFileSync(path.join(staging, 'catalog-version.json'), JSON.stringify({v: catalogVersion, count: publishedIndex.length}) + '\n');

    // Build-time SSR of _site/index.html
    const shownDate = a => a.published_at || a.date || '';
    const sortedIndex = publishedIndex
      .map((a, idx) => ({a, idx}))
      .sort((x, y) => {
        const cmp = shownDate(y.a).localeCompare(shownDate(x.a));
        return cmp !== 0 ? cmp : x.idx - y.idx;
      })
      .map(x => x.a);
    const indexHtml = fs.readFileSync(path.join(staging, 'index.html'), 'utf8');
    const ssrIndex = renderSsrIndex({indexHtml, sortedIndex, contentHtmlByFile, catalogVersion, siteUrl});
    fs.writeFileSync(path.join(staging, 'index.html'), ssrIndex);

    // Deterministic Service Worker stamping
    const swPath = path.join(root, 'sw.js');
    if (fs.existsSync(swPath) && fs.statSync(swPath).isFile()) {
      const swTemplate = fs.readFileSync(swPath, 'utf8');
      const assetList = collectVersionedAssets(root);
      const buildHash = sha256(swTemplate + assetList.join(',')).slice(0, 12);
      const precache = ['./', './index.html', './manifest.webmanifest', './assets/icon-192.png', ...assetList];
      const stampedSw = swTemplate
        .replace(/__HALO_BUILD_HASH__/g, buildHash)
        .replace(/['"]__HALO_PRECACHE__['"]/g, JSON.stringify(precache));
      fs.writeFileSync(path.join(staging, 'sw.js'), stampedSw);
    }

    fs.writeFileSync(path.join(staging, OUTPUT_MARKER), MARKER_CONTENT);
    // Recheck immediately before replacing a previously generated build.
    checkOutput(root, output);
    if (fs.existsSync(output)) fs.rmSync(output, {recursive: true});
    fs.renameSync(staging, output);
    return {output, count: files.length, indexed: index.length, manifest, build};
  } finally {
    if (fs.existsSync(staging)) fs.rmSync(staging, {recursive: true});
  }
}

if (require.main === module) {
  const options = {};
  try {
    for (let i = 2; i < process.argv.length; i++) {
      const flag = process.argv[i], value = process.argv[++i];
      if (!value || !['--output', '--site-url'].includes(flag)) throw new Error('usage: node scripts/build_site.cjs [--output PATH] [--site-url URL]');
      options[flag === '--output' ? 'output' : 'siteUrl'] = value;
    }
    const result = buildSite(options);
    console.log(`Built ${result.count} complete articles (${result.indexed} indexed) in ${result.output}`);
  } catch (error) { console.error('Static build failed: ' + error.message); process.exitCode = 1; }
}

module.exports = {buildSite, renderArticle, readImageDimensions, normalizeSource, articleUrl, fromArticlePage, DEFAULT_SITE_URL, OUTPUT_MARKER};
