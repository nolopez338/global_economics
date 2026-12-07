from pathlib import Path
import shutil

review = Path(__file__).resolve().parent
target = review.parents[1] / 'book/fundamentals/mathematics_notation_posters.tex'
old = target.read_bytes()
current = old.decode('utf-8')
refined = (review / 'refined.tex').read_text(encoding='utf-8')
start, end = current.index('% PAGE A-2:'), current.index('% PAGE B-1:')
rs, re = refined.index('% PAGE A-2:'), refined.index('% PAGE B-1:')
block = refined[rs:re].replace('3.72', '3.32').replace('5 physical mm', '5.4 physical mm')
block = block.replace('% Flush the preceding physical page',
                      '% Final ink: y=31.99--904.03 PDF pt, giving 11.29/11.28 mm top/bottom.\n'
                      '% The 17.23 physical mm gained are distributed through measured clearances.\n'
                      '% Flush the preceding physical page', 1)
merged = current[:start] + block + current[end:]
assert target.read_bytes() == old
(review / 'before-refinement.tex').write_bytes(old)
shutil.copyfile(review / 'final-build/mathematics_notation_posters.pdf', review / 'before-refinement.pdf')
target.write_text(merged, encoding='utf-8')
(review / 'final-source.tex').write_text(merged, encoding='utf-8')
# Keep a final isolated source for the exact baseline-neighbor comparison.
(review / 'isolated-final.tex').write_text(refined[:rs] + block + refined[re:], encoding='utf-8')
print('Applied only the measured A-2 refinement; neighboring source retained exactly.')
