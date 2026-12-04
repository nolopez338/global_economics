// Focused integration checks; run with Playwright on NODE_PATH and Chrome installed.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http'),assert=require('node:assert/strict');
const {chromium}=require('playwright');
const root=path.resolve(__dirname,'../../..');
const mime={'.html':'text/html','.js':'text/javascript','.css':'text/css','.svg':'image/svg+xml'};
fs.mkdirSync(path.join(root,'.build/link-buttons'),{recursive:true});
const server=http.createServer((req,res)=>{
 const f=path.resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://localhost').pathname));
 if(!f.startsWith(root+path.sep))return res.writeHead(403).end();
 try{res.setHeader('Content-Type',mime[path.extname(f)]||'application/octet-stream');res.end(fs.readFileSync(f));}catch{res.writeHead(404).end();}
});
(async()=>{
 let browser;
 try{
  await new Promise(r=>server.listen(0,'127.0.0.1',r));const origin=`http://127.0.0.1:${server.address().port}`;
  browser=await chromium.launch({channel:'chrome',headless:true});const page=await browser.newPage({reducedMotion:'reduce',viewport:{width:390,height:900}});
  page.setDefaultTimeout(5000);
  await page.route('**/*',r=>new URL(r.request().url()).origin===origin?r.continue():r.abort());
  for(const file of ['mind_map.html','Gn_Tm.html','template_practice.html','template_practice_full.html']){
   await page.goto(origin+'/assets/html/'+file,{waitUntil:'domcontentloaded'});
   const a=page.locator('a[data-link-button]').first();assert(await a.count());
   assert.equal(await a.evaluate(e=>e.classList.contains('link-button')),false);
   await a.evaluate(e=>e.href='../../grade10/index.html');
   await page.waitForFunction(()=>!!document.querySelector('a[data-link-button].link-button--internal'));
   assert.notEqual(await a.evaluate(e=>getComputedStyle(e,'::before').maskImage),'none');
   assert.equal(await a.evaluate(e=>getComputedStyle(e).transitionDuration),'0s');
  }
  await page.goto(origin+'/seminars/index.html');
  assert.equal(await page.locator('span.link-button[aria-disabled="true"]').count(),2);
  assert.equal(await page.locator('span.link-button').evaluateAll(es=>es.some(e=>e.hasAttribute('href')||e.tabIndex>=0)),false);
  await page.goto(origin+'/index.html');
  const nav=page.locator('.site-shortcuts');await nav.scrollIntoViewIfNeeded();
  const boxes=await nav.locator('a').evaluateAll(es=>es.map(e=>{const r=e.getBoundingClientRect();return {l:r.left,r:r.right,t:r.top,b:r.bottom};}));
  assert(boxes[0].b<=boxes[1].t||boxes[1].b<=boxes[0].t||boxes[0].r<=boxes[1].l||boxes[1].r<=boxes[0].l);
  await nav.screenshot({path:path.join(root,'.build/link-buttons/homepage-shortcuts-mobile.png')});
  await page.goto(origin+'/teacher/pages/class.html?grade=10&section=A');
  assert(await page.locator('a.materials-button.link-button--internal').count()>0);
  const links=await page.locator('a.materials-button').evaluateAll(es=>es.map(e=>({href:e.getAttribute('href'),bg:getComputedStyle(e).backgroundColor})));
  assert(links.every(e=>e.href.includes('grade=10')&&e.href.includes('section=A')&&e.href.includes('date=')&&e.bg==='rgb(46, 64, 87)'));
  await page.goto(origin+'/teacher/pages/class_view.html');
  assert.equal(await page.locator('#presentation-exit').evaluate(e=>e.classList.contains('link-button')),false);
  const presentation=await page.locator('#presentation-exit').evaluate(e=>({label:e.getAttribute('aria-label'),minHeight:getComputedStyle(e).minHeight}));
  assert.equal(presentation.label,'Return to normal Class View');
  assert.equal(presentation.minHeight,'44px');
  console.log('Passed four template activations, reduced motion, two disabled placeholders, mobile shortcut separation, real schedule-link rendering, and accessible presentation-action names.');
 }finally{if(browser)await browser.close();await new Promise(r=>server.close(r));}
})().catch(e=>{console.error(e);process.exitCode=1;});
