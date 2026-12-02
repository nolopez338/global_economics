// Servidor: python -m http.server 8765 --directory <carpeta-del-proyecto>
import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath,pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';
const req=createRequire(import.meta.url);
const {chromium}=req(req.resolve('playwright',process.env.ARTIFACT_RUNTIME_ROOT?{paths:[process.env.ARTIFACT_RUNTIME_ROOT]}:undefined));
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const out=process.env.PROJECT_CHECK_OUT||path.join(root,'assets/verificacion');
const baseUrl=process.env.PROJECT_URL||pathToFileURL(path.join(root,'index.html')).href;
const executablePath=process.env.CHROME_PATH||'C:/Program Files/Google/Chrome/Application/chrome.exe';
const browser=await chromium.launch({headless:true,executablePath});
const result={fecha:'2026-12-02',vistas:[],errores:[]};
await fs.mkdir(out,{recursive:true});
const capturePage=async(page,target)=>{
 const {width,height}=page.viewportSize();
 const total=await page.evaluate(()=>document.documentElement.scrollHeight);
 if(total<16000){await page.screenshot({path:target,fullPage:true});return;}
 // Evita el límite de textura de Chrome en páginas móviles de gran altura.
 const tiles=[];
 for(let y=0;y<total;y+=height){
  await page.evaluate(top=>scrollTo({top,behavior:'instant'}),y);
  tiles.push({y:await page.evaluate(()=>scrollY),data:(await page.screenshot()).toString('base64')});
 }
 await page.evaluate(()=>scrollTo({top:0,behavior:'instant'}));
 const canvasPage=await browser.newPage();
 try{
  const data=await canvasPage.evaluate(async({width,total,tiles})=>{
   const canvas=document.createElement('canvas');canvas.width=width;canvas.height=total;
   const ctx=canvas.getContext('2d');
   for(const tile of tiles){
    const img=new Image();img.src='data:image/png;base64,'+tile.data;await img.decode();ctx.drawImage(img,0,tile.y);
   }
   return canvas.toDataURL('image/png').split(',')[1];
  },{width,total,tiles});
  await fs.writeFile(target,Buffer.from(data,'base64'));
 }finally{await canvasPage.close();}
};
const checkLayout=async(page,name,state)=>{
 const issues=await page.evaluate(()=>{
  const problems=[];
  if(document.documentElement.scrollWidth>innerWidth)problems.push('página más ancha que la ventana');
  for(const e of document.querySelectorAll('.resource,.primary,details,.table-wrap,td,summary')){
   if(!e.getClientRects().length)continue;
   const rect=e.getBoundingClientRect();
   if(rect.left<-.5||rect.right>innerWidth+.5||e.scrollWidth>e.clientWidth+1)problems.push(`${e.tagName}: ${e.textContent.trim().slice(0,65)}`);
  }
  return problems;
 });
 for(const issue of issues)result.errores.push(`Desbordamiento en ${name}, ${state}: ${issue}`);
 return issues.length>0;
};
try {
 for(const [name,width,height] of [['escritorio',1440,1000],['movil',390,844],['movil-estrecho',320,740],['tableta',768,1024]]) {
  console.log(`Revisando ${name}: ${width} × ${height}`);
  const page=await browser.newPage({viewport:{width,height},deviceScaleFactor:1,reducedMotion:'reduce'});
  page.on('pageerror',e=>result.errores.push(String(e)));
  page.on('console',m=>{if(m.type()==='error')result.errores.push(m.text())});
  await page.goto(baseUrl,{waitUntil:'load'});
  const capture=['escritorio','movil'].includes(name);
  if(capture)await page.screenshot({path:path.join(out,`web-${name}-inicio.png`)});
  const overflow=await checkLayout(page,name,'apartados cerrados');
  await page.keyboard.press('Tab');
  const skip=await page.locator(':focus').textContent();
  await page.keyboard.press('Enter');
  if(await page.evaluate(()=>location.hash)!=='#contenido')result.errores.push('No funciona salto al contenido');
  const nav=[];
  for(const link of await page.locator('nav a').all()){
   const expected=await link.getAttribute('href');
   await link.click();const hash=await page.evaluate(()=>location.hash);nav.push(hash);
   if(hash!==expected)result.errores.push(`No funciona navegación ${expected}`);
  }
  const details=await page.locator('details').all();
  for(const detail of details){
   const summary=detail.locator('summary');
   await summary.click();
   if(!await detail.evaluate(e=>e.open))result.errores.push('Un apartado no abre con clic');
   await summary.focus();await page.keyboard.press('Enter');
   if(await detail.evaluate(e=>e.open))result.errores.push('Un apartado no cierra con teclado');
   await page.keyboard.press('Space');
   if(!await detail.evaluate(e=>e.open))result.errores.push('Un apartado no abre con teclado');
  }
  const expandedOverflow=await checkLayout(page,name,'todos los apartados abiertos');
  const textIssues=await page.evaluate(()=>{
   const content=[document.title,document.querySelector('meta[name="description"]').content,document.body.textContent,...[...document.querySelectorAll('[aria-label],[title],[alt]')].flatMap(e=>['aria-label','title','alt'].map(a=>e.getAttribute(a)||''))].join('\n');
   const codes=content.match(/(?<![\p{L}\p{N}_])(?:[RHCIDKVM]\d+(?:[–-]\d+)?|NFC|SIC|ACS|NIST|NXP|PDF|CSV|JSON|HTML|XLSX|E|P|A|N)(?![\p{L}\p{N}_])/gu)||[];
   const ids=[...document.querySelectorAll('[id]')].map(e=>e.id);
   const brokenRefs=[...document.querySelectorAll('[aria-labelledby],a[href^="#"]')].flatMap(e=>{
    const refs=e.hasAttribute('aria-labelledby')?e.getAttribute('aria-labelledby').split(/\s+/):[e.getAttribute('href').slice(1)];
    return refs.filter(id=>!document.getElementById(id));
   });
   return {codigos:codes,ids_repetidos:ids.filter((id,i)=>ids.indexOf(id)!==i),referencias_rotas:brokenRefs};
  });
  if(Object.values(textIssues).some(a=>a.length))result.errores.push(`${name}: ${JSON.stringify(textIssues)}`);
  if(capture){
   await page.evaluate(()=>scrollTo(0,0));
   await capturePage(page,path.join(out,`web-${name}.png`));
  }
  const hrefs=await page.locator('a[href]').evaluateAll(es=>es.map(e=>e.getAttribute('href')).filter(h=>h&&!h.startsWith('#')&&!/^https?:/.test(h)));
  for(const h of new Set(hrefs)){
   if(baseUrl.startsWith('http')){
    const response=await page.request.get(new URL(h,baseUrl).href,{timeout:5000});
    if(response.status()!==200)result.errores.push(`${response.status()}: ${h}`);
   }else{
    try{await fs.access(path.join(root,h))}catch{result.errores.push(`Archivo ausente: ${h}`)}
   }
  }
  // Comprueba la descarga y el contenido guardado de cada enlace de descarga.
  const downloads=[];
  for(const link of await page.locator('a[download]').all()){
   const href=await link.getAttribute('href');
   // Al abrir por file:, Chrome puede mostrar archivos de texto en otra vista.
   // La descarga forzada de esos formatos se comprueba al servir por HTTP.
   if(baseUrl.startsWith('file:')&&!href.endsWith('.xlsx'))continue;
   const [download]=await Promise.all([page.waitForEvent('download'),link.click()]);
   const saved=await download.path();
   if(await download.failure()||!saved)result.errores.push(`Falló descarga: ${href}`);
   else if(!(await fs.readFile(saved)).equals(await fs.readFile(path.join(root,href))))result.errores.push(`Contenido de descarga distinto: ${href}`);
   downloads.push(download.suggestedFilename());
  }
  await page.goto(new URL('evidencias/propuesta/fuentes.html',baseUrl).href);
  if(await page.locator('h1').textContent()!=='Fuentes y límites de la consulta')result.errores.push('Fuentes no abre');
  await page.getByRole('link',{name:'Regresar a Asistencia Ágil'}).click();
  if(!await page.locator('#contenido').isVisible())result.errores.push('No funciona regreso de fuentes');
  await page.goto(pathToFileURL(path.join(root,'index.html')).href);
  if(!await page.locator('h1').isVisible())result.errores.push('No abre por archivo local');
  result.vistas.push({nombre:name,width,height,desbordamiento:overflow,desbordamiento_apartados_abiertos:expandedOverflow,primer_foco:skip,navegacion:nav,apartados_comprobados:details.length,apertura_y_cierre_por_teclado:true,enlaces_revisados:new Set(hrefs).size,protocolo:new URL(baseUrl).protocol,descargas_comprobadas:downloads.length,contenido_descargas_coincidente:true,textos_y_referencias:textIssues,apertura_local:true});
  await page.close();
 }
} finally {await browser.close();}
await fs.writeFile(path.join(out,'web.json'),JSON.stringify(result,null,2)+'\n');
console.log(JSON.stringify(result,null,2));if(result.errores.length)process.exit(1);
