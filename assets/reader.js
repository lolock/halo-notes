/* Reading surface: theme, saved reading position, deep-link alignment and the
   legacy Markdown fallback. No directory, no progress line, no pinned bar —
   nothing follows the reader. */
(() => {
  const el = document.getElementById('content');
  if (!el) return;
  const toggle = document.getElementById('themeToggle');
  // Resolving from this shared asset also works under a Pages project prefix.
  const siteRoot = new URL('../', document.currentScript.src);

  // We restore our own saved position; Safari's built-in restoration only
  // covers history navigation and would otherwise fight it.
  try { history.scrollRestoration = 'manual'; } catch {}

  /* ---------- reading position ---------- */
  const positionKey = (() => {
    const file = new URLSearchParams(location.search).get('file');
    let slug = file ? file.replace(/^articles\//, '').replace(/\.md$/, '') : '';
    if (!slug) {
      const match = location.pathname.match(/\/read\/([^/]+)\.html$/);
      if (match) {
        try { slug = decodeURIComponent(match[1]); } catch { slug = match[1]; }
      }
    }
    return slug ? 'halo_pos:' + slug : null;
  })();
  function readPosition() {
    if (!positionKey) return null;
    try { return JSON.parse(localStorage.getItem(positionKey) || 'null'); } catch { return null; }
  }
  function savePosition() {
    if (!positionKey) return;
    const doc = document.documentElement;
    const max = doc.scrollHeight - window.innerHeight;
    if (max <= 0) return;
    const y = Math.max(0, Math.min(max, window.scrollY));
    try {
      localStorage.setItem(positionKey, JSON.stringify({
        y, tp: y / max, bp: (y + window.innerHeight) / doc.scrollHeight,
        w: window.innerWidth, t: Date.now()
      }));
    } catch {}
  }
  // Pixels are exact on the same width; the ratio keeps the place when the
  // viewport changed (rotation, another device). bp >= 98% means finished.
  function positionTarget(position) {
    if (!position || typeof position !== 'object') return null;
    const doc = document.documentElement;
    const max = doc.scrollHeight - window.innerHeight;
    if (max <= 0) return null;
    if (Number(position.bp) >= 0.98) return 0;
    const saved = Number(position.w) === window.innerWidth ? Number(position.y) : Number(position.tp) * max;
    return Number.isFinite(saved) ? Math.max(0, Math.min(max, saved)) : null;
  }
  // Read before any listener could overwrite it.
  const savedPosition = readPosition();

  let saveTimer = 0;
  function scheduleSave() {
    if (saveTimer) return;
    saveTimer = setTimeout(() => { saveTimer = 0; savePosition(); }, 1000);
  }
  window.addEventListener('scroll', scheduleSave, {passive: true});
  window.addEventListener('pagehide', savePosition);
  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'hidden') savePosition();
  });

  /* ---------- theme ---------- */
  function themeLabel() {
    const dark = document.documentElement.dataset.theme === 'dark';
    const label = dark ? '切换至浅色模式' : '切换至深色模式';
    toggle.setAttribute('aria-label', label);
    toggle.title = label;
    toggle.setAttribute('aria-pressed', String(dark));
    const color = dark ? '#0f0f0f' : '#fcfcfc';
    document.querySelectorAll('meta[name="theme-color"]').forEach(m => m.content = color);
  }
  toggle?.addEventListener('click', () => {
    const theme = document.documentElement.dataset.theme === 'light' ? 'dark' : 'light';
    document.documentElement.dataset.theme = theme;
    try { localStorage.setItem('halo_theme', theme); } catch {}
    themeLabel();
  });
  themeLabel();

  /* ---------- deep links ---------- */
  let initialAnchor = null;
  let pendingPosition = null;

  function hashTarget(hash = location.hash) {
    let id;
    try { id = decodeURIComponent(hash.slice(1)); } catch { return null; }
    const target = document.getElementById(id);
    return target && el.contains(target) ? target : null;
  }
  function alignInitialAnchor() {
    if (!initialAnchor?.isConnected) return;
    const offset = parseFloat(getComputedStyle(initialAnchor).scrollMarginTop) || 0;
    window.scrollTo({top: initialAnchor.getBoundingClientRect().top + window.scrollY - offset, behavior: 'instant'});
  }
  function applyPendingPosition() {
    if (pendingPosition === null) return;
    const y = positionTarget(pendingPosition);
    if (y !== null) window.scrollTo({top: y, behavior: 'instant'});
  }
  const stopAlignment = () => { initialAnchor = null; pendingPosition = null; };

  window.addEventListener('hashchange', () => {
    stopAlignment();
    initialAnchor = hashTarget();
    alignInitialAnchor();
  });
  // Late images, fonts and an opened source panel can move a deep link, but the
  // page must never pull a reader back once they have started scrolling.
  for (const type of ['wheel', 'touchstart', 'pointerdown']) {
    window.addEventListener(type, stopAlignment, {passive: true});
  }
  window.addEventListener('keydown', stopAlignment);
  el.addEventListener('toggle', () => { if (initialAnchor) alignInitialAnchor(); }, true);

  function settleLayout() {
    const pending = [...el.querySelectorAll('img')].filter(img => !img.complete && img.loading !== 'lazy');
    return Promise.race([
      Promise.all([
        ...pending.map(img => new Promise(resolve => {
          img.addEventListener('load', resolve, {once: true});
          img.addEventListener('error', resolve, {once: true});
        })),
        document.fonts?.ready
      ]),
      new Promise(resolve => setTimeout(resolve, 800))
    ]);
  }
  function alignAfterSettle() {
    if (!initialAnchor && pendingPosition === null) return;
    settleLayout().then(() => requestAnimationFrame(() => {
      if (initialAnchor) alignInitialAnchor();
      applyPendingPosition();
      initialAnchor = null;
      pendingPosition = null;
    }));
  }
  function restorePosition() {
    initialAnchor = hashTarget();
    pendingPosition = initialAnchor ? null : savedPosition;
    applyPendingPosition();
    alignInitialAnchor();
    alignAfterSettle();
  }

  /* ---------- progressive image fade-in & lookahead ---------- */
  let imgObserver = null;
  function enhanceImages(rootEl) {
    if (!rootEl) return;
    if (imgObserver) { imgObserver.disconnect(); imgObserver = null; }
    const imgs = [...rootEl.querySelectorAll('img')];
    for (const img of imgs) {
      if (!img.complete) {
        img.classList.add('img-loading');
        const reveal = () => img.classList.remove('img-loading');
        img.addEventListener('load', reveal, {once: true});
        img.addEventListener('error', reveal, {once: true});
        setTimeout(reveal, 1500);
      }
    }
    if ('IntersectionObserver' in window) {
      const lazyImgs = imgs.filter(img => img.getAttribute('loading') === 'lazy');
      if (lazyImgs.length) {
        imgObserver = new IntersectionObserver(entries => {
          for (const entry of entries) {
            if (!entry.isIntersecting) continue;
            const img = entry.target;
            img.loading = 'eager';
            imgObserver.unobserve(img);
          }
        }, {rootMargin: '1600px 0px'});
        for (const img of lazyImgs) imgObserver.observe(img);
      }
    }
  }

  /* ---------- legacy Markdown fallback ---------- */
  function articlePath(file) {
    if (!file) throw new Error('缺少文章地址');
    const path = file.startsWith('articles/') ? file : 'articles/' + file;
    if (!/^articles\/[^/\\]+\.md$/.test(path) || path.includes('..') || /[\u0000-\u001f\u007f]/.test(path)) {
      throw new Error('文章地址无效');
    }
    return path;
  }
  async function staticDestination(path) {
    // Source-only local previews have no generated manifest and keep working.
    try {
      const response = await fetch(new URL('static-articles.json', siteRoot));
      if (!response.ok) return null;
      const manifest = await response.json();
      const entry = Object.hasOwn(manifest, path) ? manifest[path] : null;
      if (typeof entry !== 'string' || !/^read\/[^/?#\\]+\.html$/.test(entry)) return null;
      const name = decodeURIComponent(entry.slice('read/'.length));
      if (/[/\\\u0000-\u001f\u007f]/.test(name) || name.includes('..')) return null;
      const target = new URL(entry, siteRoot);
      if (target.origin !== siteRoot.origin || !target.pathname.startsWith(siteRoot.pathname + 'read/')
        || target.search || target.hash) return null;
      target.hash = location.hash;
      return target;
    } catch { return null; }
  }
  async function load() {
    try {
      const path = articlePath(new URLSearchParams(location.search).get('file'));
      el.textContent = '加载中…';
      const destination = await staticDestination(path);
      if (destination) { location.replace(destination.href); return; }
      const url = new URL(path.split('/').map(encodeURIComponent).join('/'), siteRoot);
      const response = await fetch(url);
      if (!response.ok) throw new Error('读取失败（' + response.status + '）');
      const markdown = await response.text();
      if (!window.HaloArticle || !window.marked || !window.DOMPurify) throw new Error('阅读组件加载失败');
      const reading = window.HaloArticle.render(el, markdown, {
        marked: window.marked, purify: window.DOMPurify, bilingual: window.HaloBilingual
      });
      document.title = (reading.title || '文章阅读') + ' - Halo Notes';
      enhanceImages(el);
      restorePosition();
    } catch (error) {
      stopAlignment();
      el.replaceChildren(document.createTextNode('加载失败：' + error.message + ' '));
      const retry = document.createElement('button');
      retry.textContent = '重试'; retry.className = 'retry';
      retry.addEventListener('click', load, {once: true});
      el.append(retry);
    }
  }

  if ('serviceWorker' in navigator) {
    navigator.serviceWorker.register(new URL('sw.js', siteRoot).href).catch(() => {});
  }

  if (el.dataset.rendered === 'true') {
    enhanceImages(el);
    restorePosition();
  } else {
    load();
  }
})();
