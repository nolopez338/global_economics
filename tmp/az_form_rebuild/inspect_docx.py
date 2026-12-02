from zipfile import ZipFile
from lxml import etree as E
from pathlib import Path
z=ZipFile('teacher/assets/pdf/AZ-formato_editable.docx')
out=Path('tmp/az_form_rebuild')
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def xml(e): return E.tostring(e,pretty_print=True,encoding='unicode')
for name in ['document','styles','fontTable','settings','theme/theme1']:
    p=f'word/{name}.xml'
    (out/(name.replace('/','_')+'.xml')).write_text(xml(E.fromstring(z.read(p))),encoding='utf-8')
d=E.fromstring(z.read('word/document.xml'))
lines=[]
for i,e in enumerate(d.find('w:body',ns)):
    if E.QName(e).localname=='tbl':
        lines.append(f'TABLE {i}: '+xml(e.find('w:tblPr',ns))+xml(e.find('w:tblGrid',ns)))
        for j,row in enumerate(e.findall('w:tr',ns)):
            lines.append(f' ROW {j}: '+xml(row.find('w:trPr',ns)) if row.find('w:trPr',ns) is not None else f' ROW {j}')
            for k,c in enumerate(row.findall('w:tc',ns)):
                lines.append(f' CELL {k}: '+xml(c)) if (j<2 or j>41) else None
    else: lines.append(f'BODY {i}: '+xml(e))
(out/'structure.txt').write_text('\n'.join(lines),encoding='utf-8')
for n in z.namelist():
    if n.startswith('word/media/'):
        (out/Path(n).name).write_bytes(z.read(n))
print('Saved XML and structure report to',out)
