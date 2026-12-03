from pathlib import Path
import re
p=Path('book/grade11/term_2/2-class_activities/G11_T2_L1_C4_classroom_activity.tex')
s=p.read_text(encoding='utf-8')
Path('tmp/c4-moe-review/before.tex').write_text(s,encoding='utf-8')
updated,count=re.subn(r'(?<![A-Za-z])E(?![A-Za-z])',lambda m:r'\mathrm{MoE}',s)
assert count>0
assert updated.replace(r'\mathrm{MoE}','E')==s
p.write_text(updated,encoding='utf-8')
print(f'Replaced {count} margin symbols, including reference margins; all other source content preserved.')
