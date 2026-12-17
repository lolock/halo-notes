/* Halo Notes Service Worker — offline resilience & instant repeat/navigation loads. */
const BUILD_HASH = '__HALO_BUILD_HASH__';
const PRECACHE = '__HALO_PRECACHE__';

const STATIC_CACHE = 'halo-static-v2';
// v3: home/index navigations and catalog indexes are Network-First now, so the
// old SWR entries from v2 must never answer a refresh — drop them at activate.
const PAGES_CACHE = 'halo-pages-v3';
const MEDIA_CACHE = 'halo-media-v2';
const VALID_CACHES = new Set([STATIC_CACHE, PAGES_CACHE, MEDIA_CACHE]);
const MAX_PAGE_ENTRIES = 250;
const MAX_MEDIA_ENTRIES = 500;

function cacheKeyFor(url) {
  return url.origin + url.pathname + (url.searchParams.has('v') ? '?v=' + url.searchParams.get('v') : '');
}

function trimCache(cacheName, maxEntries) {
  return caches.open(cacheName).then(cache =>
    cache.keys().then(keys => {
      if (keys.length <= maxEntries) return;
      const excess = keys.slice(0, keys.length - maxEntries);
      return Promise.all(excess.map(req => cache.delete(req)));
    })
  ).catch(() => {});
}

// Network-First: always consult the network, keep a fresh copy for offline use,
// and fall back to that copy only when the network is unreachable or errors.
function networkFirst(cacheName, key, request) {
  return caches.open(cacheName).then(cache =>
    fetch(request, {cache: 'no-cache'}).then(res => {
      if (res && res.ok) {
        cache.put(key, res.clone())
          .then(() => trimCache(cacheName, MAX_PAGE_ENTRIES))
          .catch(() => {});
      }
      return res;
    }).catch(err => {
      return cache.match(key, {ignoreVary: true}).then(cached => {
        if (cached) return cached;
        return caches.open(STATIC_CACHE).then(sc => sc.match(key, {ignoreVary: true})).then(scCached => {
          if (scCached) return scCached;
          throw err;
        });
      });
    })
  );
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
  const list = Array.isArray(PRECACHE) ? PRECACHE : [];
  const scope = self.registration.scope;
  const expectedPrecache = new Set(list.map(rel => cacheKeyFor(new URL(rel, scope))));

  event.waitUntil(
    caches.keys()
      .then(keys => Promise.all(
        keys
          .filter(k => k.startsWith('halo-') && !VALID_CACHES.has(k))
          .map(k => caches.delete(k))
      ))
      .then(() => caches.open(STATIC_CACHE).then(cache =>
        cache.keys().then(reqs => Promise.all(
          reqs.map(req => {
            const u = new URL(req.url);
            if (u.searchParams.has('v') && !expectedPrecache.has(cacheKeyFor(u))) {
              return cache.delete(req);
            }
          })
        ))
      ).catch(() => {}))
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

  // 1. Explicit cache bypasses (?t= busting or no-store/no-cache/reload) must
  // never be answered from a stale snapshot, whatever the resource is.
  const cacheBypass = url.searchParams.has('t')
    || ['no-store', 'no-cache', 'reload'].includes(request.cache);
  if (cacheBypass) {
    event.respondWith(networkFirst(PAGES_CACHE, cacheKeyFor(url), request));
    return;
  }

  // 2. catalog-version.json: Network-First (cache fallback offline)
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

  // 3. Versioned static assets (/assets/*?v=...) & local images: Cache-First
  const isVersionedAsset = path.includes('/assets/') && url.searchParams.has('v');
  const isLocalImage = /(?:^|\/)(?:articles\/(?:thumbs|opt|assets)|visuals)\/.+\.(?:webp|jpe?g|png|gif|avif|svg)$/i.test(path);
  if (isVersionedAsset || isLocalImage) {
    const targetCache = isVersionedAsset ? STATIC_CACHE : MEDIA_CACHE;
    const key = cacheKeyFor(url);
    event.respondWith(
      caches.open(targetCache).then(cache =>
        cache.match(key, {ignoreVary: true}).then(cached => {
          if (cached) return cached;
          return fetch(request).then(res => {
            if (res && res.ok) {
              cache.put(key, res.clone()).then(() => {
                if (targetCache === MEDIA_CACHE) trimCache(MEDIA_CACHE, MAX_MEDIA_ENTRIES);
              }).catch(() => {});
            }
            return res;
          });
        })
      )
    );
    return;
  }

  // 4. Home/index navigations and the catalog indexes: Network-First, so a
  // refresh or a foreground return always shows what was just published. The
  // fresh copy still lands in the cache as the offline fallback.
  const isHomeNavigation = request.mode === 'navigate'
    && (path.endsWith('/') || path.endsWith('/index.html'));
  const isCatalogIndex = path.endsWith('/articles.json') || path.endsWith('/static-articles.json');
  if (isHomeNavigation || isCatalogIndex) {
    event.respondWith(networkFirst(PAGES_CACHE, cacheKeyFor(url), request));
    return;
  }

  // 5. Other navigations and /read/*.html article pages: Stale-While-Revalidate.
  // Article bodies are immutable once published, so the instant cached open
  // stays; the background revalidation keeps the copy honest.
  const isPageOrIndex = request.mode === 'navigate'
    || /\/read\/[^/]+\.html$/.test(path);

  if (isPageOrIndex) {
    const key = cacheKeyFor(url);
    event.respondWith(
      caches.open(PAGES_CACHE).then(cache =>
        cache.match(key, {ignoreVary: true}).then(cached => {
          const networkFetch = fetch(request).then(res => {
            if (res && res.ok) {
              return cache.put(key, res.clone())
                .then(() => trimCache(PAGES_CACHE, MAX_PAGE_ENTRIES))
                .catch(() => {})
                .then(() => res);
            }
            return res;
          }).catch(() => cached);

          event.waitUntil(networkFetch);
          return cached || networkFetch;
        })
      )
    );
  }
});
