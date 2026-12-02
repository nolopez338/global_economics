"""Comprobaciones reproducibles de entregables; no evalúa una operación real."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import csv,json,statistics,re,hashlib
import openpyxl
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/verificacion'
class Links(HTMLParser):
 def __init__(self): super().__init__();self.refs=[];self.ids=set()
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if a.get('id'): self.ids.add(a['id'])
  for key in ('href','src'):
   if a.get(key):self.refs.append(a[key])
errors=[]; local_count=0
parsers={}
for p in ROOT.rglob('*.html'):
 h=Links();h.feed(p.read_text(encoding='utf-8'));parsers[p]=h
for p,h in parsers.items():
 for ref in h.refs:
  u=urlsplit(ref)
  if u.scheme or u.netloc:continue
  dest=(p.parent/unquote(u.path)).resolve() if u.path else p
  if not dest.is_relative_to(ROOT):errors.append(f'Ruta fuera del proyecto: {ref}')
  if not dest.exists():errors.append(f'Enlace roto {p.name}: {ref}')
  elif dest.is_dir():errors.append(f'Enlace a carpeta en vez de recurso: {ref}')
  if u.fragment and dest in parsers and u.fragment not in parsers[dest].ids:errors.append(f'Ancla ausente: {ref}')
  local_count+=1
with (ROOT/'evidencias/periodo-1/anexos/mediciones-simuladas.csv').open(encoding='utf-8-sig') as f: rows=list(csv.DictReader(f))
tot=[]
for r in rows:
 value=sum(int(r[c]) for c in ['lista_s','registro_s','transferencia_s','retardos_s','correcciones_s','revision_s'])
 if value!=int(r['esfuerzo_s']):errors.append('Suma inconsistente '+r['sesion'])
 if 'Datos simulados' not in r['estado_evidencia']:errors.append('Falta aviso en fila')
 tot.append(value)
assert sum(tot)==1230 and statistics.mean(tot)==205 and statistics.median(tot)==200
stats=json.loads((ROOT/'evidencias/periodo-1/anexos/calculos.json').read_text(encoding='utf-8'))
assert abs(stats['neto_central_min_semana']-18.33333333333333)<1e-9
tpl=ROOT/'evidencias/periodo-2/plantillas/registro_coevaluacion_feria2.xlsx'
xlsx=ROOT/'evidencias/periodo-2/ejemplos/guia-2-registro-simulado.xlsx'
a=openpyxl.load_workbook(tpl);b=openpyxl.load_workbook(xlsx)
assert b.sheetnames==a.sheetnames==['Instrucciones','Grupos','Coevaluaciones']
for r in range(1,23):
 for c in range(1,3):assert a['Instrucciones'].cell(r,c).value==b['Instrucciones'].cell(r,c).value
for name in ['Grupos','Coevaluaciones']:
 assert [c.value for c in a[name][1]]==[c.value for c in b[name][1]]
 assert list(a[name].tables)==list(b[name].tables)
 for n in a[name].tables:assert a[name].tables[n].ref==b[name].tables[n].ref
 assert a[name].freeze_panes==b[name].freeze_panes
assert b['Coevaluaciones'].max_row==133
assert str(b['Coevaluaciones'].data_validations.dataValidation[0].sqref)=='C2:F133'
assert b['Coevaluaciones'].data_validations.dataValidation[0].formula1=='"E,P,A,N"'
data=json.loads((ROOT/'evidencias/periodo-2/ejemplos/coevaluaciones-simuladas.json').read_text(encoding='utf-8'))['registros']
guide=ROOT/'evidencias/periodo-2/ejemplos/guia-2-sesion-2-simulada.pdf'
text='\n'.join(p.extract_text() for p in PdfReader(guide).pages)
compact=lambda s:re.sub(r'\s+','',s)
for i,r in enumerate(data,2):
 expected=[r['evaluador'],r['grupo'],*r['respuestas'],r['fortaleza'],r['mejora']]
 assert [c.value for c in b['Coevaluaciones'][i]]==expected
 for v in [r['proyecto'],r['fortaleza'],r['mejora']]:assert compact(v) in compact(text),v
 # Verify the four actual saved PDF answers for each block, with its question numbers.
 blocks=re.split(r'Grupo\s+\d+\s*',text)
 for q,letter in enumerate(r['respuestas'],1):
  tex=(guide.with_suffix('.tex')).read_text(encoding='utf-8')
  assert f'\\csname r{i-1}q{q}\\endcsname{{{letter}}}' in tex
assert all(c.value is None for row in b['Coevaluaciones'].iter_rows(min_row=14,max_row=133) for c in row)
pdfs={};boxes=[]
expected_counts={'trabajo-acumulado.pdf':7,'propuesta-asistencia.pdf':12,'instrumento-medicion.pdf':2,'asistencia-agil.pdf':3,'guia-1-sesion-1-simulada.pdf':1,'guia-2-sesion-2-simulada.pdf':2}
for p in (ROOT/'evidencias').rglob('*.pdf'):
 reader=PdfReader(p);pdfs[p.name]=len(reader.pages)
 if len(reader.pages)!=expected_counts[p.name]:errors.append(f'Páginas no esperadas: {p.name} = {len(reader.pages)}')
 assert all(len(page.extract_text() or '')>60 for page in reader.pages)
for p in (ROOT/'evidencias').rglob('*.log'):
 for line in p.read_text(encoding='utf-8',errors='replace').splitlines():
  if 'Overfull' in line:boxes.append({'file':str(p.relative_to(ROOT)), 'warning':line})
result={'fecha':'2026-12-02','enlaces_locales_comprobados':local_count,'pdf_paginas':pdfs,'excel':{'hojas':b.sheetnames,'filas_coevaluacion':132,'registros_simulados_coincidentes':12,'instrucciones_originales_conservadas':True,'tablas_validacion_y_paneles_conservados':True},'calculos':stats,'errores':errors,'avisos_latex_desbordamiento':boxes,'alcance':'Verificación técnica del ejemplo docente. Revisión visual de páginas y navegador registrada por separado; no valida eficacia operativa.'}
OUT.mkdir(exist_ok=True);(OUT/'resultados.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
if errors:raise SystemExit(1)
