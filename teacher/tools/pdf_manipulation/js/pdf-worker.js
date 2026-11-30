import '../vendor/pdf-lib/dist/pdf-lib.min.js';
import {placement} from './core.js';
const {PDFDocument, pushGraphicsState, popGraphicsState, rectangle, clip, endPath} = globalThis.PDFLib;
self.onmessage = async ({data: {kind, files, groups, options}}) => {
  try {
    const results = [];
    if (kind === 'images') {
      const doc = await PDFDocument.create();
      for (let i=0;i<files.length;i++) {
        const f = files[i], image = await doc.embedPng(f.bytes);
        const p = placement(f.width,f.height,options.size,options.orientation,options.margin,options.fit);
        const page = doc.addPage([p.w,p.h]);
        page.pushOperators(pushGraphicsState(), rectangle(p.m,p.m,p.w-2*p.m,p.h-2*p.m),clip(),endPath());
        page.drawImage(image,{x:p.x,y:p.y,width:p.iw,height:p.ih}); page.pushOperators(popGraphicsState());
        self.postMessage({progress:(i+1)/files.length});
      }
      results.push(await doc.save());
    } else {
      const sources = [];
      for (const f of files) sources.push(await PDFDocument.load(f.bytes));
      if (kind === 'merge') {
        const out = await PDFDocument.create();
        for (let i=0;i<sources.length;i++) {
          (await out.copyPages(sources[i],sources[i].getPageIndices())).forEach(p=>out.addPage(p));
          self.postMessage({progress:(i+1)/sources.length});
        }
        results.push(await out.save());
      } else {
        for(let i=0;i<groups.length;i++) {
          const out = await PDFDocument.create();
          (await out.copyPages(sources[0],groups[i])).forEach(p=>out.addPage(p));
          results.push(await out.save()); self.postMessage({progress:(i+1)/groups.length});
        }
      }
    }
    self.postMessage({results});
  } catch(e) {self.postMessage({error: /encrypt|password/i.test(e.message) ? 'Encrypted PDFs are not supported. Use an unencrypted copy.' : 'PDF processing failed. Try exporting a fresh copy from the original application.'});}
};
