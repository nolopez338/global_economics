// Run with: node --test general_fundamentals/permutations_combinations.test.cjs
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { LETTERS, factorial, choiceTree, outcomes, arrangements, groups, complement } = require('./permutations_combinations.js');

test('full trees expose every unique arrangement', () => {
  [1, 2, 6, 24, 120].forEach((expected, i) => {
    const letters = LETTERS.slice(0, i + 1), tree = choiceTree(letters), paths = outcomes(tree);
    assert.equal(paths.length, expected);
    assert.equal(new Set(paths).size, expected);
    assert.equal(paths.length, factorial(letters.length));
    const inherited = tree.children.find(child => child.prefix === letters.at(-1));
    assert.deepEqual(outcomes(inherited).map(p => p.slice(1)), arrangements(letters.slice(0, -1)));
  });
});
test('ordered outcomes have the exact stopping counts and no repeated objects', () => {
  [120, 120, 60, 20, 5].forEach((expected, i) => {
    const k = 5 - i, result = arrangements(LETTERS, k);
    assert.equal(result.length, expected);
    assert.equal(new Set(result).size, expected);
    result.forEach(order => { assert.equal(order.length, k); assert.equal(new Set(order).size, k); assert.ok([...order].every(x => LETTERS.includes(x))); });
    assert.equal(result.length, factorial(5) / factorial(5 - k));
  });
});
test('membership partitions the ordered outcomes into equal factorial-sized groups', () => {
  [1, 5, 10, 10, 5].forEach((expected, i) => {
    const k = 5 - i, result = groups(LETTERS, k);
    assert.equal(result.length, expected);
    result.forEach(g => { assert.equal(g.key.length, k); assert.equal(g.orders.length, factorial(k)); g.orders.forEach(order => assert.equal([...order].sort().join(''), g.key)); });
    assert.equal(result.flatMap(g => g.orders).length, arrangements(LETTERS, k).length);
  });
  const four = groups(LETTERS, 4).find(g => g.key === 'ABCD');
  ['ABCD', 'ABDC', 'BACD', 'DCBA'].forEach(x => assert.ok(four.orders.includes(x)));
});
test('complements are one-to-one, exhaustive and reversible', () => {
  for (let k = 0; k <= 5; k++) {
    const keys = groups(LETTERS, k).map(g => g.key), complements = keys.map(key => complement(key));
    assert.equal(new Set(complements).size, keys.length);
    assert.deepEqual([...complements].sort(), groups(LETTERS, 5 - k).map(g => g.key).sort());
    keys.forEach(key => { const other = complement(key); assert.equal(complement(other), key); assert.ok([...key].every(x => !other.includes(x))); assert.equal([...key, ...other].sort().join(''), LETTERS.join('')); });
  }
});
test('each parent offers the matching decreasing factor at every decision', () => {
  const tree = choiceTree(LETTERS), nodes = [tree];
  while (nodes.length) {
    const node = nodes.pop();
    if (node.depth < 5) assert.equal(node.children.length, 5 - node.depth);
    node.children.forEach(child => { assert.equal(child.depth, node.depth + 1); assert.equal(child.prefix.slice(0, -1), node.prefix); nodes.push(child); });
  }
});
test('page asset paths resolve and static ids are unique', () => {
  const html = fs.readFileSync(path.join(__dirname, 'permutations_combinations.html'), 'utf8');
  for (const [, ref] of html.matchAll(/(?:src|href)="([^"]+)"/g)) {
    if (!ref.startsWith('#')) assert.ok(fs.existsSync(path.resolve(__dirname, ref)), `Missing local asset: ${ref}`);
  }
  const ids = [...html.matchAll(/\bid="([^"]+)"/g)].map(m => m[1]);
  assert.equal(ids.length, new Set(ids).size);
});
const { layoutTree, expandBranch, revealPath } = require('./permutations_combinations.js');

test('complete diagrams include every model edge and every stopping prefix', () => {
  for (let n = 1; n <= 5; n++) {
    const objects = LETTERS.slice(0, n), tree = choiceTree(objects), diagram = layoutTree(tree);
    const expected = [];
    (function visit(node) { expected.push(node.prefix); node.children.forEach(visit); })(tree);
    assert.deepEqual(diagram.nodes.map(x => x.prefix), expected);
    assert.equal(diagram.edges.length, expected.length - 1);
    assert.ok(diagram.nodes.every(x => !x.collapsed));
    for (let k = 1; k <= n; k++) {
      assert.deepEqual(diagram.nodes.filter(x => x.depth === k).map(x => x.prefix), arrangements(objects, k));
    }
  }
});

test('all edges move right and decision columns stay anchored as levels are added', () => {
  const xs = new Map();
  for (let n = 1; n <= 5; n++) {
    for (const complete of [false, true]) {
      const diagram = layoutTree(choiceTree(LETTERS.slice(0, n)), { collapsed: new Set(complete ? [] : LETTERS.slice(0, n - 1)) });
      diagram.edges.forEach(e => {
        assert.ok(e.to.x > e.from.x);
        assert.equal(e.to.x - e.from.x, 155);
        assert.equal(e.to.prefix, e.from.prefix + e.to.prefix.at(-1));
      });
      diagram.nodes.forEach(node => {
        if (xs.has(node.depth)) assert.equal(node.x, xs.get(node.depth));
        xs.set(node.depth, node.x);
      });
    }
  }
  const cab = layoutTree(choiceTree(LETTERS.slice(0, 3))).nodes.find(x => x.prefix === 'CAB');
  assert.equal(cab.prefix, 'CAB');
});

test('every focused membership diagram exposes all k! orders through actual paths', () => {
  const full = choiceTree(LETTERS);
  for (let k = 1; k <= 5; k++) {
    for (const group of groups(LETTERS, k)) {
      const d = layoutTree(full, { members: group.key, k });
      assert.deepEqual(d.nodes.filter(x => x.depth === k).map(x => x.prefix), group.orders);
      for (const order of group.orders) {
        for (let depth = 1; depth <= k; depth++) {
          assert.ok(d.edges.some(e => e.to.prefix === order.slice(0, depth)));
        }
      }
    }
  }
});

test('four-choice paths each have exactly one fifth continuation', () => {
  const d = layoutTree(choiceTree(LETTERS));
  const four = d.nodes.filter(x => x.depth === 4);
  assert.equal(four.length, 120);
  four.forEach(node => {
    const continuations = d.edges.filter(e => e.from.prefix === node.prefix);
    assert.equal(continuations.length, 1);
    assert.equal(continuations[0].to.prefix, node.prefix + complement(node.prefix));
  });
});
// A small DOM boundary exercises the real controller and its timer lifecycle.
// Rendered DOM, SVG geometry, keyboard input, and layouts are checked in-browser.
function controllerHarness(reduceMotion) {
  const vm = require('node:vm');
  const elements = new Map(), listeners = new Map(), windowListeners = new Map(), timers = new Map();
  let timerId = 0;
  function element(id) {
    if (elements.has(id)) return elements.get(id);
    const el = {
      id, innerHTML: '', textContent: '', value: '', disabled: false, hidden: false,
      dataset: {}, style: { setProperty() {} }, classList: { add() {}, remove() {}, toggle() {} },
      parentElement: { hidden: false }, clientWidth: 900, clientHeight: 400,
      scrollHeight: 800, scrollWidth: 1010, scrollTop: 0, scrollLeft: 0,
      clientLeft: 0, clientTop: 0,
      min: id === 'zoom' ? Math.log(.9) : '', max: id === 'zoom' ? Math.log(1.6) : '',
      setPointerCapture() { this.captured = true; }, hasPointerCapture() { return !!this.captured; }, releasePointerCapture() { this.captured = false; },
      addEventListener(type, fn) { this[type] = fn; },
      setAttribute(name, value) { this[name] = value; }, removeAttribute(name) { delete this[name]; },
      querySelectorAll() { return []; }, querySelector(selector) { return element(selector); },
      getBoundingClientRect() { return { left: 0, top: 0, right: 100, bottom: 100, width: 100, height: 100 }; },
      focus() {}
    };
    elements.set(id, el); return el;
  }
  const document = {
    getElementById: element, querySelectorAll: () => [], querySelector: selector => selector === '.direction' ? element('direction') : null,
    addEventListener(type, fn) { listeners.set(type, fn); }
  };
  const context = vm.createContext({ document, window: { addEventListener(type, fn) { windowListeners.set(type, fn); }, matchMedia: () => ({ matches: reduceMotion, addEventListener() {} }) },
    ResizeObserver: class { observe() {} }, requestAnimationFrame() {},
    setTimeout(fn) { const id = ++timerId; timers.set(id, fn); return id; },
    clearTimeout(id) { timers.delete(id); }
  });
  vm.runInContext(fs.readFileSync(path.join(__dirname, 'permutations_combinations.js'), 'utf8'), context);
  return {
    element, timers, document,
    emit(id, type, data = {}) {
      const event = { target: element(id), preventDefault() { this.defaultPrevented = true; }, ...data };
      (id === 'window' ? windowListeners.get(type) : id === 'document' ? listeners.get(type) : element(id)[type])?.(event);
      return event;
    },
    click(id) {
      if (element(id).click) return element(id).click({ detail: 0 });
      listeners.get('click')({ target: { closest(selector) { return selector === '#' + id ? element(id) : null; } } });
    },
    tick() {
      const first = timers.entries().next().value;
      assert.ok(first, 'An animation frame should be pending'); timers.delete(first[0]); first[1]();
    }
  };
}

test('branch redraws retain scroll anchors and orientation at every tree stage', () => {
  const ui = controllerHarness(true), scroll = ui.element('tree-scroll');
  for (let stage = 0; stage < 12; stage++) {
    if (stage) ui.click('next');
    for (let view = 0; view < 2; view++) {
      scroll.scrollLeft = 500;
      ui.click('view-toggle');
      assert.equal(scroll.scrollLeft, 500);
      assert.match(ui.element('tree-canvas').innerHTML, /left-to-right/);
      assert.match(ui.element('tree-canvas').innerHTML, /data-root="" cx="60"/);
    }
  }
});

test('reduced motion reveals final paths and walkthrough counts without timers', () => {
  const ui = controllerHarness(true);
  for (let i = 0; i < 4; i++) ui.click('next');
  assert.equal(ui.element('trace-record').textContent, 'EABCD');
  assert.equal(ui.element('pause').disabled, true);
  assert.equal(ui.timers.size, 0);
  ui.click('next');
  for (let i = 0; i < 4; i++) ui.click('next-product');
  ui.click('walk');
  assert.ok(ui.element('walkthrough').innerHTML.includes('5 → 4 → 3 → 2 → 1'));
  assert.ok(ui.element('walkthrough').innerHTML.includes('5 → 20 → 60 → 120 → 120'));
  assert.equal(ui.timers.size, 0);
  for (let i = 0; i < 6; i++) ui.click('next');
  ui.click('merge');
  assert.ok(ui.element('investigation').innerHTML.includes('Expand orders'));
  assert.equal(ui.timers.size, 0);
});

test('pause freezes a path, replay restarts it, and navigation cancels its timer', () => {
  const ui = controllerHarness(false);
  ui.click('next');
  assert.equal(ui.element('trace-record').textContent, 'B');
  assert.equal(ui.timers.size, 1);
  ui.click('pause');
  assert.equal(ui.element('pause').textContent, 'Resume');
  assert.equal(ui.timers.size, 0);
  assert.equal(ui.element('trace-record').textContent, 'B');
  ui.click('pause'); ui.tick();
  assert.equal(ui.element('trace-record').textContent, 'BA');
  assert.equal(ui.timers.size, 0);
  ui.click('replay');
  assert.equal(ui.element('trace-record').textContent, 'B');
  ui.click('next');
  assert.equal(ui.element('trace-record').textContent, 'C');
  assert.equal(ui.timers.size, 1);
  ui.tick(); ui.tick();
  assert.equal(ui.element('trace-record').textContent, 'CAB');
  assert.equal(ui.element('progress-text').textContent, '3 / 14');
  assert.equal(ui.timers.size, 0);
});

test('complement replay remains pausable and stops when a pair is selected', () => {
  const ui = controllerHarness(false);
  for (let i = 0; i < 12; i++) ui.click('next');
  ui.click('replay');
  assert.equal(ui.element('pause').disabled, false);
  ui.click('pause');
  assert.equal(ui.timers.size, 0);
  ui.click('pause');
  ui.tick();
  assert.ok(ui.element('investigation').innerHTML.includes('Selected ABCE. Omitted D.'));
  ui.click('swap');
  assert.equal(ui.timers.size, 0);
  assert.ok(ui.element('investigation').innerHTML.includes('Selected D. Omitted ABCE.'));
  ui.click('swap');
  assert.ok(ui.element('investigation').innerHTML.includes('Selected ABCE. Omitted D.'));
});

const { ZOOM_MIN, ZOOM_MAX, ZOOM_FACTOR, clampZoom, zoomPercent } = require('./permutations_combinations.js');
const currentZoom = ui => Math.exp(Number(ui.element('zoom').value));
const closeTo = (actual, expected) => assert.ok(Math.abs(actual - expected) < 1e-9, `${actual} ≈ ${expected}`);
function zoomKey(ui, key, repeat = false, target = 'zoom') {
  return ui.emit('zoom-controls', 'keydown', { target: ui.element(target), key, repeat });
}
function pointerDown(ui, id = 'zoom-in', pointerType = 'mouse') {
  ui.emit(id, 'pointerdown', { isPrimary: true, button: 0, pointerId: 1, pointerType });
}

test('proportional zoom extends both slider endpoints and synchronizes accessible percentages', () => {
  const ui = controllerHarness(true), svg = ui.element('svg');
  const originalMarkup = ui.element('tree-canvas').innerHTML;
  for (let i = 0; i < 20; i++) ui.click('zoom-in');
  closeTo(currentZoom(ui), ZOOM_FACTOR ** 20);
  assert.ok(Number(ui.element('zoom').max) > Math.log(1.6));
  assert.equal(ui.element('zoom-value').textContent, zoomPercent(currentZoom(ui)));
  assert.equal(ui.element('zoom')['aria-valuetext'], ui.element('zoom-value').textContent);
  closeTo(Number(svg.width), 1010 * currentZoom(ui));
  for (let i = 0; i < 110; i++) ui.click('zoom-out');
  closeTo(currentZoom(ui), ZOOM_MIN);
  assert.ok(Number(ui.element('zoom').min) <= Math.log(ZOOM_MIN));
  assert.equal(ui.element('zoom-value').textContent, '0.1%');
  assert.equal(ui.element('tree-canvas').innerHTML, originalMarkup, 'Zoom must retain the SVG and its targets');
  for (let i = 0; i < 120; i++) ui.click('zoom-in');
  closeTo(currentZoom(ui), ZOOM_MAX);
  assert.equal(ui.element('zoom-value').textContent, '1600%');
  for (const invalid of [0, -1, NaN, Infinity, -Infinity]) assert.equal(clampZoom(invalid), null);
  assert.ok(5870 * ZOOM_MAX < 100000);
});

test('slider endpoint input does not constrain subsequent buttons or native key repeats', () => {
  const ui = controllerHarness(true), slider = ui.element('zoom');
  slider.value = slider.max; ui.emit('zoom', 'input');
  closeTo(currentZoom(ui), 1.6);
  zoomKey(ui, 'ArrowRight'); zoomKey(ui, 'ArrowUp', true, 'zoom-in');
  closeTo(currentZoom(ui), 1.6 * ZOOM_FACTOR ** 2);
  slider.value = slider.min; ui.emit('zoom', 'input');
  const before = currentZoom(ui);
  for (let i = 0; i < 40; i++) assert.equal(zoomKey(ui, i % 2 ? 'ArrowDown' : 'ArrowLeft', i > 0, 'zoom-out').defaultPrevented, true);
  closeTo(currentZoom(ui), before / ZOOM_FACTOR ** 40);
  const saved = currentZoom(ui);
  assert.equal(zoomKey(ui, 'ArrowRight', false, 'fit').defaultPrevented, undefined);
  assert.equal(zoomKey(ui, 'Enter', false, 'zoom-in').defaultPrevented, undefined);
  closeTo(currentZoom(ui), saved);
  assert.equal(ui.timers.size, 0, 'Keyboard repeat is native, without a second repeat timer');
});

test('mouse and touch press repeat after delay, stop on release, and do not double count clicks', () => {
  for (const pointerType of ['mouse', 'touch']) {
    const ui = controllerHarness(true);
    pointerDown(ui, 'zoom-in', pointerType);
    closeTo(currentZoom(ui), 1.1);
    ui.tick(); ui.tick(); closeTo(currentZoom(ui), 1.1 ** 3);
    ui.emit('zoom-in', 'pointerup'); assert.equal(ui.timers.size, 0);
    ui.emit('zoom-in', 'click', { detail: 1, pointerType }); closeTo(currentZoom(ui), 1.1 ** 3);
    pointerDown(ui, 'zoom-out', pointerType); ui.emit('zoom-out', 'pointerup');
    ui.emit('zoom-out', 'click', { detail: 1, pointerType }); closeTo(currentZoom(ui), 1.1 ** 2);
    ui.click('zoom-in'); closeTo(currentZoom(ui), 1.1 ** 3); // Enter/Space/AT native click.
  }
});

test('all cancellation boundaries stop held zoom without clearing lesson animation', () => {
  for (const [id, type] of [['zoom-in', 'pointercancel'], ['zoom-in', 'lostpointercapture'], ['zoom-controls', 'focusout'], ['window', 'pointerup'], ['window', 'pointercancel'], ['window', 'blur'], ['window', 'pagehide'], ['document', 'visibilitychange']]) {
    const ui = controllerHarness(true); pointerDown(ui);
    ui.document.hidden = true; ui.emit(id, type);
    assert.equal(ui.timers.size, 0, `${id} ${type}`);
  }
  const ui = controllerHarness(false); ui.click('next');
  const path = ui.element('trace-record').textContent;
  pointerDown(ui); assert.equal(ui.timers.size, 2);
  ui.emit('window', 'blur'); assert.equal(ui.timers.size, 1);
  assert.equal(ui.element('trace-record').textContent, path);
  assert.equal(ui.element('pause').disabled, false);
  pointerDown(ui); ui.click('next'); assert.equal(ui.timers.size, 1, 'Navigation removes only the zoom hold');
});

test('Fit includes the complete tree vertically and horizontally on narrow screens', () => {
  const ui = controllerHarness(true);
  for (let i = 0; i < 4; i++) ui.click('next');
  ui.click('view-toggle');
  ui.element('tree-scroll').clientWidth = 250; ui.element('tree-scroll').clientHeight = 360;
  const path = ui.element('trace-record').textContent;
  ui.click('fit');
  closeTo(currentZoom(ui), 358 / 5870);
  assert.equal(ui.element('trace-record').textContent, path);
  assert.equal((ui.element('tree-canvas').innerHTML.match(/class="svg-order"/g) || []).length, 120);
});

test('zoom preserves the viewport center when scrolling has room', () => {
  const ui = controllerHarness(true), scroll = ui.element('tree-scroll'), svg = ui.element('svg');
  scroll.scrollLeft = 90; scroll.scrollTop = 180;
  svg.getBoundingClientRect = () => ({ left: -scroll.scrollLeft, top: -scroll.scrollTop });
  scroll.getBoundingClientRect = () => ({ left: 0, top: 0 });
  ui.click('zoom-in');
  closeTo(scroll.scrollLeft, (90 + 450) * 1.1 - 450);
  closeTo(scroll.scrollTop, (180 + 200) * 1.1 - 200);
});


test('independent sibling and nested expansion uses complete prefix identities', () => {
  const tree = choiceTree(LETTERS), collapsed = new Set(['A', 'B', 'C', 'E']);
  const visible = () => layoutTree(tree, { collapsed }).nodes.map(n => n.prefix);
  assert.ok(visible().includes('DABCE'));
  collapsed.add('D');
  assert.deepEqual(visible(), ['', ...LETTERS]);
  expandBranch(collapsed, 'C');
  assert.equal(visible().filter(p => p.startsWith('C') && p.length === 5).length, 24);
  expandBranch(collapsed, 'B');
  assert.equal(visible().filter(p => /^[BC]/.test(p) && p.length === 5).length, 48);
  const before = layoutTree(tree, { collapsed }).height;
  collapsed.add('CA');
  assert.ok(visible().includes('CA'));
  assert.ok(!visible().includes('CAB'));
  for (const p of ['CBADE', 'CDABE', 'CEABD', 'BACDE']) assert.ok(visible().includes(p), p);
  assert.ok(layoutTree(tree, { collapsed }).height < before);
  collapsed.add('CAB'); collapsed.add('BA');
  expandBranch(collapsed, 'CA');
  assert.ok(visible().includes('CABDE'));
  assert.ok(!visible().includes('BAC'));
  assert.deepEqual([...collapsed].sort(), ['A', 'BA', 'D', 'E']);
  assert.equal(outcomes(tree).length, 120, 'Visibility never changes the complete outcome model');
});

test('revealing a hidden path opens required ancestors without clearing siblings or nested state', () => {
  const collapsed = new Set(['C', 'CA', 'CAB', 'CB', 'B', 'BA']);
  revealPath(collapsed, 'CABDE');
  assert.deepEqual([...collapsed], ['CB', 'B', 'BA']);
  const nodes = layoutTree(choiceTree(LETTERS), { collapsed }).nodes;
  assert.ok(nodes.some(n => n.prefix === 'CABDE'));
  assert.ok(!nodes.some(n => n.prefix === 'CBA'));
  assert.ok(!nodes.some(n => n.prefix === 'BA'));
});

test('both layouts attach edges to distinct prefixes, remain bounded and compact hidden subtrees', () => {
  const tree = choiceTree(LETTERS);
  for (const orientation of ['lr', 'tb']) {
    const full = layoutTree(tree, { orientation });
    const compact = layoutTree(tree, { orientation, collapsed: new Set(['A', 'B', 'C', 'D', 'E']) });
    assert.equal(full.nodes.length, 326);
    assert.equal(compact.nodes.length, 6);
    assert.ok(orientation === 'lr' ? compact.height < full.height : compact.width < full.width);
    for (const d of [full, compact]) {
      for (const n of d.nodes) { assert.ok(n.x >= 0 && n.x + 70 < d.width); assert.ok(n.y >= 0 && n.y + 22 < d.height); }
      d.edges.forEach(e => {
        assert.equal(e.to[orientation === 'lr' ? 'x' : 'y'] - e.from[orientation === 'lr' ? 'x' : 'y'], 155);
        assert.equal(e.to.prefix.slice(0, -1), e.from.prefix);
      });
    }
  }
});

test('selected tokens use the Available helper for partial paths, Undo, Reset and replay', () => {
  const ui = controllerHarness(true);
  while (!ui.element('available-objects').innerHTML.includes('object E')) ui.click('next');
  ui.click('trace-back');
  assert.equal(ui.element('trace-record').textContent, 'EABC');
  const tokens = () => [...ui.element('selected-tokens').innerHTML.matchAll(/class="object ([A-E])"/g)].map(m => m[1]).join('');
  assert.equal(tokens(), 'EABC');
  ui.click('trace-reset'); assert.equal(tokens(), '');
  ui.click('replay'); assert.equal(tokens(), 'EABCD');
});

test('orientation and Fit preserve selection and use current layout bounds', () => {
  const ui = controllerHarness(true);
  while (!ui.element('available-objects').innerHTML.includes('object E')) ui.click('next');
  ui.click('view-toggle');
  const path = ui.element('trace-record').textContent;
  for (const orientation of ['tb', 'lr']) {
    ui.element('orientation').value = orientation; ui.emit('orientation', 'change');
    const d = layoutTree(choiceTree(LETTERS), { orientation });
    ui.click('fit');
    closeTo(currentZoom(ui), Math.min(898 / d.width, 398 / d.height));
    assert.equal(ui.element('trace-record').textContent, path);
    assert.match(ui.element('tree-canvas').innerHTML, orientation === 'tb' ? /top-to-bottom/ : /left-to-right/);
  }
});

test('Previous tree comparison assets and event hooks are fully removed; navigation remains', () => {
  for (const ext of ['html', 'css', 'js']) {
    const source = fs.readFileSync(path.join(__dirname, 'permutations_combinations.' + ext), 'utf8');
    assert.doesNotMatch(source, /previous-map|previous-shape|inherited|branch-select|data-prev-case|renderPrevious/);
  }
  const ui = controllerHarness(true); ui.click('next'); ui.click('previous');
  assert.equal(ui.element('progress-text').textContent, '1 / 14');
});
