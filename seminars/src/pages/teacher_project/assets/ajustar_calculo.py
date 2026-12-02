"""Ajusta exclusivamente calcPr del XLSX; no modifica celdas, hojas ni estilos.
La utilidad del runtime no admite os.fchmod en Windows; este reemplazo usa solo stdlib.
"""
from pathlib import Path
import re,sys,zipfile,os,tempfile
p=Path(sys.argv[1]).resolve()
with zipfile.ZipFile(p) as z: content={n:z.read(n) for n in z.namelist()}
xml=content['xl/workbook.xml'].decode('utf-8')
match=re.search(r'<((?:\w+:)?)workbook\b',xml)
prefix=match.group(1)
node=f'<{prefix}calcPr calcMode="autoNoTable" iterate="1" iterateCount="100" iterateDelta="0.001"/>'
if re.search(r'<(?:\w+:)?calcPr\b[^>]*/>',xml):xml=re.sub(r'<(?:\w+:)?calcPr\b[^>]*/>',node,xml)
else:xml=xml.replace(f'</{prefix}workbook>',node+f'</{prefix}workbook>')
content['xl/workbook.xml']=xml.encode('utf-8')
with tempfile.NamedTemporaryFile(dir=p.parent,suffix='.xlsx',delete=False) as temp: dest=Path(temp.name)
try:
 with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
  for n,data in content.items():z.writestr(n,data)
 os.replace(dest,p)
finally:
 if dest.exists():dest.unlink()
print('Configuración de cálculo guardada; celdas intactas.')
