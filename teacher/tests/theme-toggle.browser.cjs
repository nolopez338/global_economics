// Run with Playwright on NODE_PATH and installed Chrome:
// node teacher/tests/theme-toggle.browser.cjs
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const { chromium } = require('playwright');
const root = path.resolve(__dirname, '../..');
const out = path.join(root, '.build/theme-qa');
fs.mkdirSync(out, { recursive: true });
const walk = dir => fs.readdirSync(dir, { withFileTypes: true }).flatMap(e => e.isDirectory() ? walk(path.join(dir, e.name)) : e.name.endsWith('.html') ? [path.join(dir, e.name)] : []);
const files = walk(path.join(root, 'teacher'));
const mime = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.wasm': 'application/wasm', '.css': 'text/css', '.svg': 'image/svg+xml', '.json': 'application/json', '.png': 'image/png', '.xlsx': 'application/octet-stream' };
const server = http.createServer((req, res) => {
  const url = new URL(req.url, 'http://localhost');
  if (url.pathname.endsWith('/pdf_manipulation/api/capabilities')) { res.setHeader('Content-Type', 'application/json'); return res.end('{"tools":[]}'); }
  if (url.pathname === '/favicon.ico') return res.writeHead(204).end();
  const file = path.resolve(root, '.' + decodeURIComponent(url.pathname));
  if (!file.startsWith(root + path.sep)) return res.writeHead(403).end();
  try {
    let data = fs.readFileSync(file);
    // Test redirect fallback UI without changing production navigation. Record
    // the destination; the separate redirect pass exercises unmodified sources.
    if (url.searchParams.has('themeFallback') && file.endsWith('.html')) data = Buffer.from(data.toString().replace(/(?:window\.)?location\.replace\(/g, 'window.__redirect = ('));
    res.setHeader('Content-Type', mime[path.extname(file)] || 'application/octet-stream');
    res.end(data);
  } catch { res.writeHead(404).end(); }
});
const reps = ['pages/instructions.html', 'pages/instructions/exam_instructions.html', 'pages/instructions/catchup_instructions.html', 'pages/class_schedules/10A.html', 'tools/students_manager.html', 'pages/study-hour.html', 'tools/2026-09-29_Results/criterion_attainment_histograms.html', 'schedule.html', 'pages/timer_view.html', 'pages/general_calendar.html', 'pages/class_view.html', 'pages/class.html', 'pages/full_schedule.html', 'pages/instructions/class_instructions.html', 'pause/game_subtraction.html', 'tools/index.html', 'tools/student-portraits/index.html', 'tools/student-portraits/manager/index.html', 'tools/criterion-attainment/index.html', 'tools/level-up-comparison/index.html', 'tools/survey/index.html', 'tools/pdf_manipulation/index.html', 'tools/storage_management/index.html', 'tools/assessment-extraction/index.html'];
(async () => {
  let browser;
  const report = [], failures = [], diagnostics = [];
  try {
    await new Promise(r => server.listen(0, '127.0.0.1', r));
    const origin = `http://127.0.0.1:${server.address().port}`;
    browser = await chromium.launch({ channel: 'chrome', headless: true });
    const context = await browser.newContext({ colorScheme: 'dark' });
    const page = await context.newPage();
    page.setDefaultTimeout(6000);
    let current = '';
    page.on('pageerror', e => diagnostics.push({ page: current, type: 'pageerror', message: e.message }));
    page.on('console', m => { if (m.type() === 'error') diagnostics.push({ page: current, type: 'console', message: m.text() }); });
    page.on('response', r => { if (r.status() >= 400) diagnostics.push({ page: current, type: 'http', message: `${r.status()} ${new URL(r.url()).pathname}` }); });
    const urlFor = file => origin + '/' + file + '?themeFallback=1' + (file === 'teacher/pages/class.html' ? '&grade=10&section=A' : '');
    async function state(dark) {
      assert.equal(await page.locator('#dark-mode-toggle').count(), 1);
      assert.equal(await page.locator('.teacher-theme-switch').count(), 1);
      assert.equal(await page.locator('#dark-mode-toggle').isChecked(), dark);
      assert.equal(await page.locator('body').evaluate(e => e.classList.contains('dark-theme')), dark);
      assert.equal(await page.locator('html').getAttribute('data-teacher-theme'), dark ? 'dark' : 'light');
      assert.equal(await page.locator('.teacher-theme-switch svg[aria-hidden="true"]').count(), 2);
      assert(await page.locator('#dark-mode-toggle').getAttribute('aria-label'));
      const thumb = await page.locator('.teacher-theme-thumb').evaluate(e => getComputedStyle(e).transform);
      assert.equal(thumb, dark ? 'matrix(1, 0, 0, 1, 42, 0)' : 'none');
      if (await page.locator('#timer-page').count()) assert.equal(await page.locator('#timer-page').getAttribute('data-theme'), dark ? 'dark' : 'light');
    }
    // Reduced motion gives deterministic selected-position checks; a separate
    // check below verifies the regular transition.
    await page.emulateMedia({ reducedMotion: 'reduce' });
    for (const file of files) {
      const relative = path.relative(root, file).replaceAll('\\', '/');
      const source = fs.readFileSync(file, 'utf8');
      for (const asset of ['theme-toggle.css', 'theme-toggle.js']) {
        const refs = [...source.matchAll(/(?:href|src)="([^"]+)"/g)].map(m => m[1]).filter(s => s.endsWith('/' + asset));
        assert.equal(refs.length, 1, relative + ': one shared ' + asset);
        assert(fs.existsSync(path.resolve(path.dirname(file), refs[0])), relative + ': correct relative path');
      }
      const redirect = /location\.replace\(/.test(source);
      for (const width of [1440, 390]) {
        current = relative + ' @ ' + width;
        try {
          await page.setViewportSize({ width, height: 900 });
          await page.goto(urlFor(relative));
          await page.evaluate(() => localStorage.removeItem('scheduleTeacherTheme'));
          await page.reload();
          await state(false);
          const light = await page.locator('body').evaluate(e => getComputedStyle(e).backgroundColor);
          await page.locator('#dark-mode-toggle').check();
          await state(true);
          if (redirect) assert.equal(await page.locator('html').evaluate(e => getComputedStyle(e).backgroundColor), 'rgb(15, 23, 42)', 'fallback viewport backdrop is dark');
          const dark = await page.locator('body').evaluate(e => getComputedStyle(e).backgroundColor);
          assert.notEqual(light, dark, 'page background must change');
          await page.reload();
          await state(true);
          await page.evaluate(() => { TeacherTheme.initialize(); TeacherTheme.initialize(); });
          await state(true);
          const placement = page.locator('.teacher-theme-placement');
          if (await placement.count()) {
            await page.evaluate(() => scrollTo(0, 0));
            const box = await page.locator('.teacher-theme-switch').boundingBox();
            assert(box.x >= width - 120 && box.x + box.width <= width, 'top right');
            assert(box.y >= 0 && box.y < 50, 'top corner');
            assert.equal(await page.locator('.teacher-theme-switch').evaluate(el => {
              const a = el.getBoundingClientRect();
              return [...document.querySelectorAll('h1, nav a, button, input:not(#dark-mode-toggle)')].filter(e => {
                const b = e.getBoundingClientRect();
                return b.width && b.height && a.left < b.right && a.right > b.left && a.top < b.bottom && a.bottom > b.top;
              }).length;
            }), 0, 'new control overlaps content');
          }
          if (reps.includes(relative.replace('teacher/', ''))) {
            const name = relative.replace(/[^a-z0-9]+/gi, '-');
            await page.evaluate(() => scrollTo(0, 0));
            await page.screenshot({ path: path.join(out, `${name}-${width}-dark.png`) });
            await page.locator('#dark-mode-toggle').uncheck();
            await page.evaluate(() => scrollTo(0, 0));
            await page.screenshot({ path: path.join(out, `${name}-${width}-light.png`) });
          }
          report.push({ page: relative, width, redirect, placement: await placement.count() ? 'new top right' : 'existing', result: 'pass' });
        } catch (e) { failures.push({ page: current, message: e.message }); }
      }
    }
    current = 'shared regression';
    await page.goto(urlFor('teacher/schedule.html'));
    const plain = page.locator('#plain-mode-toggle');
    const plainBefore = await plain.isChecked();
    await plain.locator('xpath=ancestor::label').click();
    assert.equal(await plain.isChecked(), !plainBefore);
    assert.equal(await plain.locator('xpath=ancestor::label').locator('svg').count(), 0);
    await page.locator('#dark-mode-toggle').focus();
    const before = await page.locator('#dark-mode-toggle').isChecked();
    await page.keyboard.press('Space');
    await state(!before);
    assert.equal(await page.locator('.teacher-theme-track').evaluate(e => getComputedStyle(e).outlineStyle), 'solid');
    assert.equal(await page.locator('.teacher-theme-thumb').evaluate(e => getComputedStyle(e).transitionDuration), '0s');
    await page.emulateMedia({ reducedMotion: 'no-preference' });
    assert.equal(await page.locator('.teacher-theme-thumb').evaluate(e => getComputedStyle(e).transitionDuration), '0.16s');
    await page.emulateMedia({ reducedMotion: 'reduce' });
    // Dynamic date changes replace the whole full-schedule content. The control
    // stays in its existing section and remains bound to the shared controller.
    await page.goto(urlFor('teacher/pages/full_schedule.html'));
    await page.locator('#dark-mode-toggle').check();
    await page.locator('input[type="date"]').fill('2026-12-01');
    await page.locator('input[type="date"]').dispatchEvent('change');
    await state(true);
    assert.equal(await page.locator('.theme-toggle-section #dark-mode-toggle').count(), 1);
    await page.evaluate(() => {
      TeacherTheme.initialize(); TeacherTheme.initialize();
      window.__themeChanges = 0;
      document.addEventListener('teacher-theme-change', () => window.__themeChanges++);
    });
    await page.locator('#dark-mode-toggle').uncheck();
    assert.equal(await page.evaluate(() => window.__themeChanges), 1, 'one change handler after rerender/initialization');
    // Projection controls are usable inside the element that enters fullscreen.
    await page.goto(urlFor('teacher/pages/instructions/class_instructions.html'));
    await page.locator('#fullscreen-toggle').click();
    await page.waitForFunction(() => !!document.fullscreenElement);
    assert(await page.locator('.teacher-theme-switch').isVisible());
    await page.locator('#dark-mode-toggle').check();
    await state(true);
    await page.locator('#fullscreen-toggle').click();
    await page.waitForFunction(() => !document.fullscreenElement);
    await page.goto(urlFor('teacher/schedule.html'));
    await page.locator('#dark-mode-toggle').uncheck();
    // Real same-origin storage events, including removal and clear.
    const other = await context.newPage();
    await other.goto(urlFor('teacher/pages/timer_view.html'));
    await other.locator('#dark-mode-toggle').check();
    await page.waitForFunction(() => document.body.classList.contains('dark-theme'));
    await state(true);
    await other.evaluate(() => localStorage.removeItem('scheduleTeacherTheme'));
    await page.waitForFunction(() => !document.body.classList.contains('dark-theme'));
    await state(false);
    await other.locator('#dark-mode-toggle').uncheck();
    await other.locator('#dark-mode-toggle').check();
    await page.waitForFunction(() => document.body.classList.contains('dark-theme'));
    await other.evaluate(() => localStorage.clear());
    await page.waitForFunction(() => !document.body.classList.contains('dark-theme'));
    await other.close();
    // Storage access can throw in restricted contexts; repeated initialization
    // must retain the current in-memory selection and exactly one handler.
    const restricted = await browser.newContext();
    await restricted.addInitScript(() => {
      Storage.prototype.getItem = Storage.prototype.setItem = () => { throw new DOMException('Denied', 'SecurityError'); };
    });
    const blocked = await restricted.newPage();
    const blockedErrors = [];
    blocked.on('pageerror', e => blockedErrors.push(e.message));
    await blocked.goto(urlFor('teacher/pages/timer_view.html'));
    await blocked.locator('#dark-mode-toggle').check();
    await blocked.evaluate(() => { TeacherTheme.initialize(); TeacherTheme.initialize(); });
    assert.equal(await blocked.locator('#dark-mode-toggle').isChecked(), true);
    assert.equal(await blocked.locator('#timer-page').getAttribute('data-theme'), 'dark');
    await blocked.locator('#dark-mode-toggle').uncheck();
    assert.equal(await blocked.locator('#timer-page').getAttribute('data-theme'), 'light');
    assert.deepEqual(blockedErrors, []);
    await restricted.close();
    // Exercise loaded charts, selected records, forms, and a native dialog.
    const headers = ['No.', 'Student Name', 'Grade', 'Group', ...Array.from({ length: 10 }, (_, i) => 'C' + (i + 1)), 'Total Periodo', '% Periodo'];
    const csv = [headers,
      ['1', 'Synthetic Learner', '10', 'A', ...Array(10).fill('Yes'), '10', '100%'],
      ['2', 'Another Synthetic Learner', '10', 'B', ...Array(10).fill('No'), '0', '0%']
    ].map(row => row.join(',')).join('\r\n');
    await page.goto(urlFor('teacher/tools/criterion-attainment/index.html'));
    await page.locator('#csvFile').setInputFiles({ name: 'synthetic.csv', mimeType: 'text/csv', buffer: Buffer.from(csv) });
    await page.locator('.segment').first().waitFor();
    await page.locator('#dark-mode-toggle').check();
    await page.locator('.segment').first().click();
    assert(await page.locator('#selectionPanel').isVisible());
    for (const dark of [true, false]) {
      await page.locator('#dark-mode-toggle').setChecked(dark);
      await page.locator('#heatmapCard').screenshot({ path: path.join(out, `loaded-criterion-${dark ? 'dark' : 'light'}.png`) });
    }
    await page.goto(urlFor('teacher/tools/survey/index.html'));
    await page.locator('.chart-host svg').first().waitFor();
    for (const dark of [true, false]) {
      await page.locator('#dark-mode-toggle').setChecked(dark);
      await page.locator('.chart-host').first().screenshot({ path: path.join(out, `loaded-survey-${dark ? 'dark' : 'light'}.png`) });
    }
    await page.goto(urlFor('teacher/tools/storage_management/index.html'));
    await page.locator('#dark-mode-toggle').check();
    await page.evaluate(() => document.querySelector('#detailDialog').showModal());
    assert.equal(await page.locator('#detailDialog').evaluate(e => getComputedStyle(e).backgroundColor), 'rgb(23, 34, 53)');
    await page.locator('#closeDetail').click();
    // Exercise real redirects with original query/hash handling.
    for (const file of files.filter(f => /location\.replace\(/.test(fs.readFileSync(f, 'utf8')))) {
      const relative = path.relative(root, file).replaceAll('\\', '/');
      current = 'redirect ' + relative;
      await page.goto(origin + '/' + relative + '?themeQA=1#theme-qa');
      await page.waitForFunction(() => !document.documentElement.matches('[data-teacher-palette="redirect"]'));
      assert.equal(await page.locator('#dark-mode-toggle').count(), 1);
      if (relative.includes('/class_schedules/')) assert(new URL(page.url()).searchParams.has('grade'));
      else {
        assert.equal(new URL(page.url()).searchParams.get('themeQA'), '1');
        assert.equal(new URL(page.url()).hash, '#theme-qa');
      }
    }
    assert.deepEqual(diagnostics, [], 'no console errors, script errors, or missing assets');
  } catch (e) { failures.push({ page: 'shared regression', message: e.stack }); }
  finally {
    fs.writeFileSync(path.join(out, 'results.json'), JSON.stringify({ report, failures, diagnostics }, null, 2));
    console.log(JSON.stringify({ pageChecks: report.length, failures, diagnostics }, null, 2));
    if (browser) await browser.close();
    server.close();
  }
  if (failures.length) process.exitCode = 1;
})();
