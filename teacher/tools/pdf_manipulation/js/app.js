import * as pdfjs from '../vendor/pdfjs-dist/build/pdf.mjs';
import {LIMITS, ranges, groupsFor, sniff, safeName} from './core.js';
pdfjs.GlobalWorkerOptions.workerSrc = new URL('../vendor/pdfjs-dist/build/pdf.worker.mjs',import.meta.url).href;
const $ = id => document.getElementById(id);
const tools = [
 ['merge','Merge PDF','Merge','Combine handouts in the order you choose.','⇉'],
 ['ranges','Split by ranges','Split','Divide a PDF into custom page ranges.','↦'],
 ['every','Split every N pages','Split','Make evenly sized packs, including the last group.','⋮'],
 ['extract','Extract pages','Split','Save just the pages you need in one PDF.','↗'],
 ['each','Export each page','Split','Give every page its own PDF file.','▤'],
 ['images','JPG / PNG to PDF','Convert to PDF','Turn photos and images into a classroom PDF.','▧'],
 ['word','Word to PDF','Convert to PDF','Convert a DOCX document with a local engine.','W',true],
 ['powerpoint','PowerPoint to PDF','Convert to PDF','Convert a PPTX presentation to PDF.','P',true],
 ['excel','Excel to PDF','Convert to PDF','Convert an XLSX workbook to printable pages.','X',true],
 ['html','HTML to PDF','Convert to PDF','Convert a self-contained HTML file.','⌘',true],
 ['render','PDF to JPG / PNG','Convert from PDF','Render full pages as shareable images.','▧'],
 ['to-word','PDF to Word','Convert from PDF','Editable document conversion needs a suitable engine.','W',true],
 ['to-powerpoint','PDF to PowerPoint','Convert from PDF','Editable slide reconstruction is unavailable.','P',true],
 ['to-excel','PDF to Excel','Convert from PDF','Reliable table reconstruction is unavailable.','X',true],
 ['pdfa','PDF to PDF/A','Convert from PDF','Archival conversion requires a validated profile.','A',true]
].map(([id,title,category,description,icon,server=false])=>({id,title,category,description,icon,server}));
let active=null, files=[], results=[], urls=[], busy=false, loading=false, epoch=0, worker=null, renderTask=null, serverAbort=null, selected=new Set(), previewLimit=80, capabilities=[], filter='All', lastCard=null;
const api = new URL('../api/',import.meta.url);
function node(tag,text,cls){const n=document.createElement(tag);if(text!==undefined)n.textContent=text;if(cls)n.className=cls;return n;}
function status(s){$('status').textContent=s;}
function error(e){$('error').textContent=e.message||String(e);$('error').hidden=false;}
function clearError(){$('error').hidden=true;}
function clearResults(){urls.forEach(u=>URL.revokeObjectURL(u));urls=[];results=[];$('downloads').replaceChildren();$('results').hidden=true;}
function available(t){return !t.server||capabilities.includes(t.id);}
async function detect(){
  try {const r=await fetch(new URL('capabilities',api),{signal:AbortSignal.timeout(2500),cache:'no-store'});if(!r.ok)throw Error();const data=await r.json();capabilities=Array.isArray(data.tools)?data.tools.filter(x=>['word','powerpoint','excel','html'].includes(x)):[];}catch{capabilities=[];}
  $('engine-status').textContent=capabilities.length?'Local conversion engine connected':'Browser tools ready · Optional engine offline';
  $('engine-detail').textContent=`Engine endpoint: ${api.href}. Files are sent here only after you explicitly start a server conversion. No external conversion service is used.`;
  drawCards();
}
function drawCards(){
  $('tools').replaceChildren();
  tools.filter(t=>filter==='All'||filter===t.category).forEach(t=>{
    const b=node('button',undefined,'tool-card'+(!available(t)?' unavailable':''));b.type='button';b.dataset.tool=t.id;b.dataset.category=t.category;
    b.dataset.buttonIcon='pdf';
    const label=node('span',undefined,'button-label');
    label.append(node('strong',t.title),node('span',t.description,'tool-summary'),node('span',!t.server?'On your device':available(t)?'Local server':'Unavailable. Engine required.','tool-availability'));
    b.append(label);
    b.onclick=()=>{lastCard=t.id;choose(t);};$('tools').append(b);
  });
}
for(const f of ['All','Merge','Split','Convert to PDF','Convert from PDF']){const b=node('button',f);b.setAttribute('aria-pressed',f===filter);b.onclick=()=>{filter=f;[...$('filters').children].forEach(x=>x.setAttribute('aria-pressed',x===b));drawCards();};$('filters').append(b);}
function label(text,id,type='text',value=''){const l=node('label',text);const input=node('input');input.id=id;input.type=type;input.value=value;l.append(input);$('options').append(l);return input;}
function select(text,id,opts){const l=node('label',text), s=node('select');s.id=id;opts.forEach(([v,t])=>{const o=node('option',t);o.value=v;s.append(o);});l.append(s);$('options').append(l);return s;}
function isSplit(){return active?.category==='Split';}
function splitUploadState(loaded,animate=true){
  const area=$('upload-area'), restart=$('split-restart');
  const wasLoaded=area.classList.contains('split-loaded');
  const height=area.getBoundingClientRect().height;
  area.getAnimations().forEach(a=>a.cancel());
  for(const el of [restart,$('upload-controls')])el.getAnimations().forEach(a=>a.cancel());
  area.classList.toggle('split-upload',isSplit());
  area.classList.toggle('split-loaded',loaded);
  $('upload-controls').hidden=loaded;restart.hidden=!loaded;
  $('reset').hidden=isSplit();
  if(wasLoaded===loaded||!animate||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  const timing={duration:200,easing:'ease-out'};
  area.animate([{height:`${height}px`},{height:`${area.getBoundingClientRect().height}px`}],timing);
  (loaded?restart:$('upload-controls')).animate([{opacity:0,transform:'translateY(6px)'},{opacity:1,transform:'translateY(0)'}],timing);
}
function reset(){epoch++;worker?.terminate();worker=null;renderTask?.cancel();serverAbort?.abort();files.forEach(f=>{f.task?.destroy();if(f.preview)URL.revokeObjectURL(f.preview);});files=[];selected.clear();previewLimit=80;loading=false;busy=false;clearResults();clearError();$('file-list').replaceChildren();$('thumbnails').replaceChildren();$('page-section').hidden=true;$('file-input').value='';$('progress').hidden=true;status('Choose files to get started.');lock(false);}
function choose(t,animateUpload=false){reset();active=t;$('catalog').hidden=true;document.querySelector('.intro').hidden=true;$('workspace').hidden=false;$('workspace-title').textContent=t.title;$('workspace-category').textContent=t.category;$('workspace-description').textContent=t.description;$('processing-badge').textContent=t.server?'Optional local server':'Files stay on your device';$('options').replaceChildren();
  splitUploadState(false,animateUpload);
  const isMulti=['merge','images'].includes(t.id);$('file-input').multiple=isMulti;
  $('file-input').accept=t.id==='images'?'image/jpeg,image/png':t.server?({word:'.docx',powerpoint:'.pptx',excel:'.xlsx',html:'.html,.htm'}[t.id]||'.pdf'):'application/pdf';
  $('upload-title').textContent=isMulti?'Add your files':'Add your file';$('upload-help').textContent=t.id==='images'?'JPG and PNG images':t.server?({word:'DOCX document',powerpoint:'PPTX presentation',excel:'XLSX workbook',html:'Self-contained HTML; scripts and remote resources are not supported.'}[t.id]||'PDF document'):'PDF documents';
  label('Output filename','output-name','text',t.id==='merge'?'merged-handouts':t.id==='images'?'classroom-images':'classroom-pages');
  if(['ranges','extract','render'].includes(t.id)){
    if(t.id==='render')select('Pages','page-mode',[['all','All pages'],['selected','Selected ranges']]);
    const r=label('Page ranges','ranges','text','');r.placeholder='1-3, 5, 8-10';r.setAttribute('aria-describedby','range-help');const help=node('p','Entered order is preserved. Duplicate and overlapping pages are rejected.','small');help.id='range-help';$('options').append(help);
    if(t.id==='ranges')select('Package selected ranges','separate',[['yes','Separate PDF for each range'],['no','One combined PDF']]);
    r.oninput=()=>{clearResults();syncSelection();};
    if($('page-mode'))$('page-mode').onchange=()=>{clearResults();syncSelection();};
  }
  if(t.id==='every'){const n=label('Pages per PDF','every','number','2');n.min=1;n.max=500;}
  if(t.id==='images'){
    select('Page size','size',[['a4','A4'],['letter','Letter'],['image','Image size (96 pixels per inch)']]);select('Orientation','orientation',[['portrait','Portrait'],['landscape','Landscape']]);select('Margins','margin',[['10','10 mm'],['0','No margin'],['20','20 mm']]);select('Image placement','fit',[['fit','Fit entire image'],['fill','Fill page (crops image)']]);
    $('size').onchange=()=>{const v=$('size').value==='image';for(const id of ['orientation','margin','fit'])$(id).disabled=v;};
  }
  if(t.id==='render'){select('Image format','format',[['png','PNG (lossless)'],['jpeg','JPG (smaller files)']]);select('Resolution','dpi',[['96','Screen · 96 DPI'],['150','Standard · 150 DPI'],['300','Print · 300 DPI']]);const q=label('JPG quality (50–100)','quality','number','90');q.min=50;q.max=100;$('format').onchange=()=>q.disabled=$('format').value!=='jpeg';q.disabled=true;}
  $('limitations').textContent=t.id==='images'?'Aspect ratio is preserved. Fill crops to the printable area. PNG transparency is kept; EXIF orientation is applied. Image-sized pages use 96 pixels per inch and no margins.':t.id==='render'?'Renders full PDF pages, including annotations. This does not extract original embedded images. PNG is lossless; JPG quality affects file size and detail.':t.server?'Fonts, equations, tables, print areas, and complex layouts may change. Check the converted document before sharing.':'Page size, orientation, and vector content are retained. Forms, bookmarks, attachments, accessibility tags, and signatures may not survive copying. Outputs do not preserve digital signature validity.';
  $('server-notice').hidden=!t.server;$('server-notice').textContent=available(t)?`Clicking Convert and upload sends this file to ${api.origin}${api.pathname}. Jobs are isolated and deleted after processing. No remote URL fetching.`:t.id==='pdfa'?'Unavailable: no PDF/A conversion and veraPDF validation engine is configured. Ordinary PDFs will never be labeled PDF/A.':t.id.startsWith('to-')?'Unavailable: no reliable editable reconstruction engine is included. Page screenshots are not editable Office documents.':'Unavailable until the optional isolated LibreOffice server is running. See Help for installation.';
  $('dropzone').hidden=!available(t);$('run').textContent=t.id==='render'?'Render pages to images':t.server?'Convert and upload':'Create PDF';lock(false);$('workspace-title').focus({preventScroll:animateUpload});
}
function lock(on){busy=on;for(const el of document.querySelectorAll('#options input,#options select,#file-list button,#thumbnails button,#back,#reset,#file-input,#more-pages'))el.disabled=on||loading;for(const b of $('thumbnails').children)b.disabled=on||loading||!$('ranges');for(const [i,li]of [...$('file-list').children].entries())for(const b of li.querySelectorAll('[data-direction]'))b.disabled=on||loading||i+(+b.dataset.direction)<0||i+(+b.dataset.direction)>=files.length;$('run').disabled=on||loading||!files.length||!available(active||{});$('cancel').hidden=!on; if(!on&&active?.id==='images'&&$('size'))$('size').onchange();if(!on&&active?.id==='render'&&$('format'))$('format').onchange();}
function count(){return files.reduce((n,f)=>n+(f.pages||1),0);}
async function addFiles(list){
  if(isSplit()&&files.length)return;
  if(busy||loading||!active||!available(active))return;loading=true;lock(false);clearError();clearResults();const token=epoch;
  try {
    if(!['merge','images'].includes(active.id)&&files.length)throw Error('Start over before choosing a replacement file.');
    if(!['merge','images'].includes(active.id)&&list.length!==1)throw Error('Choose one document for this tool.');
    for(const file of list){
      if(epoch!==token)return;
      if(file.size>LIMITS.file||files.reduce((s,f)=>s+f.file.size,0)+file.size>LIMITS.total)throw Error('File limit exceeded: use files under 50 MB each and 150 MB in total.');
      if(files.length>=LIMITS.images)throw Error('Use no more than 100 files per job.');
      status(`Reading ${file.name}…`);const bytes=new Uint8Array(await file.arrayBuffer());let item={file,bytes};
      if(active.id==='images'){
        if(!['jpeg','png'].includes(sniff(bytes)))throw Error(`${file.name}: choose a genuine JPG or PNG image.`);
        const bitmap=await createImageBitmap(file,{imageOrientation:'from-image'});
        try{if(bitmap.width*bitmap.height>LIMITS.pixels)throw Error('Image exceeds 24 megapixels. Resize it before adding it.');if(files.reduce((n,f)=>n+f.width*f.height,0)+bitmap.width*bitmap.height>150_000_000)throw Error('This image job exceeds 150 megapixels in total. Use fewer or smaller images.');item.width=bitmap.width;item.height=bitmap.height;
          const canvas=document.createElement('canvas');canvas.width=bitmap.width;canvas.height=bitmap.height;canvas.getContext('2d').drawImage(bitmap,0,0);const blob=await new Promise(r=>canvas.toBlob(r,'image/png'));canvas.width=canvas.height=0;if(!blob)throw Error('Image decoding failed.');item.bytes=new Uint8Array(await blob.arrayBuffer());item.preview=URL.createObjectURL(blob);
        }finally{bitmap.close();}
      }else if(!active.server){
        if(sniff(bytes)!=='pdf')throw Error(`${file.name}: this is not a PDF. Export it as PDF first.`);
        const task=pdfjs.getDocument({data:bytes.slice(),cMapUrl:new URL('../vendor/pdfjs-dist/cmaps/',import.meta.url).href,cMapPacked:true,standardFontDataUrl:new URL('../vendor/pdfjs-dist/standard_fonts/',import.meta.url).href,wasmUrl:new URL('../vendor/pdfjs-dist/wasm/',import.meta.url).href,iccUrl:new URL('../vendor/pdfjs-dist/iccs/',import.meta.url).href,isEvalSupported:false});
        task.onPassword=()=>task.destroy();
        try{item.doc=await task.promise;item.task=task;}catch(e){await task.destroy();throw Error(/password|destroyed/i.test(e.message)?'Encrypted PDFs are not supported. Use an unencrypted copy.':'Cannot read this PDF. It may be corrupt or password protected. Export a fresh, unencrypted copy.');}
        if(await item.doc.getPermissions()!==null){await item.task.destroy();throw Error('Encrypted PDFs are not supported. Use an unencrypted copy.');}item.pages=item.doc.numPages;if(count()+item.pages>LIMITS.pages){await item.task.destroy();throw Error('This job exceeds 500 PDF pages. Use smaller documents.');}
      }else{
        const ext={word:'docx',powerpoint:'pptx',excel:'xlsx',html:'html'}[active.id];
        if(ext==='html'){if(!/<!doctype\s+html|<html[\s>]/i.test(new TextDecoder().decode(bytes.slice(0,4096))))throw Error('Choose a complete HTML document.');}
        else if(bytes[0]!==80||bytes[1]!==75||!file.name.toLowerCase().endsWith('.'+ext))throw Error(`Choose an authentic .${ext} document. The server also validates its contents.`);
      }
      if(epoch!==token){item.task?.destroy();if(item.preview)URL.revokeObjectURL(item.preview);return;}files.push(item);drawFiles();
    }
    status(`${files.length} file${files.length===1?'':'s'} ready${active.server?'':` · ${count()} ${active.id==='images'?'images':'pages'}`}.`);
    if(files[0]?.doc&&active.id!=='merge'){if($('ranges')&&!$('ranges').value)$('ranges').value=`1-${files[0].pages}`;syncSelection();await previews(token);}
  }catch(e){error(e);}finally{if(epoch===token){loading=false;lock(false);$('file-input').value='';if(isSplit()&&files.length){const focusUpload=$('dropzone').contains(document.activeElement);splitUploadState(true);if(focusUpload)$('split-restart').focus({preventScroll:true});}}}
}
function move(i,j){if(j<0||j>=files.length)return;const [f]=files.splice(i,1);files.splice(j,0,f);clearResults();drawFiles();status(`Moved ${f.file.name} to position ${j+1}.`);$('file-list').children[j].querySelector('button').focus();}
function drawFiles(){
  $('file-list').replaceChildren();files.forEach((f,i)=>{
    const li=node('li',undefined,'file-row');li.draggable=['merge','images'].includes(active.id)&&!busy;li.ondragstart=e=>{e.dataTransfer.setData('text/x-pdf-order',String(i));};li.ondragover=e=>e.preventDefault();li.ondrop=e=>{e.preventDefault();e.stopPropagation();const from=e.dataTransfer.getData('text/x-pdf-order');if(from!==''&&!busy&&!loading)move(+from,i);};
    if(f.preview){const img=node('img');img.src=f.preview;img.alt='';li.append(img);}const info=node('div',undefined,'file-info');info.append(node('strong',`${i+1}. ${f.file.name}`),node('span',`${(f.file.size/1024/1024).toFixed(2)} MB${f.pages?` · ${f.pages} pages`:f.width?` · ${f.width} × ${f.height} px`:''}`));li.append(info);
    if(isSplit()){$('file-list').append(li);return;}
    const controls=node('div',undefined,'file-controls');if(['merge','images'].includes(active.id)){for(const [text,delta]of [['↑',-1],['↓',1]]){const b=node('button',text);b.setAttribute('aria-label',`Move ${f.file.name} ${delta<0?'up':'down'}`);b.dataset.direction=delta;b.disabled=i+delta<0||i+delta>=files.length;b.onclick=()=>move(i,i+delta);controls.append(b);}}
    const remove=node('button','Remove');remove.setAttribute('aria-label',`Remove ${f.file.name}`);remove.onclick=()=>{epoch++;f.task?.destroy();if(f.preview)URL.revokeObjectURL(f.preview);files.splice(i,1);clearResults();drawFiles();$('thumbnails').replaceChildren();$('page-section').hidden=true;lock(false);$('file-input').focus();};controls.append(remove);li.append(controls);$('file-list').append(li);
  });
}
function syncSelection(){if(!files[0]?.doc)return;try{selected=new Set(active.id==='render'&&$('page-mode').value==='all'?Array.from({length:files[0].pages},(_,i)=>i):$('ranges')?ranges($('ranges').value,files[0].pages).flat():Array.from({length:files[0].pages},(_,i)=>i));if($('ranges'))$('ranges').removeAttribute('aria-invalid');clearError();}catch(e){selected=new Set();$('ranges')?.setAttribute('aria-invalid','true');error(e);}for(const b of $('thumbnails').children){const yes=selected.has(+b.dataset.page);b.setAttribute('aria-pressed',yes);b.querySelector('span').textContent=(yes?'✓ ':'')+'Page '+(+b.dataset.page+1);}}
async function previews(token){
  $('page-section').hidden=false;const doc=files[0].doc;const start=$('thumbnails').children.length, end=Math.min(doc.numPages,previewLimit);$('preview-note').textContent=`${end} of ${doc.numPages} pages`;
  for(let i=start;i<end;i++){if(epoch!==token)return;const p=await doc.getPage(i+1), base=p.getViewport({scale:1}), viewport=p.getViewport({scale:110/Math.max(base.width,base.height)}), c=document.createElement('canvas');c.width=Math.ceil(viewport.width);c.height=Math.ceil(viewport.height);
    try{await p.render({canvasContext:c.getContext('2d'),viewport}).promise;if(epoch!==token)return;const b=node('button',undefined,'page-thumb');b.dataset.page=i;b.setAttribute('aria-label',`Page ${i+1}`);b.setAttribute('aria-pressed',selected.has(i));const img=node('img');img.alt='';img.src=c.toDataURL();b.append(img,node('span',`${selected.has(i)?'✓ ':''}Page ${i+1}`));b.disabled=!$('ranges');b.onclick=()=>{if(busy)return;if(active.id==='render')$('page-mode').value='selected';selected.has(i)?selected.delete(i):selected.add(i);$('ranges').value=[...selected].sort((a,b)=>a-b).map(n=>n+1).join(', ');clearResults();syncSelection();};$('thumbnails').append(b);}finally{c.width=c.height=0;p.cleanup();}
  }
  $('more-pages').hidden=end===doc.numPages;
}
function progress(p){$('progress').value=p;status(`Processing… ${Math.round(p*100)}%`);}
function pdfJob(kind,groups,options){return new Promise((resolve,reject)=>{worker=new Worker(new URL('pdf-worker.js',import.meta.url),{type:'module'});worker.onerror=()=>reject(Error('PDF worker failed. Check local vendor files and serve over HTTP.'));worker.onmessage=({data})=>{if(data.error)reject(Error(data.error));else if(data.results)resolve(data.results);else progress(data.progress);};worker.postMessage({kind,files:files.map(f=>({bytes:f.bytes,width:f.width,height:f.height})),groups,options});});}
async function run(){
  if(busy||loading)return;clearError();clearResults();const token=++epoch;lock(true);$('progress').hidden=false;progress(0);
  try{
    const id=active.id, base=safeName($('output-name').value);let out=[];
    if(id==='render'){
      const doc=files[0].doc, pages=$('page-mode').value==='all'?Array.from({length:doc.numPages},(_,i)=>i):ranges($('ranges').value,doc.numPages).flat(), dpi=+$('dpi').value, type=$('format').value, q=+$('quality').value;
      if(type==='jpeg'&&(!Number.isFinite(q)||q<50||q>100))throw Error('JPG quality must be between 50 and 100.');
      let totalPixels=0;for(const n of pages){const p=await doc.getPage(n+1),v=p.getViewport({scale:dpi/72});if(Math.ceil(v.width)*Math.ceil(v.height)>LIMITS.pixels)throw Error(`Page ${n+1} exceeds 24 megapixels at this resolution. Choose a lower DPI.`);totalPixels+=Math.ceil(v.width)*Math.ceil(v.height);p.cleanup();}if(totalPixels>150_000_000)throw Error('This export exceeds 150 megapixels in total. Select fewer pages or choose a lower DPI.');
      for(let i=0;i<pages.length;i++){
        if(epoch!==token)return;const p=await doc.getPage(pages[i]+1),v=p.getViewport({scale:dpi/72}),c=document.createElement('canvas');c.width=Math.ceil(v.width);c.height=Math.ceil(v.height);
        try{renderTask=p.render({canvasContext:c.getContext('2d'),viewport:v,background:'rgb(255,255,255)'});await renderTask.promise;const blob=await new Promise(r=>c.toBlob(r,'image/'+type,q/100));if(!blob)throw Error('Image rendering failed. Try a lower resolution.');out.push({name:`${base}-page-${String(pages[i]+1).padStart(3,'0')}.${type==='jpeg'?'jpg':'png'}`,blob});progress((i+1)/pages.length);}finally{c.width=c.height=0;p.cleanup();renderTask=null;}
      }
    }else if(active.server){
      serverAbort=new AbortController();status('Uploading to your configured local engine. Conversion may take up to 90 seconds.');$('progress').removeAttribute('value');const r=await fetch(new URL('convert/'+id,api),{method:'POST',headers:{'Content-Type':'application/octet-stream','X-Toolkit-Request':'1'},body:files[0].bytes,signal:serverAbort.signal});if(!r.ok)throw Error((await r.json()).error||'Conversion failed.');const blob=await r.blob();if(sniff(new Uint8Array(await blob.slice(0,5).arrayBuffer()))!=='pdf')throw Error('The engine did not return a PDF.');out=[{name:base+'.pdf',blob}];
    }else{
      const groups=['merge','images'].includes(id)?null:groupsFor(id,files[0].pages,$('ranges')?.value||'',+$('every')?.value,$('separate')?.value==='yes');
      const data=await pdfJob(id==='merge'?'merge':id==='images'?'images':'split',groups,id==='images'?{size:$('size').value,orientation:$('orientation').value,margin:+$('margin').value,fit:$('size').value==='image'?'fit':$('fit').value}:{});
      out=data.map((bytes,i)=>({name:base+(data.length>1?`-${String(i+1).padStart(3,'0')}`:'')+'.pdf',blob:new Blob([bytes],{type:'application/pdf'})}));
    }
    if(epoch!==token)return;results=out;await downloads(token,base);if(epoch!==token)return;status(`Done. ${out.length} file${out.length===1?' is':'s are'} ready to download.`);$('progress').value=1;$('results').hidden=false;$('results-title').focus();
  }catch(e){if(epoch===token){error(e);status('No output was saved. Review the message and try again.');}}finally{if(epoch===token){worker?.terminate();worker=null;lock(false);}}
}
function zip(files){return new Promise((resolve,reject)=>window.fflate.zip(files,{level:0},(err,data)=>err?reject(err):resolve(data)));}
async function downloads(token,base){
  if(results.length>1){status('Packaging ZIP download…');const entries={};for(const r of results)entries[r.name]=new Uint8Array(await r.blob.arrayBuffer());const data=await zip(entries);if(epoch!==token)return;addDownload(base+'.zip',new Blob([data],{type:'application/zip'}),'Download all as ZIP');}
  results.forEach(r=>addDownload(r.name,r.blob));
}
function addDownload(name,blob,text='Download'){const url=URL.createObjectURL(blob);urls.push(url);const row=node('div',undefined,'download'),a=node('a',text,'button');a.href=url;a.download=name;if(window.LinkButtons?.documentType(name)){a.classList.add('link-button');a.dataset.linkCategory=window.LinkButtons.documentType(name);window.LinkButtons.enhance(a,location.href);}row.append(node('span',`${name} · ${(blob.size/1024).toFixed(1)} KB`),a);$('downloads').append(row);}
$('file-input').onchange=e=>addFiles([...e.target.files]);$('dropzone').ondragover=e=>{e.preventDefault();$('dropzone').classList.add('dragover');};$('dropzone').ondragleave=()=>$('dropzone').classList.remove('dragover');$('dropzone').ondrop=e=>{e.preventDefault();$('dropzone').classList.remove('dragover');addFiles([...e.dataTransfer.files]);};window.addEventListener('dragover',e=>e.preventDefault());window.addEventListener('drop',e=>e.preventDefault());
$('run').onclick=run;$('options').onsubmit=e=>{e.preventDefault();run();};for(const event of ['input','change'])$('options').addEventListener(event,()=>{if(!busy)clearResults();});
$('split-restart').onclick=()=>{choose(active,true);$('preview-note').textContent='';$('more-pages').hidden=true;$('progress').value=0;$('error').textContent='';$('file-input').focus({preventScroll:true});};
$('cancel').onclick=()=>{epoch++;worker?.terminate();worker=null;renderTask?.cancel();serverAbort?.abort();clearResults();lock(false);status(active.server?'Upload cancelled. A running server job will stop at its timeout and clean up.':'Processing cancelled. Your source files are ready for another attempt.');$('progress').hidden=true;};
$('reset').onclick=()=>{const t=active;choose(t);$('file-input').focus();};$('back').onclick=()=>{reset();$('workspace').hidden=true;$('catalog').hidden=false;document.querySelector('.intro').hidden=false;document.querySelector(`[data-tool="${lastCard}"]`)?.focus();};$('more-pages').onclick=async()=>{loading=true;lock(false);previewLimit+=80;try{await previews(epoch);}catch(e){error(e);}finally{loading=false;lock(false);}};$('check-engine').onclick=detect;
window.addEventListener('beforeunload',()=>{files.forEach(f=>f.task?.destroy());urls.forEach(URL.revokeObjectURL);});
window.toolkitReady=true;drawCards();detect();
