// Run with Playwright on NODE_PATH and Chrome installed.
// Recursively covers static grade pages, native details and live renderers.
const assert = require('node:assert/strict');
const fs = require('node:fs'), path = require('node:path'), http = require('node:http');
const {chromium} = require('playwright');
const root = path.resolve(__dirname, '../../..');
const out = path.join(root, '.build/button-structure/section-chevrons');
fs.mkdirSync(out, {recursive:true});
const section = '.collapse-toggle,.subsection-toggle,.collapsible-toggle,.control-group[data-collapsible] > .group-header,.right-control-toggle,details:not(.practice-multiselect) > summary';
const walk = dir => fs.readdirSync(dir, {withFileTypes:true}).flatMap(e => e.isDirectory() ? walk(path.join(dir,e.name)) : e.name.endsWith('.html') ? [path.relative(root,path.join(dir,e.name)).replaceAll('\\','/')] : []);
const mime = {'.html':'text/html','.js':'text/javascript','.css':'text/css','.svg':'image/svg+xml','.json':'application/json'};
const server = http.createServer((req,res) => {
  const pathname = decodeURIComponent(new URL(req.url,'http://localhost').pathname).replace(/^\/global_economics\//,'/');
  let file = path.resolve(root,'.'+pathname);
  if (!file.startsWith(root+path.sep)) return res.writeHead(403).end();
  try {
    if (fs.statSync(file).isDirectory()) file = path.join(file,'index.html');
    res.setHeader('Content-Type',mime[path.extname(file)]||'application/octet-stream'); res.end(fs.readFileSync(file));
  } catch {res.writeHead(404).end();}
});
function inspect(selector) {
  return [...document.querySelectorAll(selector)].map(e => {
    const before = getComputedStyle(e,'::before'), after = getComputedStyle(e,'::after');
    const label = e.querySelector(':scope > .button-label');
    const r = e.getBoundingClientRect(), l = label?.getBoundingClientRect();
    return {id:e.id, text:e.textContent.trim().slice(0,90), expanded:e.getAttribute('aria-expanded'),
      native:e.matches('summary') ? e.parentElement.open : null,
      marked:e.classList.contains('button-control--section'), labels:e.querySelectorAll(':scope > .button-label').length,
      mask:before.maskImage, before:before.content, after:after.content,
      remnants:e.querySelectorAll('svg,img,.toggle-icon,.step-chevron,.gh-icon').length,
      marker:e.matches('summary') ? getComputedStyle(e,'::marker').content : null,
      overflow:!!r.width && !!r.height && l && (l.left<r.left-1||l.right>r.right+1||l.top<r.top-1||l.bottom>r.bottom+1),
      overlap:!!r.width && !!l?.width && l.left < r.left+parseFloat(before.width)-1};
  });
}
(async () => {
  let browser;
  const report = {pages:[], failures:[], assets:[], diagnostics:[]};
  try {
    await new Promise(r=>server.listen(0,'127.0.0.1',r));
    const origin = `http://127.0.0.1:${server.address().port}`;
    browser = await chromium.launch({channel:'chrome',headless:true});
    const page = await browser.newPage({reducedMotion:'reduce'});
    page.setDefaultTimeout(5000);
    await page.route('**/*',r=>new URL(r.request().url()).origin===origin?r.continue():r.abort());
    let current;
    page.on('pageerror',e=>report.diagnostics.push({page:current,error:e.message}));
    page.on('response',r=>{if(r.status()>=400&&/chevron-(up|down)\.svg/.test(r.url())) report.assets.push(r.url());});
    const settle = () => page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
    const check = async (stage) => {
      const controls = await page.evaluate(inspect,section);
      for (const c of controls) {
        const expected = c.expanded==='true'?'chevron-up.svg':'chevron-down.svg';
        if (!c.marked||c.labels!==1||!c.text||!c.mask.includes('/'+expected)||c.before!=='""'||c.after!=='none'||c.remnants||c.overflow||c.overlap||c.native!==null&&(String(c.native)!==c.expanded||c.marker!=='""')) report.failures.push({page:current,stage,...c});
      }
      return controls.length;
    };
    const files = [...walk(path.join(root,'grade10')),...walk(path.join(root,'grade11'))];
    for (const file of files) {
      current = file;
      await page.setViewportSize({width:1440,height:900});
      await page.goto(origin+'/global_economics/'+file,{waitUntil:'domcontentloaded'}); await settle();
      const initial = await check('initial desktop');
      // Exercise all nested sections, including controls hidden by ancestors.
      // Native open and click handlers remain responsible for content state.
      await page.evaluate(selector=>{
        document.querySelectorAll(selector).forEach(e=>{
          if(e.matches('summary')) e.parentElement.open=true;
          else if(e.getAttribute('aria-expanded')==='false') e.click();
        });
      },section); await settle();
      await check('expanded desktop');
      await page.setViewportSize({width:390,height:844}); await settle();
      await check('expanded mobile');
      report.pages.push({file,controls:initial});
    }
    // Real mouse, Enter, Space, visible focus and programmatic state changes.
    for (const file of ['grade10/src/G10_T2.html','grade11/src/G11_T2.html','grade11/src/pages/distributions.html','grade11/src/pages/normal_distribution.html','grade10/src/pages/term1/g10-t1-inequalities.html']) {
      current=file;
      for (const width of [1440,390]) {
        await page.setViewportSize({width,height:900});
        await page.goto(origin+'/global_economics/'+file); await settle();
        await page.screenshot({path:path.join(out,file.replaceAll('/','_')+`-${width}-initial.png`)});
        const button=page.locator(section).first(), initial=await button.getAttribute('aria-expanded');
        await button.click(); await settle(); assert.notEqual(await button.getAttribute('aria-expanded'),initial);
        await button.focus(); await page.keyboard.press('Enter'); await settle(); assert.equal(await button.getAttribute('aria-expanded'),initial);
        assert.notEqual(await button.evaluate(e=>getComputedStyle(e).outlineStyle),'none');
        await page.keyboard.press('Space'); await settle(); assert.notEqual(await button.getAttribute('aria-expanded'),initial);
        await check('mouse and keyboard');
        await page.screenshot({path:path.join(out,file.replaceAll('/','_')+`-${width}.png`)});
      }
    }
    // Actual practice-selector renderer: delayed solutions and replacement.
    for(const file of ['grade10/src/pages/term1/g10-t1-c1c2-practice1.html','grade10/src/pages/term1/g10-t1-c1c3-practice2.html']) {
      current=file;
      await page.goto(origin+'/global_economics/'+file); await settle();
      const select=page.locator('#practice-problem-select');
      assert(await select.count(),`${file} uses the reusable practice selector`);
      for (const index of [1,2]) {
        await select.selectOption({index}); await settle();
        const solution=page.locator('#selected-problem .subsection-toggle');
        assert.equal(await solution.getAttribute('aria-expanded'),'false');
        await check('dynamic solution');
        await solution.click(); await settle(); assert.equal(await solution.getAttribute('aria-expanded'),'true');
        await solution.focus(); await page.keyboard.press('Enter'); await settle(); assert.equal(await solution.getAttribute('aria-expanded'),'false');
        await check('dynamic solution toggled');
      }
      await page.screenshot({path:path.join(out,file.replaceAll('/','_')+'-dynamic-mobile.png')});
    }
    // Render nested term sections and lesson steps for visual review.
    for (const file of ['grade10/src/G10_T2.html','grade11/src/pages/term1/g11-t1-c2-intro2.html']) {
      current=file; await page.goto(origin+'/global_economics/'+file); await settle();
      if (file.includes('G10_T2')) {
        await page.locator('#first-learning-evidence-toggle').click();
        await page.locator('#first-learning-evidence-c1-toggle').click();
        await page.locator('#first-learning-evidence').scrollIntoViewIfNeeded();
      } else {
        await page.locator('.solution-step > summary').first().scrollIntoViewIfNeeded();
      }
      await settle(); await check('nested visual review');
      await page.screenshot({path:path.join(out,file.replaceAll('/','_')+'-nested-mobile.png')});
    }
    // A summary's embedded switch retains its drawing and independent action.
    current='grade10/src/pages/term1/g10-t1-inequalities.html';
    await page.goto(origin+'/global_economics/'+current); await settle();
    const limits=page.locator('.graph-limits-toggle'), fixed=page.locator('#fixGraphLimits');
    assert.equal(await limits.locator('.graph-limits-switch').count(),1);
    const wasFixed=await fixed.isChecked();
    await limits.click(); await settle(); assert.equal(await fixed.isChecked(),!wasFixed);
    assert.equal(await limits.evaluate(e=>e.closest('details').open),true);
    await fixed.focus(); await page.keyboard.press('Space'); await settle(); assert.equal(await fixed.isChecked(),wasFixed);
    // Late insertion, explicit stale icons, misleading labels and native state.
    current='grade11 dynamic fixtures';
    await page.goto(origin+'/grade11/src/G11_T2.html'); await settle();
    await page.evaluate(()=>{
      const host=document.createElement('section'); host.id='late-sections';
      host.innerHTML='<button class="subsection-toggle" aria-expanded="false" data-button-icon="expand"><span class="toggle-icon" aria-hidden="true">⛶</span><span class="toggle-label">Back to resources with a long label that must wrap on mobile</span></button><details><summary>Expand the explanation</summary><p>Explanation</p></details>';
      document.body.prepend(host);
    }); await settle(); await check('late insertion');
    const late=page.locator('#late-sections button');
    await late.evaluate(e=>e.setAttribute('aria-expanded','true')); await settle();
    assert((await late.evaluate(e=>getComputedStyle(e,'::before').maskImage)).includes('chevron-up.svg'));
    await page.locator('#late-sections details').evaluate(e=>e.open=true); await settle(); await check('programmatic native open');
    await page.locator('#late-sections details').evaluate(e=>e.open=false); await settle(); await check('programmatic native close');
    // Outside-grade sections and genuine actions retain their original SVGs.
    for (const file of ['assets/html/Gn_Tm.html','teacher/pages/tasks.html','index.html','grade10/src/G10_curriculum_outline.html','grade11/src/pages/term2/g11-t2-C3-slides.html']) {
      current=file; await page.goto(origin+'/'+file); await settle();
      await page.evaluate(()=>{
        const host=document.createElement('div');host.id='action-fixtures';
        host.innerHTML='<button class="fullscreen-toggle" aria-expanded="false">Enter fullscreen</button><button aria-expanded="true">Minimize demonstration</button><button>Resize panel</button><button>Back</button><button>Download report</button>';
        document.body.append(host);
      }); await settle();
      const icons=await page.locator('#action-fixtures button').evaluateAll(es=>es.map(e=>({mask:getComputedStyle(e,'::before').maskImage,section:e.classList.contains('button-control--section')})));
      icons.forEach((c,i)=>{assert(!c.section);assert(c.mask.endsWith('/'+['expand','collapse','expand','back','download'][i]+'.svg")'));});
      if (!file.startsWith('grade')) assert.equal(await page.locator('.button-control--section').count(),0);
      if (file.includes('C3-slides')) assert((await page.locator('#laboratory-toggle').evaluate(e=>getComputedStyle(e,'::before').maskImage)).includes('/collapse.svg'));
    }
    assert.equal(report.assets.length,0,'local chevron assets resolve');
    assert.equal(report.failures.length,0,JSON.stringify(report.failures.slice(0,15),null,2));
    console.log(`Passed ${report.pages.length} grade pages, ${report.pages.reduce((n,p)=>n+p.controls,0)} section controls, desktop/mobile layouts, mouse/keyboard, dynamic solutions, native/programmatic state, and action/outside-grade exclusions.`);
  } finally {
    fs.writeFileSync(path.join(out,'report.json'),JSON.stringify(report,null,2));
    if(browser)await browser.close(); await new Promise(r=>server.close(r));
  }
})().catch(e=>{console.error(e);process.exitCode=1;});
