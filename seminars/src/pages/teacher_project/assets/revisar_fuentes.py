"""Auditoría opcional del repositorio: no copia contenido ni identidades al ejemplo.
Requiere pypdf y el repositorio completo; no forma parte de la reconstrucción offline.
"""
from pathlib import Path
from pypdf import PdfReader
import re
ROOT=Path(__file__).resolve().parents[1]
REPO=ROOT.parents[3]
files=list((REPO/'book/seminars').rglob('*.pdf'))+list((REPO/'seminars').rglob('*.pdf'))
files=[p for p in files if not p.is_relative_to(ROOT)]
print('PDF candidatos:',len(files))
matches=[];errors=[]
for p in files:
 try:
  text=' '.join(q.extract_text() or '' for q in PdfReader(p).pages)
  if re.search(r'asistencia|attendance',text,re.I):
   matches.append(p)
   print('Coincidencia en fuente:',p.relative_to(REPO))
   # Only print brief attendance context; no content is saved into project files.
   for m in re.finditer(r'asistencia|attendance',text,re.I):
    s=text[max(0,m.start()-80):m.end()+230]
    print(re.sub(r'\s+',' ',s))
 except Exception as e:errors.append(type(e).__name__)
print('Archivos con coincidencias:',len(matches),'errores:',errors)
