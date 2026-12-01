// Synthetic-only integration QA. Requires Playwright and installed Chrome.
// node teacher/tools/tests/hub.browser.cjs
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),http=require('node:http');
const {spawn}=require('node:child_process'),{chromium}=require('playwright');
const checkManager=require('../student-portraits/tests/manager.browser.cjs');
const root=path.resolve(__dirname,'../../..'),out=path.join(root,'.build/tools-reorganization/qa');
fs.mkdirSync(out,{recursive:true});
const X=require('../../assets/vendor/sheetjs/xlsx.full.min.js');
const C=require('../survey/js/survey-core.js');
const headers=['No.','Student Name','Grade','Group',...Array.from({length:10},(_,i)=>'C'+(i+1)),'Total Periodo','% Periodo'];
const before=[headers,['1','Synthetic Learner','10','A','No',...Array(9).fill('Yes'),'9','90%']];
const after=[headers,['1','Synthetic Learner','10','A',...Array(10).fill('Yes'),'10','100%']];
const csv=rows=>rows.map(r=>r.join(',')).join('\r\n');
function surveyFixture(){
 const source=fs.readFileSync(path.join(root,'teacher/tools/survey/js/survey-core.js'),'utf8');
 const fields=[...source.slice(source.indexOf('const originals'),source.indexOf('const topic')).matchAll(/(q\d{2}_\w+):\s*\[/g)].map(m=>m[1]);
 const wb=X.utils.book_new();
 const sheet=(name,rows)=>X.utils.book_append_sheet(wb,X.utils.aoa_to_sheet(rows),name);
 sheet('Clean answers',[['questionnaire_id','grade','group_section',...fields],...Array.from({length:3},(_,i)=>['synthetic-'+i,10,'A',...fields.map(f=>f==='q05_sleep_hours'?7+i:f==='q11_height_cm'?160+i*5:2+i)])]);
 sheet('Answer status',[['questionnaire_id','answer_column','original_condition','final_status','transformation_method']]);
 sheet('Audit',[['questionnaire_id','field','original_value','result','reason','source_reference']]);
 sheet('Derivation config',[['Setting','Value','Meaning'],['Survey reference date',new Date('2026-01-01T00:00:00Z'),'Synthetic fixture']]);
 sheet('Derived dictionary',[['Field','Source questions','Units','Classification','Calculation and assumptions']]);
 sheet('Derived issues',[['Questionnaire ID','Field','Issue','Recorded value','Handling']]);
 sheet('Data dictionary',[['Column','Answer / option','Data type','Unit / encoding','Allowed values / meaning'],...fields.map(f=>[f,f,'number','units','Synthetic fixture'])]);
 const model=C.parseWorkbook(wb,X);assert.equal(model.rows.length,3);assert.equal(C.stats(model.rows.map(r=>r.q05_sleep_hours)).mean,8);
 return X.write(wb,{type:'buffer',bookType:'xlsx'});
}
const workbook=surveyFixture();
const png=Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jRZkAAAAASUVORK5CYII=','base64');
const portraitDir=path.join(out,'synthetic-portraits');fs.mkdirSync(portraitDir,{recursive:true});fs.writeFileSync(path.join(portraitDir,'A-Synthetic Learner.png'),png);
for(const name of ['B-Another Student.png','Ungrouped Student.png'])fs.writeFileSync(path.join(portraitDir,name),png);
const excel='<html><table><tr><th>Student Name</th>'+Array.from({length:10},(_,i)=>'<th>C'+(i+1)+'</th>').join('')+'</tr><tr><td>Synthetic Learner</td>'+Array(10).fill('<td>Yes</td>').join('')+'</tr></table></html>';
const mime={'.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.css':'text/css','.svg':'image/svg+xml','.wasm':'application/wasm','.json':'application/json'};
const staticServer=http.createServer((req,res)=>{
 const url=new URL(req.url,'http://localhost');
 if(!url.pathname.startsWith('/global_economics/'))return res.writeHead(404).end();
 const relative=decodeURIComponent(url.pathname.slice('/global_economics/'.length)),file=path.resolve(root,relative||'.');
 if(!file.startsWith(root+path.sep)&&file!==root)return res.writeHead(403).end();
 // Never load any real survey or assessment data during QA.
 if(relative==='assets/data/survey_data_extended.xlsx'){res.setHeader('Content-Type','application/octet-stream');return res.end(workbook);}
 if(/(?:original|Extracted)\//.test(relative))return res.writeHead(403).end();
 try{
  const target=fs.statSync(file).isDirectory()?path.join(file,'index.html'):file;
  let data=fs.readFileSync(target);
  if(target.endsWith(path.join('level-up-comparison','index.html')))data=Buffer.from(data.toString().replace(/(<script type="application\/json" id="snapshotData">)[\s\S]*?(<\/script>)/,(_,a,b)=>a+JSON.stringify({before,after})+b));
  res.setHeader('Content-Type',mime[path.extname(target)]||'application/octet-stream');res.end(data);
 }catch{res.writeHead(404).end();}
});
// A real browser exercises application code against synthetic file handles.
// This intentionally does not claim native browser permission/rename support.
function syntheticPicker(pngBytes){
 const bytes=new Uint8Array(pngBytes),entries=new Map();
 const folder={kind:'directory',name:'grade10Pictures',async queryPermission(){return 'granted';},async requestPermission(){return 'granted';},async *values(){yield* entries.values();},async *entries(){yield* entries.entries();},[Symbol.asyncIterator](){return this.entries();},async getDirectoryHandle(name){if(name==='grade10Pictures')return folder;throw new DOMException('Not found','NotFoundError');},async getFileHandle(name,options={}){if(entries.has(name))return entries.get(name);if(!options.create)throw new DOMException('Not found','NotFoundError');return make(name,'');},async removeEntry(name){entries.delete(name);}};
 function make(name,content){let data=content;const handle={kind:'file',name,async getFile(){return new File([data],this.name,{type:this.name.endsWith('.png')?'image/png':'text/plain'});},async createWritable(){return {async write(next){data=next;},async close(){}};},async move(next){entries.delete(this.name);this.name=next;entries.set(next,this);}};entries.set(name,handle);return handle;}
 make('A-Synthetic Learner.png',bytes);make('file_names.txt','A-Synthetic Learner.png\n');
 window.showDirectoryPicker=async()=>folder;window.__syntheticEntries=entries;
}
(async()=>{
 let browser,helper;const failures=[],report=[];
 try{
  await new Promise(r=>staticServer.listen(0,'127.0.0.1',r));
  const origin=`http://127.0.0.1:${staticServer.address().port}`,base=origin+'/global_economics/teacher/tools/',schedule=origin+'/global_economics/teacher/schedule-teacher.html';
  helper=spawn('python',['-B',path.join(__dirname,'serve-fixtures.py')],{stdio:['pipe','pipe','pipe'],windowsHide:true});
  const local=await new Promise((resolve,reject)=>{let text='';helper.once('error',reject);helper.stdout.on('data',b=>{text+=b;if(text.includes('\n')){try{resolve(JSON.parse(text.split('\n')[0]));}catch(e){reject(e);}}});helper.once('exit',code=>reject(Error('Fixture helpers exited '+code)));});
  browser=await chromium.launch({channel:'chrome',headless:true});
  const context=await browser.newContext({viewport:{width:1440,height:1000},acceptDownloads:true});
  const page=await context.newPage();
  page.on('pageerror',e=>failures.push(e.message));
  page.on('console',m=>{if(m.type()==='error'&&!m.text().includes('404 (Not Found)'))failures.push(m.text());});
  page.on('response',r=>{if(r.status()>=400&&!r.url().includes('/api/capabilities'))failures.push(`HTTP ${r.status()} ${r.url()}`);});
  await page.goto(schedule);await page.locator('.tools-entry a').click();await page.waitForURL(base+'index.html');
  const cards=await page.locator('.tool-card').evaluateAll(a=>a.map(el=>({href:el.getAttribute('href'),name:el.querySelector('h3').textContent})));
  assert.equal(cards.length,7);
  assert.equal(await page.locator('#result-status').textContent(),'7 tools available');
  assert.deepEqual(cards.filter(c=>c.href.startsWith('student-')), [{href:'student-portraits/index.html',name:'Student portraits and name'}]);
  for(const term of ['picture management','group assignment','name practice','portraits']){
   await page.locator('#tool-search').fill(term);assert.equal(await page.locator('.tool-card:visible').count(),1,term);
   assert.equal(await page.locator('.tool-card:visible').getAttribute('href'),'student-portraits/index.html');
  }
  await page.locator('#tool-search').fill('snapshots');assert.equal(await page.locator('.tool-card:visible').count(),1);
  await page.locator('#tool-search').fill('no-such-tool');assert(await page.locator('#empty-results').isVisible());assert.equal(await page.locator('.tool-group:visible').count(),0);
  await page.locator('#tool-search').fill('');await page.locator('#dark-mode-toggle').check();assert(await page.locator('body').evaluate(e=>e.classList.contains('dark-theme')));
  await page.screenshot({path:path.join(out,'hub-dark-desktop.png'),fullPage:true});
  await page.locator('#dark-mode-toggle').uncheck();await page.locator('.tool-card').first().focus();await page.keyboard.press('Tab');await page.keyboard.press('Shift+Tab');assert.notEqual(await page.locator('.tool-card').first().evaluate(e=>getComputedStyle(e).outlineStyle),'none');
  await page.screenshot({path:path.join(out,'hub-desktop.png'),fullPage:true});
  report.push('Schedule bottom Tools anchor; seven semantic cards; search, live empty state, theme persistence and visible keyboard focus');
  for(const card of cards){
   await page.goto(base);await page.locator(`.tool-card[href="${card.href}"]`).click();await page.waitForURL(base+card.href);
   assert(await page.getByRole('heading',{level:1}).first().isVisible(),card.name);assert.equal(await page.locator('.tools-return a').first().evaluate(e=>getComputedStyle(e).color),'rgb(255, 255, 255)',card.name+' return contrast');
   for(const width of [1440,390,320]){
    await page.setViewportSize({width,height:1000});
    assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),`${card.name}: overflow at ${width}`);
    if(width===390)await page.screenshot({path:path.join(out,card.href.split('/')[0]+'-mobile.png'),fullPage:true});
   }
   await page.setViewportSize({width:1440,height:1000});
   await page.locator('.tools-return a').first().click();await page.waitForURL(base+'index.html');
  }
  for(const width of [390,320]){await page.setViewportSize({width,height:1000});assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await page.screenshot({path:path.join(out,'hub-'+width+'.png'),fullPage:true});}
  await page.setViewportSize({width:1440,height:1000});
  // Ensure card navigation still works without the hub enhancement.
  const noJS=await browser.newContext({javaScriptEnabled:false});const plain=await noJS.newPage();await plain.goto(base);assert.equal(await plain.locator('.tool-card').count(),7);await plain.locator('.tool-card').first().click();assert(plain.url().includes('student-portraits/index.html'));await noJS.close();
  report.push('Every card and return link at repository subpath; 1440/390/320px layouts; navigation without JavaScript');
  const redirects={'students_visualizer.html':'student-portraits/index.html','students_manager.html':'student-portraits/manager/index.html','students_grade_assign.html':'student-portraits/manager/index.html','student-picture-manager/index.html':'student-portraits/manager/index.html','student-group-assignment/index.html':'student-portraits/manager/index.html','criterion_attainment_histograms.html':'criterion-attainment/index.html','criterion_attainment_level_up_report.html':'level-up-comparison/index.html','../pages/survey_visualization.html':'survey/index.html'};
  for(const [old,target] of Object.entries(redirects)){await page.goto(base+old+'?fixture=one%20two#details');await page.waitForURL(base+target+'?fixture=one%20two#details');}
  const fallbackContext=await browser.newContext({javaScriptEnabled:false});const fallbackPage=await fallbackContext.newPage();
  for(const [old,target] of Object.entries(redirects)){
   await fallbackPage.goto(base+old+'?fixture=one%20two#details');
   const link=fallbackPage.locator('#destination');assert.equal(await link.evaluate(e=>new URL(e.getAttribute('href'),location.href).pathname),new URL(base+target).pathname);
   await link.click();assert.equal(new URL(fallbackPage.url()).pathname,new URL(base+target).pathname);
  }
  await fallbackPage.goto(base+'student-portraits/index.html');await fallbackPage.getByRole('link',{name:'Manager',exact:true}).click();
  assert.equal(fallbackPage.url(),base+'student-portraits/manager/index.html');
  await fallbackPage.getByRole('link',{name:'← Student portraits',exact:true}).click();assert.equal(fallbackPage.url(),base+'student-portraits/index.html');
  await fallbackContext.close();
  report.push('Eight direct compatibility redirects retain query parameters/fragments; no-JavaScript fallback links and gallery/Manager navigation');
  await page.goto(base+'criterion-attainment/index.html');await page.locator('#csvFile').setInputFiles({name:'synthetic.csv',mimeType:'text/csv',buffer:Buffer.from(csv(after))});await page.waitForFunction(()=>document.getElementById('studentRows').children.length===1);assert.match(await page.locator('#studentRows').textContent(),/Synthetic Learner/);
  await page.goto(base+'level-up-comparison/index.html');await page.locator('#before-csv').setInputFiles({name:'before.csv',mimeType:'text/csv',buffer:Buffer.from(csv(before))});await page.locator('#after-csv').setInputFiles({name:'after.csv',mimeType:'text/csv',buffer:Buffer.from(csv(after))});await page.locator('#compare-files').click();await page.waitForFunction(()=>document.getElementById('snapshot-status').textContent.includes('complete'));assert.match(await page.locator('#qualitySummary').textContent(),/Matched students: 1/);await page.screenshot({path:path.join(out,'comparison-desktop.png'),fullPage:true});
  report.push('Synthetic attainment CSV and before/after upload, matched transitions, quality summary');
  await page.goto(base+'student-portraits/index.html');
  await page.locator('#folderInput').setInputFiles(portraitDir);await page.waitForFunction(()=>!document.getElementById('practiceModeBtn').disabled);
  assert.equal(await page.locator('.card').count(),3);
  await page.locator('#sortSelect').selectOption('za');assert.match(await page.locator('.card .student-name').first().textContent(),/Ungrouped/);
  await page.locator('#sortSelect').selectOption('az');assert.match(await page.locator('.card .student-name').first().textContent(),/A-Synthetic/);
  await page.locator('#searchInput').fill('no match');assert.equal(await page.locator('.card').count(),0);await page.locator('#searchInput').fill('Synthetic');
  const groupB=page.locator('.group-card[data-group=B] input');await groupB.focus();await page.keyboard.press('Space');assert.equal(await page.locator('.card').count(),0);await page.keyboard.press('Space');
  await page.locator('#sortSelect').selectOption('za');assert.equal(await page.locator('.card').count(),1);
  for(const width of [1440,390,320]){await page.setViewportSize({width,height:1000});assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await page.screenshot({path:path.join(out,'gallery-loaded-'+width+'.png'),fullPage:true});}
  await page.locator('#practiceModeBtn').click();assert(await page.locator('#practiceInput').isVisible());
  await page.locator('#practiceInput').fill('Synthetic');await page.locator('#practiceInput').press('Enter');assert.match(await page.locator('#practiceResultMessage').textContent(),/Correct/);
  for(const width of [1440,390,320]){await page.setViewportSize({width,height:1000});assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await page.screenshot({path:path.join(out,'gallery-practice-'+width+'.png'),fullPage:true});}
  await page.getByRole('link',{name:'Manager',exact:true}).click();await page.waitForURL(base+'student-portraits/manager/index.html');
  for(const width of [1440,390,320]){await page.setViewportSize({width,height:1000});assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));}
  assert.equal(await page.getByRole('link',{name:'← Tools',exact:true}).getAttribute('href'),'../../index.html');
  await page.getByRole('link',{name:'Back to teacher schedule',exact:true}).click();await page.waitForURL(schedule);
  await page.goto(base+'student-portraits/manager/index.html');await page.getByRole('link',{name:'← Tools',exact:true}).click();await page.waitForURL(base+'index.html');
  await page.goto(base+'student-portraits/manager/index.html');await page.getByRole('link',{name:'← Student portraits',exact:true}).click();await page.waitForURL(base+'student-portraits/index.html');
  await page.setViewportSize({width:1440,height:1000});
  report.push('Read-only gallery filters, sort, keyboard group filters and name practice; loaded gallery/practice and direct Manager at 1440/390/320px; gallery/Manager/Tools/schedule navigation');
  await checkManager(browser,base,png,out);
  report.push('Unified Manager: one project selection, native rename and A–E keyboard/drag assignment, unchanged PNG bytes, verified list, no PNG copy/delete, unsupported/mixed handles, denied permission, picker/confirmation cancellation, invalid names, live collisions, rename failure, partial list failure and retry, missing/stale list, download fallback, visible focus, loaded/assignment layouts');
  const filesContext=await browser.newContext();await filesContext.addInitScript(syntheticPicker,Array.from(png));const filesPage=await filesContext.newPage();filesPage.on('pageerror',e=>failures.push(e.message));filesPage.on('dialog',d=>d.accept());
  await filesPage.goto(base+'storage_management/index.html');await filesPage.locator('#browserPick').click();await filesPage.waitForFunction(()=>document.getElementById('scanStamp').textContent.includes('Scanned'));await filesPage.locator('[data-view=compare]').click();const storageDownload=filesPage.waitForEvent('download');await filesPage.getByRole('button',{name:'Download CSV',exact:true}).click();assert.match((await storageDownload).suggestedFilename(),/csv$/);
  await filesContext.close();report.push('Synthetic handle workflow: read-only storage scan/export; real browser filesystem permissions and move() remain capability dependent');
  await page.goto(base+'survey/index.html');await page.waitForFunction(()=>document.getElementById('variable').options.length>0);assert.match(await page.locator('#chart-caption').textContent(),/n=3|3/);const exportEvent=page.waitForEvent('download');await page.locator('#analysis-export').click();const exported=await exportEvent;assert.match(exported.suggestedFilename(),/csv$/);report.push('Synthetic survey workbook: parse, distributions and CSV export');
  await page.goto(local.extraction+'/?return='+encodeURIComponent(base+'index.html'));await page.waitForFunction(()=>!document.getElementById('extract').disabled);assert.equal(await page.locator('[data-tools-link]').getAttribute('href'),base+'index.html');
  await page.locator('#workbooks').setInputFiles({name:'10A-results.xls',mimeType:'application/vnd.ms-excel',buffer:Buffer.from(excel)});await page.locator('#extract').click();await page.locator('#results').waitFor({state:'visible'});const zipDownload=page.waitForEvent('download');await page.locator('#download').click();const zip=fs.readFileSync(await(await zipDownload).path());assert(zip.subarray(0,2).equals(Buffer.from('PK')));assert.match(await page.locator('#status').textContent(),/complete/);await page.screenshot({path:path.join(out,'extraction-results.png'),fullPage:true});await page.setViewportSize({width:390,height:1000});assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await page.screenshot({path:path.join(out,'extraction-results-mobile.png'),fullPage:true});await page.setViewportSize({width:1440,height:1000});
  await page.locator('#workbooks').setInputFiles({name:'invalid.xls',mimeType:'application/vnd.ms-excel',buffer:Buffer.from(excel)});await page.locator('#extract').click();assert.match(await page.locator('#status').textContent(),/filename/);report.push('Local extraction: authenticated upload, Python execution, downloadable ZIP and invalid filename feedback');
  for(const key of ['storage','pdf']){await page.goto(local[key]+'/?return='+encodeURIComponent(base+'index.html'));if(key==='pdf')await page.waitForFunction(()=>window.toolkitReady);if(key==='storage')await page.waitForFunction(()=>state.mode==='helper');assert.equal(await page.locator('[data-tools-link]').getAttribute('href'),base+'index.html');await page.locator('[data-tools-link]').click();await page.waitForURL(base+'index.html');await page.goto(local[key]);await page.locator('[data-tools-link]').click();assert(await page.locator('#tools-return-help').isVisible());}
  report.push('Isolated PDF/storage return URLs and standalone return-help fallback');
  await page.goto(schedule);if(!await page.locator('#dark-mode-toggle').isChecked())await page.locator('label[for=dark-mode-toggle]').click();await page.locator('label[for=plain-mode-toggle]').click();assert.equal(await page.locator('#plain-mode-toggle').isChecked(),true);assert.equal(await page.locator('a[href^="pages/class.html?grade=10&section=A"]').count()>0,true);assert(await page.locator('#teacher-schedule-table').isVisible());await page.locator('.tools-entry a').click();assert(await page.locator('body').evaluate(e=>e.classList.contains('dark-theme')));report.push('Schedule timetable, class links, plain toggle and shared theme retained');
  assert.deepEqual(failures,[]);
  fs.writeFileSync(path.join(out,'report.json'),JSON.stringify({passed:report,errors:failures},null,2));console.log(report.join('\n'));
 }finally{if(browser)await browser.close();if(helper){helper.stdin.end('\n');await new Promise(r=>helper.once('exit',r));}await new Promise(r=>staticServer.close(r));}
})().catch(e=>{console.error(e);process.exitCode=1;});
