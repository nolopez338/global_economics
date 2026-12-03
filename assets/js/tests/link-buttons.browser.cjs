/* Run with Playwright on NODE_PATH and Chrome installed. No remote requests. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const { chromium } = require('playwright');
const root = path.resolve(__dirname, '../../..');
const out = path.join(root, '.build/link-buttons');
fs.mkdirSync(out, { recursive: true });
const skip = new Set(['.git','.build','tmp','vendor','node_modules','.agents','.codex']);
const walk = dir => fs.readdirSync(dir, {withFileTypes:true}).flatMap(e => e.isDirectory() ? skip.has(e.name) ? [] : walk(path.join(dir,e.name)) : e.name.endsWith('.html') ? [path.join(dir,e.name)] : []);
const files = walk(root).map(p => path.relative(root,p).replaceAll('\\','/'));
const mime = {'.html':'text/html','.css':'text/css','.js':'text/javascript','.mjs':'text/javascript','.wasm':'application/wasm','.svg':'image/svg+xml','.json':'application/json','.png':'image/png','.jpg':'image/jpeg','.pdf':'application/pdf'};
const server = http.createServer((req,res) => {
  let pathname = decodeURIComponent(new URL(req.url,'http://localhost').pathname).replace(/^\/global_economics(?=\/|$)/,'');
  if (pathname === '/favicon.ico') return res.writeHead(204).end();
  if (pathname.endsWith('/api/capabilities')) { res.setHeader('Content-Type','application/json');return res.end('{"tools":[]}'); }
  let file = path.resolve(root,'.'+pathname);
  if (!file.startsWith(root + path.sep)) return res.writeHead(403).end();
  try {
    if (fs.statSync(file).isDirectory()) file=path.join(file,'index.html');
    let content=fs.readFileSync(file);
    // Inspect compatibility fallback links without navigating away.
    if (file.endsWith('.html')) content=Buffer.from(content.toString().replace(/(?:window\.)?location\.replace\(/g,'window.__redirect = ('));
    res.setHeader('Content-Type',mime[path.extname(file)] || 'application/octet-stream');res.end(content);
  } catch {res.writeHead(404).end();}
});
const luminance = rgb => {
  const c=rgb.match(/[\d.]+/g).slice(0,3).map(Number).map(v=>{v/=255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4;});
  return c[0]*.2126+c[1]*.7152+c[2]*.0722;
};
const contrast=(a,b)=>{const x=luminance(a),y=luminance(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05);};
(async()=>{
  let browser;
  const report={pages:[],failures:[],unmigrated:[],assets:[],diagnostics:[],fixtures:[]};
  try {
    await new Promise(r=>server.listen(0,'127.0.0.1',r));
    const origin=`http://127.0.0.1:${server.address().port}`;
    browser=await chromium.launch({channel:'chrome',headless:true});
    const context=await browser.newContext({reducedMotion:'reduce'});
    await context.route('**/*',route=>new URL(route.request().url()).origin===origin?route.continue():route.abort());
    const page=await context.newPage();
    page.setDefaultTimeout(5000);
    let current='';
    page.on('pageerror',e=>report.diagnostics.push({page:current,message:e.message}));
    page.on('response',r=>{if(r.status()>=400 && /(?:link-buttons\.(?:css|js)|svg\/link-buttons\/)/.test(r.url()))report.assets.push(r.url());});
    const inspect = async () => page.evaluate(()=>[...document.querySelectorAll('a.link-button[href]')].map(a=>{
      const c=getComputedStyle(a),before=getComputedStyle(a,'::before'),after=getComputedStyle(a,'::after');
      return {href:a.getAttribute('href'),text:a.textContent.trim().slice(0,100),categories:[...a.classList].filter(x=>/^link-button--/.test(x)),color:c.color,bg:c.backgroundColor,before:before.content,mask:before.maskImage,after:after.content,display:c.display,visible:!!a.getClientRects().length,iconWidth:before.width,shrink:before.flexShrink,legacyIcons:a.querySelectorAll('.youtube-logo,.youtube-play-icon,.coevaluation-excel-download svg').length};
    }));
    for (const file of files) {
      current=file;
      try {
        await page.setViewportSize({width:1440,height:900});
        await page.goto(origin+'/global_economics/'+file,{waitUntil:'domcontentloaded'});
        await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
        const links=await inspect();
        for(const a of links){
          assert.equal(a.categories.length,1,`${file}: one category: ${a.href}`);
          assert.notEqual(a.mask,'none',`${file}: category icon: ${a.href}`);
          assert.equal(a.before,'""',`${file}: decorative icon: ${a.href}`);
          assert.equal(a.legacyIcons,0,`${file}: duplicate legacy icon`);
          assert.notEqual(a.after,'none',`${file}: type label: ${a.href}`);
          assert(contrast(a.color,a.bg)>=4.5,`${file}: text contrast ${contrast(a.color,a.bg).toFixed(2)}: ${a.href} (${a.color} / ${a.bg})`);
          const colors={external:'rgb(107, 33, 168)',youtube:'rgb(185, 28, 28)',excel:'rgb(22, 101, 52)',pdf:'rgb(131, 24, 67)',word:'rgb(55, 48, 163)'};
          const category=a.categories[0].replace('link-button--','');
          const internal=file.startsWith('grade10/')?'rgb(27, 82, 160)':file.startsWith('grade11/')?'rgb(11, 98, 91)':'rgb(46, 64, 87)';
          assert.equal(a.bg,category==='internal'?internal:colors[category],`${file}: category/theme identity: ${a.href}`);
        }
        const missed=await page.evaluate(()=>[...document.querySelectorAll('a[href]:not(.link-button)')].filter(a=>{
          if(!window.LinkButtons || !LinkButtons.classify(a.getAttribute('href'),{baseURL:a.baseURI,siteBase:new URL('../../',document.querySelector('script[src$="/link-buttons.js"]').src).href}))return false;
          if(a.matches('.brand,.class-card,.block,.tool-card,.instruction-card')||a.querySelector('img')||a.closest('h1,h2,h3,h4'))return false;
          const s=getComputedStyle(a);
          return parseFloat(s.borderRadius)>=4 && parseFloat(s.paddingTop)>=3 && (s.backgroundColor!=='rgba(0, 0, 0, 0)'||parseFloat(s.borderWidth)>0);
        }).map(a=>({href:a.getAttribute('href'),class:a.className,text:a.textContent.trim().slice(0,100)})));
        if(missed.length)report.unmigrated.push({page:file,links:missed});
        report.pages.push({file,buttons:links.length});
      } catch(e){report.failures.push({page:file,message:e.message});}
      if(report.pages.length%40===0)console.log(`Audited ${report.pages.length} HTML pages`);
    }
    const reps=['index.html','grade10/src/G10_T2.html','grade11/src/G11_T2.html','seminars/src/G10_T2.html','teacher/schedule-teacher.html','teacher/pages/magis.html','teacher/pages/instructions.html','teacher/pages/class_view.html','teacher/pages/class.html?grade=10&section=A','teacher/pages/full_schedule.html?date=2026-12-03','teacher/tools/pdf_manipulation/index.html','general_fundamentals/index.html','other/cambridge/angles_and_constructions.html','assets/interactive/index.html'];
    for(const file of reps){
      for(const width of [1440,390]){
        current=file+' @ '+width;
        await page.setViewportSize({width,height:900});
        await page.goto(origin+'/global_economics/'+file,{waitUntil:'domcontentloaded'});
        for(const mode of (file.startsWith('teacher/')?['light','dark','plain-light','plain-dark']:['default'])){
          if(mode.startsWith('plain') && !(await page.locator('#plain-mode-toggle').count()))continue;
          if(file.startsWith('teacher/')){
            await page.locator('#dark-mode-toggle').setChecked(mode.endsWith('dark'));
            assert.equal(await page.locator('html').getAttribute('data-teacher-theme'),mode.endsWith('dark')?'dark':'light');
            if(await page.locator('#plain-mode-toggle').count()){
              if(await page.locator('#plain-mode-toggle').isChecked()!==mode.startsWith('plain'))await page.locator('label[for="plain-mode-toggle"]').click();
              assert.equal(await page.locator('#plain-mode-toggle').isChecked(),mode.startsWith('plain'));
            }
          }
          // Fixture is temporary, using the real surrounding page and mode.
          await page.evaluate(()=>{
            document.getElementById('link-button-fixture')?.remove();
            const section=document.createElement('section');section.id='link-button-fixture';section.setAttribute('aria-label','Destination button verification');
            section.addEventListener('click',e=>e.preventDefault());
            section.style.cssText='margin:20px;padding:16px;max-width:900px;background:#f8fafc;color:#0f172a;border:1px solid #64748b';
            section.innerHTML='<h2>Destination buttons</h2><div class="link-button-group">'+[
              ['internal','../index.html','Return to another page'],['external','https://example.org/','External reference'],['youtube','https://www.youtube.com/watch?v=abc&t=42s','Watch lesson'],['excel','sheet.XLSX?download=1','Download workbook'],['pdf','https://example.org/document.PDF#page=3','Read document'],['word','report.DOCX','Editable document'],['internal','../index.html','A very long navigation label with an unbrokenidentifier123456789012345678901234567890123456789012345678901234567890 to verify wrapping at narrow widths and browser zoom']
            ].map(([c,h,t])=>`<a class="link-button link-button--${c}" href="${h}">${t}</a>`).join('')+'</div>';
            document.body.prepend(section);
          });
          // Pages without live destination buttons (other/) load the same fixture assets.
          if(!await page.evaluate(()=>!!window.LinkButtons)){
            await page.addStyleTag({url:origin+'/global_economics/assets/css/theme.css'});
            await page.addStyleTag({url:origin+'/global_economics/assets/css/link-buttons.css'});
            await page.addScriptTag({url:origin+'/global_economics/assets/js/link-buttons.js'});
          }
          await page.evaluate(()=>new Promise(r=>requestAnimationFrame(r)));
          const fixture=page.locator('#link-button-fixture');
          const values=(await inspect()).filter(a=>a.visible);
          for(const a of values)assert(contrast(a.color,a.bg)>=4.5,`${current} ${mode}: contrast ${a.text}`);
          const sizes=await fixture.locator('a').evaluateAll(as=>as.map(a=>({client:a.clientWidth,scroll:a.scrollWidth,width:a.getBoundingClientRect().width,icon:getComputedStyle(a,'::before').width,shrink:getComputedStyle(a,'::before').flexShrink})));
          for(const size of sizes){assert(size.scroll<=size.client+1,`${current}: long label overflow`);assert.equal(size.shrink,'0');}
          if(file==='index.html' && width===1440){
            const dim=(rgb,factor)=>'rgb('+rgb.match(/[\d.]+/g).slice(0,3).map(v=>Number(v)*factor).join(',')+')';
            for(const a of await fixture.locator('a').all()){
              await a.hover();
              let s=await a.evaluate(e=>({filter:getComputedStyle(e).filter,color:getComputedStyle(e).color,bg:getComputedStyle(e).backgroundColor}));
              assert.equal(s.filter,'brightness(0.88)');assert(contrast(dim(s.color,.88),dim(s.bg,.88))>=4.5);
              await page.mouse.down();
              s=await a.evaluate(e=>({active:e.matches(':active'),filter:getComputedStyle(e).filter,color:getComputedStyle(e).color,bg:getComputedStyle(e).backgroundColor}));
              assert(s.active);assert.equal(s.filter,'brightness(0.75)');assert(contrast(dim(s.color,.75),dim(s.bg,.75))>=4.5);
              await page.mouse.up();
            }
            await page.mouse.move(0,0);
          }
          await page.keyboard.press('Tab');
          await fixture.locator('a').first().focus();
          const focus=await fixture.locator('a').first().evaluate(a=>({visible:a.matches(':focus-visible'),style:getComputedStyle(a).outlineStyle,width:getComputedStyle(a).outlineWidth}));
          assert(focus.visible && focus.style!=='none' && parseFloat(focus.width)>=3,`${current}: keyboard focus`);
          const prefix=file.replace(/[^\w.-]/g,'_')+`-${width}-${mode}`;
          await page.screenshot({path:path.join(out,prefix+'.png')});
          await fixture.screenshot({path:path.join(out,prefix+'-fixture.png')});
          if(width===390 && ['default','light'].includes(mode)){
            // CSS zoom exercises enlarged text and controls at 200%, in
            // addition to narrow-viewport reflow: 640 / 2 = 320 CSS px.
            await page.setViewportSize({width:640,height:900});
            await page.evaluate(()=>document.body.style.zoom='2');
            const enlarged=await fixture.locator('a').evaluateAll(as=>as.map(a=>({client:a.clientWidth,scroll:a.scrollWidth,shrink:getComputedStyle(a,'::before').flexShrink})));
            for(const a of enlarged){assert(a.scroll<=a.client+1,`${current}: 200% zoom label overflow`);assert.equal(a.shrink,'0');}
            await fixture.screenshot({path:path.join(out,prefix+'-zoom200.png')});
            await page.evaluate(()=>document.body.style.zoom='');
            await page.setViewportSize({width,height:900});
          }
          report.fixtures.push({file,width,mode,buttons:sizes.length});
          await fixture.evaluate(e=>e.remove());
          await page.screenshot({path:path.join(out,prefix+'-page.png')});
        }
      }
    }
    // Dynamic insertion, reclassification and repeated enhancement must settle.
    await page.goto(origin+'/global_economics/index.html');
    await page.evaluate(()=>{
      const a=document.createElement('a');a.id='dynamic-destination';a.className='link-button';a.href='https://example.org/report.PDF?x=1#page=2';a.textContent='Dynamic report';document.body.append(a);
    });
    await page.waitForFunction(()=>document.querySelector('#dynamic-destination').classList.contains('link-button--pdf'));
    await page.locator('#dynamic-destination').evaluate(a=>{a.href='https://youtu.be/abc?t=43';LinkButtons.enhance(a,location.origin+'/global_economics/');LinkButtons.enhance(a,location.origin+'/global_economics/');});
    assert.deepEqual(await page.locator('#dynamic-destination').evaluate(a=>[...a.classList].filter(x=>x.startsWith('link-button--'))),['link-button--youtube']);
    await page.locator('#dynamic-destination').evaluate(a=>a.href='#local');
    await page.waitForFunction(()=>!document.querySelector('#dynamic-destination').classList.contains('link-button'));
    await page.locator('#dynamic-destination').evaluate(a=>a.href='https://example.org/report.DOCX');
    await page.waitForFunction(()=>document.querySelector('#dynamic-destination').classList.contains('link-button--word'));
    await page.locator('#dynamic-destination').evaluate(a=>{LinkButtons.start(document,location.origin+'/global_economics/');LinkButtons.start(document,location.origin+'/global_economics/');});
    assert.equal(await page.locator('#dynamic-destination').evaluate(a=>[...a.classList].filter(x=>x.startsWith('link-button--')).length),1);
    await page.evaluate(()=>{
      const scope=document.createElement('div');scope.className='theme-grade10';
      scope.innerHTML='<a class="link-button link-button--internal" href="index.html">Blue section</a><div class="theme-grade11"><a class="link-button link-button--internal" href="index.html">Teal nested section</a></div>';
      document.body.append(scope);
    });
    assert.deepEqual(await page.locator('.theme-grade10 a.link-button').evaluateAll(as=>as.map(a=>getComputedStyle(a).backgroundColor)),['rgb(27, 82, 160)','rgb(11, 98, 91)']);
    console.log('Responsive/theme, focus, hover, active, zoom and dynamic transitions passed');
    // Exercise a real blob PDF generated by the existing toolkit renderer.
    current='teacher/tools/pdf_manipulation/index.html (generated PDF)';
    await page.goto(origin+'/global_economics/teacher/tools/pdf_manipulation/index.html');
    await page.waitForFunction(()=>window.toolkitReady);
    await page.locator('[data-tool="merge"]').click();
    const {PDFDocument}=require('../../../teacher/tools/pdf_manipulation/vendor/pdf-lib/dist/pdf-lib.min.js');
    const pdf=await PDFDocument.create();pdf.addPage([200,200]);
    await page.locator('#file-input').setInputFiles({name:'button-fixture.pdf',mimeType:'application/pdf',buffer:Buffer.from(await pdf.save())});
    await page.waitForFunction(()=>!document.getElementById('run').disabled);
    await page.locator('#run').click();
    await page.waitForFunction(()=>!!document.querySelector('#downloads a.link-button--pdf'));
    const download=page.locator('#downloads a.link-button--pdf').first();
    assert((await download.getAttribute('href')).startsWith('blob:'));
    assert((await download.getAttribute('download')).endsWith('.pdf'));
    await download.evaluate(async a=>{const response=await fetch(a.href);if(!response.ok||!(await response.blob()).size)throw Error('Generated PDF download failed');});
    assert.equal(report.assets.length,0,'shared asset resolution');
    assert.equal(report.failures.length,0,JSON.stringify(report.failures));
    assert.equal(report.unmigrated.length,0,JSON.stringify(report.unmigrated));
    console.log(`Verified ${report.pages.length} pages, ${report.pages.reduce((n,p)=>n+p.buttons,0)} rendered buttons, ${report.fixtures.length} responsive/theme fixtures; dynamic insertion and reclassification passed.`);
  } finally {
    fs.writeFileSync(path.join(out,'browser-report.json'),JSON.stringify(report,null,2));
    if(browser)await browser.close();await new Promise(r=>server.close(r));
  }
})().catch(e=>{console.error(e);process.exitCode=1;});
