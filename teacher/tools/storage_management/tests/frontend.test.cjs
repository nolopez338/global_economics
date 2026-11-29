// Contract tests for actual app.js, with minimal DOM/browser capability fixtures.
// Interactive behavior is also verified in a real browser; this is not a DOM clone.
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const path=require('node:path');
const source=fs.readFileSync(path.join(__dirname,'../assets/app.js'),'utf8');
class Element {
  constructor(){this.textContent='';this.value='';this.hidden=false;this.disabled=false;this.style={};this.events={};this.children=[];this.className='';this.classList={toggle(){}};}
  addEventListener(name,fn){this.events[name]=fn;}
  append(...nodes){this.children.push(...nodes);}
  replaceChildren(...nodes){this.children=nodes;}
  setAttribute(name,value){this[name]=value;}
  add(node){this.children.push(node);}
  click(){this.events.click?.();}
}
function app(protocol='https:',directoryPicker=false,fetchImpl,pathname='/'){
  const elements=new Map();let requests=[];
  const context={console,URL,URLSearchParams,Blob,setTimeout,clearTimeout,Map,Set,Option:class extends Element{},
    location:{protocol,pathname,hostname:protocol==='http:'?'127.0.0.1':'trusted.example',origin:protocol+'//trusted.example'},
    document:{getElementById(id){if(!elements.has(id))elements.set(id,new Element());return elements.get(id);},createElement(){return new Element();},querySelectorAll(){return [];}},
    window:{addEventListener(){},...(directoryPicker?{showDirectoryPicker:async()=>{throw Error('Not invoked automatically');}}:{})},
    fetch:async(...args)=>{requests.push(args);if(fetchImpl)return fetchImpl(...args);throw Error('Unavailable helper');}};
  vm.createContext(context);vm.runInContext(source,context);
  return {context,elements,requests,eval:code=>vm.runInContext(code,context)};
}
test('hosted onboarding never selects or contacts the hosting repository',async()=>{
  const a=app();await Promise.resolve();assert.equal(a.requests.length,0);assert.equal(a.eval('state.session'),null);assert.equal(a.elements.get('browserPick').disabled,true);assert.match(a.elements.get('browserCapability').textContent,/does not expose/);assert.equal(a.elements.get('helperSetup').hidden,false);
});
test('file URL explains launcher instead of silently failing',async()=>{
  const a=app('file:');await Promise.resolve();assert.match(a.elements.get('notice').textContent,/Start the Python launcher/);assert.equal(a.requests.length,0);
});
test('directory capability is detected without invoking a picker',async()=>{
  const a=app('https:',true);await Promise.resolve();assert.equal(a.elements.get('browserPick').disabled,false);assert.match(a.elements.get('browserCapability').textContent,/detected/);assert.equal(a.eval('state.browserHandle'),null);
});
test('unavailable local helper retains setup fallback',async()=>{
  const a=app('http:');await new Promise(r=>setImmediate(r));assert.equal(a.requests.length,1);assert.equal(a.requests[0][0],'/api/bootstrap');assert.equal(a.eval('state.session'),null);assert.equal(a.elements.get('helperSetup').hidden,false);
});
test('localhost repository hosting does not probe the isolated helper API',async()=>{
  const a=app('http:',false,undefined,'/repo/teacher/tools/storage_management/index.html');
  await new Promise(r=>setImmediate(r));
  assert.equal(a.requests.length,0);
  assert.equal(a.eval('state.session'),null);
  assert.equal(a.elements.get('helperSetup').hidden,false);
});
test('revoked and lost browser handles cannot scan',async()=>{
  const a=app();await assert.rejects(a.eval('browserScan()'),/Choose a local folder again/);
  a.eval("state.browserHandle={queryPermission:async()=> 'denied'}");await assert.rejects(a.eval('browserScan()'),/revoked/);
});
test('safe text rendering and signed units have explicit semantics',()=>{
  const a=app();assert.equal(a.eval("el('div','<img src=x onerror=alert(1)>').textContent"),'<img src=x onerror=alert(1)>');assert.equal(a.eval('bytes(null)'),'Unavailable');assert.equal(a.eval('bytes(1048576)'),'1 MiB');assert.match(a.eval('exact(1000000)'),/1.00 MB/);assert.ok(!source.includes('.innerHTML'));
});
test('browser inventory table remains bounded for 20,000 records',async()=>{
  const a=app();a.eval(`cursorFiles=async function(callback){for(let i=0;i<20000;i++)callback({path:'item-'+String(i).padStart(6,'0')+'.txt',size:i,classification:'Keep',category:'browser-unclassified',git_status:'--'});}`);
  const page=await a.eval("browserPage({offset:'19000',limit:'100',sort:'path',descending:'false'})");assert.equal(page.total,20000);assert.equal(page.files.length,100);assert.equal(page.files[0].path,'item-019000.txt');assert.equal(page.nodes.length,100);assert.equal(page.node_count,20000);assert.ok(page.omitted_node_bytes>0);
});
test('browser selection cannot claim helper write capabilities',()=>{
  const a=app();a.eval("state.mode='browser';state.session={repository:'Browser folder',id:'browser',write:false}");assert.throws(()=>a.eval('needLocal()'),/local Python helper/);assert.equal(a.eval('state.plan'),null);
});
test('disconnected helper reports a useful fallback',async()=>{
  const a=app();a.eval("state.base='http://127.0.0.1:8765';state.token='in-memory-only'");await assert.rejects(a.eval("api('summary')"),/Continue|continue in the local application/);assert.equal(a.elements.get('connectionLabel').textContent,'Helper disconnected');assert.ok(!a.requests.at(-1)[0].includes('in-memory-only'));
});
