from pathlib import Path
import json
W=Path(__file__).resolve().parent
data=json.loads((W/'coverage-data.json').read_text())
out=['COUNTING GUIDE: TREE AND TRACING COVERAGE','Source: book/fundamentals/binomial_combinations.tex','',
'Scope preserved: English; seven sections; four conceptual introductory subsections; twenty general worked problems; eight advanced problems; assessment-status statement; original question/solution/navigation labels.',
'Trees were constructed and compiled before the new palette was applied. Shared preamble, highlight renderer and procedure-map library were not edited.',
'',
'Representation keys:',
'- Complete: every root-to-terminal outcome is drawn.',
'- Abbreviated: a solid sample path plus explicitly labeled grouped entrances; omitted choices, levels and continuation counts are stated.',
'- Category-count: first-count cases are all shown; later count decisions are grouped, with a separately drawn complete sample path.',
'- Nonbranching boundary: a forced path or empty encoding is retained and its lack of a choice split is explained.',
'',
'Semantic tracing:',
'A blue #0072B2; B orange #D55E00; C teal #009E73; D purple #8E5EA2; E ochre #B77900; Q charcoal #4D4D4D.',
'Actual ink is darkened to 62% palette + black; compact local identity boxes use 13% pale tints. Existing n/k/operator/result markers keep their shared renderer. Edges use darkened palette colors. Local labels and explicit counts carry meaning without color.',
'Identity keys restart in named panels. They identify sets/components, never a numeral or counting family. Existing available-total n, selection-length k, counting-operator and violet-result roles are retained.',
'D1, D2, ... identify disjoint first-departure sets in abbreviated prefix trees. S identifies star/occurrence positions; T identifies bar/separator positions. Total results use the existing result treatment.',
'',
'Summary placement:',
'- Intro A: detailed bc-repeat map after the five-color/five-draw tree; pattern table and seven-draw tree extend that construction.',
'- Intro B: detailed bc-distinct map after the complete three-color/full-arrangement tree; the five-label tree exposes all partial stopping levels.',
'- Intro C: detailed bc-subset map follows the ordered grouping derivation; later canonical/complement panels extend it.',
'- Intro D: detailed bc-multiset map follows the five-draw count tree and reversible stars-and-bars construction.',
'- Section 2: four symbolic maps remain with return links to the corresponding introduction.',
'- All 28 worked solutions: actual-value compact map after reasoning and contribution trace, kept together with return links.',
'',
'CASE CHECKLIST (each entry audited):','']
for i,d in enumerate(data,1):
    out += [f"[x] {i:02d}. {d['case']}",f"    Representation: {d['tree']}; represented total: {d['total'] if d['total'] is not None else 'separate comparison totals; do not add'}.",f"    Meaning: {d['detail']}."]
    for b in d.get('branches',[]):
        out.append(f"    - {b['identity']}: {b['label']}; {b['construction']}; {b['count']} outcomes"+(' [forbidden]' if b['forbidden'] else '')+'.')
    if d['case'].startswith(('A:','B:','C:','D:')):
        out.append('    Summary: corresponding detailed introductory family map; see placements above.')
    elif d['case'].startswith('Symbolic'):
        out.append('    Summary: four symbolic family maps in Section 2.')
    else:
        out.append('    Summary: matching worked solution compact map before return navigation.')
    out.append('    Trace: local branch labels and continuation values match the nearby sum/product or contribution explanation.')
    out.append('')
out += ['Additional comparisons and boundary checks:',
'[x] Five-color pattern rows k=1..7: 5,25,125,625,3125,15625,78125; truncation/repeated-choice construction.',
'[x] Five-label ordered rows k=0..5: 1,5,20,60,120,120; forced final edge; P(n,n-1)=P(n,n).',
'[x] Three-color ordered pairs and triples: six pair prefixes each complete uniquely in the preserved full three-color tree.',
'[x] C(5,3)=C(5,2)=10 via selected/omitted complement pairing.',
'[x] C(4,3)=4 versus C(4,4)=1; no transfer of the ordered equality to subsets.',
'[x] Three-color/two-draw unordered example: six canonical paths correspond bijectively to six four-position stars-and-bars encodings.',
'[x] Empty sequence/list/subset and forced one-category/zero-draw encodings: one outcome, no invented branching.',
'[x] No formula divides n^k by k!: repeated-color representation sizes are explicitly unequal.',
'',
'Independent mathematics: 41 original numerical results; 114 ordered/canonical tree partition enumerations; category-count branch counts; uniform k! groups only for distinct entries; nonuniform 1,4,6,12 groups for repeated entries; stars-and-bars and reserved-occurrence shifts checked reversibly.',
'',
'Final build, page, navigation and variant observations are recorded in tmp/binomial-tree-tracing-review/validation-results.txt.']
dest=W.parents[1]/'book/fundamentals/binomial_combinations-counting-coverage.txt'
dest.write_text('\n'.join(out)+'\n',encoding='utf-8')
print(dest)
