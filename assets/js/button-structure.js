/* One decorative local SVG and one readable label, for static and live controls.
   This layer never changes destinations, listeners, disabled state or semantics. */
(function () {
  'use strict';
  const scriptURL = document.currentScript.src;
  // Resolve against the site root, including deployments under a URL prefix.
  // Themes are insufficient: some nested grade tools do not use a grade theme.
  const gradeSections = ['grade10/', 'grade11/'].some(directory =>
    location.pathname.startsWith(new URL('../../' + directory, scriptURL).pathname));
  const sectionSelector = '.collapse-toggle, .subsection-toggle, .collapsible-toggle, .control-group[data-collapsible] > .group-header, .right-control-toggle, details:not(.practice-multiselect) > summary';
  const selector = 'button, a.link-button, a[data-link-button], span.link-button, a.page-link, a.pdf-link, a.video-link, a.back-link, a.return-link, a.subsection-back-link, a.button, a.btn, a.primary, a.secondary, a[class*="button"], .section-toc a, #table-of-contents .collapsible-content a, #contents .collapsible-content a, [role="button"]' + (gradeSections ? ', details:not(.practice-multiselect) > summary' : '');
  const icons = new Set(['back', 'forward', 'home', 'download', 'upload', 'save', 'add', 'subtract', 'remove', 'close', 'check', 'reset', 'play', 'pause', 'stop', 'search', 'edit', 'copy', 'print', 'calendar', 'clock', 'expand', 'collapse', 'settings', 'sort', 'zoom-in', 'zoom-out', 'move', 'select', 'help', 'undo', 'redo', 'internal', 'external', 'pdf', 'word', 'excel', 'youtube']);
  // Only edge adornments are disposable: arrows within a mathematical label
  // (for example A → B) remain meaningful content.
  const decoration = /^\s*[\p{Extended_Pictographic}\uFE0F\u200D←→↔↶↷‹›«»▲▼△▽⌄⌃⏱⏸⏹▶◀⮞⮜↻↺]+\s*|\s*[\p{Extended_Pictographic}\uFE0F\u200D←→↔↶↷‹›«»▲▼△▽⌄⌃⏱⏸⏹▶◀⮞⮜↻↺]+\s*$/gu;
  const symbolOnly = /^[\s+−–—\-×✕✖✗✓✔□▢⊞⋮…↑↓↗↙▸▾▴◂⛶<>|/x?]+$/u;
  const labelsFromNames = new WeakMap();
  const signatures = new WeakMap();

  function signature(control) {
    return [control.innerHTML, accessibleLabel(control), control.className, control.getAttribute('aria-expanded'), control.getAttribute('aria-busy'), control.dataset.buttonIcon].join('\0');
  }

  function accessibleLabel(control) {
    return control.getAttribute('aria-label') || (control.getAttribute('aria-labelledby') || '').split(/\s+/).map(id => document.getElementById(id)?.textContent || '').join(' ').trim() || control.title;
  }
  function iconFor(control, label) {
    // Section state takes precedence over label words such as "Back", "Next",
    // "Expand" or "Resources" and over any obsolete explicit action icon.
    if (gradeSections && control.matches(sectionSelector)) {
      return control.getAttribute('aria-expanded') === 'true' ? 'chevron-up' : 'chevron-down';
    }
    if (icons.has(control.dataset.buttonIcon)) return control.dataset.buttonIcon;
    const text = `${label} ${control.id}`.toLowerCase();
    if (control.getAttribute('aria-busy') === 'true' || /^(loading|saving|generating|processing)/i.test(label.trim())) return 'clock';
    if (/zoom.out/.test(text)) return 'zoom-out';
    if (/zoom.in/.test(text)) return 'zoom-in';
    if (control.matches('.link-button--pdf')) return 'pdf';
    for (const category of ['word', 'excel', 'youtube']) if (control.matches('.link-button--' + category)) return category;
    if (/\b(home|inicio|main page|main menu|main hub)\b/.test(text)) return 'home';
    if (/\b(back|return|previous|prev|anterior|volver|regresar)\b/.test(text)) return 'back';
    if (/\b(next|forward|continue|siguiente|reveal next|go to)\b/.test(text)) return 'forward';
    if (control.matches('.link-button--external')) return 'external';
    if (/\b(undo)\b/.test(text)) return 'undo';
    if (/\b(redo)\b/.test(text)) return 'redo';
    if (/\b(close|cancel|cerrar|exit|salir)\b/.test(text)) return 'close';
    if (/\b(fullscreen|resize|expand|maximize)\b/.test(text)) return 'expand';
    if (/\b(minimize|collapse)\b/.test(text)) return 'collapse';
    if (/\b(download|export|descargar)\b/.test(text)) return 'download';
    if (/\b(upload|import|load|open file|connect|cargar)\b/.test(text)) return 'upload';
    if (/\b(save|guardar)\b/.test(text)) return 'save';
    if (/\b(copy|duplicate|copiar)\b/.test(text)) return 'copy';
    if (/\b(print|imprimir)\b/.test(text)) return 'print';
    if (/\b(pause|pausar)\b/.test(text)) return 'pause';
    if (/\b(stop|detener)\b/.test(text)) return 'stop';
    if (/\b(reset|restart|clear|restore|reiniciar|limpiar)\b/.test(text)) return 'reset';
    if (/\b(remove|delete|quitar|eliminar)\b/.test(text)) return 'remove';
    if (/\b(add|increase|increment|new|create|agregar|añadir|nuevo)\b/.test(text) || /^\+\d/.test(label)) return 'add';
    if (/\b(decrease|decrement|reduce)\b/.test(text) || /^[−-]\d/.test(label)) return 'subtract';
    if (/\b(edit|rename|monitor|editar)\b/.test(text)) return 'edit';
    if (/^move\b/.test(text)) return 'move';
    if (/\b(search|find|filter|buscar)\b/.test(text)) return 'search';
    if (/\b(sort|ascending|descending|ordenar)\b/.test(text)) return 'sort';
    if (/\b(calendar|date|day|week|month|today|calendario)\b/.test(text)) return 'calendar';
    if (/\b(timer|clock|countdown|time|pospone)\b/.test(text)) return 'clock';
    if (/\b(help|hint|reference|ayuda)\b/.test(text)) return 'help';
    if (/\b(start|play|autoplay|run|simulate|animate|iniciar)\b/.test(text)) return 'play';
    if (control.hasAttribute('aria-expanded')) return control.getAttribute('aria-expanded') === 'true' ? 'collapse' : 'expand';
    if (/\b(settings|options|configure|style|mode|opciones)\b/.test(text)) return 'settings';
    if (control.matches('.link-button--internal')) return 'internal';
    if (control.matches('a')) return control.matches('.link-button--external') ? 'external' : 'internal';
    if (/\b(check|submit|confirm|apply|verify|done|comprobar)\b/.test(text)) return 'check';
    return 'select';
  }
  function enhance(control) {
    // SVG graph nodes keep their native coordinate system; nested roles belong
    // to the enclosing semantic control and must not become a second button.
    if (control.namespaceURI !== 'http://www.w3.org/1999/xhtml' || control.parentElement?.closest('button,a.button-control,[role="button"]')) return;
    const sectionSummary = gradeSections && control.matches('details:not(.practice-multiselect) > summary');
    if (gradeSections && control.matches(sectionSelector)) {
      // Native details are authoritative; open also changes programmatically.
      if (sectionSummary) {
        const expanded = String(control.parentElement.open);
        if (control.getAttribute('aria-expanded') !== expanded) control.setAttribute('aria-expanded', expanded);
      }
      if (!control.classList.contains('button-control--section')) control.classList.add('button-control--section');
    }
    // The compact live clock also acts as an exit control. Keep its drawing,
    // timer nodes and references intact while adding a readable action label.
    if (control.matches('.circular-progress[role="button"]')) {
      let label = control.querySelector(':scope > .button-label');
      if (!label) { label = document.createElement('span'); label.className = 'button-label'; control.append(label); }
      const name = accessibleLabel(control).replace(/\s*\([^)]*\)$/, '');
      if (label.textContent !== name) label.textContent = name;
      if (!control.classList.contains('button-control--graphic')) control.classList.add('button-control', 'button-control--graphic');
      control.style.setProperty('--button-icon', `url("${new URL('../svg/link-buttons/back.svg', scriptURL).href}")`);
      return;
    }
    if (signatures.get(control) === signature(control)) return;
    // Remove actual supplementary elements, including old icon-only adornments.
    // A native summary may contain independent controls (for example a graph
    // limits switch). Their drawings and hit targets are part of the content.
    const adornments = sectionSummary ? '.toggle-icon,.collapsible-icon,.step-chevron,.button-icon,.btn-icon' : '.button-badge,.type-badge,.format-badge,.resource-badge,.toggle-icon,.collapsible-icon,.class-icon,.youtube-logo,.youtube-play-icon,.button-icon,.btn-icon,svg,img[alt=""],span[aria-hidden="true"]';
    control.querySelectorAll(adornments).forEach(node => {
      if (!node.closest('mjx-container,.katex,[data-button-content]')) node.remove();
    });
    const walker = document.createTreeWalker(control, NodeFilter.SHOW_TEXT);
    let node;
    while ((node = walker.nextNode())) {
      const original = node.nodeValue;
      // Preserve whitespace between inline notation nodes.
      const cleaned = original.trim() ? original.replace(decoration, '') : original;
      if (cleaned !== node.nodeValue) node.nodeValue = cleaned;
    }
    let text = control.textContent.trim();
    const named = accessibleLabel(control);
    const derived = labelsFromNames.get(control);
    if (derived && text !== derived) labelsFromNames.delete(control);
    if (text === named) labelsFromNames.set(control, named);
    if ((derived && text === derived) || !text || symbolOnly.test(text)) {
      if (named) {
        // Icon-only controls now expose their existing accessible wording.
        let label = control.querySelector(':scope > .button-label');
        if (!label) { label = document.createElement('span'); label.className = 'button-label'; control.replaceChildren(label); }
        if (label.textContent !== named) label.textContent = named;
        labelsFromNames.set(control, named);
        text = named;
      }
    }
    if (!control.querySelector(':scope > .button-label')) {
      const children = [...control.childNodes].filter(n => n.nodeType !== 3 || n.textContent.trim());
      // Keep native summary headings and compound layouts in their own boxes.
      if (!sectionSummary && children.length === 1 && children[0].nodeType === 1) children[0].classList.add('button-label');
      else {
        const label = document.createElement('span'); label.className = 'button-label';
        label.append(...control.childNodes); control.append(label);
      }
    }
    control.classList.add('button-control');
    control.style.setProperty('--button-icon', `url("${new URL('../svg/link-buttons/' + iconFor(control, text) + '.svg', scriptURL).href}")`);
    signatures.set(control, signature(control));
  }
  function scan(root) {
    if (root.nodeType === 3) { root.parentElement?.closest(selector) && enhance(root.parentElement.closest(selector)); return; }
    if (![1, 9, 11].includes(root.nodeType)) return;
    if (root.matches?.(selector)) enhance(root);
    root.querySelectorAll(selector).forEach(enhance);
  }
  function start() {
    scan(document);
    const observer = new MutationObserver(records => {
      const controls = new Set();
      for (const record of records) {
        if (record.type === 'attributes' && record.target.matches('.button-control--graphic:not([role="button"])')) {
          record.target.querySelector(':scope > .button-label')?.remove();
          record.target.classList.remove('button-control', 'button-control--graphic');
          record.target.style.removeProperty('--button-icon');
        }
        const owner = (record.target.nodeType === 3 ? record.target.parentElement : record.target).closest?.(selector);
        if (owner) controls.add(owner);
        if (record.type === 'childList') record.addedNodes.forEach(scan);
        if (record.type === 'attributes') scan(record.target);
      }
      controls.forEach(enhance);
    });
    observer.observe(document.documentElement, {subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: ['class', 'role', 'aria-label', 'aria-labelledby', 'aria-expanded', 'aria-busy', 'title', 'data-button-icon', ...(gradeSections ? ['open'] : [])]});
    window.ButtonStructure = {enhance, scan};
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start, {once: true});
  else start();
})();
