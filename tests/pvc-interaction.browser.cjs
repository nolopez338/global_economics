// Real pointer/keyboard regression checks. Run: node tests/pvc-interaction.browser.cjs
// Requires Playwright and installed Chrome; no production test hooks or fixture files.
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path'),http=require('node:http');
const {chromium}=require('playwright');
const root=path.resolve(__dirname,'..'),out=path.join(root,'tmp/pvc-interaction');
fs.mkdirSync(out,{recursive:true});
const hook=`
const screen=p=>{const r=canvas.getBoundingClientRect(),v=p.clone().project(camera);return {x:r.left+(v.x+1)*r.width/2,y:r.top+(1-v.y)*r.height/2};};
window.qa={
 tick:()=>orbit.update(),
 state:()=>({data:model.data(),selected:[...selected],joint:selectedJoint,ports:clone(pickedPorts),mode,activeGizmo,jointOverlaysVisible,overlayCount:overlays.children.length,gizmoVisible:gizmo.getHelper().visible,gizmoEnabled:gizmo.enabled,dragging:gizmo.dragging,owner:pointerGesture?.owner??null,gestureId:pointerGesture?.id,marquee:!$('#marquee-box').hidden,orbit:orbit.enabled,orbitState:orbit.state,orbitPointers:orbit._pointers.length,transaction:!!transaction,placement:!!placement,placementConnection:!!placement?.connection,undo:undo.length,camera:camera.position.toArray(),target:orbit.target.toArray(),q:camera.quaternion.toArray(),candidate:!!candidate}),
 seed:()=>{cancelInteraction();cancelPlacement();model=new Design();const a=model.add('tube',[0,60,0]);a.id='a';const c=model.add('coupling',[225,60,0]);c.id='c';model.connect({id:'a',port:1},{id:'c',port:0},false);const b=model.add('tube',[0,60,-450]);b.id='b';selected.clear();selectedJoint=null;pickedPorts=[];undo=[];redo=[];setMode('move');orbit.enableDamping=false;orbit.update();orbit.enableDamping=true;camera.position.set(1000,850,1100);orbit.target.set(0,80,0);orbit.update();frame();exported=JSON.stringify(model.data());},
 piece:id=>{scene.updateMatrixWorld(true);const p=screen(vec(model.get(id).p));for(let d=0;d<120;d+=2)for(const [x,y] of [[d,0],[-d,0],[0,d],[0,-d]]){const e={clientX:p.x+x,clientY:p.y+y};if(gizmo.enabled)gizmo.pointerHover(gizmoPointer(e));if(hitPiece(e)===id&&!hitOverlay(e)&&!(gizmo.enabled&&gizmo.axis))return {x:e.clientX,y:e.clientY};}throw Error('No piece hit '+id);},
 marker:kind=>{scene.updateMatrixWorld(true);const m=overlays.children.find(m=>kind==='joint'?m.userData.joint:m.userData.endpoint);if(!m)throw Error('No marker '+kind);return {...screen(m.position),data:clone(m.userData)};},
 handle:axis=>{scene.updateMatrixWorld(true);const p=screen(pivot.position);for(let dy=-110;dy<=110;dy+=3)for(let dx=-110;dx<=110;dx+=3){const e={clientX:p.x+dx,clientY:p.y+dy};gizmo.pointerHover(gizmoPointer(e));if(gizmo.axis===axis)return {x:e.clientX,y:e.clientY};}throw Error('No gizmo handle '+axis);},
 empty:()=>{const r=canvas.getBoundingClientRect();for(const [x,y] of [[30,80],[r.width-40,r.height-60],[35,r.height-65]]){const e={clientX:r.left+x,clientY:r.top+y};if(!hitPiece(e)&&!hitOverlay(e))return {x:e.clientX,y:e.clientY};}throw Error('No empty space');},
 endpoint:([id,index])=>screen(port(model.get(id),index).position),
 blocked:()=>{for(const p of model.pieces)if(p.type==='tube'&&model.lengthPlan(p.id).locked){try{return qa.piece(p.id);}catch{}}throw Error('No visible locked tube');},
 rect:()=>{const r=canvas.getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height};}
};`;
const server=http.createServer((req,res)=>{
  try{
    const file=path.resolve(root,'.'+new URL(req.url,'http://localhost').pathname);
    if(!file.startsWith(root+path.sep))throw Error('Outside repository');
    let body=fs.readFileSync(file);
    if(file===path.join(root,'assets/js/pvc-app.mjs'))body=Buffer.from(body.toString()+hook);
    res.setHeader('Content-Type',({'.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.css':'text/css','.svg':'image/svg+xml'})[path.extname(file)]||'application/octet-stream');
    res.end(body);
  }catch{res.writeHead(404).end();}
});
let browser,page;
const state=()=>page.evaluate(()=>qa.state());
const point=(kind,arg)=>page.evaluate(([kind,arg])=>qa[kind](arg),[kind,arg]);
const key=k=>page.keyboard.press(k);
const settle=async()=>{await page.evaluate(()=>{for(let i=0;i<180;i++)qa.tick();});await page.waitForTimeout(80);};
const data=s=>JSON.stringify(s.data);
const distance=(a,b)=>Math.hypot(...a.map((n,i)=>n-b[i]));
async function click(p,shift=false){if(shift)await page.keyboard.down('Shift');await page.mouse.click(p.x,p.y);if(shift)await page.keyboard.up('Shift');}
async function drag(p,dx,dy,button='left',release=true){await page.mouse.move(p.x,p.y);await page.mouse.down({button});await page.mouse.move(p.x+dx,p.y+dy,{steps:8});if(release)await page.mouse.up({button});}
async function mode(name){await page.locator(`[data-mode-button="${name}"]`).click();await page.locator('#workspace canvas').focus();}
async function seed(){await page.evaluate(()=>qa.seed());await settle();}
async function idle(){const s=await state();assert.equal(s.owner,null);assert.equal(s.dragging,false);assert.equal(s.marquee,false);assert.equal(s.transaction,false);assert.equal(s.orbit,true);assert.equal(s.orbitPointers,0);assert.equal(s.orbitState,-1);}
async function check(name,fn){await fn();console.log('PASS '+name);}
(async()=>{
  await new Promise(r=>server.listen(0,'127.0.0.1',r));
  browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-webgl','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  const context=await browser.newContext({viewport:{width:1440,height:1000},acceptDownloads:true});
  page=await context.newPage();const errors=[];page.on('pageerror',e=>errors.push(e.message));page.on('dialog',d=>d.accept());
  await page.goto(`http://127.0.0.1:${server.address().port}/general_fundamentals/pvc_design.html`);
  await page.waitForFunction(()=>!!window.qa);
  await check('Startup and toolbar',async()=>{
    assert.deepEqual(await page.locator('[data-mode-button]').allTextContents(),['✥ Move','◉ Interact']);
    assert.equal(await page.locator('[aria-pressed="true"][data-mode-button]').getAttribute('data-mode-button'),'move');
    const s=await state();assert.equal(s.mode,'move');assert.equal(s.activeGizmo,null);assert.equal(s.gizmoVisible,false);assert.equal(s.gizmoEnabled,false);
    await key('t');await key('R');assert.equal((await state()).activeGizmo,null);
    await page.screenshot({path:path.join(out,'startup.png')});
  });
  await seed();
  await check('Move clicks, threshold, Shift toggles and double-click',async()=>{
    const a=await point('piece','a'),before=await state();await click(a);
    let s=await state();assert.deepEqual(s.selected,['a']);assert.equal(data(s),data(before));assert.ok(distance(s.camera,before.camera)<1e-7);
    await drag(a,2,1);s=await state();assert.deepEqual(s.selected,['a']);assert.ok(distance(s.camera,before.camera)<1e-7);
    await click(await point('piece','b'),true);assert.equal((await state()).selected.length,2);
    await click(a,true);assert.deepEqual((await state()).selected,['b']);
    await page.mouse.dblclick(a.x,a.y);s=await state();assert.equal(s.mode,'move');assert.equal(s.activeGizmo,null);assert.equal(data(s),data(before));
    await click(await point('empty'));assert.deepEqual((await state()).selected,[]);
  });
  await check('Move camera pans over pieces; right orbits; middle pans; scroll zooms',async()=>{
    await click(await point('piece','b'));const before=await state();
    await drag(await point('piece','a'),80,35);await settle();let s=await state();
    assert.deepEqual(s.selected,before.selected);assert.equal(data(s),data(before));assert.ok(distance(s.target,before.target)>1);assert.ok(distance(s.q,before.q)<1e-6);
    const pan=s;await drag(await point('piece','b'),65,20,'right');await settle();s=await state();assert.ok(distance(s.q,pan.q)>.001);assert.deepEqual(s.selected,before.selected);assert.equal(data(s),data(before));
    const orbit=s;await drag(await point('empty'),35,20,'middle');await settle();s=await state();assert.ok(distance(s.target,orbit.target)>1);assert.ok(distance(s.q,orbit.q)<1e-6);
    const dist=distance(s.camera,s.target);await page.mouse.wheel(0,-180);await settle();s=await state();assert.ok(distance(s.camera,s.target)<dist);await idle();
  });
  await seed();await click(await point('piece','a'));
  await check('Gizmo state table, case, repeats, retarget, Escape and obsolete keys',async()=>{
    for(const [k,want] of [['t','translate'],['t',null],['R','rotate'],['r',null],['T','translate'],['r','rotate'],['t','translate']]){await key(k);const s=await state();assert.equal(s.activeGizmo,want);assert.equal(s.gizmoVisible,!!want);assert.equal(s.gizmoEnabled,!!want);}
    await page.keyboard.down('t');const once=(await state()).activeGizmo;await page.keyboard.down('t');assert.equal((await state()).activeGizmo,once);await page.keyboard.up('t');
    await key('r');await click(await point('piece','b'));assert.equal((await state()).activeGizmo,'rotate');
    await key('g');await key('v');assert.equal((await state()).mode,'move');assert.equal((await state()).activeGizmo,'rotate');
    await key('Escape');assert.equal((await state()).activeGizmo,null);assert.deepEqual((await state()).selected,['b']);
    await key('Escape');assert.deepEqual((await state()).selected,[]);await key('t');assert.equal((await state()).activeGizmo,null);
  });
  await seed();await click(await point('piece','a'));
  await check('Translation handles, connected assembly, grid snapping, undo/redo and stale hover',async()=>{
    await page.locator('#port-snap').uncheck();await page.locator('#grid-snap').check();await page.locator('#workspace canvas').focus();await key('t');
    let h=await point('handle','X');await page.mouse.move(h.x,h.y);const before=await state();await drag(h,75,0);await settle();let s=await state();
    assert.notEqual(data(s),data(before));assert.equal(s.undo,before.undo+1);assert.ok(distance(s.camera,before.camera)<1e-7);
    const da=s.data.pieces[0].p.map((n,i)=>n-before.data.pieces[0].p[i]),dc=s.data.pieces[1].p.map((n,i)=>n-before.data.pieces[1].p[i]);assert.ok(distance(da,dc)<1e-6);assert.ok(Math.abs(s.data.pieces[0].p[0]/25-Math.round(s.data.pieces[0].p[0]/25))<1e-6);
    await key('Control+z');assert.equal(data(await state()),data(before));await key('Control+Shift+z');assert.equal(data(await state()),data(s));
    // Find a handle (sets hover), then press elsewhere without a hover move.
    const empty=await point('empty');await page.mouse.move(empty.x,empty.y);await point('handle','X');await page.mouse.down();assert.equal((await state()).owner,'camera');await key('Escape');await page.mouse.up();await idle();
    await drag(await point('piece','a'),45,20);await settle();assert.equal(data(await state()),data(s));
    h=await point('handle','X');const preOrbit=await state();await drag(h,55,20,'right');await settle();s=await state();assert.equal(data(s),data(preOrbit));assert.ok(distance(s.q,preOrbit.q)>.001);await idle();
  });
  await seed();await click(await point('piece','b'));
  await check('Gizmo port-snap preview commits exactly once and undoes',async()=>{
    await page.locator('#port-snap').check();await page.locator('#grid-snap').uncheck();await page.locator('#workspace canvas').focus();await key('t');
    const before=await state(),h=await point('handle','X'),target=await point('endpoint',['c',1]);await drag(h,target.x-h.x,target.y-h.y,'left',false);assert.equal((await state()).candidate,true);
    await page.mouse.up();const s=await state();assert.equal(s.data.connections.length,before.data.connections.length+1);assert.equal(s.undo,before.undo+1);assert.ok(distance(s.camera,before.camera)<1e-7);
    await key('Control+z');assert.equal(data(await state()),data(before));await idle();await page.locator('#port-snap').uncheck();
  });
  await seed();await click(await point('piece','a'));
  await check('Rotation rings and history',async()=>{
    await page.locator('#workspace canvas').focus();await key('r');const h=await point('handle','Y'),before=await state();await drag(h,45,30);await settle();const s=await state();assert.notEqual(data(s),data(before));assert.equal(s.undo,before.undo+1);assert.ok(distance(s.camera,before.camera)<1e-7);await key('Control+z');assert.equal(data(await state()),data(before));await idle();
  });
  await seed();await click(await point('piece','a'));await key('t');
  await check('Interact entry, hidden overlay hit testing, marker priority, pairing and right orbit',async()=>{
    await mode('interact');let s=await state();assert.deepEqual(s.selected,['a']);assert.equal(s.activeGizmo,null);assert.equal(s.gizmoVisible,false);assert.equal(s.gizmoEnabled,false);assert.equal(s.jointOverlaysVisible,true);assert.ok(s.overlayCount>0);
    const m=await point('marker','joint');await click(m);s=await state();assert.equal(s.joint,m.data.joint);assert.deepEqual(s.selected,[]);
    await key('j');s=await state();assert.equal(s.jointOverlaysVisible,false);assert.equal(s.overlayCount,0);assert.equal(s.joint,m.data.joint);
    await click(m);assert.equal((await state()).joint,null);await key('J');assert.ok((await state()).overlayCount>0);
    await page.keyboard.down('j');const visible=(await state()).jointOverlaysVisible;await page.keyboard.down('j');assert.equal((await state()).jointOverlaysVisible,visible);await page.keyboard.up('j');await key('j');
    await click(await point('marker','port'));assert.equal((await state()).ports.length,1);await key('j');await key('j');assert.equal((await state()).ports.length,1);
    const before=await state();await drag(await point('marker','joint'),60,20,'right');await settle();s=await state();assert.ok(distance(s.q,before.q)>.001);assert.equal(data(s),data(before));assert.deepEqual(s.ports,before.ports);
    await key('t');await key('r');assert.equal((await state()).activeGizmo,null);await idle();
    await key('j');await mode('move');const move=await state();await key('j');assert.equal((await state()).overlayCount,move.overlayCount);await mode('interact');assert.equal((await state()).jointOverlaysVisible,true);
  });
  await seed();await mode('interact');
  await check('Free-port pairing from markers without piece selection',async()=>{
    await click(await point('endpoint',['b',0]));await click(await point('endpoint',['c',1]));
    const before=await state();assert.equal(before.ports.length,2);assert.deepEqual(before.selected,[]);assert.equal(await page.locator('#connect').isVisible(),true);
    await page.locator('#connect').click();const s=await state();assert.equal(s.data.connections.length,before.data.connections.length+1);assert.equal(s.undo,before.undo+1);
    await page.locator('#workspace canvas').focus();await key('Control+z');assert.equal(data(await state()),data(before));
  });
  await seed();await mode('interact');
  await check('Interact piece/marker drags do nothing; empty click and centre marquee with Shift-add',async()=>{
    await click(await point('piece','a'));const before=await state();await drag(await point('piece','b'),80,30);let s=await state();assert.deepEqual(s.selected,before.selected);assert.equal(data(s),data(before));assert.ok(distance(s.camera,before.camera)<1e-7);
    await drag(await point('marker','joint'),60,30);s=await state();assert.deepEqual(s.selected,before.selected);assert.equal(s.joint,null);assert.equal(data(s),data(before));assert.ok(distance(s.camera,before.camera)<1e-7);
    const empty=await point('empty');await drag(empty,2,0,'left',false);assert.equal((await state()).marquee,false);await page.mouse.up();assert.deepEqual((await state()).selected,[]);
    const r=await point('rect'),start={x:r.x+5,y:r.y+55};await page.mouse.move(start.x,start.y);await page.mouse.down();await page.mouse.move(start.x+2,start.y+1);assert.equal((await state()).marquee,false);await page.mouse.move(r.x+r.width-8,r.y+r.height-45,{steps:8});assert.equal((await state()).marquee,true);await page.mouse.up();assert.equal((await state()).selected.length,3);await idle();
    await click(empty);await click(await point('piece','b'));const a=await point('piece','a');await page.keyboard.down('Shift');const shiftStart=await point('empty');await drag(shiftStart,a.x+30-shiftStart.x,a.y+30-shiftStart.y);await page.keyboard.up('Shift');s=await state();assert.ok(s.selected.includes('a')&&s.selected.includes('b'));assert.equal(data(s),data(before));
  });
  await check('Mode changes, Escape, pointercancel, lost capture and blur cancel gestures',async()=>{
    for(const cancel of ['mode','escape','pointercancel','lostcapture','blur']){
      await seed();await click(await point('piece','a'));await key('t');const before=await state();await drag(await point('handle','X'),60,0,'left',false);assert.notEqual(data(await state()),data(before));
      if(cancel==='mode')await page.evaluate(()=>document.querySelector('[data-mode-button="interact"]').click());
      if(cancel==='escape')await key('Escape');
      if(cancel==='pointercancel')await page.evaluate(()=>document.querySelector('#workspace canvas').dispatchEvent(new PointerEvent('pointercancel',{pointerId:qa.state().gestureId,bubbles:true})));
      if(cancel==='lostcapture')await page.evaluate(()=>{const c=document.querySelector('#workspace canvas');c.releasePointerCapture(qa.state().gestureId);});
      if(cancel==='blur')await page.evaluate(()=>window.dispatchEvent(new Event('blur')));
      await page.mouse.up();assert.equal(data(await state()),data(before));assert.equal((await state()).undo,before.undo);await idle();
      if(cancel==='mode'){assert.equal((await state()).activeGizmo,null);assert.equal((await state()).mode,'interact');assert.deepEqual((await state()).selected,before.selected);}
    }
    await mode('interact');const empty=await point('empty');await drag(empty,80,60,'left',false);assert.equal((await state()).marquee,true);await key('Escape');await page.mouse.up();await idle();
    await mode('move');await drag(await point('empty'),60,20,'right',false);await page.evaluate(()=>document.querySelector('[data-mode-button="interact"]').click());await page.mouse.up({button:'right'});await idle();
  });
  await seed();await click(await point('piece','a'));
  await check('Typing, modifiers, Help, placement, inspector, copy/paste, history and bounds',async()=>{
    await page.locator('#position-x').focus();await key('t');await key('r');await key('j');assert.equal((await state()).activeGizmo,null);
    await page.locator('#camera').focus();await key('t');assert.equal((await state()).activeGizmo,null);
    await page.locator('#workspace canvas').focus();for(const k of ['Control+t','Meta+r','Alt+j'])await page.evaluate(k=>{const [mod,key]=k.split('+');document.querySelector('#workspace canvas').dispatchEvent(new KeyboardEvent('keydown',{key,bubbles:true,ctrlKey:mod==='Control',metaKey:mod==='Meta',altKey:mod==='Alt'}));},k);assert.equal((await state()).activeGizmo,null);
    await page.locator('#help-toggle').click();await key('t');await key('r');await key('j');assert.equal((await state()).activeGizmo,null);await page.locator('#help-close').click();
    await page.locator('[data-type="person"]').click();await page.locator('#workspace canvas').focus();await key('t');await key('r');await key('j');assert.equal((await state()).activeGizmo,null);assert.equal((await state()).placement,true);await key('q');await key('Escape');assert.equal((await state()).placement,false);await idle();
    await page.locator('#position-x').fill('50');await page.locator('#position-x').press('Enter');await page.locator('#workspace canvas').focus();let s=await state();assert.equal(s.data.pieces[0].p[0],50);assert.equal(s.data.pieces[1].p[0],275);
    await key('Control+c');const count=s.data.pieces.length;await key('Control+v');s=await state();assert.equal(s.data.pieces.length,count+1);assert.equal(s.mode,'move');await key('Control+z');assert.equal((await state()).data.pieces.length,count);
    await page.locator('#selection-bounds').click();await page.locator('#workspace canvas').focus();await key('q');await key('e');assert.equal((await state()).activeGizmo,null);
    const saved=await page.evaluate(()=>JSON.parse(localStorage.getItem('pvc-studio-v1')));assert.deepEqual(saved,(await state()).data);
  });
  await check('JSON download, import and PDF export',async()=>{
    const before=await state();const jsonWait=page.waitForEvent('download');await page.locator('#export').click();const json=await jsonWait;assert.equal(json.suggestedFilename(),'pvc-design.json');const file=await json.path();const imported=JSON.parse(fs.readFileSync(file,'utf8'));assert.deepEqual(imported,before.data);
    await page.locator('#file').setInputFiles({name:'roundtrip.json',mimeType:'application/json',buffer:Buffer.from(JSON.stringify(imported))});await page.waitForFunction(()=>document.querySelector('#status').textContent.startsWith('Loaded '));assert.equal(data(await state()),data(before));
    const pdfWait=page.waitForEvent('download',{timeout:60000});await page.locator('#download-pdf').click();const pdf=await pdfWait;assert.equal(pdf.suggestedFilename(),'pvc-design.pdf');assert.ok(fs.statSync(await pdf.path()).size>10000);await pdf.saveAs(path.join(out,'pvc-design.pdf'));assert.equal(data(await state()),data(before));
  });
  await seed();
  await check('Catalog placement, connection preview, Q/E, native drag and placement cancellation',async()=>{
    await page.locator('#port-snap').check();await page.locator('#grid-snap').uncheck();
    const before=await state(),target=await point('endpoint',['c',1]);await page.locator('[data-type="tube"]').click();await page.mouse.move(target.x,target.y);assert.equal((await state()).placementConnection,true);
    await key('q');assert.equal((await state()).placementConnection,true);await click(target);let s=await state();assert.equal(s.data.pieces.length,before.data.pieces.length+1);assert.equal(s.data.connections.length,before.data.connections.length+1);await idle();
    await page.locator('[data-type="person"]').dragTo(page.locator('#workspace canvas'),{targetPosition:{x:200,y:220}});s=await state();assert.ok(s.data.pieces.some(p=>p.type==='person'));assert.equal(s.placement,false);
    const selection=s.selected;await page.locator('[data-type="tube"]').click();await mode('interact');s=await state();assert.equal(s.placement,false);assert.deepEqual(s.selected,selection);await idle();
  });
  await check('Templates and blocking joint action',async()=>{
    await page.locator('#camera').selectOption('perspective');await page.locator('#template').selectOption({index:5});await page.locator('#load-template').click();await page.waitForFunction(()=>qa.state().data.pieces.length>10);assert.equal((await state()).mode,'move');
    await page.locator('#select-all').click();await mode('interact');await page.screenshot({path:path.join(out,'interact.png')});
    // A tube in the closed template should offer the existing blocking-joint action.
    await mode('move');await click(await point('blocked'));assert.equal(await page.locator('#detach-blocking').isVisible(),true);
    await page.locator('#detach-blocking').click();const s=await state();assert.equal(s.mode,'interact');assert.equal(s.jointOverlaysVisible,true);assert.ok(s.joint);await page.locator('#detach').click();assert.equal((await state()).joint,null);
    const menus=await page.evaluate(()=>{const inside=new MouseEvent('contextmenu',{bubbles:true,cancelable:true}),outside=new MouseEvent('contextmenu',{bubbles:true,cancelable:true});document.querySelector('#workspace canvas').dispatchEvent(inside);document.querySelector('.app-header').dispatchEvent(outside);return [inside.defaultPrevented,outside.defaultPrevented];});assert.deepEqual(menus,[true,false]);
  });
  await check('Right drag also orbits from camera presets; Shift preserves camera button roles',async()=>{
    await seed();await mode('interact');await page.locator('#camera').selectOption('top');await settle();let before=await state();await drag(await point('empty'),55,25,'right');await settle();let s=await state();assert.ok(distance(s.q,before.q)>.001);assert.equal(data(s),data(before));
    await mode('move');before=await state();await page.keyboard.down('Shift');await drag(await point('empty'),40,20);await page.keyboard.up('Shift');await settle();s=await state();assert.ok(distance(s.target,before.target)>1);assert.ok(distance(s.q,before.q)<1e-6);
    before=s;await page.keyboard.down('Shift');await drag(await point('empty'),45,20,'right');await page.keyboard.up('Shift');await settle();s=await state();assert.ok(distance(s.q,before.q)>.001);assert.equal(data(s),data(before));await idle();
  });
  assert.deepEqual(errors,[]);console.log('All PVC interaction browser checks passed.');
})().catch(async e=>{console.error(e);if(page)await page.screenshot({path:path.join(out,'failure.png')}).catch(()=>{});process.exitCode=1;}).finally(async()=>{await browser?.close();server.close();});
