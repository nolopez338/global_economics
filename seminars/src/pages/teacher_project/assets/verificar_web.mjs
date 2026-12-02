// Servidor: python -m http.server 8765 --directory <carpeta-del-proyecto>
import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath,pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';
const req=createRequire(import.meta.url);
const {chromium}=req(req.resolve('playwright',process.env.ARTIFACT_RUNTIME_ROOT?{paths:[process.env.ARTIFACT_RUNTIME_ROOT]}:undefined));
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const out=path.join(root,'assets/verificacion');
const baseUrl=process.env.PROJECT_URL||pathToFileURL(path.join(root,'index.html')).href;
const executablePath=process.env.CHROME_PATH||'C:/Program Files/Google/Chrome/Application/chrome.exe';
const browser=await chromium.launch({headless:true,executablePath});
const result={fecha:'2026-12-02',vistas:[],errores:[]};
try {
 for(const [name,width,height] of [['escritorio',1440,1000],['movil',390,844]]) {
  const page=await browser.newPage({viewport:{width,height},deviceScaleFactor:1});
  page.on('pageerror',e=>result.errores.push(String(e)));
  page.on('console',m=>{if(m.type()==='error')result.errores.push(m.text())});
  await page.goto(baseUrl,{waitUntil:'load'});
  await page.screenshot({path:path.join(out,`web-${name}.png`),fullPage:true});
  const overflow=await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth);
  if(overflow)result.errores.push(`Desbordamiento horizontal en ${name}`);
  await page.keyboard.press('Tab');
  const skip=await page.locator(':focus').textContent();
  await page.keyboard.press('Enter');
  if(await page.evaluate(()=>location.hash)!=='#contenido')result.errores.push('No funciona salto al contenido');
  const nav=[];
  for(const link of await page.locator('nav a').all()){
   await link.click();nav.push(await page.evaluate(()=>location.hash));
  }
  await page.locator('summary').click();
  if(!await page.locator('details').evaluate(e=>e.open))result.errores.push('Detalles no abre');
  const hrefs=await page.locator('a[href]').evaluateAll(es=>es.map(e=>e.getAttribute('href')).filter(h=>h&&!h.startsWith('#')&&!/^https?:/.test(h)));
  for(const h of new Set(hrefs)){
   if(baseUrl.startsWith('http')){
    const response=await page.request.get(new URL(h,baseUrl).href);
    if(response.status()!==200)result.errores.push(`${response.status()}: ${h}`);
   }else{
    try{await fs.access(path.join(root,h))}catch{result.errores.push(`Archivo ausente: ${h}`)}
   }
  }
  const [download]=await Promise.all([page.waitForEvent('download'),page.locator('a[download][href$=".xlsx"]').first().click()]);
  await download.path();
  await page.goto(new URL('evidencias/propuesta/fuentes.html',baseUrl).href);
  if(await page.locator('h1').textContent()!=='Fuentes y límites de la consulta')result.errores.push('Fuentes no abre');
  await page.goto(pathToFileURL(path.join(root,'index.html')).href);
  if(!await page.locator('h1').isVisible())result.errores.push('No abre por archivo local');
  result.vistas.push({nombre:name,width,height,desbordamiento:overflow,primer_foco:skip,navegacion:nav,enlaces_revisados:new Set(hrefs).size,protocolo:new URL(baseUrl).protocol,descarga_excel:download.suggestedFilename(),apertura_local:true});
  await page.close();
 }
} finally {await browser.close();}
await fs.writeFile(path.join(out,'web.json'),JSON.stringify(result,null,2)+'\n');
console.log(JSON.stringify(result,null,2));if(result.errores.length)process.exit(1);
