from pathlib import Path
import re
w=Path(__file__).resolve().parent
stem='G10_T2_L1_C4_practice_activity'
destination=w/'delivery-enabled'
destination.mkdir(exist_ok=True)
aux=(w/'integrated-enabled'/f'{stem}.aux').read_text()
# Reuse the checked reference cache after moving the navigation-only page 97.
# The real TeX run remains authoritative: rerun if it reports changed labels.
aux=re.sub(r'(\\newlabel\{[^\n]*?\}\{\{[^\n]*?\}\{)(\d+)(\})',
           lambda m:m[1]+str(int(m[2])-(int(m[2])>97))+m[3],aux)
aux=re.sub(r'(\\contentsline \{[^\n]*?\}\{[^\n]*?\}\{)(\d+)(\})',
           lambda m:m[1]+str(int(m[2])-(int(m[2])>97))+m[3],aux)
aux=aux.replace(r'\gdef \@abspage@last{119}',r'\gdef \@abspage@last{118}')
assert re.search(r'\\newlabel\{sol:c4-restaurant-decision\}\{\{[^}]*\}\{97\}',aux)
assert re.search(r'\\newlabel\{prob:defects\}\{\{[^}]*\}\{102\}',aux)
(destination/f'{stem}.aux').write_text(aux)
(destination/f'{stem}.toc').write_bytes((w/'integrated-enabled'/f'{stem}.toc').read_bytes())
print('Prepared existing reference cache; TeX and PDF link checks will verify actual page bindings.')
