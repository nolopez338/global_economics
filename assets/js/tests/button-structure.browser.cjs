/* Full HTML control sweep, plus real actions and live-label regression cases. */
const assert = require('node:assert/strict');
const fs = require('node:fs'), path = require('node:path'), http = require('node:http');
const { chromium } = require('playwright');
const root = path.resolve(__dirname, '../../..'), out = path.join(root, '.build/button-structure');
fs.mkdirSync(out, {recursive: true});
const skip = new Set(['.git', '.build', 'tmp', 'vendor', 'node_modules', '.agents', '.codex']);
const walk = dir => fs.readdirSync(dir, {withFileTypes: true}).flatMap(e => e.isDirectory() ? skip.has(e.name) ? [] : walk(path.join(dir, e.name)) : e.name.endsWith('.html') ? [path.relative(root, path.join(dir, e.name)).replaceAll('\\', '/')] : []);
const mime = {'.html':'text/html','.css':'text/css','.js':'text/javascript','.mjs':'text/javascript','.svg':'image/svg+xml','.json':'application/json','.wasm':'application/wasm'};
const server = http.createServer((req, res) => {
  const url = new URL(req.url, 'http://localhost');
  if (url.pathname.endsWith('/api/capabilities')) {res.setHeader('Content-Type','application/json'); return res.end('{"tools":[]}');}
  let file = path.resolve(root, '.' + decodeURIComponent(url.pathname));
  if (!file.startsWith(root + path.sep)) return res.writeHead(403).end();
  try {
    if (fs.statSync(file).isDirectory()) file = path.join(file, 'index.html');
    let data = fs.readFileSync(file);
    if (file.endsWith('.html')) data = Buffer.from(data.toString().replace(/(?:window\.)?location\.replace\(/g, 'window.__redirect = ('));
    res.setHeader('Content-Type', mime[path.extname(file)] || 'application/octet-stream'); res.end(data);
  } catch {res.writeHead(404).end();}
});
function inspect() {
  return [...document.querySelectorAll('button,a.button-control,span.link-button,[role="button"]')].filter(e => e.namespaceURI.includes('xhtml') && !e.parentElement.closest('button,a.button-control,[role="button"]')).map(e => {
    const s = getComputedStyle(e), before = getComputedStyle(e, '::before'), after = getComputedStyle(e, '::after');
    const r = e.getBoundingClientRect(), label = e.querySelector(':scope > .button-label'), l = label?.getBoundingClientRect();
    const visible = !!r.width && !!r.height && s.visibility !== 'hidden' && !!e.getClientRects().length;
    let scroller = e.parentElement;
    while (scroller && scroller !== document.body && !(scroller.scrollWidth > scroller.clientWidth + 1 && /auto|scroll/.test(getComputedStyle(scroller).overflowX))) scroller = scroller.parentElement;
    return {id:e.id, cls:e.className, text:e.textContent.trim().slice(0,100), structured:e.classList.contains('button-control'), labels:e.querySelectorAll(':scope > .button-label').length,
      visible, labelVisible:!!l?.width && !!l?.height && getComputedStyle(label).visibility !== 'hidden' && getComputedStyle(label).clipPath !== 'inset(50%)', mask:before.maskImage, before:before.content, after:after.content,
      icons:e.querySelectorAll('svg,img,.toggle-icon,.class-icon,[class*="badge"]').length,
      overflow:visible && l && (l.left < r.left-1 || l.right > r.right+1 || l.top < r.top-1 || l.bottom > r.bottom+1),
      viewportOverflow:visible && (!scroller || scroller === document.body) && (r.left < -1 || r.right > innerWidth+1), minHeight:s.minHeight};
  });
}
(async () => {
  let browser;
  const report = {pages:[], failures:[], overflow:[], unmigrated:[], diagnostics:[], assets:[], fixtures:[]};
  try {
    await new Promise(r => server.listen(0, '127.0.0.1', r));
    const origin = `http://127.0.0.1:${server.address().port}`;
    browser = await chromium.launch({channel:'chrome', headless:true});
    const page = await browser.newPage({reducedMotion:'reduce'});
    page.setDefaultTimeout(5000);
    await page.route('**/*', r => new URL(r.request().url()).origin === origin ? r.continue() : r.abort());
    let current;
    page.on('pageerror', e => report.diagnostics.push({page:current,error:e.message}));
    page.on('response', r => {if (r.status() >= 400 && /(?:button-structure|svg\/link-buttons)/.test(r.url())) report.assets.push(r.url());});
    const settle = () => page.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))));
    for (const file of walk(root)) {
      current = file;
      await page.setViewportSize({width:1440,height:900});
      await page.goto(origin + '/' + file, {waitUntil:'domcontentloaded'}); await settle();
      const controls = await page.evaluate(inspect);
      const missed = await page.evaluate(() => [...document.querySelectorAll('a[href]:not(.button-control)')].filter(a => {
        if (a.matches('.brand,.class-card,.block,.tool-card,.instruction-card,.skip,.skip-link') || a.querySelector('img') || a.closest('h1,h2,h3,h4')) return false;
        const s=getComputedStyle(a);
        return parseFloat(s.borderRadius)>=4 && parseFloat(s.paddingTop)>=3 && (s.backgroundColor!=='rgba(0, 0, 0, 0)'||parseFloat(s.borderWidth)>0);
      }).map(a=>({classes:a.className,text:a.textContent.trim(),href:a.getAttribute('href')})));
      if (missed.length) report.unmigrated.push({page:file,links:missed});
      const iconOnly = file === 'teacher/pages/class_view.html';
      for (const c of controls) {
        if (!c.structured || c.labels !== 1 || !c.text || c.before !== '""' || c.mask === 'none' || c.after !== 'none' || c.icons || c.visible && (iconOnly ? c.labelVisible : !c.labelVisible)) report.failures.push({page:file,...c});
        if (c.overflow && !iconOnly) report.overflow.push({page:file,...c});
      }
      report.pages.push({file, controls:controls.length});
    }
    console.log(`Swept ${report.pages.length} pages and ${report.pages.reduce((n,p)=>n+p.controls,0)} controls`);
    const reps = ['index.html','grade10/src/G10_T2.html','grade11/src/G11_T2.html','seminars/index.html','teacher/schedule-teacher.html','teacher/pages/class_view.html','teacher/pages/instructions/exam_instructions.html','teacher/pages/tasks.html','teacher/tools/pdf_manipulation/index.html','teacher/tools/storage_management/index.html','general_fundamentals/normal-table.html','general_fundamentals/population_sample_simulation.html','general_fundamentals/permutations_combinations.html','other/cambridge/angles_and_constructions.html','assets/interactive/index.html'];
    for (const file of reps) for (const width of [1440,390]) {
      current = file; await page.setViewportSize({width,height:900});
      await page.goto(origin + '/' + file,{waitUntil:'domcontentloaded'}); await settle();
      const controls = await page.evaluate(inspect);
      const overflow = controls.filter(c => (file !== 'teacher/pages/class_view.html' && c.overflow) || c.viewportOverflow);
      report.fixtures.push({file,width,overflow});
      await page.screenshot({path:path.join(out,file.replaceAll('/','_')+`-${width}.png`),fullPage:true});
    }
    // Use real collapsible controls with mouse and keyboard, preserving ARIA state.
    await page.goto(origin+'/grade10/src/G10_T2.html'); await settle();
    const toggle = page.locator('button[aria-expanded]').first();
    const original = await toggle.getAttribute('aria-expanded');
    await toggle.click(); assert.notEqual(await toggle.getAttribute('aria-expanded'), original);
    await toggle.focus(); await page.keyboard.press('Enter'); assert.equal(await toggle.getAttribute('aria-expanded'), original);
    assert.notEqual(await toggle.evaluate(e=>getComputedStyle(e).outlineStyle),'none');
    // A label update must replace its icon without losing handlers or disabled state.
    await page.evaluate(() => {
      const b = document.createElement('button'); b.id='live-action'; b.textContent='Download report'; b.disabled=true;
      b.onclick=()=>b.dataset.clicked='yes'; document.body.append(b);
    }); await settle();
    assert(await page.locator('#live-action').isDisabled());
    assert((await page.locator('#live-action').evaluate(e=>getComputedStyle(e,'::before').maskImage)).includes('/download.svg'));
    await page.locator('#live-action').evaluate(b=>{b.textContent='Generating report…';b.setAttribute('aria-busy','true');}); await settle();
    assert((await page.locator('#live-action').evaluate(e=>getComputedStyle(e,'::before').maskImage)).includes('/clock.svg'));
    await page.locator('#live-action').evaluate(b=>{b.textContent='Download report';b.removeAttribute('aria-busy');b.disabled=false;}); await settle();
    await page.locator('#live-action').click(); assert.equal(await page.locator('#live-action').getAttribute('data-clicked'),'yes');
    // State-driven accessible names remain visible for formerly icon-only controls.
    await page.evaluate(()=>{const b=document.createElement('button');b.id='named-action';b.setAttribute('aria-label','Enter fullscreen');b.innerHTML='<svg aria-hidden="true"></svg>';document.body.append(b);}); await settle();
    await page.locator('#named-action').evaluate(b=>b.setAttribute('aria-label','Exit fullscreen')); await settle();
    assert.equal(await page.locator('#named-action .button-label').innerText(),'Exit fullscreen');
    assert.equal(await page.locator('#named-action').evaluate(e=>e.querySelectorAll('svg').length),0);
    await page.evaluate(()=>{
      const b=document.createElement('button');b.id='math-action';b.innerHTML='<span>Compare </span><span>A → B</span>';
      b.firstElementChild.addEventListener('custom-check',()=>b.dataset.childHandler='retained');document.body.append(b);
    }); await settle();
    assert.equal(await page.locator('#math-action').textContent(),'Compare A → B');
    await page.locator('#math-action').evaluate(b=>{b.querySelector('.button-label span').dispatchEvent(new Event('custom-check'));b.dataset.buttonIcon='search';}); await settle();
    assert.equal(await page.locator('#math-action').getAttribute('data-child-handler'),'retained');
    assert((await page.locator('#math-action').evaluate(e=>getComputedStyle(e,'::before').maskImage)).includes('/search.svg'));
    assert.equal(report.assets.length,0,'local button assets resolve');
    assert.equal(report.unmigrated.length,0,JSON.stringify(report.unmigrated,null,2));
    assert.equal(report.failures.length,0,JSON.stringify(report.failures.slice(0,10),null,2));
    assert.equal(report.overflow.length,0,JSON.stringify(report.overflow.slice(0,10),null,2));
    assert.equal(report.fixtures.filter(f=>f.overflow.length).length,0,JSON.stringify(report.fixtures.filter(f=>f.overflow.length).map(f=>({file:f.file,width:f.width,controls:f.overflow.slice(0,4)})),null,2));
    console.log('Passed one-icon/one-label coverage, responsive fit, dynamic labels/loading/disabled behavior, and mouse/keyboard activation.');
  } finally {
    fs.writeFileSync(path.join(out,'report.json'),JSON.stringify(report,null,2));
    if (browser) await browser.close(); await new Promise(r=>server.close(r));
  }
})().catch(e=>{console.error(e);process.exitCode=1;});
