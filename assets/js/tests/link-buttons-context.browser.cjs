// Focused PDF context/state/reflow checks using actual pages and nested fixtures.
const fs = require('node:fs'), path = require('node:path'), http = require('node:http'), assert = require('node:assert/strict');
const { chromium } = require('playwright');
const { sampleButton, assertPdf, contrast } = require('./link-buttons-colors.cjs');
const root = path.resolve(__dirname, '../../..'), out = path.join(root, '.build/link-buttons/context');
fs.mkdirSync(out, {recursive: true});
const mime = {'.html':'text/html', '.css':'text/css', '.js':'text/javascript', '.svg':'image/svg+xml'};
const server = http.createServer((req, res) => {
  const f = path.resolve(root, '.' + decodeURIComponent(new URL(req.url, 'http://localhost').pathname));
  if (!f.startsWith(root + path.sep)) return res.writeHead(403).end();
  try { res.setHeader('Content-Type', mime[path.extname(f)] || 'application/octet-stream'); res.end(fs.readFileSync(f)); }
  catch { res.writeHead(404).end(); }
});
const report = [];
(async () => {
  let browser;
  try {
    await new Promise(r => server.listen(0, '127.0.0.1', r));
    const origin = `http://127.0.0.1:${server.address().port}`;
    browser = await chromium.launch({channel:'chrome', headless:true});
    const page = await browser.newPage({reducedMotion:'reduce'});
    page.setDefaultTimeout(5000);
    await page.route('**/*', r => new URL(r.request().url()).origin === origin ? r.continue() : r.abort());
    async function check(a, label, expected) {
      await page.mouse.move(0, 0); await a.evaluate(e => e.blur());
      const normal = await a.evaluate(sampleButton); assertPdf(normal, label, 'default', expected);
      assert.equal(normal.transition, '0s', `${label}: reduced motion`);
      const capture = async state => {
        if (label !== 'grade10/src/G10_T2.html 390 grade10') return;
        await a.scrollIntoViewIfNeeded();
        const b = await a.boundingBox();
        // Include the outline outside the button's border box.
        await page.screenshot({path:path.join(out, `exam-${state}.png`), clip:{x:b.x-10, y:b.y-10, width:b.width+20, height:b.height+20}});
      };
      await capture('default');
      await a.hover(); const hover = await a.evaluate(sampleButton); assertPdf(hover, label, 'hover', expected); await capture('hover');
      await page.mouse.down();
      let active;
      try { active = await a.evaluate(sampleButton); assert(active.active); assertPdf(active, label, 'active', expected); await capture('active'); }
      finally { await page.mouse.up(); }
      await page.mouse.move(0, 0); await page.keyboard.press('Tab'); await a.focus();
      const focus = await a.evaluate(sampleButton); assertPdf(focus, label, 'focus', expected); await capture('focus');
      const size = await a.evaluate(e => ({scroll:e.scrollWidth, client:e.clientWidth, width:e.getBoundingClientRect().width}));
      assert(size.scroll <= size.client + 1, `${label}: text overflow`);
      assert(size.width <= await page.evaluate(() => innerWidth), `${label}: viewport overflow`);
      report.push({label, context:expected || normal.expectedContext, dark:normal.dark, bg:normal.bg, foreground:normal.color,
        states:Object.fromEntries(Object.entries({default:normal,hover,active,focus}).map(([state, s]) => [state, {background:s.bg,foreground:s.color,contrast:contrast(s.color,s.bg)}]))});
      await a.evaluate(e => e.blur());
    }
    async function open(file) {
      await page.goto(origin + '/' + file, {waitUntil:'load'});
      await page.evaluate(() => {
        // Exercise native disclosure controls to expose the real material links.
        document.querySelectorAll('.collapse-toggle[aria-expanded="false"],.subsection-toggle[aria-expanded="false"]').forEach(e => e.click());
        document.addEventListener('click', e => {if (e.target.closest('a.link-button')) e.preventDefault();});
      });
    }
    for (const width of [1440, 390]) {
      await page.setViewportSize({width, height:1000});
      for (const grade of [10, 11]) {
        const file = `grade${grade}/src/G${grade}_T2.html`; await open(file);
        const picks = [
          ['outline', 'a[data-pdf-context="outline"]'],
          ...['slides', 'classroom-activities', 'practice-activities'].map(c => [c, `.material-${c} a.link-button--pdf`]),
          [`grade${grade}`, grade === 10 ? 'a[href$="/G10_T2_L1_C1C2_exam.pdf"]' : 'a.link-button--pdf:not([data-pdf-context])']
        ];
        for (const [context, selector] of picks) await check(page.locator(selector).first(), `${file} ${width} ${context}`, context);
        const colors = await page.locator('.material-category').evaluateAll(es => es.map(e => ({
          type:['slides','classroom-activities','practice-activities'].find(c => e.classList.contains('material-' + c)),
          border:getComputedStyle(e).borderTopColor, heading:getComputedStyle(e.querySelector('h3,.toggle-label')).color
        })));
        const expected = {slides:'rgb(37, 99, 235)', 'classroom-activities':'rgb(21, 128, 61)', 'practice-activities':'rgb(180, 83, 9)'};
        for (const c of colors) {assert.equal(c.border, expected[c.type]); assert.equal(c.heading, expected[c.type]);}
        await page.locator('a[data-pdf-context="outline"]').screenshot({path:path.join(out, `grade${grade}-${width}-outline.png`)});
        await page.locator('.material-category').first().screenshot({path:path.join(out, `grade${grade}-${width}-slides.png`)});
        if (grade === 10) await page.locator('#first-learning-evidence-part-1-exam').screenshot({path:path.join(out, `exam-${width}.png`)});
      }
      await open('seminars/src/G10_T1.html');
      await check(page.locator('a[data-pdf-context="outline"]'), `seminar ${width} outline`, 'outline');
      await open('seminars/src/G10_T2.html');
      await check(page.locator('a.link-button--pdf').first(), `seminar ${width} fallback`, 'shared');
      await check(page.locator('[data-pdf-context="classroom-activities"] a.link-button--pdf').first(), `seminar ${width} classroom`, 'classroom-activities');
      await open('grade10/src/G10_T1.html');
      for (const c of ['classroom-activities','practice-activities'])
        await check(page.locator(`[data-pdf-context="${c}"] a.link-button--pdf`).first(), `legacy grade10 ${width} ${c}`, c);
      await open('grade10/src/pages/term1/g10-t1-c1c2-practice1.html');
      await check(page.locator('a[data-pdf-context="practice-activities"]'), `practice version ${width}`, 'practice-activities');

      await open('teacher/schedule-teacher.html');
      // Material fixtures use the same stylesheet as the instructional pages;
      // the real teacher page intentionally has no theme.css dependency.
      await page.addStyleTag({url:origin + '/assets/css/term-materials.css'});
      await page.evaluate(() => {
        const s = document.createElement('section'); s.id = 'pdf-context-fixture';
        s.style.cssText = 'margin:20px;padding:16px;border:1px solid #64748b;max-width:850px';
        s.innerHTML = '<h2>PDF contextual states</h2>' + ['slides','classroom-activities','practice-activities'].map(c =>
          `<div class="material-category material-${c} link-button-group"><a href="fixture.pdf" class="link-button link-button--pdf">${c}: A long contextual PDF label with unbrokenidentifier12345678901234567890123456789012345678901234567890</a></div>`).join('') +
          '<div class="link-button-group"><a href="fixture.pdf" class="link-button link-button--pdf" data-pdf-context="outline">Outline PDF</a></div>';
        document.body.append(s);
      });
      for (const mode of ['light', 'dark', 'plain-light', 'plain-dark']) {
        await page.locator('#dark-mode-toggle').setChecked(mode.endsWith('dark'));
        const plain = page.locator('#plain-mode-toggle');
        if (await plain.isChecked() !== mode.startsWith('plain')) await page.locator('label[for="plain-mode-toggle"]').click();
        assert.equal(await plain.isChecked(), mode.startsWith('plain'));
        await check(page.locator('a[href="assets/pdf/schedule.pdf"]'), `teacher ${width} ${mode} fallback`, 'shared');
        for (const c of ['slides', 'classroom-activities', 'practice-activities'])
          await check(page.locator(`#pdf-context-fixture .material-${c} a`), `teacher ${width} ${mode} ${c}`, c);
        await check(page.locator('#pdf-context-fixture [data-pdf-context]'), `teacher ${width} ${mode} outline`, 'outline');
        await page.locator('#pdf-context-fixture').screenshot({path:path.join(out, `teacher-${width}-${mode}.png`)});
        if (width === 390) {
          await page.setViewportSize({width:640, height:1000}); await page.evaluate(() => document.body.style.zoom = '2');
          for (const a of await page.locator('#pdf-context-fixture a').all()) await check(a, `teacher 200% ${mode}`);
          await page.locator('#pdf-context-fixture').screenshot({path:path.join(out, `teacher-zoom200-${mode}.png`)});
          await page.evaluate(() => document.body.style.zoom = ''); await page.setViewportSize({width, height:1000});
        }
      }
    }
    // Independent nested cases also prove contexts never depend on URL/title.
    await page.setViewportSize({width:900, height:1000}); await open('index.html');
    await page.addStyleTag({url:origin + '/assets/css/term-materials.css'});
    await page.evaluate(() => {
      const a = id => `<a id="${id}" class="link-button link-button--pdf" href="/practice/slides/outline.pdf" title="Classroom activity">Identical PDF destination</a>`;
      const s = document.createElement('section'); s.id = 'nested-pdfs';
      s.innerHTML = a('neutral') + `<div class="material-category"><div class="theme-grade11">${a('untyped-material-fallback')}</div></div>` +
        `<div class="theme-grade10">${a('blue')}<div class="theme-grade11">${a('teal')}<div data-link-theme="shared">${a('shared')}</div></div></div>` +
        `<div class="material-category material-slides"><div class="theme-grade11">${a('material-over-theme')}</div><div class="material-category material-classroom-activities">${a('nearest-green')}<div class="material-category material-practice-activities">${a('nearest-orange')}</div></div></div>` +
        `<div data-pdf-context="outline"><div class="material-category material-practice-activities">${a('role-over-material')}<div data-pdf-context="classroom-activities">${a('nearest-role')}</div></div></div>` +
        `<div style="--pdf-context-color:#0b625b"><div class="material-category material-slides">${a('custom-override')}</div></div>`;
      document.body.append(s);
    });
    const expected = {neutral:'shared', 'untyped-material-fallback':'grade11', blue:'grade10', teal:'grade11', shared:'shared', 'material-over-theme':'slides', 'nearest-green':'classroom-activities', 'nearest-orange':'practice-activities', 'role-over-material':'outline', 'nearest-role':'classroom-activities', 'custom-override':'grade11'};
    for (const [id, c] of Object.entries(expected)) await check(page.locator('#' + id), 'nested ' + id, c);
    await page.locator('#blue').evaluate(a => a.parentElement.className = 'theme-grade11');
    await check(page.locator('#blue'), 'live theme fallback change', 'grade11');
    await page.locator('#nearest-green').evaluate(a => a.parentElement.className = 'material-category material-practice-activities');
    await check(page.locator('#nearest-green'), 'live material change', 'practice-activities');
    await page.evaluate(() => document.documentElement.dataset.teacherTheme = 'dark');
    for (const [id, c] of Object.entries({...expected, blue:'grade11', 'nearest-green':'practice-activities'}))
      await check(page.locator('#' + id), 'dark nested ' + id, c);
    await page.evaluate(() => delete document.documentElement.dataset.teacherTheme);
    // Ordinary inline links, card links, and action/disabled hooks stay outside
    // PDF presentation even when placed inside the same context.
    await page.evaluate(() => {
      const s = document.createElement('div');
      s.innerHTML = '<a id="inline-pdf" href="report.pdf">Inline PDF</a><a id="card-pdf" class="tool-card" href="report.pdf">Card PDF</a><button id="pdf-action">Action</button><a id="disabled-pdf" class="link-button link-button--pdf" aria-disabled="true">Unavailable</a>';
      document.body.append(s);
    });
    const excluded = async () => Promise.all(['inline-pdf','card-pdf','pdf-action'].map(id => page.locator('#' + id).evaluate(e => {
      const s = getComputedStyle(e), icon = getComputedStyle(e, '::before'), badge = getComputedStyle(e, '::after');
      return {classes:e.className, display:s.display, color:s.color, bg:s.backgroundColor, border:s.border, padding:s.padding, icon:icon.content, mask:icon.maskImage, badge:badge.content, badgeColor:badge.color, badgeBg:badge.backgroundColor};
    })));
    const withComponent = await excluded();
    await page.locator('link[href$="/link-buttons.css"]').evaluate(e => e.disabled = true);
    assert.deepEqual(await excluded(), withComponent, 'inline/card/action presentations match their existing styles');
    await page.locator('link[href$="/link-buttons.css"]').evaluate(e => e.disabled = false);
    assert.equal(await page.locator('#disabled-pdf').evaluate(e => getComputedStyle(e).backgroundColor), 'rgb(71, 85, 105)');
    // Also inspect standard-motion rendering after the reduced-motion matrix.
    await page.emulateMedia({reducedMotion:'no-preference'}); await page.locator('#neutral').hover(); await page.waitForTimeout(150);
    assertPdf(await page.locator('#neutral').evaluate(sampleButton), 'standard motion hover', 'hover', 'shared');
    console.log(`Passed ${report.length} PDF cases across four states, nested contexts, live inheritance, teacher modes, narrow and 200% layouts.`);
  } finally {
    fs.writeFileSync(path.join(out, 'report.json'), JSON.stringify(report, null, 2));
    if (browser) await browser.close(); await new Promise(r => server.close(r));
  }
})().catch(e => {console.error(e); process.exitCode = 1;});
