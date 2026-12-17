'use strict';
/* Functional checks for sw.js freshness routing, run against a mocked service
   worker environment. Covers the regression where hard-refreshed requests
   (?t= / no-store) were answered from a stale Stale-While-Revalidate cache. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const ROOT = path.resolve(__dirname, '..');
let assertions = 0;
function check(condition, message) { assert.ok(condition, message); assertions++; }

function fakeResponse(label) {
  return {
    ok: true,
    status: 200,
    body: label,
    clone() { return fakeResponse(label); },
  };
}

function makeCacheStore() {
  const store = new Map();
  return {
    _store: store,
    put(key, res) { store.set(String(key), res); return Promise.resolve(); },
    match(key) {
      const hit = store.get(String(key));
      return Promise.resolve(hit || undefined);
    },
    keys() { return Promise.resolve([...store.keys()].map(k => ({url: k}))); },
    delete(key) { return Promise.resolve(store.delete(String(key.url || key))); },
  };
}

async function loadServiceWorker({networkResponder, seedCaches = {}} = {}) {
  const listeners = {};
  const cacheStores = new Map();
  for (const [name, entries] of Object.entries(seedCaches)) {
    const store = makeCacheStore();
    for (const [key, res] of Object.entries(entries)) store._store.set(key, res);
    cacheStores.set(name, store);
  }
  const existingCaches = new Set(Object.keys(seedCaches));

  const sandbox = {
    URL,
    Promise,
    fetch: (request) => {
      const url = typeof request === 'string' ? request : request.url;
      return networkResponder(url);
    },
    caches: {
      open(name) {
        if (!cacheStores.has(name)) cacheStores.set(name, makeCacheStore());
        return Promise.resolve(cacheStores.get(name));
      },
      match() { return Promise.resolve(undefined); },
      keys() { return Promise.resolve([...existingCaches]); },
      delete(name) { existingCaches.delete(name); cacheStores.delete(name); return Promise.resolve(true); },
    },
    self: {
      location: {origin: 'https://halo.250315.xyz'},
      registration: {scope: 'https://halo.250315.xyz/'},
      addEventListener(type, fn) { listeners[type] = fn; },
      skipWaiting() { return Promise.resolve(); },
      clients: {claim() { return Promise.resolve(); }},
    },
  };
  sandbox.self.caches = sandbox.caches;
  vm.createContext(sandbox);
  const stamped = fs.readFileSync(path.join(ROOT, 'sw.js'), 'utf8')
    .replace('__HALO_PRECACHE__', '[]')
    .replace('__HALO_BUILD_HASH__', 'testhash');
  vm.runInContext(stamped, sandbox);

  function fireFetch(url, {mode = 'no-cors', cache = 'default'} = {}) {
    let responsePromise = null;
    let waited = null;
    const event = {
      request: {url, method: 'GET', mode, cache, headers: {has: () => false}},
      respondWith(p) { responsePromise = p; },
      waitUntil(p) { waited = p; },
    };
    listeners.fetch(event);
    return {responsePromise, waited};
  }

  async function runActivate() {
    let waited = null;
    listeners.activate({waitUntil(p) { waited = p; }});
    await waited;
  }

  return {listeners, fireFetch, runActivate, cacheStores, existingCaches};
}

async function resolveAndBody(p) {
  const res = await p;
  return res ? res.body : undefined;
}

(async () => {
  // --- stale cache seeds: yesterday's copies ---
  const stalePage = fakeResponse('STALE_PAGE');
  const staleIndex = fakeResponse('STALE_INDEX');
  const seed = () => ({
    'halo-pages-v2': {
      'https://halo.250315.xyz/index.html': stalePage,
      'https://halo.250315.xyz/articles.json': staleIndex,
    },
    'halo-pages-v3': {
      'https://halo.250315.xyz/index.html': stalePage,
      'https://halo.250315.xyz/articles.json': staleIndex,
    },
  });

  // 1. activate() must delete the old v2 cache entirely
  {
    const sw = await loadServiceWorker({networkResponder: () => Promise.resolve(fakeResponse('FRESH')), seedCaches: seed()});
    await sw.runActivate();
    check(!sw.existingCaches.has('halo-pages-v2'), 'activate deletes halo-pages-v2');
    check(sw.existingCaches.has('halo-pages-v3'), 'activate keeps halo-pages-v3');
  }

  // 2. articles.json (plain) → Network-First: fresh network wins over stale cache
  for (const [label, url, opts] of [
    ['articles.json', 'https://halo.250315.xyz/articles.json'],
    ['articles.json?t=…', 'https://halo.250315.xyz/articles.json?t=1700000000000'],
    ['static-articles.json', 'https://halo.250315.xyz/static-articles.json'],
    ['navigation /', 'https://halo.250315.xyz/', {mode: 'navigate'}],
    ['navigation /index.html', 'https://halo.250315.xyz/index.html', {mode: 'navigate'}],
    ['no-store request', 'https://halo.250315.xyz/articles.json', {cache: 'no-store'}],
    ['no-cache request', 'https://halo.250315.xyz/index.html', {mode: 'navigate', cache: 'no-cache'}],
  ]) {
    const sw = await loadServiceWorker({networkResponder: () => Promise.resolve(fakeResponse('FRESH')), seedCaches: seed()});
    const {responsePromise} = sw.fireFetch(url, opts);
    check(await resolveAndBody(responsePromise) === 'FRESH', label + ' is Network-First (never stale)');
  }

  // 3. offline: network failure falls back to the cached copy
  const offlineSeeds = {
    'articles.json': ['https://halo.250315.xyz/articles.json', {}, staleIndex, 'STALE_INDEX'],
    'navigation /': ['https://halo.250315.xyz/', {mode: 'navigate'}, stalePage, 'STALE_PAGE'],
  };
  for (const [label, [url, opts, cached, expected]] of Object.entries(offlineSeeds)) {
    const sw = await loadServiceWorker({
      networkResponder: () => Promise.reject(new Error('offline')),
      seedCaches: {'halo-pages-v3': {[url]: cached}},
    });
    const {responsePromise} = sw.fireFetch(url, opts);
    check(await resolveAndBody(responsePromise) === expected, label + ' offline falls back to cache');
  }

  // 4. fresh network copy is written back to the cache for offline use
  {
    const sw = await loadServiceWorker({networkResponder: () => Promise.resolve(fakeResponse('FRESH')), seedCaches: seed()});
    const {responsePromise} = sw.fireFetch('https://halo.250315.xyz/articles.json');
    await responsePromise;
    await new Promise(r => setTimeout(r, 20));
    const pages = sw.cacheStores.get('halo-pages-v3');
    check(pages._store.get('https://halo.250315.xyz/articles.json').body === 'FRESH', 'fresh articles.json written back to pages cache');
  }

  // 5. versioned static assets stay Cache-First: cached copy answers, network untouched
  {
    let networkHits = 0;
    const versioned = fakeResponse('CACHED_ASSET');
    const sw = await loadServiceWorker({
      networkResponder: () => { networkHits++; return Promise.resolve(fakeResponse('NETWORK_ASSET')); },
      seedCaches: {'halo-static-v2': {'https://halo.250315.xyz/assets/home.js?v=abc': versioned}},
    });
    const {responsePromise} = sw.fireFetch('https://halo.250315.xyz/assets/home.js?v=abc');
    check(await resolveAndBody(responsePromise) === 'CACHED_ASSET', 'versioned /assets/*?v= stays Cache-First');
    check(networkHits === 0, 'cached versioned asset never hits network');
  }

  // 6. local article images stay Cache-First
  {
    const img = fakeResponse('CACHED_IMG');
    const sw = await loadServiceWorker({
      networkResponder: () => Promise.resolve(fakeResponse('NETWORK_IMG')),
      seedCaches: {'halo-media-v2': {'https://halo.250315.xyz/articles/thumbs/x/cover.webp': img}},
    });
    const {responsePromise} = sw.fireFetch('https://halo.250315.xyz/articles/thumbs/x/cover.webp');
    check(await resolveAndBody(responsePromise) === 'CACHED_IMG', 'articles/thumbs images stay Cache-First');
  }

  // 7. article pages /read/*.html stay Stale-While-Revalidate: instant cached
  //    answer while the network revalidates in the background
  {
    const cachedArticle = fakeResponse('CACHED_ARTICLE');
    const sw = await loadServiceWorker({
      networkResponder: () => Promise.resolve(fakeResponse('FRESH_ARTICLE')),
      seedCaches: {'halo-pages-v3': {'https://halo.250315.xyz/read/some-article.html': cachedArticle}},
    });
    const {responsePromise} = sw.fireFetch('https://halo.250315.xyz/read/some-article.html', {mode: 'navigate'});
    check(await resolveAndBody(responsePromise) === 'CACHED_ARTICLE', '/read/*.html opens instantly from cache (SWR kept)');
  }

  // 8. catalog-version.json stays Network-First
  {
    const sw = await loadServiceWorker({
      networkResponder: () => Promise.resolve(fakeResponse('FRESH_VERSION')),
      seedCaches: {'halo-pages-v3': {'https://halo.250315.xyz/catalog-version.json': fakeResponse('STALE_VERSION')}},
    });
    const {responsePromise} = sw.fireFetch('https://halo.250315.xyz/catalog-version.json');
    check(await resolveAndBody(responsePromise) === 'FRESH_VERSION', 'catalog-version.json is Network-First');
  }

  // 9. offline navigation to /index.html falls back to STATIC_CACHE precache when PAGES_CACHE misses
  {
    const precachedIndex = fakeResponse('PRECACHED_INDEX');
    const sw = await loadServiceWorker({
      networkResponder: () => Promise.reject(new Error('offline')),
      seedCaches: {'halo-static-v2': {'https://halo.250315.xyz/index.html': precachedIndex}},
    });
    const {responsePromise} = sw.fireFetch('https://halo.250315.xyz/index.html', {mode: 'navigate'});
    check(await resolveAndBody(responsePromise) === 'PRECACHED_INDEX', 'offline /index.html falls back to halo-static-v2 precache when halo-pages-v3 misses');
  }

  console.log(`sw_freshness_checks passed: ${assertions} assertions.`);
})().catch(err => { console.error(err); process.exit(1); });
