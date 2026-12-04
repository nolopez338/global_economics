// Optional real-browser regression: RUN_BROWSER_TESTS=1 node --test this-file.cjs
// Requires Playwright on NODE_PATH and installed Chrome (or CHROME_PATH).
// The lesson itself has no dependency or build step.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');
const http = require('node:http');

test('Chrome: zoom inputs, anchoring, lesson state, Fit and responsive layout', {
  skip: process.env.RUN_BROWSER_TESTS !== '1', timeout: 240000
}, async t => {
  const { chromium } = require('playwright');
  const root = path.resolve(__dirname, '..');
  const server = http.createServer(async (req, res) => {
    const file = path.resolve(root, '.' + decodeURIComponent(new URL(req.url, 'http://localhost').pathname));
    if (!file.startsWith(root + path.sep)) { res.writeHead(403).end(); return; }
    try {
      const body = await fs.readFile(file);
      const types = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml' };
      res.writeHead(200, { 'Content-Type': types[path.extname(file)] || 'application/octet-stream' }).end(body);
    } catch { res.writeHead(404).end(); }
  });
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  t.after(() => new Promise(resolve => {
    server.closeAllConnections();
    server.close(resolve);
  }));
  const browser = await chromium.launch({ headless: true,
    ...(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : { channel: 'chrome' }) });
  t.after(() => browser.close());
  const context = await browser.newContext({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce', hasTouch: true });
  const page = await context.newPage(), errors = [];
  page.on('pageerror', e => errors.push(e.message));
  page.on('console', msg => { if (msg.type() === 'error') errors.push(msg.text()); });
  const url = `http://127.0.0.1:${server.address().port}/general_fundamentals/permutations_combinations.html`;
  await page.goto(url);
  const zoom = () => page.locator('#zoom').evaluate(el => Math.exp(Number(el.value)));
  const near = (a, b, tolerance = 1e-7) => assert.ok(Math.abs(a - b) < tolerance, `${a} ≈ ${b}`);
  const setSlider = value => page.locator('#zoom').evaluate((el, value) => {
    el.value = String(value); el.dispatchEvent(new Event('input', { bubbles: true }));
  }, value);
  const repeatKeys = async (id, key, count) => {
    await page.locator('#' + id).focus();
    for (let i = 0; i < count; i++) await page.keyboard.down(key);
    await page.keyboard.up(key);
  };
  const stableAfter = async action => {
    await action(); const saved = await zoom();
    await page.waitForTimeout(450); near(await zoom(), saved);
  };
  const snapshot = () => page.evaluate(() => {
    const scroll = document.querySelector('#tree-scroll'), svg = document.querySelector('#tree-canvas svg');
    const a = scroll.getBoundingClientRect(), b = svg.getBoundingClientRect(), z = svg.width.baseVal.value / 1010;
    return { z, x: (a.left + scroll.clientLeft + scroll.clientWidth / 2 - b.left) / z,
      y: (a.top + scroll.clientTop + scroll.clientHeight / 2 - b.top) / z,
      path: document.querySelector('#trace-record').textContent };
  });

  await t.test('left-to-right geometry and interactions at every tree-bearing stage on desktop and mobile', async () => {
    const lesson = await context.newPage();
    try {
      const inspect = async (n, k, complete) => {
        const result = await lesson.evaluate(({ n, k }) => {
          const svg = document.querySelector('#tree-canvas svg'), region = document.querySelector('#tree-scroll');
          const point = el => { const m = el.transform.baseVal.consolidate().matrix; return { x: m.e, y: m.f }; };
          const root = svg.querySelector('[data-root]');
          const nodes = new Map([['', { x: root.cx.baseVal.value, y: root.cy.baseVal.value }],
            ...[...svg.querySelectorAll('[data-prefix]')].map(el => [el.dataset.prefix, point(el)])]);
          const issues = [];
          for (const edge of svg.querySelectorAll('[data-edge]')) {
            const child = nodes.get(edge.dataset.edge), parent = nodes.get(edge.dataset.edge.slice(0, -1));
            const values = edge.getAttribute('d').match(/-?[\d.]+/g).map(Number);
            if (child.x - parent.x !== 155 || values[0] !== parent.x + 22 || values[6] !== child.x - 22 ||
                !(values[0] < values[2] && values[2] < values[4] && values[4] < values[6])) issues.push('edge ' + edge.dataset.edge);
          }
          for (const column of svg.querySelectorAll('[data-column]')) {
            const depth = Number(column.dataset.column);
            if (column.querySelector('text').x.baseVal[0].value !== 60 + depth * 155 ||
                column.classList.contains('inactive') !== (depth > k)) issues.push('column ' + depth);
          }
          const stop = svg.querySelector('.stop-line');
          if ((k < n) !== !!stop || (stop && stop.x1.baseVal.value !== 60 + k * 155 + 120)) issues.push('stop');
          for (const node of svg.querySelectorAll('[data-prefix]')) {
            if ((node.getAttribute('aria-disabled') === 'true') !== (node.dataset.depth > k)) issues.push('inactive node');
          }
          const labels = [...svg.querySelectorAll('.svg-order, .column-label')];
          for (const label of labels) {
            const b = label.getBBox(), v = svg.viewBox.baseVal;
            if (b.x < 0 || b.y < 0 || b.x + b.width > v.width || b.y + b.height > v.height) issues.push('clipped ' + label.textContent);
            if (label.matches('.svg-order')) {
              const p = nodes.get(label.dataset.order), expandable = svg.querySelector(`[data-toggle="${label.dataset.order}"]`), link = svg.querySelector(`[data-link="${label.dataset.order}"]`);
              if (label.getAttribute('text-anchor') !== 'start' || b.x <= p.x + 22 || label.textContent !== label.dataset.order ||
                  link.getAttribute('d') !== `M ${p.x + (expandable ? 70 : 22)} ${p.y} h 10`) issues.push('outcome ' + label.textContent);
            }
            for (const node of nodes.values()) {
              if (b.x < node.x + 22 && b.x + b.width > node.x - 22 && b.y < node.y + 22 && b.y + b.height > node.y - 22)
                issues.push('label over node ' + label.textContent);
            }
          }
          const boxes = labels.map(el => ({ text: el.textContent, b: el.getBBox() }));
          for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) {
            const a = boxes[i].b, b = boxes[j].b;
            if (a.x < b.x + b.width && b.x < a.x + a.width && a.y < b.y + b.height && b.y < a.y + a.height)
              issues.push('overlap ' + boxes[i].text + '/' + boxes[j].text);
          }
          const a = region.getBoundingClientRect(), b = svg.getBoundingClientRect();
          return { issues, columns: svg.querySelectorAll('[data-column]').length, left: region.scrollLeft,
            rootVisible: b.left + root.cx.baseVal.value * svg.width.baseVal.value / 1010 >= a.left &&
              b.top + root.cy.baseVal.value * svg.width.baseVal.value / 1010 >= a.top &&
              b.top + root.cy.baseVal.value * svg.width.baseVal.value / 1010 <= a.bottom,
            direction: svg.getAttribute('aria-label'),
            title: svg.querySelector('title').textContent,
            caption: document.querySelector('#path-table caption').textContent,
            available: document.querySelector('#available-objects').textContent,
            overflow: document.documentElement.scrollWidth - innerWidth };
        }, { n, k });
        assert.deepEqual(result.issues, [], `${n}/${k}/${complete}: ${result.issues.join(', ')}`);
        assert.equal(result.columns, n);
        assert.match(result.direction, /left-to-right/); assert.equal(result.available, 'ABCDE'.slice(0, n));
        assert.match(result.title, /left to right/); assert.match(result.caption, /left to right/);
        assert.ok(result.overflow <= 1);
      };
      for (const width of [1280, 375, 320]) {
        await lesson.setViewportSize({ width, height: 900 }); await lesson.goto(url);
        for (let stage = 0; stage <= 11; stage++) {
          if (stage) await lesson.locator('#next').click();
          const n = stage < 5 ? stage + 1 : stage === 5 ? 1 : 5;
          const k = stage < 6 ? n : stage < 11 ? 11 - stage : 4;
          await lesson.locator('#view-toggle').click(); await inspect(n, k, true);
          await lesson.locator('#collapse-all').click(); await inspect(n, k, false);
          assert.equal(await lesson.locator('.tree-node').count(), n);
          await lesson.locator('#view-toggle').click();
          if (stage === 5) {
            for (let count = 2; count <= 5; count++) {
              await lesson.locator('#next-product').click();
              await inspect(count, count, false);
              await lesson.locator('#view-toggle').click(); await inspect(count, count, true);
              await lesson.locator('#collapse-all').click();
            }
          }
          if (stage >= 5 && stage <= 10) {
            await lesson.locator('#tree-canvas [data-column="1"]').focus(); await lesson.keyboard.press('Enter');
            assert.equal(await lesson.locator('#tree-canvas [data-column="1"] .active-column').count(), 1);
            if (k < n) {
              await lesson.locator(`#tree-canvas [data-column="${k + 1}"]`).focus(); await lesson.keyboard.press('Space');
              assert.match(await lesson.locator('#column-message').textContent(), /Omitted/);
              const inactive = lesson.locator(`#tree-canvas [data-depth="${k + 1}"].tree-node`).first();
              const saved = await lesson.locator('#trace-record').textContent();
              await inactive.evaluate(el => el.dispatchEvent(new MouseEvent('click', { bubbles: true })));
              assert.equal(await lesson.locator('#trace-record').textContent(), saved);
            }
          }
          if (stage === 4) {
            if (await lesson.locator('#trace-reset').isEnabled()) await lesson.locator('#trace-reset').click();
            for (const letter of 'ABC') await lesson.locator(`[data-trace="${letter}"]`).click();
            assert.equal(await lesson.locator('#trace-record').textContent(), 'ABC');
            assert.equal(await lesson.locator('#tree-canvas .tree-node.on-path').count(), 3);
            assert.equal(await lesson.locator('#tree-canvas .tree-edge.on-path').count(), 3);
            assert.ok(await lesson.locator('#tree-scroll').evaluate(el => el.scrollLeft > 0) || width === 1280);
            await lesson.locator('#trace-back').click(); assert.equal(await lesson.locator('#trace-record').textContent(), 'AB');
            await lesson.locator('#trace-reset').click(); assert.equal(await lesson.locator('#trace-record').textContent(), '—');
            const node = lesson.locator('#tree-canvas [data-prefix="ABC"]');
            await node.focus(); await lesson.keyboard.press('Enter'); assert.equal(await lesson.locator('#trace-record').textContent(), 'ABC');
            const order = lesson.locator('#tree-canvas [data-order="ABCDE"]');
            await order.focus(); await lesson.keyboard.press('Space'); assert.equal(await lesson.locator('#trace-record').textContent(), 'ABCDE');
            assert.equal(await lesson.locator('#tree-canvas [data-link="ABCDE"].on-path').count(), 1);
            await lesson.locator('#replay').click(); assert.equal(await lesson.locator('#trace-record').textContent(), 'ABCDE');
            if (process.env.ZOOM_SCREENSHOTS) {
              await fs.mkdir(process.env.ZOOM_SCREENSHOTS, { recursive: true });
              await lesson.locator('#view-toggle').click();
              await lesson.screenshot({ path: path.join(process.env.ZOOM_SCREENSHOTS, `tree-${width}.png`), fullPage: true });
            }
            await lesson.locator('#zoom-in').click();
            near(await lesson.locator('#zoom').evaluate(el => Math.exp(Number(el.value))), 1.1);
            await lesson.locator('#fit').click();
            assert.ok(await lesson.locator('#tree-scroll').evaluate(el => {
              const svg = el.querySelector('svg'); return svg.width.baseVal.value <= el.clientWidth && svg.height.baseVal.value <= el.clientHeight;
            }));
            await lesson.emulateMedia({ reducedMotion: 'no-preference' });
            await lesson.locator('#replay').click(); await lesson.locator('#pause').click();
            const paused = await lesson.locator('#trace-record').textContent();
            await lesson.waitForTimeout(1450); assert.equal(await lesson.locator('#trace-record').textContent(), paused);
            await lesson.locator('#pause').click();
            await lesson.waitForFunction(saved => document.querySelector('#trace-record').textContent !== saved, paused);
            await lesson.locator('#trace-reset').click();
            await lesson.emulateMedia({ reducedMotion: 'reduce' });
          }
          if (stage === 11) {
            for (const groupK of [5, 4, 3, 2, 1]) {
              await lesson.locator('#group-k').selectOption(String(groupK)); await inspect(5, groupK, false);
              await lesson.locator('#view-toggle').click(); await inspect(5, groupK, true);
              await lesson.locator('#collapse-all').click();
            }
          }
        }
      }
    } finally { await lesson.close(); }
  });

  await t.test('complete five-object tree retains all 120 paths and accessible alternatives', async () => {
    for (let i = 0; i < 4; i++) await page.locator('#next').click();
    await page.locator('#view-toggle').click();
    assert.equal(await page.locator('#tree-canvas .svg-order').count(), 120);
    assert.equal(await page.locator('#gallery button').count(), 120);
    assert.equal(await page.locator('#path-table tbody tr').count(), 120);
    assert.equal(await page.locator('#trace-record').textContent(), 'EABCD');
    await page.evaluate(() => { window.originalTreeSvg = document.querySelector('#tree-canvas svg'); });
  });

  await t.test('buttons exceed the original slider limits without duplicate click increments', async () => {
    await setSlider(Math.log(1.6));
    await page.getByRole('button', { name: 'Zoom in', exact: true }).click();
    near(await zoom(), 1.76);
    await setSlider(Math.log(.9));
    await page.getByRole('button', { name: 'Zoom out', exact: true }).click();
    near(await zoom(), .9 / 1.1);
    assert.ok(await page.locator('#zoom').evaluate(el => Number(el.min) < Math.log(.9)));
    assert.equal(await page.evaluate(() => window.originalTreeSvg === document.querySelector('#tree-canvas svg')), true);
    assert.equal(await page.locator('#trace-record').textContent(), 'EABCD');
  });

  await t.test('native repeated arrow events on slider and buttons; Enter/Space and shortcut scope', async () => {
    for (const id of ['zoom', 'zoom-in', 'zoom-out']) {
      const before = await zoom();
      await repeatKeys(id, 'ArrowRight', 16); near(await zoom(), before * 1.1 ** 16);
      await repeatKeys(id, 'ArrowDown', 16); near(await zoom(), before);
    }
    const before = await zoom();
    await page.locator('#zoom-in').focus(); await page.keyboard.press('Enter'); near(await zoom(), before * 1.1);
    await page.keyboard.press('Space'); near(await zoom(), before * 1.1 ** 2);
    await page.locator('#tree-scroll').focus(); await page.keyboard.press('ArrowLeft');
    near(await zoom(), before * 1.1 ** 2);
  });

  await t.test('mouse hold/release, capture outside button, blur, focus loss and navigation cancel repeats', async () => {
    const button = page.locator('#zoom-in');
    const box = await button.boundingBox(); await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
    const before = await zoom(); await page.mouse.down();
    near(await zoom(), before * 1.1); // Immediate single increment before the delay.
    await page.waitForTimeout(550); assert.ok(await zoom() > before * 1.1 ** 2);
    await page.mouse.move(5, 5); await stableAfter(() => page.mouse.up());
    for (const cancellation of ['blur', 'focusout', 'pagehide', 'visibilitychange', 'navigation']) {
      await button.scrollIntoViewIfNeeded(); const b = await button.boundingBox();
      await page.mouse.move(b.x + b.width / 2, b.y + b.height / 2); await page.mouse.down();
      await stableAfter(async () => {
        if (cancellation === 'focusout') await page.locator('#fit').focus();
        else if (cancellation === 'navigation') await page.locator('#next').evaluate(el => el.click());
        else if (cancellation === 'visibilitychange') await page.evaluate(() => {
          Object.defineProperty(document, 'hidden', { configurable: true, value: true });
          document.dispatchEvent(new Event('visibilitychange')); delete document.hidden;
        });
        else await page.evaluate(type => window.dispatchEvent(new Event(type)), cancellation);
      });
      await page.mouse.up();
    }
    // Return from the counting lesson to the complete five-object tree.
    await page.locator('#previous').click(); await page.locator('#view-toggle').click();
  });

  await t.test('touch hold/release and pointer cancellation stop repeats', async () => {
    const cdp = await context.newCDPSession(page);
    for (const type of ['touchEnd', 'touchCancel']) {
      const button = page.locator('#zoom-out'); await button.scrollIntoViewIfNeeded();
      const b = await button.boundingBox(), before = await zoom();
      await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: b.x + b.width / 2, y: b.y + b.height / 2, id: 1 }] });
      await page.waitForTimeout(850); assert.ok(await zoom() < before / 1.1 ** 5);
      await stableAfter(() => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: [] }));
    }
    await cdp.detach();
  });

  await t.test('viewport center, real SVG hit targets and highlights survive scaling', async () => {
    await repeatKeys('zoom-in', 'ArrowUp', 15);
    await setSlider(Math.log(2));
    await page.locator('#tree-scroll').evaluate(el => { el.scrollLeft = 50; el.scrollTop = 1600; });
    const before = await snapshot(); await page.locator('#zoom-in').click(); const after = await snapshot();
    near(after.x, before.x, 1); near(after.y, before.y, 1); assert.equal(after.path, before.path);
    for (const target of [.3, 3, 16]) {
      // Extend via buttons first, then exercise SVG geometry at the requested scale.
      await repeatKeys('zoom-in', 'ArrowUp', 40);
      await setSlider(Math.log(target)); near(await zoom(), target);
      const node = page.locator('#tree-canvas [data-prefix="EAB"]');
      await node.scrollIntoViewIfNeeded(); await node.click();
      assert.equal(await page.locator('#trace-record').textContent(), 'EAB');
      assert.match(await node.getAttribute('class'), /on-path/);
    }
  });

  await t.test('safety bounds, small percentages and slider synchronization', async () => {
    await repeatKeys('zoom-out', 'ArrowLeft', 130); near(await zoom(), .001);
    assert.equal(await page.locator('#zoom-value').textContent(), '0.1%');
    assert.equal(await page.locator('#zoom').getAttribute('aria-valuetext'), '0.1%');
    await repeatKeys('zoom-in', 'ArrowRight', 140); near(await zoom(), 16);
    assert.equal(await page.locator('#zoom-value').textContent(), '1600%');
    near(await page.locator('#tree-canvas svg').evaluate(el => el.width.baseVal.value), 16160);
    near(await page.locator('#tree-canvas svg').evaluate(el => el.height.baseVal.value), 93920);
  });

  await t.test('Fit and compact one-row zoom controls at desktop and narrow widths', async () => {
    for (const width of [1280, 375, 320]) {
      await page.setViewportSize({ width, height: 820 }); await page.locator('#fit').click();
      const dimensions = await page.evaluate(() => {
        const region = document.querySelector('#tree-scroll'), svg = document.querySelector('#tree-canvas svg');
        const controls = document.querySelector('#zoom-controls'), rect = controls.getBoundingClientRect();
        return { w: svg.width.baseVal.value, h: svg.height.baseVal.value, cw: region.clientWidth, ch: region.clientHeight,
          overflow: document.documentElement.scrollWidth - innerWidth,
          row: [...controls.children].every(el => Math.abs(el.getBoundingClientRect().top + el.getBoundingClientRect().height / 2 - rect.top - rect.height / 2) < 2),
          outside: !region.contains(controls), controlWidth: rect.width, controlHeight: rect.height,
          touchTargets: [...controls.querySelectorAll('button, input')].every(el => {
            const r = el.getBoundingClientRect(); return r.width >= 44 && r.height >= 44;
          }) };
      });
      assert.ok(dimensions.w <= dimensions.cw && dimensions.h <= dimensions.ch, JSON.stringify(dimensions));
      assert.ok(dimensions.overflow <= 1, JSON.stringify(dimensions));
      assert.ok(dimensions.row && dimensions.outside);
      assert.ok(dimensions.controlHeight <= 48, JSON.stringify(dimensions));
      assert.ok(dimensions.touchTargets, JSON.stringify(dimensions));
      await page.locator('#zoom-in').focus(); await page.keyboard.press('Tab'); await page.keyboard.press('Shift+Tab');
      assert.notEqual(await page.locator('#zoom-in').evaluate(el => getComputedStyle(el).outlineStyle), 'none');
      if (process.env.ZOOM_SCREENSHOTS) {
        await fs.mkdir(process.env.ZOOM_SCREENSHOTS, { recursive: true });
        await page.screenshot({ path: path.join(process.env.ZOOM_SCREENSHOTS, `zoom-${width}.png`), fullPage: true });
      }
    }
  });

  await t.test('factor selection, grouping and paused animation persist while zooming', async () => {
    await page.setViewportSize({ width: 1280, height: 900 });
    await page.locator('#next').click();
    await page.locator('[data-factor="1"]').click();
    await page.locator('#zoom-in').click();
    assert.equal(await page.locator('[data-factor="1"]').getAttribute('aria-pressed'), 'true');
    assert.equal(await page.locator('.active-column').count(), 1);
    for (let i = 0; i < 6; i++) await page.locator('#next').click();
    await page.locator('[data-group="ABCE"]').first().click();
    await page.locator('#zoom-out').click();
    assert.equal(await page.locator('[data-group="ABCE"]').getAttribute('aria-pressed'), 'true');
    await page.emulateMedia({ reducedMotion: 'no-preference' });
    await page.locator('#previous').click(); await page.locator('#previous').click();
    await page.locator('#replay').click(); await page.locator('#pause').click();
    const saved = await page.locator('#trace-record').textContent();
    await page.locator('#zoom-in').click();
    assert.equal(await page.locator('#pause').textContent(), 'Resume');
    assert.equal(await page.locator('#trace-record').textContent(), saved);
    await page.locator('#pause').click();
    assert.equal(await page.locator('#pause').textContent(), 'Pause');
    assert.deepEqual(errors, []);
  });

  await t.test('independent branches, selection panel, orientation and fullscreen workspace', async t => {
    const lesson = await context.newPage();
    lesson.on('pageerror', e => errors.push(e.message));
    lesson.on('console', msg => { if (msg.type() === 'error') errors.push(msg.text()); });
    t.after(() => lesson.close());
    await lesson.goto(url);
    // Locate the five-object full-arrangement case by its data, not a stage index.
    while (await lesson.locator('#available-objects .object').count() !== 5) await lesson.locator('#next').click();
    assert.equal(await lesson.locator('#outcome-total').textContent(), '120');
    const node = p => lesson.locator(`[data-prefix="${p}"]`);
    const toggle = p => lesson.locator(`[data-toggle="${p}"]`);
    const prefixes = () => lesson.locator('[data-prefix]').evaluateAll(els => els.map(el => el.dataset.prefix));
    const tokens = () => lesson.locator('#selected-tokens .object').allTextContents();
    const selectOrder = async (order, panel = 'gallery') => {
      await lesson.locator(panel === 'gallery' ? '#outcomes-panel' : '#tree-alternative').evaluate(el => { el.open = true; });
      await lesson.locator(`#${panel === 'gallery' ? 'gallery' : 'path-table'} [data-order="${order}"]`).click();
    };
    const panelGeometry = async () => {
      await lesson.waitForTimeout(60);
      return lesson.evaluate(() => {
        const p = document.querySelector('#selected-permutation'), v = document.querySelector('#tree-scroll');
        const a = p.getBoundingClientRect(), b = v.getBoundingClientRect(), workspace = document.querySelector('#tree-workspace').getBoundingClientRect();
        return { hidden: p.hidden, top: a.top, bottom: a.bottom, left: a.left, right: a.right, center: (a.top + a.bottom) / 2,
          visibleCenter: (Math.max(0, b.top) + Math.min(innerHeight, b.bottom)) / 2,
          viewportRight: b.right, width: innerWidth, height: innerHeight, workspaceTop: workspace.top };
      });
    };
    const assertPanel = async () => {
      const r = await panelGeometry();
      assert.equal(r.hidden, false, JSON.stringify(r));
      assert.ok(r.top >= -1 && r.bottom <= r.height + 1 && r.right <= r.width + 1, JSON.stringify(r));
      assert.ok(r.left >= r.viewportRight, 'Selection has its own reserved space');
      near(r.center, r.visibleCenter, 2);
    };
    const shot = async name => {
      if (!process.env.ZOOM_SCREENSHOTS) return;
      await fs.mkdir(process.env.ZOOM_SCREENSHOTS, { recursive: true });
      await lesson.screenshot({ path: path.join(process.env.ZOOM_SCREENSHOTS, name + '.png') });
    };

    await t.test('the D, C, B, CA double-click scenario and keyboard/touch alternatives', async () => {
      await lesson.locator('#collapse-all').click(); await node('D').dblclick();
      assert.equal(await node('D').getAttribute('aria-expanded'), 'true');
      assert.equal((await prefixes()).filter(p => p.startsWith('D') && p.length === 5).length, 24);
      await node('D').dblclick();
      assert.deepEqual(await prefixes(), ['A', 'B', 'C', 'D', 'E']);
      assert.deepEqual(await tokens(), ['D']);
      await node('C').dblclick();
      assert.equal((await prefixes()).filter(p => p.startsWith('C') && p.length === 5).length, 24);
      await node('B').dblclick();
      assert.equal((await prefixes()).filter(p => /^[BC]/.test(p) && p.length === 5).length, 48);
      const before = await lesson.locator('#tree-canvas svg').getAttribute('height');
      await node('CA').dblclick();
      assert.equal(await node('CA').getAttribute('aria-expanded'), 'false');
      assert.equal(await node('CAB').count(), 0);
      assert.equal(await node('BA').getAttribute('aria-expanded'), 'true');
      for (const p of ['CB', 'CD', 'CE']) assert.equal(await node(p).getAttribute('aria-expanded'), 'true');
      assert.ok(Number(await lesson.locator('#tree-canvas svg').getAttribute('height')) < Number(before));
      assert.deepEqual(await tokens(), ['C', 'A']);
      await node('CA').dblclick();
      assert.equal(await node('CABDE').count(), 1);
      await toggle('CA').focus(); await lesson.keyboard.press('Space');
      assert.equal(await node('CAB').count(), 0);
      await toggle('CA').tap();
      assert.equal(await node('CABDE').count(), 1);
      const hit = await toggle('CA').boundingBox(); assert.ok(hit.width >= 44 && hit.height >= 44);
      assert.equal(await toggle('CABDE').count(), 0, 'Leaves have no expansion action');
      assert.equal(await lesson.locator('#outcome-total').textContent(), '120');
      assert.equal(await lesson.locator('#gallery [data-order]').count(), 120);
      assert.equal(await lesson.locator('#path-table tbody tr').count(), 120);
      assert.equal(await lesson.locator('#previous').count(), 1);
      assert.equal(await lesson.locator('#inherited, #previous-map, #branch-select').count(), 0);
    });

    await t.test('partial/complete tokens, collapsing selection and revealing only required ancestors', async () => {
      await selectOrder('CABDE');
      assert.deepEqual(await tokens(), [...'CABDE']);
      await toggle('CA').click();
      assert.equal(await lesson.locator('#trace-record').textContent(), 'CA');
      assert.deepEqual(await tokens(), ['C', 'A']);
      assert.equal(await lesson.locator('[data-trace="B"]').count(), 1);
      await toggle('B').click(); // Leave B collapsed while revealing a hidden C path.
      await selectOrder('CABDE', 'table');
      assert.equal(await node('CABDE').count(), 1);
      assert.equal(await node('B').getAttribute('aria-expanded'), 'false');
      await lesson.locator('#trace-back').click(); assert.deepEqual(await tokens(), [...'CABD']);
      await lesson.locator('#trace-reset').click();
      assert.deepEqual(await tokens(), []); assert.equal(await lesson.locator('#selected-permutation').isHidden(), true);
      for (const x of 'CA') await lesson.locator(`[data-trace="${x}"]`).click();
      assert.deepEqual(await tokens(), ['C', 'A']);
      await lesson.locator('#tree-scroll').scrollIntoViewIfNeeded();
      await lesson.waitForTimeout(60);
      const styles = await lesson.evaluate(() => {
        const a = document.querySelector('#available-objects .C'), b = document.querySelector('#selected-tokens .C');
        return { separate: a !== b, values: ['color', 'backgroundColor', 'borderRadius', 'width', 'height', 'borderColor'].map(k => [k, getComputedStyle(a)[k], getComputedStyle(b)[k]]) };
      });
      assert.ok(styles.separate);
      for (const [key, a, b] of styles.values) {
        if (['width', 'height'].includes(key)) near(parseFloat(a), parseFloat(b), .02); else assert.equal(a, b, key);
      }
      assert.equal(await lesson.locator('#available-objects').count(), 1);
      assert.equal(await lesson.locator('#path-status').getAttribute('role'), 'status');
      await lesson.locator('#replay').click(); assert.equal((await tokens()).length, 5);
      await lesson.emulateMedia({ reducedMotion: 'no-preference' });
      await lesson.locator('#replay').click();
      await toggle('C').click();
      assert.equal(await lesson.locator('#pause').isDisabled(), true);
      const saved = await tokens(); await lesson.waitForTimeout(1450); assert.deepEqual(await tokens(), saved);
      await lesson.emulateMedia({ reducedMotion: 'reduce' });
    });

    await t.test('upright geometry, compact branches and Fit in both directions', async () => {
      await lesson.locator('#view-toggle').click(); await selectOrder('CABDE');
      await toggle('BA').click();
      for (const direction of ['tb', 'lr']) {
        const saved = await lesson.locator('#zoom').inputValue();
        await lesson.locator('#orientation').selectOption(direction);
        assert.equal(await lesson.locator('#zoom').inputValue(), saved);
        assert.deepEqual(await tokens(), [...'CABDE']);
        assert.equal(await node('BA').getAttribute('aria-expanded'), 'false');
        const issues = await lesson.locator('#tree-canvas svg').evaluate((svg, direction) => {
          const issues = [], vertical = direction === 'tb', bounds = svg.viewBox.baseVal;
          const point = el => { const m = el.transform.baseVal.consolidate().matrix; return { x: m.e, y: m.f, upright: m.a === 1 && m.b === 0 && m.c === 0 && m.d === 1 }; };
          const root = svg.querySelector('[data-root]');
          const nodes = new Map([['', { x: root.cx.baseVal.value, y: root.cy.baseVal.value }], ...[...svg.querySelectorAll('[data-prefix]')].map(el => [el.dataset.prefix, point(el)])]);
          for (const [prefix, p] of nodes) if (prefix && !p.upright) issues.push('rotated ' + prefix);
          for (const edge of svg.querySelectorAll('[data-edge]')) {
            const p = nodes.get(edge.dataset.edge.slice(0, -1)), c = nodes.get(edge.dataset.edge), v = edge.getAttribute('d').match(/-?[\d.]+/g).map(Number);
            if (vertical ? c.y - p.y !== 155 || v[0] !== p.x || v[1] !== p.y + 22 || v[6] !== c.x || v[7] !== c.y - 22 : c.x - p.x !== 155 || v[0] !== p.x + 22 || v[1] !== p.y || v[6] !== c.x - 22 || v[7] !== c.y) issues.push('connector ' + edge.dataset.edge);
          }
          const labels = [...svg.querySelectorAll('.svg-order, .column-label')];
          for (const label of labels) {
            const b = label.getBBox();
            if (b.x < 0 || b.y < 0 || b.x + b.width > bounds.width || b.y + b.height > bounds.height) issues.push('clipped ' + label.textContent);
            for (const p of nodes.values()) if (b.x < p.x + 22 && b.x + b.width > p.x - 22 && b.y < p.y + 22 && b.y + b.height > p.y - 22) issues.push('overlap ' + label.textContent);
          }
          return issues;
        }, direction);
        assert.deepEqual(issues, []);
        await lesson.locator('#fit').click();
        assert.ok(await lesson.locator('#tree-scroll').evaluate(el => { const s = el.querySelector('svg'); return s.width.baseVal.value <= el.clientWidth && s.height.baseVal.value <= el.clientHeight; }));
        assert.match(await lesson.locator('#tree-description').textContent(), direction === 'tb' ? /row down/ : /column right/);
      }
      // Check stopping bands/labels with inactive decisions in the vertical layout.
      await lesson.locator('#next').click(); await lesson.locator('#next').click(); await lesson.locator('#next').click();
      await lesson.locator('#orientation').selectOption('tb');
      const stop = lesson.locator('.stop-line');
      assert.equal(await stop.getAttribute('y1'), '800'); assert.equal(await stop.getAttribute('y2'), '800');
      assert.equal(await lesson.locator('[data-column="5"]').getAttribute('class'), 'tree-column inactive');
      await lesson.locator('#previous').click(); await lesson.locator('#previous').click(); await lesson.locator('#previous').click();
    });

    await t.test('panel stays within visible workspace during page/internal scroll, zoom and resizing', async () => {
      await lesson.locator('#orientation').selectOption('lr');
      await lesson.locator('#view-toggle').click(); await selectOrder('CABDE');
      await lesson.locator('#zoom').evaluate(el => { el.value = '0'; el.dispatchEvent(new Event('input', { bubbles: true })); });
      await lesson.locator('#tree-scroll').scrollIntoViewIfNeeded(); await assertPanel();
      await lesson.locator('#tree-scroll').evaluate(el => { el.scrollTop += 240; el.scrollLeft += 150; }); await assertPanel();
      const top = await lesson.locator('#tree-scroll').evaluate(el => el.getBoundingClientRect().top + scrollY);
      await lesson.evaluate(top => window.scrollTo(0, top + 100), top); await assertPanel();
      await lesson.locator('#zoom-in').click(); await assertPanel();
      await shot('workspace-desktop');
      for (const width of [375, 320]) {
        await lesson.setViewportSize({ width, height: 820 });
        await lesson.locator('#tree-scroll').scrollIntoViewIfNeeded(); await assertPanel();
        assert.ok(await lesson.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
        await shot('workspace-' + width);
      }
      await lesson.evaluate(() => { document.body.style.paddingBottom = '1200px'; const r = document.querySelector('#tree-scroll').getBoundingClientRect(); window.scrollTo(0, scrollY + r.bottom + 1); });
      await lesson.waitForTimeout(60); assert.equal(await lesson.locator('#selected-permutation').isHidden(), true);
      await lesson.evaluate(() => { document.body.style.paddingBottom = ''; });
      await lesson.setViewportSize({ width: 1280, height: 900 });
    });

    await t.test('native fullscreen entry/exit and Escape preserve branch, selection, zoom and direction', async () => {
      await lesson.locator('#orientation').selectOption('tb'); await selectOrder('CABDE');
      const saved = { path: await tokens(), nodes: await prefixes(), zoom: await lesson.locator('#zoom').inputValue() };
      for (const exit of ['button', 'Escape']) {
        await lesson.locator('#fullscreen').click();
        await lesson.waitForFunction(() => document.fullscreenElement?.id === 'tree-workspace' && document.querySelector('#fullscreen').textContent === 'Exit fullscreen');
        assert.equal(await lesson.locator('#fullscreen').textContent(), 'Exit fullscreen');
        await assertPanel(); await shot('workspace-fullscreen');
        const usable = await lesson.evaluate(() => {
          const w = document.querySelector('#tree-workspace').getBoundingClientRect(), v = document.querySelector('#tree-scroll').getBoundingClientRect();
          return Math.abs(w.width - innerWidth) < 2 && Math.abs(w.height - innerHeight) < 2 && v.height < w.height && [...document.querySelectorAll('.tree-tools button, .tree-tools select')].every(el => { const r = el.getBoundingClientRect(); return r.top >= 0 && r.bottom <= innerHeight; });
        });
        assert.ok(usable);
        if (exit === 'button') await lesson.locator('#fullscreen').click(); else await lesson.keyboard.press('Escape');
        await lesson.waitForFunction(() => !document.fullscreenElement && document.querySelector('#fullscreen').textContent === 'Enter fullscreen');
        assert.equal(await lesson.locator('#fullscreen').textContent(), 'Enter fullscreen');
        assert.deepEqual(await tokens(), saved.path); assert.deepEqual(await prefixes(), saved.nodes);
        assert.equal(await lesson.locator('#zoom').inputValue(), saved.zoom);
        assert.equal(await lesson.locator('#orientation').inputValue(), 'tb');
      }
      await lesson.setViewportSize({ width: 320, height: 820 });
      await lesson.locator('#fullscreen').click(); await lesson.waitForFunction(() => !!document.fullscreenElement);
      await assertPanel(); await shot('workspace-fullscreen-narrow');
      await lesson.locator('#fullscreen').click();
      // Exercise rejected and absent APIs without an unhandled rejection.
      await lesson.evaluate(() => { document.querySelector('#tree-workspace').requestFullscreen = () => Promise.reject(new Error('Denied for test')); });
      await lesson.locator('#fullscreen').click(); assert.match(await lesson.locator('#fullscreen-status').textContent(), /unavailable/);
      await lesson.evaluate(() => { document.querySelector('#tree-workspace').requestFullscreen = undefined; });
      await lesson.locator('#fullscreen').click(); assert.match(await lesson.locator('#fullscreen-status').textContent(), /not supported/);
      for (let i = 0; i < 8; i++) await lesson.locator('#next').click();
      assert.equal(await lesson.locator('#tree-section').isHidden(), true);
      assert.equal(await lesson.locator('#selected-permutation').isHidden(), true);
      assert.deepEqual(errors, []);
    });
  });

});
