import http from 'node:http';
import fs from 'node:fs/promises';
import path from 'node:path';
import {spawn} from 'node:child_process';
const root=path.resolve('seminars/src/pages/teacher_project');
const types={'.html':'text/html; charset=utf-8','.css':'text/css; charset=utf-8','.pdf':'application/pdf','.json':'application/json','.md':'text/plain; charset=utf-8','.xlsx':'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'};
const server=http.createServer(async(req,res)=>{
 try{
  if(req.url==='/favicon.ico'){res.writeHead(204).end();return;}
  const relative=decodeURIComponent(new URL(req.url,'http://localhost').pathname).replace(/^\//,'')||'index.html';
  const target=path.resolve(root,relative);
  if(!target.startsWith(root+path.sep)&&target!==root){res.writeHead(403).end();return;}
  const data=await fs.readFile(target);
  res.writeHead(200,{'Content-Type':types[path.extname(target)]||'text/plain; charset=utf-8','Content-Length':data.length});res.end(data);
 }catch{res.writeHead(404).end();}
});
await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
const address=server.address();
console.log(`Servidor temporal: http://127.0.0.1:${address.port}/`);
try{
 const child=spawn(process.execPath,[path.join(root,'assets/verificar_web.mjs')],{stdio:'inherit',env:{...process.env,PROJECT_URL:`http://127.0.0.1:${address.port}/`,PROJECT_CHECK_OUT:path.resolve('tmp/teacher_project_review/http')}});
 process.exitCode=await new Promise((resolve,reject)=>{child.on('error',reject);child.on('exit',code=>resolve(code??1));});
}finally{await new Promise(resolve=>server.close(resolve));}
