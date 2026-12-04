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
        assert(c.mask.includes('/svg/link-buttons/') || c.mask.includes('/svg/class-view-'), c.id + ': local icon');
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
      const resizeMasks = await page.locator('[data-class-view-icon]').evaluateAll(nodes => nodes.map(el => getComputedStyle(el, '::before').maskImage));
      assert.equal(new Set(resizeMasks).size, 3, 'three distinct Resize symbols');
      for (const [i, name] of ['circle', 'countdown', 'class'].entries()) assert(resizeMasks[i].endsWith(`/class-view-${name}.svg")`));
      for (const id of pairs.map(pair => pair[0])) assert((await page.locator('#' + id).evaluate(el => getComputedStyle(el, '::before').maskImage)).endsWith('/expand.svg")'), 'Presentation icon unchanged');
      assert.equal(await page.locator('.teacher-theme-switch svg:visible').count(), await visible('.teacher-theme-switch') ? 2 : 0);
      if (await visible('.teacher-theme-switch')) {
        const themeBox = await box('.teacher-theme-switch');
        assert.equal(themeBox.width, 88); assert.equal(themeBox.height, 44);
      }

    }
    async function choose(id, key) {
      if (await visible('#presentation-options') && !await visible('#' + id)) {
        await page.locator('#presentation-options').click();
        assert.equal(await page.locator('#presentation-options').getAttribute('aria-expanded'), 'true');
      }
      if (key) { await page.locator('#' + id).focus(); await page.keyboard.press(key); }
      else await page.locator('#' + id).click();
      await settled();
      await page.waitForFunction(id => document.querySelector('#' + id).getAttribute('aria-pressed') === 'true', id).catch(async error => {
        error.message += ` (${id}: ${await page.locator('#presentation-message').textContent()})`;
        throw error;
      });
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
        assert(numberBox.y < circleBox.y && numberBox.y + numberBox.height > circleBox.y, 'countdown frame straddles circle top edge');
        assert(Math.abs(numberBox.x + numberBox.width / 2 - circleBox.x - circleBox.width / 2) < 1, 'countdown centered on circle');
        assert(!intersects(numberBox, labelBox), 'countdown and end time separated');
        assert(labelBox.y >= circleBox.y + circleBox.height, 'end time below circle');
        const frame = await page.locator(remaining).evaluate(el => { const s = getComputedStyle(el); return { bg: s.backgroundColor, border: parseFloat(s.borderTopWidth), width: [el.scrollWidth, el.clientWidth], height: [el.scrollHeight, el.clientHeight], fits: el.scrollWidth <= el.clientWidth + 1 && el.scrollHeight <= el.clientHeight + 1 }; });
        assert(frame.bg !== 'transparent' && !frame.bg.endsWith(', 0)') && frame.border >= 1 && frame.fits, 'opaque fitted frame with unclipped digits: ' + JSON.stringify(frame));
        assert(await page.locator(remaining).evaluate(e => parseFloat(getComputedStyle(e).fontSize) >= 20));
      }
      for (const control of ['#presentation-exit', '#presentation-options']) {
        const c = await box(control);
        within(c, bounds, control);
        assert(!intersects(c, circleBox) && !intersects(c, labelBox) && (design !== 2 || !intersects(c, await box(remaining))), 'toolbar clear of values');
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
          assert(Math.abs(circleBox.y - (design === 2 ? 0 : reserved / 2) + circleBox.height / 2 - (stage.y + stage.height / 2)) < 1, 'vertical center of visualization');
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
    const reference = await browser.newPage();
    await reference.goto(pathToFileURL(path.join(root, 'teacher/schedule.html')).href);
    async function themeStyle(target) {
      return target.locator('.teacher-theme-switch').evaluate(el => {
        const props = ['display', 'width', 'height', 'minWidth', 'flexBasis', 'padding', 'borderRadius', 'backgroundColor', 'color', 'border', 'boxShadow', 'outline', 'outlineOffset', 'transform', 'stroke', 'strokeWidth', 'transitionDuration'];
        return [el, ...el.querySelectorAll('.teacher-theme-track,.teacher-theme-thumb,svg,svg *')].map((node, i) => {
          const style = getComputedStyle(node);
          return Object.fromEntries(props.filter(p => p !== 'color' || (i !== 0 && i !== 2)).map(p => [p,
            p === 'border' && style.borderStyle === 'none' || p === 'outline' && style.outlineStyle === 'none' ? 'none' : style[p]]));
        });
      });
    }
    for (const target of [page, reference]) await target.emulateMedia({ reducedMotion: 'reduce' });
    for (const dark of [false, true]) {
      for (const state of ['idle', 'hover', 'focus']) {
        for (const target of [page, reference]) {
          await target.locator('#dark-mode-toggle').setChecked(dark);
          await target.mouse.move(0, 0);
          await target.locator('#dark-mode-toggle').evaluate(el => el.blur());
          if (state === 'hover') await target.locator('.teacher-theme-switch').hover();
          if (state === 'focus') { await target.keyboard.press('Tab'); await target.locator('#dark-mode-toggle').focus(); }
        }
        assert.deepEqual(await themeStyle(page), await themeStyle(reference), `schedule theme toggle match: ${dark}/${state}`);
        if (state === 'focus') {
          const before = await page.locator('#dark-mode-toggle').isChecked();
          await page.keyboard.press('Space');
          assert.equal(await page.locator('#dark-mode-toggle').isChecked(), !before);
          await page.keyboard.press('Space');
        }
        await page.locator('.teacher-theme-switch').screenshot({ path: path.join(shots, `class-theme-${dark}-${state}.png`) });
        await reference.locator('.teacher-theme-switch').screenshot({ path: path.join(shots, `schedule-theme-${dark}-${state}.png`) });
      }
    }
    await reference.close();
    await page.bringToFront();
    await page.locator('#dark-mode-toggle').uncheck();
    console.log('PASS: schedule theme toggle dimensions, icons, selected/hover/focus styling and keyboard interaction');
    assert.equal(await page.locator('#return-link').getAttribute('href'), '../schedule-teacher.html');
    assert.equal(await page.locator('#schedule-source').getAttribute('src'), '../schedule-teacher.html');
    // All six modes, real fullscreen and rendered desktop/mobile/landscape.
    for (const [width, height] of viewports) {
      await page.setViewportSize({ width, height });
      await icons();
      if (width <= 420 && height >= 568) {
        for (const selector of ['#return-link', '#presentation-controls', '#timer-toggle', '.teacher-theme-switch', '#block-visual', '#block-end']) {
          within(await box(selector), { x: 0, y: 0, width, height }, 'normal portrait: ' + selector);
        }
      }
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
    // Long schedule values and both twins remain fitted during live resizing.
    await page.clock.setSystemTime(new Date('2026-11-10T00:05:00'));
    await page.waitForFunction(() => document.querySelector('#activity-title').textContent === 'Before classes');
    for (const dark of [false, true]) {
      await page.locator('#dark-mode-toggle').setChecked(dark);
      for (const id of pairs[1]) {
        await choose(id);
        for (const [width, height] of viewports) {
          await page.setViewportSize({ width, height }); await layout(id);
          assert.match(await page.locator('#block-remaining').textContent(), /^\d+:\d{2}:\d{2}$/, 'hours preserved');
          assert.equal(await page.locator('#block-remaining').textContent(), (await page.locator('#countdown').textContent()).split(' ')[0], 'full schedule value');
          await page.screenshot({ path: path.join(shots, `schedule-hours-${id}-${width}x${height}-${dark}.png`) });
        }
        await page.locator('#presentation-exit').click(); await restored(id);
      }
    }
    await page.clock.setSystemTime(new Date('2026-11-10T10:05:00'));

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
    await page.locator('#timer-minutes').fill('999');
    await page.locator('#timer-seconds').fill('59');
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
    for (const dark of [false, true]) {
      await page.locator('#presentation-exit').click(); await restored(triggers.at(-1));
      await page.locator('#dark-mode-toggle').setChecked(dark);
      for (const id of pairs[1]) {
        await choose(id);
        for (const [width, height] of viewports) {
          await page.setViewportSize({ width, height }); await layout(id, true);
          await page.clock.runFor(100);
          const data = await timerData();
          assert.equal(data.ends, running.ends); assert.equal(data.interval, running.interval);
          assert.equal(await page.locator('#timer-remaining').textContent(), await page.evaluate(() => CountdownTimer.formatTime(testTimer.snapshot().remainingMs)), 'full live hour-based value');
          assert.match(await page.locator('#timer-remaining').textContent(), /^16:/);
          await page.screenshot({ path: path.join(shots, `timer-hours-${id}-${width}x${height}-${dark}.png`) });
        }
      }
      await choose(triggers.at(-1));
    }
    await page.setViewportSize({ width: 1440, height: 900 });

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
    await choose('resize-minimal');
    await layout('resize-minimal', true);
    const alarmFrame = await page.locator('#timer-remaining').evaluate(el => ({ bg: getComputedStyle(el).backgroundColor, ink: getComputedStyle(el).color }));
    assert.notEqual(alarmFrame.bg, alarmFrame.ink, 'completed countdown remains readable');
    await page.screenshot({ path: path.join(shots, 'timer-complete-framed.png') });
    await choose(triggers.at(-1));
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
    for (const file of ['index.html', 'teacher/schedule.html', 'teacher/schedule-teacher.html', 'teacher/pages/tasks.html']) {
      await outside.goto(pathToFileURL(path.join(root, file)).href);
      await outside.waitForSelector('.button-control .button-label');
      const labels = await outside.locator('.button-control:visible > .button-label').evaluateAll(nodes => nodes.map(e => ({ text: e.textContent.trim(), clip: getComputedStyle(e).clipPath, width: e.getBoundingClientRect().width })));
      assert(labels.length && labels.every(e => e.text && e.clip === 'none' && e.width > 1), file + ': visible labels retained');
      await outside.screenshot({ path: path.join(shots, `outside-${file.replaceAll('/', '-')}.png`) });
    }
    // The alternate routing origin remains unchanged.
    await outside.goto(url); assert.equal(await outside.locator('#return-link').getAttribute('href'), '../schedule.html');
    const persistedDark = await page.locator('#dark-mode-toggle').isChecked();
    assert.equal(await page.evaluate(() => localStorage.getItem('scheduleTeacherTheme')), persistedDark ? 'dark' : 'light');
    await page.reload();
    await page.waitForSelector('#fullscreen-toggle .button-label', { state: 'attached' });
    assert.equal(await page.locator('#dark-mode-toggle').isChecked(), persistedDark, 'theme persists on reload');
    assert.equal(await page.evaluate(() => controllerCount), 1);
    await icons();
    assert.deepEqual(errors, []);
    console.log(`PASS: fullscreen rejection/loading, keyboard/focus/Escape, schedule routing, outside-page labels. Screenshots: ${shots}`);
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
