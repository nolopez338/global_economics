from workflow import *
from author import check_math_and_compare
import shutil

def deliver():
    preserved=json.loads((WORK/'preserved-sha256.json').read_text())
    changed=[name for name,digest in preserved.items() if not (ROOT/name).exists() or sha(ROOT/name)!=digest]
    assert not changed,changed
    comparison,repetitions,errors=check_math_and_compare();assert not errors
    validations=json.loads((WORK/'validation-results.json').read_text())
    visual=json.loads((WORK/'visual-review.json').read_text())
    assert visual['all_pages_reviewed'] and visual['latest_changed_pages_reviewed']
    build_logs=[]
    for v in ('3','4'):
        for suffix in ('','_solution'):
            stem=f'{STEM}{suffix}_{v}';build=WORK/'build'/stem
            log=(build/(stem+'.log')).read_text(encoding='utf-8',errors='replace')
            for bad in ('Overfull','undefined','multiply defined','Fatal error','destination with the same identifier'):
                assert bad not in log,(stem,bad)
            assert 'Output written on' in log
            pdf=build/(stem+'.pdf');target=DEST/pdf.name
            with target.open('xb') as f:f.write(pdf.read_bytes())
            build_logs.append(dict(stem=stem,TeX_sha256=sha(DEST/(stem+'.tex')),log_sha256=sha(build/(stem+'.log')),PDF_sha256=sha(target)))
    result_name=STEM+'_solution_step_comparison_3_4.json'
    result=dict(source_pair=[STEM+'.tex',STEM+'_solution.tex'],comparison_versions=['original','1','2','3','4'],context_mappings=CONTEXT,data=DATA,solution_steps=comparison,justified_repetitions=repetitions,unresolved_repetitions=errors,independent_checks=validations,visual_review=visual,build_logs=build_logs,preserved_files=preserved,preserved_count=len(preserved),changed_preexisting_files=changed)
    write_new(DEST/result_name,json.dumps(result,indent=2,default=str))
    lines=[
      '# Alternate exam verification: shared indices 3 and 4',
      '',
      'Created exactly two additional pairs from the **original** exam and solution. Indices 3 and 4 were unused across the source directory and identifiable build outputs, and were rechecked before writing. Versions 1 and 2 (both TeX members of each pair) were inspected read-only; neither was a derivation source. No comparison artifact was missing.',
      '',
      '| Version | Student exam | Worked solution |',
      '|---|---|---|']
    for v in ('3','4'):
        def link(suffix,ext):
            p=DEST/(STEM+suffix+'_'+v+'.'+ext)
            return f'[{ext.upper()}]({p.as_posix()})'
        lines.append(f'| {v} | {link("","pdf")} / {link("","tex")} | {link("_solution","pdf")} / {link("_solution","tex")} |')
    lines += ['',
      'Both student exams have **3 pages**; both worked keys have **24 pages**. PDFs retain matching TeX basenames.',
      '',
      '## Context and mathematical-role comparison',
      '',
      'Each supplied context has one population unit, one monetary measurement in thousand COP, and one separate yes/no condition. The measurement supplies the mean/SD roles; the binary count supplies the proportion role. New places, periods, entities and conditions introduce no conversions, extra measurements or assessed steps.',
      '',
      '| Question | Original | Existing 1 | Existing 2 | New 3 | New 4 |',
      '|---|---|---|---|---|---|',
      '| 1 | Medellin retailers, October 2026; electricity bills / electronic invoicing | Medellin young adults, September 2026; grocery spending / rewards membership | Bogota households, September 2026; basic-services spending / digital bill organizer | Latin American translation contracts, January 2027; fee / advance payment | Colombian Pacific-coast fish-auction lots, April 2027; revenue / cold-chain certificate |',
      '| 2 | Cartagena savings accounts, October 2026; credited interest / mobile banking | Cartagena mobile plans, September 2026; charge / automatic renewal | Cali transport cards, September 2026; spending / subsidy | Central Colombian seed invoices, February 2027; expenditure / soil-test recommendation | Colombian equipment leases, May 2027; monthly payment / maintenance package |',
      '| 3 | Student-created economic/financial scenario; key example: Bogota deliveries, fee / insurance | Same student-created format; key example: Bogota meal purchases, price / reusable container | Same student-created format; key example: meal purchases, fresh data | **Unchanged student-created prompt**; fresh key example: European bicycle rentals, March 2027, deposit / child seat | **Unchanged student-created prompt**; fresh key example: Latin American workshop enrollments, June 2027, fee / materials kit |',
      '',
      'There are no abstract supplied numerical questions or option-selection questions. Selection-outcome diversification is therefore not applicable. The original has one confidence level in Q1, two in Q2, and one in its Q3 example. New versions preserve that pattern; existing versions 1 and 2 have extra Q1 levels, which were included in distinctness comparisons only.',
      '',
      '## Solution-first, numerical and procedural checks',
      '',
      'Contexts were mapped before data were rendered. All six new worked problems were completed and checked before the proposed partial-credit tables were inserted. Each student exam was then extracted from its completed solution. The three question blocks are byte-identical within each pair; all five shared task macros match the original exam exactly. Tables, units, marks and numbering also agree.',
      '',
      'The full linked audit records each corresponding operation, dependencies, operand count, operand values and result for the original, existing 1/2, and new 3/4. Both new versions match the original operation sequence and arities. Checks include proportions, signed differences, square root and SE, alpha/tails, critical-value lookup, margins, separate endpoints, interval assembly, width by subtraction/doubling, every subsequent coverage test, counts, percentages and absolute errors. The original key\'s unscored sample-feasibility construction and Q2 category-distance witnesses also have fresh operands.',
      '',
      'Every replaceable numerical given, corresponding procedural operand, intermediate result and numerical final result differs from the original, both inspected alternates and the other new version. Q1 new values were checked against **both** levels in each existing alternate. An independent rational-arithmetic calculation rechecked all new answers. Moment calculations verify that positive samples and a positive remaining population can realize all supplied summaries; integer condition counts, signs, regularity assumptions, nesting and non-endpoint coverage behavior remain valid.',
      '',
      '| Version / question | Confidence | SE | Initial confidence interval(s), thousand COP | Subsequent coverage; absolute error (pp) |',
      '|---|---|---:|---|---|']
    for v in ('3','4'):
        for q,d in enumerate(DATA[v],1):
            r=calc(d)
            levels=' / '.join(fmt(x['c'])+'%' for x in r['levels'])
            cis=' / '.join(f"[{fmt(x['lo'])}, {fmt(x['hi'])}]" for x in r['levels'])
            cov=' / '.join(f"{fmt(x['cover'])}/{fmt(x['total'])} = {fmt(x['cov'])}%; {fmt(x['error'])} pp" for x in r['levels'])
            lines.append(f'| {v} / Q{q}'+(' (key example)' if q==3 else '')+f' | {levels} | {fmt(r["se"])} | {cis} | {cov} |')
    lines += ['',
      '**Unavoidable repetitions, explicitly justified:** question/task/study indices, grade, school year, prescribed marks and grading thresholds are fixed assessment structure. Probability normalization 1, equal-tail/width/midpoint factor 2, percent factor 100, and the unscored sample-variance degree adjustment 1 are fixed by the method. Boolean coverage results have only two possible values; validity-test results must remain true. Q1 retains ten interval rows and the Q3 example five: changing these totals would change the number of corresponding coverage-test operands, contrary to the required procedure. These totals therefore recur as denominators. Within a version, the initial sample size equals the second and subsequent sizes by design, and a shared mean, known SD, SE or margin must recur wherever that same dependency is reused. Every interval at a given level must have the same width. These are dependency identities, not retained replacement data. The original normal-reference constants remain as mathematical reference material; selected confidence/critical-value operands change. Rounded reference values for **96% (2.054)** and **97% (2.170)** were added, verified by the inverse standard normal CDF; the calculation method is unchanged.',
      '',
      '## Scoring, builds and limitations',
      '',
      '| Question | C1 task marks | C2 task marks | Total |',
      '|---|---|---|---:|',
      '| 1 | 2 + 2 = 4 | 1 + 2 + 1 = 4 | 8 |',
      '| 2 | 2 + 2 = 4 | 1 + 2 + 1 = 4 | 8 |',
      '| 3 | 3 + 3 = 6 | 2 + 2 + 2 = 6 | 12 |',
      '| Exam | **14** | **14** | **28** |',
      '',
      'Each key has 15 proposed partial-credit tables with exact row sums and explicit totals. Existing proposed component splits were retained under the official task allocations. Pass independently at 4/14 per criterion; no score transfer. Unsupported answers receive no credit; valid procedures may earn follow-through credit after arithmetic errors. The official missing-name/late-submission penalty of one point per criterion is present in both documents. Scenario validity remains inside Q3 marks, with no construction bonus. The original key paraphrases some task prompts and omits the exam\'s penalty sentence; the original exam clearly governs these instructions, so both new keys reproduce its exact task wording and policy. The source files remain untouched.',
      '',
      'All four documents were built twice with pdfLaTeX in separate isolated directories. Every rendered page was visually reviewed for header/logo, column flow, equations, tables, rubric fit, clipping, overlap and page breaks; the revised two-level calculation pages were inspected again. Final logs have no overfull boxes, unresolved references, duplicate destinations or compilation errors. Two benign underfull alignment notices per document remain in the inherited split interval-table style; visual inspection found no defect. Each key has 58 valid internal links, with no broken destination. PDF text/glyph bounds and score matrices were checked.',
      '',
      f'**Preservation:** SHA-256 checks confirm all **{len(preserved)}** recorded pre-existing source, alternate, dependency and build-output artifacts are unchanged. No existing output was overwritten. **Unresolved limitations: none.** Normal coverage remains the same stated approximation as the source, including negligible finite-population correction and supplied critical-value rounding.',
      '',
      f'[Full solution-step comparison and validation record]({(DEST/result_name).as_posix()})',
      '']
    report=DEST/(STEM+'_verification_3_4.md');write_new(report,'\n'.join(lines))
    print('Delivered four PDFs, four TeX files, report and detailed comparison.')
    print('Preserved:',len(preserved),'files; new step records:',sum(len(q) for v in ('3','4') for q in comparison[v]))

if __name__=='__main__':deliver()
