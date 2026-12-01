from pathlib import Path
import importlib.util
from pypdf import PdfWriter
from pypdf.annotations import Link
from pypdf.generic import DictionaryObject, NameObject, TextStringObject, ArrayObject, NumberObject
work=Path(__file__).resolve().parent/'navigation-fixtures'
work.mkdir(exist_ok=True)
helper=Path(__file__).resolve().parents[2]/'.agents/skills/update-latex-complete/scripts/inspect_pdf_links.py'
spec=importlib.util.spec_from_file_location('links',helper)
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
for case in ['passing','failing']:
    writer=PdfWriter()
    writer.add_blank_page(width=200,height=200)
    writer.add_named_destination('good',0)
    writer.add_annotation(0,Link(rect=(10,10,40,40),target_page_index=0))
    if case=='failing':
        writer.add_annotation(0,DictionaryObject({NameObject('/Type'):NameObject('/Annot'),NameObject('/Subtype'):NameObject('/Link'),NameObject('/Rect'):ArrayObject([NumberObject(x) for x in [50,50,80,80]]),NameObject('/Dest'):TextStringObject('missing')}))
    pdf=work/(case+'.pdf')
    writer.write(pdf)
    aux=work/(case+'.aux')
    aux.write_text(r'\newlabel{synthetic}{{}{1}{Nested {heading}}{good}{}}',encoding='utf-8')
    result=module.inspect(pdf,aux)
    assert bool(result['errors'])==(case=='failing'),result
    assert result['aux_label_pages']=={'synthetic':1}
    print(case,result['errors'])
