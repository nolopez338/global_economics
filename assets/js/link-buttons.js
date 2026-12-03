/* Destination buttons only: ordinary links, cards and action controls opt out. */
(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  if (root.document) {
    root.LinkButtons = api;
    const script = root.document.currentScript;
    api.start(root.document, script ? new URL('../../', script.src).href : root.document.baseURI);
  }
})(typeof globalThis === 'object' ? globalThis : this, function () {
  'use strict';
  const categories = ['internal', 'external', 'youtube', 'excel', 'pdf', 'word'];
  const deployedBase = 'https://nolopez338.github.io/global_economics/';
  const observers = new WeakMap();
  const extensions = { xls: 'excel', xlsx: 'excel', xlsm: 'excel', xlsb: 'excel', xlt: 'excel', xltx: 'excel', xltm: 'excel', pdf: 'pdf', doc: 'word', docx: 'word', docm: 'word', dot: 'word', dotx: 'word', dotm: 'word' };
  function decoded(path) { try { return decodeURIComponent(path); } catch (_) { return path; } }
  function documentType(path) {
    const match = decoded(path).match(/\.([a-z0-9]+)$/i);
    return match ? extensions[match[1].toLowerCase()] || null : null;
  }
  function inSite(url, base) {
    const site = new URL(base);
    return url.origin === site.origin && (url.pathname === site.pathname.replace(/\/$/, '') || url.pathname.startsWith(site.pathname));
  }
  /** Null means excluded/ambiguous; never inspect labels or request a URL. */
  function classify(href, options = {}) {
    if (!href || /^\s*#/.test(href)) return null;
    let url;
    try { url = new URL(href, options.baseURL || deployedBase); } catch (_) { return null; }
    const declared = categories.includes(options.category) ? options.category : null;
    if (!['http:', 'https:', 'file:', 'blob:'].includes(url.protocol)) return null;
    const doc = (url.protocol === 'blob:' ? null : documentType(url.pathname)) || documentType(options.download || '');
    if (doc) return doc;
    if (declared && ['excel', 'pdf', 'word'].includes(declared)) return declared;
    if (url.protocol === 'blob:') return null;
    const host = url.hostname.toLowerCase();
    if (['youtube.com', 'youtube-nocookie.com', 'youtu.be'].some(domain => host === domain || host.endsWith('.' + domain))) return 'youtube';
    // Unsupported file types remain ordinary resource links, even off-site.
    const path = decoded(url.pathname);
    if (/\.[a-z0-9]+$/i.test(path) && !/\.(?:html?|php|aspx?)$/i.test(path)) return null;
    if (declared) return declared;
    if (options.download !== undefined && options.download !== null) return null;
    return inSite(url, options.siteBase || deployedBase) || inSite(url, deployedBase) ? 'internal' : 'external';
  }
  function enhance(link, siteBase) {
    if (!link.matches('a.link-button, a[data-link-button]')) return;
    if (!link.hasAttribute('data-link-button')) link.setAttribute('data-link-button', '');
    const category = classify(link.getAttribute('href'), {
      baseURL: link.baseURI, siteBase,
      category: link.dataset.linkCategory,
      download: link.hasAttribute('download') ? link.getAttribute('download') : undefined
    });
    const wanted = category ? 'link-button--' + category : null;
    if (category && !link.classList.contains('link-button')) link.classList.add('link-button');
    categories.forEach(value => {
      const name = 'link-button--' + value;
      if (link.classList.contains(name) !== (name === wanted)) link.classList.toggle(name, name === wanted);
    });
    // Pending/disabled term placeholders remain non-clickable. Unsupported links
    // deliberately lose the component, rather than acquiring a false identity.
    if (!category && link.hasAttribute('href') && !link.hasAttribute('data-gn-link') && link.classList.contains('link-button')) link.classList.remove('link-button');
    if (link.target === '_blank' && !link.relList.contains('noopener')) link.relList.add('noopener');
  }
  function start(doc, siteBase) {
    if (observers.has(doc)) return observers.get(doc);
    function scan(node) {
      if (node.nodeType !== 1 && node.nodeType !== 9 && node.nodeType !== 11) return;
      if (node.matches && node.matches('a.link-button, a[data-link-button]')) enhance(node, siteBase);
      node.querySelectorAll('a.link-button, a[data-link-button]').forEach(link => enhance(link, siteBase));
    }
    const observer = new MutationObserver(records => {
      for (const record of records) {
        if (record.type === 'attributes') scan(record.target);
        else record.addedNodes.forEach(scan);
      }
    });
    scan(doc);
    observer.observe(doc.documentElement, { subtree: true, childList: true, attributes: true, attributeFilter: ['href', 'download', 'data-link-category', 'class', 'target'] });
    observers.set(doc, observer);
    return observer;
  }
  return { categories, classify, enhance, start, documentType };
});
