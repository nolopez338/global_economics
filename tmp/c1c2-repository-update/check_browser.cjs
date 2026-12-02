const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  const browser = await chromium.launch({headless:true, executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe'});
  const page = await browser.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  const base = 'file:///C:/Users/orlan/Desktop/SanBartolo/global_economics/seminars/src/G10_T2.html';
  const output = __dirname;
  const reports = [];
  for (const [label, width, height] of [['desktop',1440,1000], ['mobile',390,844]]) {
    await page.setViewportSize({width, height});
    await page.goto(base + '#actividad-c1-c2');
    await page.locator('#actividad-c1-c2').waitFor({state:'visible'});
    for (const id of ['first-learning-evidence-toggle','first-evidence-classroom-activities-toggle']) {
      if (await page.locator('#'+id).getAttribute('aria-expanded') !== 'true') throw Error('Hidden deep link '+id);
    }
    const dimensions = await page.evaluate(() => ({width:innerWidth, scrollWidth:document.documentElement.scrollWidth}));
    if (dimensions.scrollWidth > width) throw Error('Horizontal overflow '+label+JSON.stringify(dimensions));
    await page.screenshot({path:path.join(output, label+'.png'), fullPage:true});
    await page.locator('#actividad-c1-c2 h3').screenshot({path:path.join(output, label+'-heading.png')});
    const download = await Promise.all([
      page.waitForEvent('download'),
      page.locator('#actividad-c1-c2 a[download]').click()
    ]).then(x=>x[0]);
    if (download.suggestedFilename() !== 'registro_coevaluacion_feria2.xlsx') throw Error('Excel filename');
    await download.saveAs(path.join(output,label+'-download.xlsx'));
    const source = fs.readFileSync(path.resolve(output,'../../book/seminars/term_2/registro_coevaluacion_feria2.xlsx'));
    if (!source.equals(fs.readFileSync(path.join(output,label+'-download.xlsx')))) throw Error('Excel download differs');
    reports.push({label, dimensions, download:download.suggestedFilename(), deepLinkVisible:true});
  }
  await page.goto(base);
  const toggles = page.locator('.collapse-toggle, .subsection-toggle');
  for (let i=0; i<await toggles.count(); i++) {
    const b = toggles.nth(i);
    await b.evaluate(button => {
      let node = button.closest('.collapsible, .subsection-minimize').parentElement;
      while(node) {
        if(node.matches('.collapsed')) {
          node.classList.remove('collapsed');
          node.querySelector('.collapse-toggle, .subsection-toggle').setAttribute('aria-expanded','true');
        }
        node=node.parentElement;
      }
    });
    const prior = await b.getAttribute('aria-expanded');
    await b.locator('.toggle-label').click();
    if (await b.getAttribute('aria-expanded') === prior) throw Error('Toggle did not change '+await b.getAttribute('id'));
    await b.focus();
    await page.keyboard.press('Enter');
    if (await b.getAttribute('aria-expanded') !== prior) throw Error('Keyboard did not restore '+await b.getAttribute('id'));
  }
  await page.evaluate(() => location.hash = 'actividad-c1-c2');
  await page.locator('#actividad-c1-c2').waitFor({state:'visible'});
  if(errors.length) throw Error(JSON.stringify(errors));
  fs.writeFileSync(path.join(output,'browser-report.json'),JSON.stringify({reports,toggles:await toggles.count(), errors},null,2));
  console.log(JSON.stringify({reports,toggles:await toggles.count(),errors}));
  await browser.close();
})().catch(e => {console.error(e);process.exitCode=1;});
