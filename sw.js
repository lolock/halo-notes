/* Halo Notes Service Worker — offline resilience & instant repeat/navigation loads. */
const BUILD_HASH = '__HALO_BUILD_HASH__';
const PRECACHE = '__HALO_PRECACHE__';

const STATIC_CACHE = 'halo-static-' + BUILD_HASH;
const PAGES_CACHE = 'halo-pages-' + BUILD_HASH;
const MEDIA_CACHE = 'halo-media-' + BUILD_HASH;
const VALID_CACHES = new Set([STATIC_CACHE, PAGES_CACHE, MEDIA_CACHE]);
const MAX_CACHE_ENTRIES = 250;

function trimCache(cacheName, maxEntries) {
  return caches.open(cacheName).then(cache =>
    cache.keys().then(keys => {
      if (keys.length <= maxEntries) return;
      const excess = keys.slice(0, keys.length - maxEntries);
      return Promise.all(excess.map(req => cache.delete(req)));
    })
  ).catch(() => {});
}

self.addEventListener('install', event => {
  const list = Array.isArray(PRECACHE) ? PRECACHE : [];
  const scope = self.registration.scope;
  event.waitUntil(
    (list.length
      ? caches.open(STATIC_CACHE).then(cache =>
          Promise.all(
            list.map(rel => {
              const url = new URL(rel, scope).href;
              return cache.add(url).catch(() => {});
            })
          )
        )
      : Promise.resolve()
    ).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys()
      .then(keys => Promise.all(
        keys
          .filter(k => k.startsWith('halo-') && !VALID_CACHES.has(k))
          .map(k => caches.delete(k))
      ))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', event => {
  const {request} = event;
  if (request.method !== 'GET') return;
  if (request.headers.has('range')) return;

  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;

  const path = url.pathname;
  // Skip video files to protect iOS PWA storage quota.
  if (/\.(?:mp4|webm)$/i.test(path)) return;

  // 1. catalog-version.json: Network-First (cache fallback offline)
  if (path.endsWith('/catalog-version.json') || path === '/catalog-version.json') {
    event.respondWith(
      fetch(request)
        .then(res => {
          if (res && res.ok) {
            const copy = res.clone();
            caches.open(PAGES_CACHE).then(c => c.put(request, copy)).catch(() => {});
          }
          return res;
        })
        .catch(() => caches.match(request))
    );
    return;
  }

  // 2. Versioned static assets (/assets/*?v=...) & optimized media (/articles/thumbs/, /articles/opt/): Cache-First
  const isVersionedAsset = path.includes('/assets/') && url.searchParams.has('v');
  const isOptMedia = path.includes('/articles/thumbs/') || path.includes('/articles/opt/');
  if (isVersionedAsset || isOptMedia) {
    const targetCache = isVersionedAsset ? STATIC_CACHE : MEDIA_CACHE;
    event.respondWith(
      caches.open(targetCache).then(cache =>
        cache.match(request).then(cached => {
          if (cached) return cached;
          return fetch(request).then(res => {
            if (res && res.ok) {
              cache.put(request, res.clone()).then(() => {
                if (targetCache === MEDIA_CACHE) trimCache(MEDIA_CACHE, MAX_CACHE_ENTRIES);
              }).catch(() => {});
            }
            return res;
          });
        })
      )
    );
    return;
  }

  // 3. Navigations, index.html, /, /read/*.html, articles.json, static-articles.json: Stale-While-Revalidate
  const isPageOrIndex = request.mode === 'navigate'
    || path.endsWith('/')
    || path.endsWith('/index.html')
    || /\/read\/[^/]+\.html$/.test(path)
    || path.endsWith('/articles.json')
    || path.endsWith('/static-articles.json');

  if (isPageOrIndex) {
    event.respondWith(
      caches.open(PAGES_CACHE).then(cache =>
        cache.match(request).then(cached => {
          const networkFetch = fetch(request).then(res => {
            if (res && res.ok) {
              cache.put(request, res.clone())
                .then(() => trimCache(PAGES_CACHE, MAX_CACHE_ENTRIES))
                .catch(() => {});
            }
            return res;
          }).catch(() => cached);

          return cached || networkFetch;
        })
      )
    );
  }
});
