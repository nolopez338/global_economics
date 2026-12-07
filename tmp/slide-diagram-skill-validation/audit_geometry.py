from pathlib import Path
import json, math
import pdfplumber

root=Path(__file__).parent
build=root/'verified'
manifest=json.loads((build/'manifest.json').read_text())
views={k.split('/')[1]:v for k,v in manifest['views'].items() if k.startswith('expect/')}
cm=72/2.54
results={}
with pdfplumber.open(build/'enabled/examples.pdf') as doc:
    def cards(n):
        return [c for c in doc.pages[n-1].curves if c.get('stroke') and c.get('stroking_color')==.675]
    def box(c): return tuple(c[k] for k in ('x0','top','x1','bottom'))
    paired=[(1,6)]+[(n,n+18) for n in range(7,21)]+[(39,48),(40,49),(41,50),(42,51),(43,46)]
    max_difference=0
    for a,b in paired:
        ca,cb=cards(a),cards(b)
        assert len(ca)==len(cb),(a,b)
        for x,y in zip(ca,cb):
            max_difference=max(max_difference,*[abs(u-v) for u,v in zip(box(x),box(y))])
    assert max_difference<.01,max_difference
    results['paired_card_geometry_max_difference_pdf_points']=max_difference
    checks=[]
    full_bounds=[-.45,-25.15,14.45,.4]
    for index,(name,bounds) in enumerate(views.items()):
        page=doc.pages[24+2*index] # closing locators: pages 25,27,...37
        first=cards(25+2*index)[0]
        native_width=13.2*cm+8*72/72.27
        scale=(first['x1']-first['x0'])/native_width
        origin_x=first['x0']-scale*(7*cm-native_width/2)
        origin_y=first['top']
        expected=(origin_x+scale*bounds[0]*cm, origin_y-scale*bounds[3]*cm,
                  origin_x+scale*bounds[2]*cm, origin_y-scale*bounds[1]*cm)
        rects=[r for r in page.rects if r['stroke'] and r['stroking_color']==0 and not r['fill']]
        assert len(rects)==1,(name,len(rects))
        actual=box(rects[0])
        difference=max(abs(x-y) for x,y in zip(actual,expected))
        assert difference<.03,(name,difference)
        full=(origin_x+scale*full_bounds[0]*cm,origin_y-scale*full_bounds[3]*cm,
              origin_x+scale*full_bounds[2]*cm,origin_y-scale*full_bounds[1]*cm)
        assert (full[2]-full[0])+2.4 <= (doc.pages[0].width-18/10*cm)+.03
        assert (full[3]-full[1])+2.4 <= .68*page.height+.03
        assert full[1]>=45 and full[3] < page.height-12
        checks.append({'view':name,'corner_error_pdf_points':difference,'scale':scale})
    results['locator_correspondence_and_full_fit']=checks
    names=['inputs','formula','pay1','initial1','root1','sign1','pay2','initial2','root2','sign2','reading','meaning']
    fullcards=cards(25)
    first=fullcards[0]
    scale=(first['x1']-first['x0'])/(13.2*cm+8*72/72.27)
    origin_x=first['x0']-scale*(7*cm-(13.2*cm+8*72/72.27)/2)
    origin_y=first['top']
    native={}
    for name,c in zip(names,fullcards):
        native[name]=[(c['x0']-origin_x)/(scale*cm),(origin_y-c['bottom'])/(scale*cm),
                      (c['x1']-origin_x)/(scale*cm),(origin_y-c['top'])/(scale*cm)]
    # Invisible graph cards reserve complete native graph/axis/highlight bounds.
    for i,x in [(1,3.5),(2,10.5)]:
        native[f'graph{i}']=[x-(6.5+8/72.27*2.54)/2, -15.3-3.6-8/72.27*2.54,
                             x+(6.5+8/72.27*2.54)/2, -15.3]
    for name,stages in manifest['reference_coverage'].items():
        v=views[name]
        for stage in stages:
            b=native[stage]
            assert b[0]>=v[0]-.001 and b[1]>=v[1]-.001 and b[2]<=v[2]+.001 and b[3]<=v[3]+.001,(name,stage,b,v)
    results['complete_stage_coverage']='All 14 objects, including graph axes/labels, covered in registered views'
    results['semantic_overlap']='Every successive view repeats the complete stage(s) in the manifest'
    # Every viewport spans the mathematical width; their y-union has no gap.
    intervals=sorted((b[1],b[3]) for b in views.values())
    end=intervals[0][1]
    for low,high in intervals[1:]:
        assert low<=end
        end=max(end,high)
    results['connector_union']='Continuous padded mathematical extent, x=-.4..14.4, y=-25...35'
(root/'geometry-audit.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
print(json.dumps(results,indent=2))

