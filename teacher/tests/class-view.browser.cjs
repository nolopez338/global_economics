// Dev-only: NODE_PATH must include Playwright; uses installed Chrome.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');
const root = path.resolve(__dirname, '../..');
const url = pathToFileURL(path.join(root, 'teacher/pages/class_view.html')).href;
const shots = process.env.CLASS_VIEW_SCREENSHOTS || path.join(os.tmpdir(), 'class-view-qa');
const pairs = [['fullscreen-toggle', 'resize-clock'], ['minimal-toggle', 'resize-minimal'], ['page-fullscreen-toggle', 'resize-page']];
const triggers = pairs.flat();
const viewports = [[1440, 900], [390, 844], [320, 568], [844, 390], [568, 320]];
(async () => {
  fs.mkdirSync(shots, { recursive: true });
  const browser = await chromium.launch({ channel: 'chrome', headless: true, args: ['--allow-file-access-from-files'] });
  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    page.setDefaultTimeout(7000);
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    await page.addInitScript(() => {
      // Observe the real shared controller without adding a production test API.
      let api;
      window.controllerCount = 0;
      Object.defineProperty(window, 'CountdownTimer', { configurable: true, get: () => api, set(value) {
        const Controller = value.Controller;
        value.Controller = class extends Controller {
          constructor(...args) { super(...args); window.testTimer = this; window.controllerCount++; }
        };
        api = value;
      } });
      window.resizeTo = window.moveTo = () => { throw Error('Native geometry must not be used'); };
    });
    await page.clock.install({ time: new Date('2026-11-10T10:05:00') });
    await page.goto(url + '?origin=schedule-teacher');
    await page.waitForFunction(() => document.querySelector('#activity-title').textContent === 'Break');
    await page.waitForSelector('#fullscreen-toggle .button-label', { state: 'attached' });
    const main = page.locator('.class-view');
    const settled = () => page.waitForFunction(() => !document.querySelector('#presentation-exit').disabled);
    const visible = selector => page.locator(selector).isVisible();
    const box = selector => page.locator(selector).boundingBox();
    const within = (child, parent, label) => {
      assert(child && parent, label + ': exists');
      assert(child.x >= parent.x - 1 && child.y >= parent.y - 1 && child.x + child.width <= parent.x + parent.width + 1 && child.y + child.height <= parent.y + parent.height + 1, label + ': fits');
    };
    const intersects = (a, b) => a.x < b.x + b.width && a.x + a.width > b.x && a.y < b.y + b.height && a.y + a.height > b.y;
    async function icons() {
      const result = await page.locator('button, a.button-control').evaluateAll(nodes => nodes.map(el => {
        const label = el.querySelector('.button-label');
        const s = getComputedStyle(el), before = getComputedStyle(el, '::before');
        const r = el.getBoundingClientRect();
        // Check real text clipping rather than merely the label's existence.
        return { id: el.id || el.type, name: el.getAttribute('aria-label'), title: el.title,
          clip: label && getComputedStyle(label).clipPath, labelWidth: label?.getBoundingClientRect().width,
          mask: before.maskImage, content: before.content, after: getComputedStyle(el, '::after').content,
          extra: el.querySelectorAll('svg,img,[class*="badge"]').length, width: r.width, height: r.height,
          visible: !!r.width && !!r.height && s.visibility !== 'hidden' };
      }));
      for (const c of result) {
        assert(c.name && c.title, c.id + ': accessible name and tooltip');
        assert(c.mask.includes('/svg/link-buttons/'), c.id + ': local icon');
        assert.equal(c.content, '""', c.id + ': decorative icon');
        assert.equal(c.after, 'none', c.id + ': no trailing icon');
        assert.equal(c.extra, 0, c.id + ': no duplicate icons/badges');
        assert(c.clip === 'inset(50%)' && c.labelWidth <= 1, c.id + ': no visible label');
        if (c.visible) assert(c.width >= 44 && c.height >= 44, c.id + ': touch target');
      }
      if (await visible('#return-link')) {
        const snapshot = await page.locator('#return-link').ariaSnapshot();
        assert(snapshot.includes('link "Return to schedule"'), 'semantic named navigation');
      }
      const theme = await page.locator('.teacher-theme-track').evaluate(el => ({ mask: getComputedStyle(el, '::before').maskImage, svgs: [...el.querySelectorAll('svg')].filter(e => getComputedStyle(e).display !== 'none').length }));
      assert(theme.mask.includes('/svg/link-buttons/') && theme.svgs === 0, 'single local theme icon');
    }
    async function choose(id, key) {
      if (await visible('#presentation-options') && !await visible('#' + id)) {
        await page.locator('#presentation-options').click();
        assert.equal(await page.locator('#presentation-options').getAttribute('aria-expanded'), 'true');
      }
      if (key) { await page.locator('#' + id).focus(); await page.keyboard.press(key); }
      else await page.locator('#' + id).click();
      await settled();
      await page.waitForFunction(id => document.querySelector('#' + id).getAttribute('aria-pressed') === 'true', id);
      assert.equal(await page.evaluate(() => document.activeElement.id), 'presentation-exit');
    }
    async function layout(id, timer = false) {
      const design = pairs.findIndex(pair => pair.includes(id)) + 1;
      const mode = pairs[design - 1][0] === id ? 'fullscreen' : 'compact';
      assert.equal(await main.getAttribute('data-design'), String(design), id);
      assert.equal(await main.getAttribute('data-display'), mode, id);
      assert.equal(await page.evaluate(() => document.fullscreenElement === document.querySelector('.class-view')), mode === 'fullscreen', id + ': genuine fullscreen');
      assert.equal(await visible('#timer-toggle'), false);
      assert.equal(await visible('#return-link'), false);
      assert.equal(await visible('#timer-dialog'), false);
      assert.equal(await visible('#live-clock'), design === 3);
      assert.equal(await visible('.status'), design === 3 && !timer);
      const circle = timer ? '#timer-visual' : '#block-visual';
      const remaining = timer ? '#timer-remaining' : '#block-remaining';
      const end = timer && design !== 3 ? '#timer-end' : timer ? '#timer-duration' : '#block-end';
      assert.equal(await visible(remaining), design === 2, 'countdown only in minimal design 2');
      assert(await visible(end), 'top value visible');
      assert((await page.locator(end).textContent()).length > 0);
      const bounds = await box('.class-view'), stage = await box('.visual-stage');
      const circleBox = await box(circle), labelBox = await box(end);
      const viewport = await page.evaluate(() => ({ width: innerWidth, height: innerHeight }));
      within(bounds, {x: 0, y: 0, ...viewport}, id + ': viewport');
      within(circleBox, bounds, id + ': circle');
      within(labelBox, bounds, id + ': end time');
      assert(Math.abs(circleBox.width - circleBox.height) < 1, id + ': circle proportions');
      assert(circleBox.width >= 90, id + ': readable circle');
      assert(!intersects(circleBox, labelBox), id + ': unobstructed end time');
      assert.equal(await main.evaluate(el => el.scrollWidth <= el.clientWidth + 1 && el.scrollHeight <= el.clientHeight + 1), true, id + ': no clipped/scrolling content');
      if (design === 2) {
        const numberBox = await box(remaining);
        within(numberBox, bounds, 'readable countdown');
        assert(numberBox.y + numberBox.height <= labelBox.y, 'countdown above end time and circle');
        assert(await page.locator(remaining).evaluate(e => parseFloat(getComputedStyle(e).fontSize) >= 20));
      }
      for (const control of ['#presentation-exit', '#presentation-options']) {
        const c = await box(control);
        within(c, bounds, control);
        assert(!intersects(c, circleBox) && !intersects(c, labelBox), 'toolbar clear of values');
      }
      if (mode === 'compact') {
        assert(Math.abs(viewport.width - bounds.x - bounds.width - 8) < 1, 'right anchor');
        assert(Math.abs(viewport.height - bounds.y - bounds.height - 8) < 1, 'bottom anchor');
        assert(bounds.width <= (design === 3 ? 560 : 208), 'content width');
        assert(bounds.height <= (design === 3 ? 470 : 360), 'content height');
        assert.equal(await main.evaluate(e => getComputedStyle(e).position), 'fixed');
      } else {
        assert.equal(bounds.width, viewport.width, 'full available width');
        assert.equal(bounds.height, viewport.height, 'full available height');
        assert(Math.abs(circleBox.x + circleBox.width / 2 - (stage.x + stage.width / 2)) < 1, 'horizontal center within visualization stage');
        const content = await box('.view-content');
        assert(Math.abs(content.x + content.width / 2 - viewport.width / 2) < 1, 'selected layout centered horizontally');
        if (design !== 3) {
          // Circle plus label reservation centered within the available stage.
          const reserved = await page.locator('.visual-stage').evaluate(e => parseFloat(getComputedStyle(e).getPropertyValue('--label-space')));
          assert(Math.abs(circleBox.y - reserved / 2 + circleBox.height / 2 - (stage.y + stage.height / 2)) < 1, 'vertical center of visualization');
        }
      }
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth && document.documentElement.scrollHeight <= innerHeight), true, 'no page overflow');
      await icons();
    }
    async function restored(id) {
      await page.waitForFunction(() => !document.querySelector('.class-view').classList.contains('presentation-active'));
      await settled();
      assert.equal(await visible('#presentation-exit'), false);
      assert.equal(await page.evaluate(() => document.fullscreenElement), null);
      assert.equal(await page.evaluate(() => document.activeElement.id), id);
      for (const control of [...triggers, 'timer-toggle', 'dark-mode-toggle', 'return-link']) assert(await visible('#' + control), control + ': restored');
      assert.equal(await page.locator('[data-design][aria-pressed="true"]').count(), 0);
    }
    assert.equal(await page.locator('#return-link').getAttribute('href'), '../schedule-teacher.html');
    assert.equal(await page.locator('#schedule-source').getAttribute('src'), '../schedule-teacher.html');
    // All six modes, real fullscreen and rendered desktop/mobile/landscape.
    for (const [width, height] of viewports) {
      await page.setViewportSize({ width, height });
      await icons();
      await page.screenshot({ path: path.join(shots, `normal-${width}x${height}.png`) });
      for (const id of triggers) {
        await choose(id);
        await layout(id);
        await page.screenshot({ path: path.join(shots, `${id}-${width}x${height}.png`) });
        await page.locator('#presentation-exit').click();
        await restored(id);
      }
    }
    console.log('PASS: six designs/modes, icon-only controls and five rendered viewport sizes');
    // Every source/target transition is reachable by the actual icon-only chooser.
    await page.setViewportSize({ width: 1440, height: 900 });
    for (const from of triggers) {
      await choose(from);
      for (const to of triggers) { await choose(from); await choose(to); await layout(to); }
      await page.locator('#presentation-exit').click(); await restored(triggers.at(-1));
    }
    // Already-fullscreen activations never leave/re-enter fullscreen.
    await page.evaluate(() => { window.fsExits = 0; document.addEventListener('fullscreenchange', () => { if (!document.fullscreenElement) window.fsExits++; }); });
    await choose('fullscreen-toggle');
    for (const id of ['fullscreen-toggle', 'minimal-toggle', 'minimal-toggle', 'page-fullscreen-toggle', 'fullscreen-toggle']) await choose(id);
    assert.equal(await page.evaluate(() => window.fsExits), 0);
    await page.evaluate(() => document.exitFullscreen()); await restored('fullscreen-toggle');
    await choose('page-fullscreen-toggle');
    await page.evaluate(() => document.exitFullscreen()); await restored('page-fullscreen-toggle');
    // Compact views stay anchored through live viewport changes.
    for (const id of pairs.map(p => p[1])) {
      await choose(id);
      for (const [width, height] of viewports.slice(1)) { await page.setViewportSize({ width, height }); await layout(id); }
      await page.locator('#presentation-exit').click(); await restored(id);
    }
    console.log('PASS: all 36 mode transitions, repeat activation, native exit, live viewport anchoring');
    await page.setViewportSize({ width: 1440, height: 900 });
    await page.locator('#dark-mode-toggle').check();
    await page.locator('#timer-toggle').click();
    assert.equal(await page.locator('#timer-toggle').getAttribute('aria-expanded'), 'true');
    await icons();
    await page.locator('#timer-minutes').fill('0'); await page.locator('#timer-seconds').fill('0');
    await page.locator('#timer-form button[type=submit]').click();
    assert(await visible('#timer-error'));
    await page.setViewportSize({ width: 320, height: 568 });
    await icons();
    within(await box('#timer-dialog'), { x: 0, y: 0, width: 320, height: 568 }, 'mobile timer dialog');
    await page.screenshot({ path: path.join(shots, 'timer-dialog-mobile-dark.png') });
    await page.setViewportSize({ width: 1440, height: 900 });
    await page.locator('#timer-cancel').click();
    assert.equal(await page.evaluate(() => document.activeElement.id), 'timer-toggle');
    await page.locator('#timer-toggle').click();
    await page.keyboard.press('Escape');
    await page.waitForFunction(() => document.querySelector('#timer-toggle').getAttribute('aria-expanded') === 'false');
    await page.locator('#timer-toggle').click();
    await page.locator('#timer-minutes').fill('8');
    await page.locator('#timer-form button[type=submit]').click();
    const timerData = () => page.evaluate(() => ({ ends: testTimer.endsAt, duration: testTimer.durationMs, state: testTimer.state, progress: testTimer.snapshot().progress, interval: testTimer.updateInterval, controllers: controllerCount, alarm: testTimer.alarmInterval }));
    const running = await timerData();
    const timerEnd = await page.locator('#timer-end').textContent();
    for (const id of triggers) {
      await choose(id); await layout(id, true);
      await page.clock.runFor(1100);
      const current = await timerData();
      assert.equal(current.ends, running.ends); assert.equal(current.interval, running.interval);
      assert(current.progress > running.progress && current.controllers === 1 && current.state === 'running');
      assert.equal(await page.locator('#timer-end').textContent(), timerEnd);
      assert(await page.locator('#dark-mode-toggle').isChecked());
    }
    await page.screenshot({ path: path.join(shots, 'running-timer-compact-dark.png') });
    // Stopped timers must stay stopped across every transition too.
    await page.evaluate(() => testTimer.stop());
    const stopped = await timerData();
    for (const id of triggers) { await choose(id); await page.clock.runFor(200); assert.equal((await timerData()).progress, stopped.progress); }
    // Resume through the existing controller, then check completion and alarm identity.
    await page.evaluate(() => testTimer.start(1000));
    await choose('resize-minimal'); await page.clock.runFor(1200);
    const complete = await timerData();
    assert.equal(complete.state, 'complete'); assert(complete.alarm);
    assert.equal(await page.locator('#timer-remaining').textContent(), '0:00');
    for (const id of triggers) { await choose(id); assert.equal((await timerData()).alarm, complete.alarm); }
    assert(await page.locator('#timer-visual').evaluate(e => e.classList.contains('timer-alarm')));
    await page.locator('#presentation-exit').click(); await restored(triggers.at(-1));
    await page.locator('#timer-toggle').click();
    assert.equal((await timerData()).state, 'idle'); assert.equal((await timerData()).alarm, null);
    assert(await visible('#block-visual'));
    console.log('PASS: timer dialog/validation, running/stopped/completed continuity, one controller/interval/alarm, theme');
    // A pending/rejected request has honest busy/disabled and pressed states.
    await page.evaluate(() => {
      window.realRequest = document.querySelector('.class-view').requestFullscreen;
      document.querySelector('.class-view').requestFullscreen = () => new Promise((resolve, reject) => { window.rejectRequest = reject; });
    });
    await page.locator('#fullscreen-toggle').click();
    assert(await page.locator('#fullscreen-toggle').isDisabled());
    assert.equal(await main.getAttribute('aria-busy'), 'true');
    assert.equal(await page.locator('#fullscreen-toggle').getAttribute('aria-pressed'), 'false');
    await page.evaluate(() => rejectRequest(Error('blocked test'))); await settled();
    assert.match(await page.locator('#presentation-message').textContent(), /blocked/);
    await restored('fullscreen-toggle');
    assert(await visible('#presentation-message'));
    // Rejection while compact keeps that usable design and focuses its chooser item.
    await choose('resize-minimal');
    await page.locator('#presentation-options').click(); await page.locator('#page-fullscreen-toggle').click();
    await page.evaluate(() => rejectRequest(Error('blocked again'))); await settled();
    assert.equal(await main.getAttribute('data-display'), 'compact');
    assert.equal(await main.getAttribute('data-design'), '2');
    assert.equal(await page.locator('#resize-minimal').getAttribute('aria-pressed'), 'true');
    assert.equal(await page.evaluate(() => document.activeElement.id), 'page-fullscreen-toggle');
    await page.locator('#presentation-exit').click(); await restored('page-fullscreen-toggle');
    await page.evaluate(() => {
      document.querySelector('.class-view').requestFullscreen = realRequest;
      Object.defineProperty(document, 'fullscreenEnabled', { configurable: true, value: false });
    });
    await page.locator('#fullscreen-toggle').click(); await settled();
    assert.match(await page.locator('#presentation-message').textContent(), /unavailable/);
    await restored('fullscreen-toggle');
    await page.evaluate(() => { delete document.fullscreenEnabled; });
    // Keyboard actions, focus rings, Escape and hidden controls absent from tab order.
    for (const key of ['Enter', 'Space']) {
      await choose('resize-page', key);
      await page.locator('#presentation-exit').focus();
      assert.notEqual(await page.locator('#presentation-exit').evaluate(e => getComputedStyle(e).outlineStyle), 'none');
      await page.keyboard.press(key); await restored('resize-page');
    }
    await choose('minimal-toggle', 'Enter');
    await page.evaluate(() => document.exitFullscreen()); await restored('minimal-toggle');
    // Check fullscreen keys before Escape: Chromium briefly suppresses fullscreen
    // reentry after a keyboard Escape, even in an otherwise eligible document.
    await choose('page-fullscreen-toggle', 'Space');
    await page.keyboard.press('Escape'); await restored('page-fullscreen-toggle');
    await choose('resize-clock');
    await page.locator('#presentation-options').click(); await page.keyboard.press('Escape');
    assert.equal(await page.locator('#presentation-options').getAttribute('aria-expanded'), 'false');
    await page.locator('#presentation-options').focus(); await page.keyboard.press('Tab');
    assert.equal(await page.evaluate(() => document.activeElement.closest('.class-view-controls')), null);
    await page.keyboard.press('Escape'); await restored('resize-clock');
    // Schedule entries keep updating naturally; mode changes never reload data.
    await page.clock.setFixedTime(new Date('2026-11-10T10:15:00'));
    await page.waitForFunction(() => document.querySelector('#activity-title').textContent === 'Free Period');
    const entryEnd = await page.locator('#block-end').textContent();
    await choose('resize-page');
    assert.equal(await page.locator('#block-end').textContent(), entryEnd);
    await page.locator('#presentation-exit').click(); await restored('resize-page');
    await page.clock.setFixedTime(new Date('2026-11-15T10:15:00'));
    await page.waitForFunction(() => document.querySelector('#activity-title').textContent === 'No scheduled classes today');
    await choose('resize-page');
    assert.equal(await visible('#block-visual'), false, 'no stale circle on days without a schedule');
    assert(await visible('#activity-title'), 'complete design retains schedule status');
    await page.locator('#presentation-exit').click(); await restored('resize-page');
    // The convention remains icon AND visible label on ordinary destination pages.
    const outside = await browser.newPage();
    for (const file of ['index.html', 'teacher/schedule-teacher.html', 'teacher/pages/tasks.html']) {
      await outside.goto(pathToFileURL(path.join(root, file)).href);
      await outside.waitForSelector('.button-control .button-label');
      const labels = await outside.locator('.button-control:visible > .button-label').evaluateAll(nodes => nodes.map(e => ({ text: e.textContent.trim(), clip: getComputedStyle(e).clipPath, width: e.getBoundingClientRect().width })));
      assert(labels.length && labels.every(e => e.text && e.clip === 'none' && e.width > 1), file + ': visible labels retained');
    }
    // The alternate routing origin remains unchanged.
    await outside.goto(url); assert.equal(await outside.locator('#return-link').getAttribute('href'), '../schedule.html');
    assert.deepEqual(errors, []);
    console.log(`PASS: fullscreen rejection/loading, keyboard/focus/Escape, schedule routing, outside-page labels. Screenshots: ${shots}`);
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
