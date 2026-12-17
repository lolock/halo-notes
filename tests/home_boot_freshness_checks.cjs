'use strict';
/* home.js boot-freshness checks: after the #halo-boot instant first paint, the
   catalog version must be verified in the background — a newer catalog repaints
   the list, an unchanged one costs zero repaints. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const {JSDOM} = require('jsdom');

const ROOT = path.resolve(__dirname, '..');
let assertions = 0;
function check(condition, message) { assert.ok(condition, message); assertions++; }

const ART_OLD = {file: 'articles/old.md', title: '旧文 / Old Article', category: '技术', date: '2026-12-15', summary: 'stale'};
const ART_NEW = {file: 'articles/new.md', title: '新文 / Fresh Article', category: '技术', published_at: '2026-12-17', date: '2026-12-17', summary: 'fresh'};

function makeResponse(body, contentType = 'application/json') {
  const text = typeof body === 'string' ? body : JSON.stringify(body);
  return {
    ok: true,
    status: 200,
    json: () => Promise.resolve(JSON.parse(text)),
    text: () => Promise.resolve(text),
    headers: {get: () => contentType},
  };
}

async function bootScenario({versionMatch}) {
  const template = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8')
    // Strip the real script tag; home.js is executed manually below.
    .replace(/<script defer src="\.\/assets\/home\.js[^"]*"><\/script>/, '');
  const dom = new JSDOM(template, {url: 'https://halo.250315.xyz/', pretendToBeVisual: true, runScripts: 'outside-only'});
  const {window} = dom;

  // Inject the stale boot payload the way build_site.cjs stamps it.
  const boot = window.document.createElement('script');
  boot.id = 'halo-boot';
  boot.type = 'application/json';
  boot.dataset.version = 'staleversion123';
  boot.textContent = JSON.stringify([ART_OLD]);
  window.document.body.append(boot);

  // Polyfills jsdom lacks.
  window.matchMedia = window.matchMedia || (query => ({
    matches: false, media: query,
    addEventListener() {}, removeEventListener() {}, addListener() {}, removeListener() {},
  }));
  window.IntersectionObserver = window.IntersectionObserver || class {
    constructor() {} observe() {} unobserve() {} disconnect() {}
  };
  window.CSS = window.CSS || {};
  window.CSS.escape = window.CSS.escape || (s => String(s).replace(/[^a-zA-Z0-9_-]/g, ch => '\\' + ch));
  window.Element.prototype.scrollIntoView = window.Element.prototype.scrollIntoView || function () {};
  window.scrollTo = () => {};

  const fetched = [];
  const newCatalog = [ART_NEW, ART_OLD];
  window.fetch = (url, opts) => {
    const u = String(url);
    fetched.push(u);
    if (u.includes('catalog-version.json')) {
      return Promise.resolve(makeResponse(versionMatch
        ? {v: 'staleversion123', count: 1}
        : {v: 'freshversion456', count: 2}));
    }
    if (u.includes('articles.json')) {
      return Promise.resolve(makeResponse(newCatalog));
    }
    return Promise.reject(new Error('unexpected fetch ' + u));
  };

  const src = fs.readFileSync(path.join(ROOT, 'assets/home.js'), 'utf8');
  vm.runInContext(src, dom.getInternalVMContext());

  // Let the boot paint + background refresh chain settle.
  await new Promise(r => setTimeout(r, 400));

  const mainText = window.document.getElementById('main').textContent;
  const result = {
    fetched,
    mainText,
    fetchedCatalogVersion: fetched.some(u => u.includes('catalog-version.json')),
    fetchedFreshIndex: fetched.some(u => u.includes('articles.json?t=')),
    fetchedPlainIndex: fetched.some(u => u.includes('articles.json') && !u.includes('articles.json?t=')),
  };
  window.close();
  return result;
}

(async () => {
  // 1. Version changed: boot paint verifies catalog-version.json, pulls the
  //    fresh articles.json and repaints with the new article.
  {
    const r = await bootScenario({versionMatch: false});
    check(r.fetchedCatalogVersion, 'boot path checks catalog-version.json in the background');
    check(r.fetchedFreshIndex, 'version change triggers a fresh articles.json fetch');
    check(r.mainText.includes('新文'), 'list repaints with the freshly published article');
  }

  // 2. Version unchanged: catalog-version.json is still consulted but the
  //    cache-busting articles.json?t= refetch is skipped — zero repaint cost.
  {
    const r = await bootScenario({versionMatch: true});
    check(r.fetchedCatalogVersion, 'catalog-version.json is consulted even when versions match');
    check(!r.fetchedFreshIndex, 'matching version skips the cache-busting articles.json refetch');
  }

  // 3. Static source guarantees for the freshness wiring.
  const src = fs.readFileSync(path.join(ROOT, 'assets/home.js'), 'utf8');
  const bootBlock = src.slice(src.indexOf('async function loadArticles'), src.indexOf('async function refreshIndex'));
  check(/upgradeFullIndex\(\);\s*\n(?:.*\n){0,6}\s*refreshIndex\(\{fresh: true\}\)/.test(bootBlock),
    '#halo-boot path triggers refreshIndex({fresh: true}) right after the first paint');
  check(src.includes('lastRefresh < 5000'), 'visibilitychange throttle shortened to 5s');
  check(/swReg\.then\(reg => reg\.update\(\)\)/.test(src), 'foreground return nudges swReg.update()');
  check(src.includes('swReg = navigator.serviceWorker.register'), 'sw registration promise is captured for update()');
  check(/addEventListener\(['"]controllerchange['"]/.test(src)
    && /hadController\s*=\s*!!navigator\.serviceWorker\.controller/.test(src)
    && /if\s*\(!hadController\)\s*\{\s*hadController\s*=\s*true;\s*return;\s*\}\s*\n\s*refreshIndex\(\{fresh:\s*true\}\)/.test(src),
    'controllerchange refreshes index when an existing controller is replaced by a new SW');

  console.log(`home_boot_freshness_checks passed: ${assertions} assertions.`);
})().catch(err => { console.error(err); process.exit(1); });
