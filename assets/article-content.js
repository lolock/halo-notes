/* One article renderer for the static build and the legacy Markdown fallback.
   Bilingual sources are rendered in Chinese only: the reading surface has a
   single column, so the translation is dropped rather than stacked under it. */
(() => {
  function render(el, md, {marked, purify, bilingual}) {
    if (!marked || !purify) throw new Error('阅读组件加载失败');
    const doc = el.ownerDocument;
    const reading = bilingual ? bilingual.render(md, marked)
      : {html: marked.parse(md, {gfm: true, breaks: false}), sections: []};
    el.innerHTML = purify.sanitize(reading.html, {
      USE_PROFILES: {html: true},
      FORBID_TAGS: ['style', 'iframe', 'form', 'input', 'button', 'audio'],
      FORBID_ATTR: ['style', 'srcset'], SANITIZE_NAMED_PROPS: true,
      ADD_TAGS: ['video'],
      ADD_ATTR: ['src', 'poster', 'loop', 'autoplay', 'muted', 'playsinline', 'controls', 'preload']
    });
    el.querySelectorAll('a[href],img[src],video').forEach(node => {
      const keys = node.tagName === 'A' ? ['href'] : node.tagName === 'VIDEO'
        ? ['src', 'poster'].filter(key => node.hasAttribute(key)) : ['src'];
      for (const key of keys) {
        try {
          const target = new URL(node.getAttribute(key), doc.baseURI);
          if (!['http:', 'https:', ...(key === 'href' ? ['mailto:'] : [])].includes(target.protocol)) node.removeAttribute(key);
        } catch { node.removeAttribute(key); }
      }
      if (node.tagName === 'VIDEO' && !node.hasAttribute('src')) node.remove();
      if (node.tagName === 'A') node.rel = 'noopener noreferrer';
    });
    const title = el.querySelector('h1')?.textContent.trim() || '';
    const isBilingual = reading.sections.length > 0;
    if (isBilingual) chineseOnly(el, doc);

    const metadata = el.querySelector(':scope > h1 + ul');
    if (metadata && /^原始链接[：:]/.test(metadata.firstElementChild?.textContent.trim() || '')) {
      const details = doc.createElement('details'); details.className = 'source-details';
      const summary = doc.createElement('summary'); summary.textContent = '来源信息';
      metadata.before(details); details.append(summary, metadata);
    }
    const headings = [...el.querySelectorAll('h2,h3')];
    const used = new Set([...el.querySelectorAll('[id]')].map(node => node.id));
    headings.forEach((heading, i) => {
      if (heading.id) return;
      let id = 'sec-' + i;
      while (used.has(id)) id += '-';
      heading.id = id; used.add(id);
    });
    return {title, bilingual: isBilingual, headings};
  }

  /* Keep the Chinese passages, drop the English column and its labels, then
     flatten the bilingual wrappers so the article reads as plain prose. */
  function chineseOnly(el, doc) {
    el.querySelectorAll('.bilingual-column[lang="en"], .language-label, .heading-translation, .heading-separator')
      .forEach(node => node.remove());
    // "一节 / First section" keeps only the Chinese half.
    const hasChinese = text => /[\u3400-\u9fff]/.test(text);
    el.querySelectorAll('h1,h2,h3').forEach(heading => {
      if (heading.childElementCount) return;
      const parts = heading.textContent.split(' / ');
      if (parts.length !== 2 || hasChinese(parts[0]) === hasChinese(parts[1])) return;
      heading.textContent = parts.find(hasChinese);
    });
    for (const group of [...el.querySelectorAll('.bilingual-group')]) {
      for (const section of [...group.querySelectorAll(':scope > .bilingual-section')]) {
        const fragment = doc.createDocumentFragment();
        for (const column of section.querySelectorAll(':scope > .bilingual-column')) {
          fragment.append(...column.childNodes);
        }
        section.replaceWith(fragment);
      }
      const fragment = doc.createDocumentFragment();
      fragment.append(...group.childNodes);
      group.replaceWith(fragment);
    }
  }

  const api = {render};
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else window.HaloArticle = api;
})();
