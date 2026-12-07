"""Record final checks and deliver only the ten scoped activity PDFs."""
from refactor import ROOT, WORK, FILES, group
import hashlib, json, re, shutil

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

reviews=json.loads((WORK/'pdf-review-results.json').read_text())
preservation=json.loads((WORK/'source-preservation.json').read_text())
manifest=json.loads((WORK/'delivery-manifest.json').read_text())
warnings={}
for p in FILES:
    old=(WORK/'baseline'/p.name).read_text(encoding='utf-8')
    new=p.read_text(encoding='utf-8')
    for command in ('title','author','date'):
        def values(text):
            return [group(text,m.end()-1)[0] for m in re.finditer(r'\\'+command+r'\{',text)]
        assert values(old)==values(new),(p.name,command)
    assert not preservation[p.name]['added_payload'] and not preservation[p.name]['removed_payload']
    d=WORK/'build'/p.stem
    log=(d/(p.stem+'.log')).read_text(encoding='utf-8',errors='replace')
    lines=[line for line in log.splitlines() if re.search(r'Warning:|Overfull|Underfull|^!|undefined|Rerun to|rerun LaTeX',line)]
    assert not any(re.search(r'^!|undefined|Rerun to|rerun LaTeX',line) for line in lines),lines
    warnings[p.name]=lines
    if p.name in manifest:
        assert digest(p)==manifest[p.name]['source_sha256'],p.name
    else:
        assert '_C2_' in p.name
        shutil.copy2(d/(p.stem+'.pdf'),p.with_suffix('.pdf'))
    assert digest(p.with_suffix('.pdf'))==digest(d/(p.stem+'.pdf')),p.name
    r=reviews[p.name]
    manifest[p.name]=dict(source_sha256=digest(p),pdf_sha256=digest(p.with_suffix('.pdf')),
        pages=r['pages'],internal_links=r['internal_links'],task_targets=len(r['task_links']),
        source_preservation='pass',metadata_preservation='pass',build='pass',
        all_final_pages_rendered_and_visually_reviewed=True,internal_navigation='pass')
    print(p.name,r['pages'],'pages; matching PDF saved; warnings:',lines)

before=json.loads((WORK/'c2-before-final-break-image-hashes.json').read_text())
render=WORK/'build'/'G11_T2_L1_C2_practice'/'render'
same=[]; changed=[]
for n in range(1,77):
    name=f'page-{n:03}.png'
    (same if digest(render/name)==before[name] else changed).append(n)
assert len(same)==58 and len(changed)==18
summary=dict(files=manifest,total_pages=sum(r['pages'] for r in manifest.values()),
    internal_links=sum(r['internal_links'] for r in manifest.values()),
    task_targets=sum(r['task_targets'] for r in manifest.values()),
    preserved_math_fragments=sum(r['math_fragments'] for r in preservation.values()),
    inspected_residual_warnings=warnings,
    c2_final_render=dict(unchanged_previously_inspected_pages=same,changed_reinspected_pages=changed),
    external_urls='preserved; not live-tested',
    highlight_variants='existing controls/mappings preserved; current rendered setting reviewed; alternate toggle builds not performed')
(WORK/'delivery-manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
(WORK/'verification-summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print('TOTAL',summary['total_pages'],'pages',summary['internal_links'],'internal links',summary['task_targets'],'tasks',summary['preserved_math_fragments'],'math fragments')
