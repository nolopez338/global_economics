// Dev-only: NODE_PATH must provide Playwright; uses installed Chrome.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const http = require('node:http');
const { chromium } = require('playwright');

(async () => {
  const root = path.resolve(__dirname, '../../..');
  const screenshots = path.join(os.tmpdir(), 'instructions-navigation-qa');
  fs.mkdirSync(screenshots, { recursive: true });
  const server = http.createServer((req, res) => {
    const file = path.resolve(root, '.' + decodeURIComponent(new URL(req.url, 'http://localhost').pathname));
    if (!file.startsWith(root + path.sep)) { res.writeHead(403).end(); return; }
    fs.readFile(file, (error, data) => {
      if (error) { res.writeHead(404).end(); return; }
      const type = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml' }[path.extname(file)];
      res.writeHead(200, { 'Content-Type': type || 'application/octet-stream' }).end(data);
    });
  });
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  let browser;
  try {
    browser = await chromium.launch({ channel: 'chrome', headless: true });
    const page = await browser.newPage();
    const errors = [];
    page.on('pageerror', e => errors.push(e.message));
    page.on('response', r => { if (r.status() >= 400) errors.push(`${r.status()} ${r.url()}`); });
    const origin = `http://127.0.0.1:${server.address().port}`;
    for (const [width, height] of [[1440, 900], [390, 844], [320, 568]]) {
      await page.setViewportSize({ width, height });
      await page.goto(`${origin}/index.html`);
      assert.equal(await page.locator('a[href*="instructions"]').count(), 1);
      await page.getByRole('link', { name: 'Class instructions', exact: true }).click();
      assert.equal(new URL(page.url()).pathname, '/teacher/pages/instructions.html');
      assert.equal(await page.locator('.instruction-card').count(), 3);
      await page.getByRole('link', { name: 'Study hub', exact: true }).focus();
      for (const name of ['Class', 'Exam', 'Catch up']) {
        await page.keyboard.press('Tab');
        assert.equal(await page.evaluate(() => document.activeElement.getAttribute('aria-labelledby')), {Class:'class-title', Exam:'exam-title', 'Catch up':'catchup-title'}[name]);
        assert.notEqual(await page.evaluate(() => getComputedStyle(document.activeElement).outlineStyle), 'none');
      }
      await page.screenshot({ path: path.join(screenshots, `selection-${width}.png`), fullPage: true });
      for (const [name, file] of [['Class', 'class'], ['Exam', 'exam'], ['Catch up', 'catchup']]) {
        await page.getByRole('link', { name, exact: true }).focus();
        await page.keyboard.press('Enter');
        await page.waitForURL(`**/instructions/${file}_instructions.html`);
        assert.equal(new URL(page.url()).pathname, `/teacher/pages/instructions/${file}_instructions.html`);
        assert(await page.locator('h1').isVisible());
        assert(await page.locator('img').evaluateAll(images => images.every(img => img.complete && img.naturalWidth > 0)));
        assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `${name} overflow at ${width}`);
        if (file === 'catchup') {
          assert(await page.getByText('Past exams with points', { exact: true }).isVisible());
          assert.match(await page.locator('.catchup-note').textContent(), /points earned for failed criteria/);
          assert.match(await page.locator('.graded-exam img').getAttribute('alt'), /C2: 2 points.*C4: 1 point/);
        }
        await page.screenshot({ path: path.join(screenshots, `${file}-${width}.png`), fullPage: true });
        await page.getByRole('link', { name: 'All instructions', exact: true }).click();
        assert.equal(new URL(page.url()).pathname, '/teacher/pages/instructions.html');
        assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
      }
    }
    assert.deepEqual(errors, []);
    console.log(`Navigation passed over HTTP: single entry, all three keyboard links, return links, assets, catch up content, desktop/390px/320px. Screenshots: ${screenshots}`);
  } finally {
    if (browser) await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
