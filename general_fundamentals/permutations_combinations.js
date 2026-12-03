/* One recursive model supplies the diagrams, paths, partitions, and counts. */
(() => {
  'use strict';
  const LETTERS = ['A', 'B', 'C', 'D', 'E'];
  const COLORS = { A: '#1d4ed8', B: '#b45309', C: '#047857', D: '#7e22ce', E: '#be185d' };
  const factorial = n => n < 2 ? 1 : n * factorial(n - 1);
  function choiceTree(objects, length = objects.length, prefix = '') {
    return { prefix, depth: prefix.length, children: prefix.length === length ? [] : objects.filter(x => !prefix.includes(x)).map(x => choiceTree(objects, length, prefix + x)) };
  }
  const outcomes = node => node.children.length ? node.children.flatMap(outcomes) : [node.prefix];
  const arrangements = (objects, k = objects.length) => outcomes(choiceTree(objects, k));
  function groups(objects, k) {
    const map = new Map();
    arrangements(objects, k).forEach(order => {
      const key = [...order].sort().join('');
      if (!map.has(key)) map.set(key, []);
      map.get(key).push(order);
    });
    return [...map].map(([key, orders]) => ({ key, orders }));
  }
  const complement = (key, objects = LETTERS) => objects.filter(x => !key.includes(x)).join('');
  // Finite rendering bounds: 0.1%–1600%; even the full tree stays below 94,000px tall.
  const ZOOM_MIN = .001, ZOOM_MAX = 16, ZOOM_FACTOR = 1.1;
  const clampZoom = value => Number.isFinite(value) && value > 0 ? Math.max(ZOOM_MIN, Math.min(ZOOM_MAX, value)) : null;
  const zoomPercent = zoom => `${Number((zoom * 100).toFixed(zoom * 100 < 10 ? 2 : 1))}%`;
  // Column positions never depend on n, k, focus, or the number of leaves.
  const depthX = depth => 60 + depth * 155;
  function layoutTree(tree, { complete = true, first = 'A', members = '', k = 5 } = {}) {
    const nodes = [], edges = []; let leaf = 0;
    function place(node) {
      let children = node.children;
      if (!complete && members) children = children.filter(c => c.depth > k || [...c.prefix].every(x => members.includes(x)));
      else if (!complete && node.depth === 1 && node.prefix !== first) children = [];
      const copy = { prefix: node.prefix, depth: node.depth, x: depthX(node.depth), y: 0, collapsed: children.length === 0 && node.children.length > 0 };
      nodes.push(copy);
      if (!children.length) copy.y = 75 + leaf++ * 48;
      else {
        const placed = children.map(place);
        copy.y = (placed[0].y + placed.at(-1).y) / 2;
        if (!complete && !members && node.depth === 0) copy.y = placed.find(x => x.prefix === first)?.y ?? copy.y;
        placed.forEach(to => edges.push({ from: copy, to }));
      }
      return copy;
    }
    place(tree);
    return { nodes, edges, width: 1010, height: Math.max(240, 110 + leaf * 48) };
  }
  const model = { LETTERS, factorial, choiceTree, outcomes, arrangements, groups, complement, layoutTree, ZOOM_MIN, ZOOM_MAX, ZOOM_FACTOR, clampZoom, zoomPercent };
  if (typeof module !== 'undefined' && module.exports) module.exports = model;
  if (typeof document === 'undefined') return;

  const $ = id => document.getElementById(id);
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  const fullTree = choiceTree(LETTERS);
  const steps = [
    ...LETTERS.map((_, i) => ({ type: 'full', n: i + 1, title: 'Full arrangements' })),
    { type: 'count', title: 'Multiplication & factorial' },
    ...[5, 4, 3, 2, 1].map(k => ({ type: 'ordered', k, title: 'Ordered selections' })),
    { type: 'groups', title: 'Combinations' },
    { type: 'complement', k: 4, title: 'Combinations · complements' },
    { type: 'complement', k: 3, title: 'Combinations · complements' }
  ];
  const state = { step: 0, visited: new Set([0]), complete: false, root: 'A', path: '', factor: 0, inherited: false, zoom: 1, timer: null, animation: null, paused: false,
    countN: 1, countSeen: 1, factorialShown: false, countWalk: 0, orderedRule: 0,
    groupK: 4, groupKey: 'ABCD', merged: false, formulaStage: 0,
    swapped: false, pair: '', complementShown: new Set() };
  let diagram;
  const step = () => steps[state.step];
  const tn = () => step().type === 'full' ? step().n : step().type === 'count' ? state.countN : 5;
  const tk = () => ['full', 'count'].includes(step().type) ? tn() : step().type === 'ordered' ? step().k : step().type === 'groups' ? state.groupK : 5;
  const letters = () => LETTERS.slice(0, tn());
  const orders = () => arrangements(letters(), tk());
  const groupMode = () => step().type === 'groups';
  const countMode = () => ['count', 'ordered'].includes(step().type);
  const token = x => `<span class="object ${x}">${x}</span>`;
  const tokens = key => `<span class="letters">${[...key].map(token).join('')}</span>`;
  const setText = key => `{${[...key].join(', ')}}`;
  const product = (n, k = n) => Array.from({ length: k }, (_, i) => n - i).join(' × ');
  const groupOrders = () => groups(LETTERS, tk()).find(g => g.key === state.groupKey).orders;

  function stopAnimation() {
    clearTimeout(state.timer); state.timer = null; state.animation = null; state.paused = false;
    document.querySelector('.merging')?.classList.remove('merging');
    $('pause').disabled = true; $('pause').textContent = 'Pause';
  }
  function go(index) {
    if (index < 0 || index >= steps.length) return;
    stopZoomHold();
    stopAnimation(); state.step = index; state.visited.add(index); state.root = LETTERS[tn() - 1];
    state.path = ''; state.factor = 0; state.inherited = false; state.complete = false; state.swapped = false; state.pair = ''; state.zoom = 1;
    $('column-message').textContent = ''; $('column-message').removeAttribute('aria-label'); $('path-status').textContent = '';
    renderLesson(); $('lesson-title').focus({ preventScroll: true });
    if (['full', 'ordered'].includes(step().type)) replay();
  }
  function renderNav() {
    $('progress-text').textContent = `${state.step + 1} / ${steps.length}`;
    $('lesson-progress').value = state.step + 1; $('lesson-progress').max = steps.length;
    $('step-links').innerHTML = steps.map((s, i) => `<button type="button" data-step="${i}" ${state.visited.has(i) ? '' : 'disabled'} ${i === state.step ? 'aria-current="step"' : ''} aria-label="Step ${i + 1}, ${s.title}${s.n ? `, n equals ${s.n}` : s.k ? `, k equals ${s.k}` : ''}">${i + 1}</button>`).join('');
    $('previous').disabled = state.step === 0; $('next').disabled = state.step === steps.length - 1;
  }
  function renderLesson() {
    renderNav(); $('lesson-title').textContent = step().title;
    const type = step().type;
    $('tree-section').hidden = type === 'complement';
    $('case-controls').innerHTML = type === 'full' ? `<span>n = ${tn()}</span>` : type === 'count' ? `<label>n <select id="count-n">${Array.from({ length: state.countSeen }, (_, i) => `<option ${tn() === i + 1 ? 'selected' : ''}>${i + 1}</option>`).join('')}</select></label>` : type === 'ordered' ? `<label>k <select id="ordered-k">${[5, 4, 3, 2, 1].map(v => `<option ${tk() === v ? 'selected' : ''} ${state.visited.has(11 - v) ? '' : 'disabled'}>${v}</option>`).join('')}</select></label><span>n = 5</span>` : type === 'groups' ? `<label>k <select id="group-k">${[5, 4, 3, 2, 1].map(v => `<option ${tk() === v ? 'selected' : ''}>${v}</option>`).join('')}</select></label><span>n = 5</span>` : `<span>${step().k} ↔ ${5 - step().k}</span>`;
    if (type !== 'complement') renderTreeSection();
    renderInvestigation(); renderCheck();
  }
  function renderTreeSection() {
    if (!letters().includes(state.root)) state.root = letters().at(-1);
    $('outcome-total').textContent = orders().length;
    $('outcome-total').setAttribute('aria-label', `${orders().length} ordered outcomes`);
    $('available-objects').innerHTML = letters().map(token).join('');
    $('branch-select').innerHTML = letters().map(x => `<option ${x === state.root ? 'selected' : ''}>${x}</option>`).join('');
    $('branch-select').parentElement.hidden = state.complete || groupMode();
    $('view-toggle').textContent = state.complete ? 'Focused tree' : 'Complete tree';
    $('view-toggle').setAttribute('aria-pressed', String(state.complete));
    $('inherited').hidden = step().type !== 'full' || tn() === 1;
    $('column-message').hidden = !countMode();
    if (!state.factor) { $('column-message').textContent = ''; $('column-message').removeAttribute('aria-label'); }
    renderFactors(); renderPrevious(); renderTree(); renderTrace(); renderOutcomes();
  }
  function renderFactors() {
    $('factor-panel').hidden = !countMode(); if (!countMode()) return;
    $('factor-panel').innerHTML = `<div class="factor-row">${Array.from({ length: tn() }, (_, i) => `${i ? '<span aria-hidden="true">×</span>' : ''}<button class="factor ${i >= tk() ? 'unused' : ''}" data-factor="${i + 1}" type="button" aria-label="Decision ${i + 1}, ${tn() - i} outgoing choices per parent${i >= tk() ? ', cancelled unused factor' : ''}" aria-pressed="false">${tn() - i}</button>`).join('')}<span>= <strong>${orders().length}</strong></span>${step().type === 'count' ? '<button id="walk" type="button" aria-label="Walk through choices and cumulative path counts">Choices</button>' : ''}</div>${step().type === 'count' ? '<div id="walkthrough" class="walkthrough" aria-live="polite"></div>' : ''}`;
    if (step().type === 'count') renderWalk();
  }
  function renderWalk() {
    const d = state.countWalk;
    $('walkthrough').innerHTML = d ? `<span>Choices</span><span>${Array.from({ length: d }, (_, i) => tn() - i).join(' → ')}</span><span>Paths</span><span>${Array.from({ length: d }, (_, i) => arrangements(letters(), i + 1).length).join(' → ')}</span>` : '';
  }
  function renderTree() {
    diagram = layoutTree(tn() === 5 ? fullTree : choiceTree(letters()), { complete: state.complete, first: state.root, members: groupMode() ? state.groupKey : '', k: tk() });
    const { nodes, edges, width, height } = diagram;
    $('tree-canvas').innerHTML = `<svg xmlns="http://www.w3.org/2000/svg" width="${width * state.zoom}" height="${height * state.zoom}" viewBox="0 0 ${width} ${height}" role="group" aria-label="${state.complete ? 'Complete' : 'Focused'} left-to-right tree, ${tn()} objects, ${tk()} active decisions">
      <title>Choose from left to right; record letters in choice order</title>
      ${Array.from({ length: tn() }, (_, i) => `<g data-column="${i + 1}" class="tree-column ${i >= tk() ? 'inactive' : ''}" ${countMode() ? `role="button" tabindex="0" aria-label="Decision ${i + 1}, factor ${tn() - i}${i >= tk() ? ', unused' : ''}"` : ''}><rect class="column-band" x="${depthX(i + 1) - 30}" y="0" width="60" height="${height}"/><text class="column-label" x="${depthX(i + 1)}" y="28">${i + 1}</text></g>`).join('')}
      ${tk() < tn() ? `<line class="stop-line" x1="${depthX(tk()) + 120}" x2="${depthX(tk()) + 120}" y1="40" y2="${height}"/><text class="column-label" x="${depthX(tk()) + 120}" y="28">k = ${tk()}</text>` : ''}
      ${edges.map(e => `<path data-edge="${e.to.prefix}" data-depth="${e.to.depth}" class="tree-edge ${e.to.depth > tk() ? 'inactive' : ''}" d="M ${e.from.x + 22} ${e.from.y} C ${e.from.x + 65} ${e.from.y}, ${e.to.x - 65} ${e.to.y}, ${e.to.x - 22} ${e.to.y}"/>`).join('')}
      ${nodes.map(node => node.depth ? `<g class="tree-node ${node.depth > tk() ? 'inactive' : ''}" data-prefix="${node.prefix}" data-depth="${node.depth}" role="button" tabindex="${node.depth <= tk() ? 0 : -1}" aria-disabled="${node.depth > tk()}" aria-label="${node.prefix}, choose ${node.prefix.at(-1)} at decision ${node.depth}" style="--node-color:${COLORS[node.prefix.at(-1)]}" transform="translate(${node.x},${node.y})"><circle r="22"/><text>${node.prefix.at(-1)}</text></g>${node.collapsed ? `<text class="branch-note" x="${node.x + (tk() === 1 ? 58 : 38)}" y="${node.y + 5}">+</text>` : ''}` : `<circle data-root="" cx="${node.x}" cy="${node.y}" r="7" fill="#2e4057"/>`).join('')}
      ${nodes.filter(node => node.depth === tk() && (!node.collapsed || tk() === 1)).map(node => `<path class="outcome-link" data-link="${node.prefix}" d="M ${node.x + 22} ${node.y} h 10"/><text class="svg-order" role="button" tabindex="0" data-order="${node.prefix}" x="${node.x + 38}" y="${node.y + 6}" text-anchor="start" aria-label="Reveal arrangement ${node.prefix}">${[...node.prefix].map(x => `<tspan fill="${COLORS[x]}">${x}</tspan>`).join('')}</text>`).join('')}
    </svg>`;
    syncZoom();
    paintPath(); if (state.factor) highlightFactor(state.factor, false);
    const scroll = $('tree-scroll'); scroll.scrollLeft = 0;
    const target = nodes.find(node => node.depth === 0);
    scroll.scrollTop = Math.max(0, (target?.y || 75) * state.zoom - scroll.clientHeight / 2);
    updateViewStatus();
  }
  function syncZoom() {
    const slider = $('zoom'), value = Math.log(state.zoom);
    // Expand beyond the current endpoints, leaving room for more slider travel.
    if (value < Number(slider.min)) slider.min = Math.max(Math.log(ZOOM_MIN), value - Math.log(2));
    if (value > Number(slider.max)) slider.max = Math.min(Math.log(ZOOM_MAX), value + Math.log(2));
    slider.value = value;
    const percentage = zoomPercent(state.zoom);
    slider.setAttribute('aria-valuetext', percentage);
    $('zoom-value').textContent = percentage;
  }
  function setZoom(value) {
    const next = clampZoom(value), svg = $('tree-canvas').querySelector('svg');
    if (next === null || !svg || !diagram) return;
    const scroll = $('tree-scroll'), viewport = scroll.getBoundingClientRect(), before = svg.getBoundingClientRect();
    const centerX = viewport.left + scroll.clientLeft + scroll.clientWidth / 2;
    const centerY = viewport.top + scroll.clientTop + scroll.clientHeight / 2;
    const x = (centerX - before.left) / state.zoom, y = (centerY - before.top) / state.zoom;
    state.zoom = next;
    // Resize the existing SVG: hit targets, highlights, focus and lesson state survive.
    svg.setAttribute('width', diagram.width * next);
    svg.setAttribute('height', diagram.height * next);
    const after = svg.getBoundingClientRect();
    scroll.scrollLeft += after.left + x * next - centerX;
    scroll.scrollTop += after.top + y * next - centerY;
    syncZoom(); updateViewStatus();
  }
  const zoomBy = direction => setZoom(state.zoom * ZOOM_FACTOR ** direction);
  let zoomHold = null;
  function stopZoomHold() {
    if (!zoomHold) return;
    const hold = zoomHold; zoomHold = null;
    clearTimeout(hold.timer);
    if (hold.button.hasPointerCapture(hold.pointerId)) hold.button.releasePointerCapture(hold.pointerId);
  }
  function bindZoomButton(id, direction) {
    const button = $(id);
    let suppressPointerClick = false;
    button.addEventListener('pointerdown', e => {
      if (!e.isPrimary || e.button !== 0) return;
      stopZoomHold(); e.preventDefault(); button.focus({ preventScroll: true });
      suppressPointerClick = true;
      button.setPointerCapture(e.pointerId);
      const hold = { button, pointerId: e.pointerId, timer: null };
      zoomHold = hold; zoomBy(direction);
      const repeat = () => {
        if (zoomHold !== hold) return;
        zoomBy(direction); hold.timer = setTimeout(repeat, 80);
      };
      hold.timer = setTimeout(repeat, 350);
    });
    button.addEventListener('click', e => {
      if ((e.detail > 0 || e.pointerType) && suppressPointerClick) { suppressPointerClick = false; return; }
      zoomBy(direction); // Native Enter/Space and assistive-technology activation.
    });
    ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(type => button.addEventListener(type, stopZoomHold));
    button.addEventListener('contextmenu', e => e.preventDefault());
  }
  function updateViewStatus() {
    if (!diagram || $('tree-section').hidden) return;
    const region = $('tree-scroll');
    const visible = diagram.nodes.filter(x => x.depth === tk() && (!x.collapsed || tk() === 1)).length;
    const cropped = region.scrollHeight > region.clientHeight + 2 || region.scrollWidth > region.clientWidth + 2;
    $('view-status').textContent = `${state.complete ? 'Complete tree' : `Focused · ${visible} / ${orders().length}`}${cropped ? ' · Partial viewport' : ''}`;
  }
  function paintPath() {
    document.querySelectorAll('[data-prefix]').forEach(el => {
      el.classList.toggle('on-path', !!state.path && state.path.startsWith(el.dataset.prefix));
      el.classList.toggle('inherited', state.inherited && el.dataset.prefix.startsWith(letters().at(-1)));
    });
    document.querySelectorAll('[data-edge]').forEach(el => {
      const p = el.dataset.edge;
      el.classList.toggle('on-path', !!state.path && state.path.startsWith(p));
      el.classList.toggle('inherited', state.inherited && p.startsWith(letters().at(-1)));
      el.classList.toggle('other-tree', state.inherited && p.length === 1 && p !== letters().at(-1));
      el.classList.toggle('forced', tk() === 4 && state.path.length === 4 && p.startsWith(state.path) && p.length === 5);
    });
    document.querySelectorAll('[data-order]').forEach(el => {
      el.setAttribute('aria-pressed', String(el.dataset.order === state.path));
      el.classList.toggle('on-path', el.dataset.order === state.path);
    });
    document.querySelectorAll('[data-link]').forEach(el => el.classList.toggle('on-path', el.dataset.link === state.path));
    document.querySelectorAll('[data-group]').forEach(el => el.setAttribute('aria-pressed', String(el.dataset.group === state.groupKey)));
    document.querySelectorAll('[data-group-order]').forEach(el => el.classList.toggle('linked', el.dataset.groupOrder === state.path));
    document.querySelectorAll('[data-group-link]').forEach(el => el.classList.toggle('on-path', el.dataset.groupLink === state.path));
  }
  function choosePath(prefix, reveal = true) {
    if (prefix.length > tk()) return;
    state.path = prefix; state.inherited = false; $('previous-map').hidden = true;
    let redraw = false;
    if (prefix && !state.complete && !groupMode() && prefix[0] !== state.root) { state.root = prefix[0]; redraw = true; }
    if (groupMode() && prefix.length === tk()) {
      const key = [...prefix].sort().join('');
      if (key !== state.groupKey) { state.groupKey = key; renderGroups(); renderCheck(); redraw = !state.complete; }
    }
    if (groupMode() && !state.complete && [...prefix].some(x => !state.groupKey.includes(x))) {
      state.complete = true; renderTreeSection(); redraw = false;
    }
    if (redraw) renderTree();
    paintPath(); renderTrace();
    $('path-status').textContent = prefix ? `${[...prefix].join(', then ')}. Recorded ${prefix}${prefix.length === tk() ? ', complete.' : '.'}` : 'Choose the first letter.';
    if (reveal && prefix) {
      const node = diagram.nodes.find(x => x.prefix === prefix), scroll = $('tree-scroll');
      if (node) {
        const x = node.x * state.zoom, y = node.y * state.zoom;
        scroll.scrollTop = Math.max(0, y - scroll.clientHeight / 2);
        if (x < scroll.scrollLeft + 80 || x > scroll.scrollLeft + scroll.clientWidth - 30) scroll.scrollLeft = Math.max(0, x - scroll.clientWidth / 2);
      }
    }
  }
  function renderTrace() {
    $('trace-record').textContent = state.path || '—';
    $('trace-choices').innerHTML = state.path.length < tk() ? letters().filter(x => !state.path.includes(x)).map(x => `<button type="button" data-trace="${x}" aria-label="Choose ${x} next">${token(x)}</button>`).join('') : '<span aria-label="Completed arrangement">✓</span>';
    $('trace-back').disabled = !state.path; $('trace-reset').disabled = !state.path;
    $('forced-choice').textContent = tk() === 4 && state.path.length === 4 ? `${state.path} ↔ ${state.path}${complement(state.path)}` : '';
  }
  function renderOutcomes() {
    const all = orders();
    $('gallery-title').textContent = `Arrangements · ${all.length}`;
    $('gallery').innerHTML = all.map(o => `<button type="button" data-order="${o}" aria-label="Reveal path ${o}" aria-pressed="${o === state.path}">${tokens(o)}</button>`).join('');
    $('path-table').innerHTML = `<table><caption class="sr-only">Every valid ordered selection; decisions proceed left to right on the diagram.</caption><thead><tr><th>Path</th>${Array.from({ length: tk() }, (_, i) => `<th>Choice ${i + 1}</th>`).join('')}<th>Members</th><th>Omitted</th></tr></thead><tbody>${all.map(o => `<tr><td><button type="button" data-order="${o}" aria-label="Reveal path ${o}">${o}</button></td>${[...o].map(x => `<td>${x}</td>`).join('')}<td>${setText([...o].sort().join(''))}</td><td>${complement(o, letters()) || '∅'}</td></tr>`).join('')}</tbody></table>`;
  }
  function highlightFactor(depth, announce = true) {
    if (!countMode()) return;
    state.factor = depth;
    document.querySelectorAll('[data-factor]').forEach(el => {
      el.classList.toggle('highlight', Number(el.dataset.factor) === depth);
      el.setAttribute('aria-pressed', String(Number(el.dataset.factor) === depth));
    });
    document.querySelectorAll('[data-column]').forEach(el => el.querySelector('rect').classList.toggle('active-column', Number(el.dataset.column) === depth));
    const representative = groupMode() && !state.complete ? groupOrders()[0] : state.root + letters().filter(x => x !== state.root).join('');
    const parent = representative.slice(0, depth - 1);
    let count = 0;
    document.querySelectorAll('[data-edge]').forEach(el => {
      const match = el.dataset.edge.length === depth && el.dataset.edge.slice(0, -1) === parent;
      el.classList.toggle('representative', match); if (match) count++;
    });
    document.querySelectorAll('[data-prefix]').forEach(el => el.classList.toggle('parent', el.dataset.prefix === parent));
    const root = document.querySelector('[data-root]');
    if (root) root.setAttribute('fill', depth === 1 ? '#b45309' : '#2e4057');
    if (announce) $('column-message').textContent = `${count} / ${tn() - depth + 1}${depth > tk() ? ' · Omitted' : ''}`;
    if (announce) {
      const node = diagram.nodes.find(x => x.prefix === parent);
      if (node) $('tree-scroll').scrollTop = Math.max(0, node.y * state.zoom - $('tree-scroll').clientHeight / 2);
    }
    $('column-message').setAttribute('aria-label', `Decision ${depth}: ${tn() - depth + 1} choices per parent, ${count} shown from the highlighted parent. ${depth > tk() ? 'This factor is cancelled.' : 'The factor counts outgoing branches from one parent, not total nodes in the column.'}`);
  }
  function renderPrevious() {
    $('previous-map').hidden = !state.inherited; if (!state.inherited) return;
    const prev = choiceTree(letters().slice(0, -1)), positioned = layoutTree(prev);
    const px = d => 30 + d * 55, py = y => 25 + (y - 75) * .65;
    const old = letters().slice(0, -1).join('');
    $('previous-map').innerHTML = `<button type="button" data-prev-case="${state.step - 1}" aria-label="Revisit the preceding full tree">n = ${tn() - 1}</button><div class="previous-shape" tabindex="0" role="region" aria-label="Complete previous left-to-right tree, now the subtree after choosing ${letters().at(-1)}"><svg width="280" height="${Math.max(70, positioned.height * .65)}" role="img" aria-label="Every arrangement of ${old}, choosing from left to right"><title>Previous tree: choose from left to right</title>${positioned.edges.map(e => `<path d="M ${px(e.from.depth)} ${py(e.from.y)} L ${px(e.to.depth)} ${py(e.to.y)}" fill="none" stroke="#b9a7d6"/>`).join('')}${positioned.nodes.filter(x => x.depth).map(x => `<text x="${px(x.depth)}" y="${py(x.y) + 5}" text-anchor="middle" fill="${COLORS[x.prefix.at(-1)]}" font-size="16">${x.prefix.at(-1)}</text>`).join('')}</svg></div><span>⟷</span><strong>${letters().at(-1)} · ${tokens(old)}</strong><span>${letters().map(() => factorial(tn() - 1)).join(' + ')} = ${orders().length}</span>`;
  }
  function renderInvestigation() {
    $('investigation').innerHTML = '';
    const type = step().type;
    if (type === 'count') {
      $('investigation').innerHTML = `<div class="equations"><div class="calculation-stack">${Array.from({ length: state.countSeen }, (_, i) => `<button type="button" data-count-n="${i + 1}" ${i + 1 === tn() ? 'aria-pressed="true"' : ''}>${product(i + 1)} = ${factorial(i + 1)}</button>`).join('')}</div>${state.countSeen < 5 ? '<button id="next-product" type="button">Next calculation</button>' : state.factorialShown ? '<div class="formula">n! = n × (n−1) × … × 2 × 1</div>' : '<button id="factorial-rule" type="button">n!</button>'}</div>`;
    } else if (type === 'ordered') {
      const explored = [5, 4, 3, 2, 1].filter(v => state.visited.has(11 - v));
      $('investigation').innerHTML = `<div class="equations"><div class="calculation-stack">${explored.map(v => `<button type="button" data-ordered-k="${v}" ${v === tk() ? 'aria-pressed="true"' : ''}>k = ${v}: ${product(5, v)} = ${arrangements(LETTERS, v).length}</button>`).join('')}</div>${explored.length === 5 ? `<div>${state.orderedRule > 0 ? '<div class="formula">P(5,k) = 5! / (5−k)!</div>' : ''}${state.orderedRule > 1 ? '<div class="formula">P(n,k) = n! / (n−k)!</div>' : ''}${state.orderedRule < 2 ? '<button id="ordered-rule" type="button">P(n,k)</button>' : ''}${state.orderedRule ? `<div class="formula" aria-label="Cancel the unused factors"><span class="fraction"><span>${product(5, tk())}${tk() < 5 ? ` × <s class="unused">(${product(5 - tk())})</s>` : ''}</span><span>${tk() < 5 ? `<s class="unused">${product(5 - tk())}</s>` : '0!'}</span></span> = ${orders().length}</div>${tk() === 5 ? '<div class="formula">0! = 1</div>' : ''}` : ''}</div>` : ''}</div>`;
    } else if (type === 'groups') renderGroups();
    else if (type === 'complement') renderComplements();
  }
  function comparisonTable() {
    return `<div class="table-scroll"><table><thead><tr><th>k</th><th>Ordered</th><th>Orders/group</th><th>Groups</th></tr></thead><tbody>${[5, 4, 3, 2, 1].map(v => `<tr class="${v === tk() ? 'current' : ''}"><td><button data-group-k="${v}" type="button" aria-label="Explore k equals ${v}">${v}</button></td><td>${arrangements(LETTERS, v).length}</td><td>${factorial(v)}</td><td>${groups(LETTERS, v).length}</td></tr>`).join('')}</tbody></table></div>`;
  }
  function renderGroups() {
    const all = groups(LETTERS, tk()), chosen = all.find(g => g.key === state.groupKey);
    $('investigation').innerHTML = `<div class="group-top"><strong>${setText(chosen.key)}</strong><button id="merge" type="button">${state.merged ? 'Expand orders' : 'Group by members'}</button></div>
      <div class="group-board ${state.merged ? 'merged' : ''}"><svg class="group-connections" aria-hidden="true"></svg>
        <div class="merge-source" ${state.merged ? 'hidden' : ''} aria-label="All ${chosen.orders.length} orders of ${chosen.key}">${chosen.orders.map(o => `<button class="mini-arrangement" type="button" data-group-order="${o}" aria-label="Reveal tree path ${o}">${o}</button>`).join('')}</div>
        <div class="membership-bridge" aria-hidden="true"><span>${chosen.orders.length}</span><svg viewBox="0 0 90 32"><path d="M0 2 Q45 2 90 16 M0 10 L90 16 M0 22 L90 16 M0 30 Q45 30 90 16"/></svg><span>1</span></div>
        <div class="membership-row">${all.map(g => `<button class="group-card" type="button" data-group="${g.key}" aria-pressed="${g.key === chosen.key}" aria-label="Expand ${g.orders.length} orders and paths for ${setText(g.key)}; omitted ${complement(g.key) || 'none'}"><span class="members">${setText(g.key)}</span><small>Omitted ${complement(g.key) || '∅'}</small><span>${g.orders.length} → 1</span></button>`).join('')}</div>
      </div>
      <div class="group-layout"><div><div class="formula" aria-label="Ordered outcomes divided by orders per group equals groups">${orders().length} ÷ ${factorial(tk())} = ${all.length}</div>${state.formulaStage > 0 ? '<div class="formula">C(5,k) = P(5,k) / k!</div>' : ''}${state.formulaStage > 1 ? '<div class="formula">C(5,k) = 5! / [k!(5−k)!]</div>' : ''}${state.formulaStage > 2 ? '<div class="formula">C(n,k) = n! / [k!(n−k)!]</div><div class="formula"><span class="binomial" aria-label="n choose k"><span>n</span><span>k</span></span> = C(n,k) · n choose k</div>' : ''}${state.formulaStage < 3 && state.merged ? '<button id="group-rule" type="button">C(n,k)</button>' : ''}</div>${comparisonTable()}</div>`;
    paintPath();
    requestAnimationFrame(drawGroupConnections);
    $('investigation').querySelector('.merge-source').addEventListener('scroll', drawGroupConnections);
  }
  function drawGroupConnections() {
    if (!groupMode()) return;
    const board = document.querySelector('.group-board'), source = board?.querySelector('.merge-source');
    if (!board || !source) return;
    const svg = board.querySelector('.group-connections'), box = board.getBoundingClientRect();
    const target = board.querySelector(`[data-group="${state.groupKey}"]`).getBoundingClientRect();
    const clip = source.getBoundingClientRect(), x = target.left + target.width / 2 - box.left, y = target.top - box.top;
    svg.setAttribute('viewBox', `0 0 ${box.width} ${box.height}`);
    svg.innerHTML = state.merged ? '' : [...source.querySelectorAll('[data-group-order]')].map(el => {
      const r = el.getBoundingClientRect();
      if (r.bottom > clip.bottom + 1 || r.top < clip.top - 1) return '';
      const sx = r.left + r.width / 2 - box.left, sy = r.bottom - box.top;
      return `<path data-group-link="${el.dataset.groupOrder}" class="${el.dataset.groupOrder === state.path ? 'on-path' : ''}" d="M${sx} ${sy} C${sx} ${y - 15},${x} ${y - 15},${x} ${y}"/>`;
    }).join('');
  }
  function setGroupK(value) {
    stopAnimation(); state.groupK = value; state.groupKey = LETTERS.slice(0, value).join(''); state.path = ''; state.factor = 0; state.merged = false;
    renderLesson();
  }
  function startMerge() {
    stopAnimation();
    if (state.merged) { state.merged = false; renderGroups(); return; }
    const source = $('investigation').querySelector('.merge-source');
    source.scrollTop = 0;
    const target = $('investigation').querySelector(`[data-group="${state.groupKey}"]`).getBoundingClientRect();
    source.querySelectorAll('.mini-arrangement').forEach(el => {
      const bounds = el.getBoundingClientRect();
      el.style.setProperty('--merge-x', `${target.left + target.width / 2 - bounds.left - bounds.width / 2}px`);
      el.style.setProperty('--merge-y', `${target.top + target.height / 2 - bounds.top - bounds.height / 2}px`);
    });
    startAnimation('merge', [1]);
  }
  function renderComplements() {
    const base = step().k, pairs = groups(LETTERS, base);
    if (!state.pair) state.pair = pairs[0].key;
    const selected = state.swapped ? complement(state.pair) : state.pair, omitted = complement(selected);
    $('outcome-total').textContent = pairs.length;
    $('outcome-total').setAttribute('aria-label', `${pairs.length} complementary pairs`);
    $('investigation').innerHTML = `<div class="complement-heading"><span class="selected-style">Selected ${tokens(selected)}</span><span>↔</span><span class="omitted-style">Omitted ${tokens(omitted)}</span><button id="swap" type="button">Swap selected and omitted</button></div>
      <div class="complement-grid">${pairs.map(g => {
        const s = state.swapped ? complement(g.key) : g.key, o = complement(s);
        return `<div class="complement-card ${state.pair === g.key ? 'active' : ''}"><button type="button" class="selected-style" data-pair="${g.key}" data-side="selected" aria-pressed="${state.pair === g.key}" aria-label="Selected ${s}; exact complement ${o}"><span class="pair-label">Selected</span><span class="pair-objects">${[...s].map(token).join('')}</span></button><span class="pair-connector" aria-hidden="true"></span><button type="button" class="omitted-style" data-pair="${g.key}" data-side="omitted" aria-pressed="${state.pair === g.key}" aria-label="Omitted ${o}; exact complement ${s}"><span class="pair-label">Omitted</span><span class="pair-objects">${[...o].map(token).join('')}</span></button></div>`;
      }).join('')}</div>${state.complementShown.has(base) ? `<div class="formula">C(5,${base}) = C(5,${5 - base}) = ${pairs.length}</div>${state.complementShown.has(4) && state.complementShown.has(3) ? '<div class="formula">C(n,k) = C(n,n−k)</div>' : ''}` : '<button id="complement-rule" type="button">C(n,k)</button>'}<span class="sr-only" role="status">Selected ${selected}. Omitted ${omitted}. ${state.swapped ? 'Swapped.' : 'Original roles.'}</span>`;
  }
  function renderCheck() {
    const type = step().type;
    if (type === 'full' && tn() < 5) {
      $('learning-check').innerHTML = `<form id="prediction-form"><label for="prediction">n = ${tn() + 1}: </label><input id="prediction" type="number" min="1" step="1" aria-label="Predict the number of full arrangements for ${tn() + 1} objects" required><span>= ?</span><button type="submit">Check</button><output id="check-feedback" class="feedback" aria-live="polite"></output></form>`;
    } else if (type === 'count') {
      $('learning-check').innerHTML = `<span aria-label="Match decision ${Math.min(3, tn())} to its factor">${Math.min(3, tn())} ↔ ?</span>${Array.from({ length: tn() }, (_, i) => `<button type="button" data-match-factor="${tn() - i}" aria-label="Match factor ${tn() - i} to decision ${Math.min(3, tn())}">${tn() - i}</button>`).join('')}<output id="check-feedback" class="feedback" aria-live="polite"></output>`;
    } else if (type === 'groups') {
      const sample = groupOrders()[0];
      $('learning-check').innerHTML = `<span aria-label="Match the members of arrangement ${sample}">${sample} ↔ ?</span>${groups(LETTERS, tk()).map(g => `<button data-match-group="${g.key}" type="button" aria-label="Match to members ${g.key}">${setText(g.key)}</button>`).join('')}<output id="check-feedback" class="feedback" aria-live="polite"></output>`;
    } else if (type === 'complement') {
      const key = step().k === 4 ? 'ABCD' : 'ACE';
      $('learning-check').innerHTML = `<span class="selected-style" aria-label="Match the complement of ${key}">${tokens(key)}</span><span>↔ ?</span>${(step().k === 4 ? ['A', 'D', 'E'] : ['AB', 'BD', 'CE']).map(x => `<button type="button" data-match-complement="${x}" aria-label="Match omitted ${x}">${tokens(x)}</button>`).join('')}<output id="check-feedback" class="feedback" aria-live="polite"></output>`;
    } else $('learning-check').innerHTML = '';
  }
  function advanceAnimation() {
    const a = state.animation; if (!a || state.paused) return;
    if (a.kind === 'merge') { state.merged = true; stopAnimation(); renderGroups(); $('merge').focus({ preventScroll: true }); return; }
    const item = a.items[a.index++];
    if (a.kind === 'path') choosePath(item);
    if (a.kind === 'count') { state.countWalk = item; highlightFactor(item); renderWalk(); }
    if (a.kind === 'complement') { state.pair = item; renderComplements(); }
    if (a.index >= a.items.length) { stopAnimation(); return; }
    state.timer = setTimeout(advanceAnimation, 1400);
  }
  function startAnimation(kind, items) {
    stopAnimation();
    if (reduced.matches) {
      if (kind === 'path') choosePath(items.at(-1));
      if (kind === 'count') { state.countWalk = items.at(-1); highlightFactor(items.at(-1)); renderWalk(); }
      if (kind === 'merge') { state.merged = true; renderGroups(); }
      if (kind === 'complement') { state.pair = items.at(-1); renderComplements(); }
      return;
    }
    state.animation = { kind, items, index: 0 }; $('pause').disabled = false;
    if (kind === 'merge') { document.querySelector('.group-board').classList.add('merging'); state.timer = setTimeout(advanceAnimation, 1200); }
    else advanceAnimation();
  }
  function replay() {
    if (step().type === 'complement') { startAnimation('complement', groups(LETTERS, step().k).map(g => g.key)); return; }
    const pool = groupMode() && !state.complete ? groupOrders() : orders();
    const target = state.path.length === tk() ? state.path : pool.find(o => o.startsWith(state.root)) || pool[0];
    choosePath(''); startAnimation('path', [...target].map((_, i) => target.slice(0, i + 1)));
  }
  function refreshCount(value) {
    stopAnimation(); state.countN = value; state.root = LETTERS[value - 1]; state.path = ''; state.factor = 0; state.countWalk = 0;
    renderLesson();
  }
  $('previous').addEventListener('click', () => go(state.step - 1));
  $('next').addEventListener('click', () => go(state.step + 1));
  $('view-toggle').addEventListener('click', () => { stopAnimation(); state.complete = !state.complete; renderTreeSection(); });
  $('branch-select').addEventListener('change', e => { stopAnimation(); state.root = e.target.value; state.path = ''; state.factor = 0; state.inherited = false; renderTreeSection(); });
  bindZoomButton('zoom-out', -1); bindZoomButton('zoom-in', 1);
  $('zoom').addEventListener('input', e => setZoom(Math.exp(Number(e.target.value))));
  $('zoom-controls').addEventListener('keydown', e => {
    if (!['zoom', 'zoom-out', 'zoom-in'].includes(e.target.id) || e.altKey || e.ctrlKey || e.metaKey) return;
    const direction = { ArrowLeft: -1, ArrowDown: -1, ArrowRight: 1, ArrowUp: 1 }[e.key];
    if (!direction) return;
    e.preventDefault(); stopZoomHold(); zoomBy(direction); // One increment per native repeat event.
  });
  $('zoom-controls').addEventListener('focusout', stopZoomHold);
  ['pointerup', 'pointercancel', 'blur', 'pagehide'].forEach(type => window.addEventListener(type, stopZoomHold));
  document.addEventListener('visibilitychange', () => { if (document.hidden) stopZoomHold(); });
  $('fit').addEventListener('click', () => {
    if (diagram) setZoom(Math.min(($('tree-scroll').clientWidth - 2) / diagram.width, ($('tree-scroll').clientHeight - 2) / diagram.height));
  });
  $('replay').addEventListener('click', replay);
  $('pause').addEventListener('click', () => {
    if (!state.animation) return;
    state.paused = !state.paused; $('pause').textContent = state.paused ? 'Resume' : 'Pause';
    document.querySelectorAll('.merging .mini-arrangement').forEach(el => { el.style.animationPlayState = state.paused ? 'paused' : 'running'; });
    if (state.paused) clearTimeout(state.timer); else state.timer = setTimeout(advanceAnimation, state.animation.kind === 'merge' ? 1200 : 1400);
  });
  $('inherited').addEventListener('click', () => { stopAnimation(); state.path = ''; state.root = letters().at(-1); state.inherited = !state.inherited; renderTreeSection(); });
  $('trace-back').addEventListener('click', () => { stopAnimation(); choosePath(state.path.slice(0, -1)); });
  $('trace-reset').addEventListener('click', () => { stopAnimation(); choosePath(''); });
  function treeAction(e) {
    const node = e.target.closest('[data-prefix]'), col = e.target.closest('[data-column]'), order = e.target.closest('[data-order]');
    if (node && node.getAttribute('aria-disabled') !== 'true') { stopAnimation(); choosePath(node.dataset.prefix); }
    else if (order) { stopAnimation(); choosePath(order.dataset.order); }
    else if (col) highlightFactor(Number(col.dataset.column));
  }
  $('tree-canvas').addEventListener('click', treeAction);
  $('tree-canvas').addEventListener('keydown', e => { if (['Enter', ' '].includes(e.key) && e.target.closest('[data-prefix], [data-column], [data-order]')) { e.preventDefault(); treeAction(e); } });
  document.addEventListener('click', e => {
    const find = selector => e.target.closest(selector);
    if (find('[data-step]')) { const i = Number(find('[data-step]').dataset.step); if (state.visited.has(i)) go(i); }
    if (find('[data-prev-case]')) go(Number(find('[data-prev-case]').dataset.prevCase));
    if (find('[data-trace]')) { stopAnimation(); choosePath(state.path + find('[data-trace]').dataset.trace); ($('trace-choices').querySelector('button') || $('trace-reset')).focus({ preventScroll: true }); }
    if (find('[data-order]') && !find('#tree-canvas')) { stopAnimation(); choosePath(find('[data-order]').dataset.order); }
    if (find('[data-group-order]')) { stopAnimation(); choosePath(find('[data-group-order]').dataset.groupOrder); }
    if (find('[data-factor]')) highlightFactor(Number(find('[data-factor]').dataset.factor));
    if (find('[data-count-n]')) refreshCount(Number(find('[data-count-n]').dataset.countN));
    if (find('#next-product')) { state.countSeen++; refreshCount(state.countSeen); }
    if (find('#factorial-rule')) { state.factorialShown = true; renderInvestigation(); }
    if (find('#walk')) startAnimation('count', Array.from({ length: tn() }, (_, i) => i + 1));
    if (find('[data-ordered-k]')) go(11 - Number(find('[data-ordered-k]').dataset.orderedK));
    if (find('#ordered-rule')) { state.orderedRule++; renderInvestigation(); }
    if (find('[data-group-k]')) setGroupK(Number(find('[data-group-k]').dataset.groupK));
    if (find('[data-group]')) {
      stopAnimation(); state.groupKey = find('[data-group]').dataset.group; state.path = ''; state.merged = false;
      renderGroups(); renderTree(); renderTrace(); renderCheck();
      $('investigation').querySelector(`[data-group="${state.groupKey}"]`)?.focus({ preventScroll: true });
    }
    if (find('#merge')) startMerge();
    if (find('#group-rule')) { state.formulaStage++; renderGroups(); }
    if (find('[data-pair]')) {
      stopAnimation();
      const key = find('[data-pair]').dataset.pair, side = find('[data-pair]').dataset.side;
      state.pair = key; renderComplements(); $('investigation').querySelector(`[data-pair="${key}"][data-side="${side}"]`).focus({ preventScroll: true });
    }
    if (find('#swap')) { stopAnimation(); state.swapped = !state.swapped; renderComplements(); $('swap').focus({ preventScroll: true }); }
    if (find('#complement-rule')) { state.complementShown.add(step().k); renderComplements(); }
    if (find('[data-match-factor]')) {
      const correct = tn() - Math.min(3, tn()) + 1, ok = Number(find('[data-match-factor]').dataset.matchFactor) === correct;
      $('check-feedback').textContent = ok ? '✓' : '↻'; highlightFactor(Math.min(3, tn()));
    }
    if (find('[data-match-group]')) {
      const ok = find('[data-match-group]').dataset.matchGroup === state.groupKey;
      $('check-feedback').textContent = ok ? '✓' : '↻';
      $('investigation').querySelector(`[data-group="${state.groupKey}"]`).classList.add('correction');
    }
    if (find('[data-match-complement]')) {
      const key = step().k === 4 ? 'ABCD' : 'ACE', ok = find('[data-match-complement]').dataset.matchComplement === complement(key);
      $('check-feedback').textContent = ok ? '✓' : '↻'; state.pair = key; renderComplements();
    }
  });
  document.addEventListener('change', e => {
    if (e.target.id === 'count-n') refreshCount(Number(e.target.value));
    if (e.target.id === 'ordered-k') go(11 - Number(e.target.value));
    if (e.target.id === 'group-k') setGroupK(Number(e.target.value));
  });
  ['pointerover', 'focusin'].forEach(event => document.addEventListener(event, e => { const f = e.target.closest('[data-factor]'); if (f) highlightFactor(Number(f.dataset.factor)); }));
  document.addEventListener('submit', e => {
    if (e.target.id !== 'prediction-form') return;
    e.preventDefault(); const correct = factorial(tn() + 1), ok = Number($('prediction').value) === correct;
    $('check-feedback').textContent = ok ? '✓' : `${tn() + 1} × ${factorial(tn())} = ${correct}`;
  });
  new ResizeObserver(() => { updateViewStatus(); drawGroupConnections(); }).observe($('tree-scroll'));
  reduced.addEventListener('change', () => { if (reduced.matches && state.animation) { const a = state.animation; startAnimation(a.kind, a.items); } });
  renderLesson(); replay();
})();
