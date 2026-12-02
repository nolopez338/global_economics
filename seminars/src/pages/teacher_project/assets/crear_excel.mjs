// Uso: node assets/crear_excel.mjs (requiere @oai/artifact-tool).
import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
const require=createRequire(import.meta.url);
const artifactPath=require.resolve('@oai/artifact-tool',process.env.ARTIFACT_RUNTIME_ROOT?{paths:[process.env.ARTIFACT_RUNTIME_ROOT]}:undefined);
const { FileBlob, SpreadsheetFile } = await import(pathToFileURL(artifactPath).href);
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const template=path.join(root,'evidencias/periodo-2/plantillas/registro_coevaluacion_feria2.xlsx');
const out=path.join(root,'evidencias/periodo-2/ejemplos/guia-2-registro-simulado.xlsx');
const data=JSON.parse(await fs.readFile(path.join(root,'evidencias/periodo-2/ejemplos/coevaluaciones-simuladas.json'),'utf8'));
const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(template));
const review=path.join(root,'assets/verificacion');
await fs.mkdir(review,{recursive:true});
if(process.argv.includes('--inspect-template')) {
 console.log((await wb.inspect({kind:'workbook,sheet,table',maxChars:4000,tableMaxRows:3,tableMaxCols:8})).ndjson);
 for (const [sheetName,range] of [['Instrucciones','A1:B25'],['Grupos','A1:E6'],['Coevaluaciones','A1:H5']]) {
  const b=await wb.render({sheetName,range,scale:1,format:'png'});
  await fs.writeFile(path.join(review,`plantilla-${sheetName}.png`),new Uint8Array(await b.arrayBuffer()));
 }
 process.exit(0);
}
// Preserve all institutional instructions, sheets, table fields and 132 evaluation rows.
const g=wb.worksheets.getItem('Grupos');
g.getRange('A2:E13').values=data.registros.map(r=>[r.grupo,r.proyecto,r.integrante,null,null]);
const c=wb.worksheets.getItem('Coevaluaciones');
c.getRange('A2:H13').values=data.registros.map(r=>[r.evaluador,r.grupo,...r.respuestas,r.fortaleza,r.mejora]);
const inst=wb.worksheets.getItem('Instrucciones');
inst.getRange('B23').values=[['EJEMPLO DIGITAL SIMULADO. Material nuevo; no transcripción de originales. Grupo: Ejemplo docente.']];
inst.getRange('B24').values=[['SIM-01 a SIM-12 y perfiles FIC son ficticios. Las 12 filas coinciden con la segunda guía digital simulada.']];
inst.getRange('B25').values=[['Sin guías auténticas disponibles. Las filas 14 a 133 no tienen registro de demostración; blanco no equivale a E/P/A/N.']];
// Use existing row/column geometry wherever possible. Fit only populated wrapped text.
inst.getRange('B23:B25').format.wrapText=true;
inst.getRange('B23:B25').format.rowHeight=36;
g.getRange('A2:E13').format.wrapText=true;
g.getRange('A2:E13').format.rowHeight=36;
c.getRange('A2:H13').format.wrapText=true;
c.getRange('A2:H13').format.rowHeight=44;
wb.recalculate();
console.log((await wb.inspect({kind:'table',range:'Coevaluaciones!A1:H13',include:'values,formulas',tableMaxRows:13,tableMaxCols:8,maxChars:6000})).ndjson);
for(const [sheetName,range] of [['Instrucciones','A1:B25'],['Grupos','A1:E13'],['Coevaluaciones','A1:H13']]) {
 const b=await wb.render({sheetName,range,scale:1.2,format:'png'});
 await fs.writeFile(path.join(review,`ejemplo-${sheetName}.png`),new Uint8Array(await b.arrayBuffer()));
}
const x=await SpreadsheetFile.exportXlsx(wb); await x.save(out);
execFileSync(process.env.PYTHON||'python',[path.join(root,'assets/ajustar_calculo.py'),out],{stdio:'inherit'});
const saved=await SpreadsheetFile.importXlsx(await FileBlob.load(out));
const values=saved.worksheets.getItem('Coevaluaciones').getRange('A2:H13').values;
const expected=data.registros.map(r=>[r.evaluador,r.grupo,...r.respuestas,r.fortaleza,r.mejora]);
if(JSON.stringify(values)!==JSON.stringify(expected)) throw new Error('Excel no coincide con fuente de guía 2');
console.log('Excel guardado y reabierto: 12 registros coincidentes.');
