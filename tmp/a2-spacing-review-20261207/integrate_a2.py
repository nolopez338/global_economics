from pathlib import Path
import hashlib

review = Path(__file__).resolve().parent
root = review.parents[1]
target = root / 'book/fundamentals/mathematics_notation_posters.tex'
old_bytes = target.read_bytes()
current = old_bytes.decode('utf-8')
baseline = (review / 'baseline.tex').read_text(encoding='utf-8')
candidate = (review / 'candidate.tex').read_text(encoding='utf-8')
def span(s):
    return s.index('% PAGE A-2:'), s.index('% PAGE B-1:')
start, end = span(current)
bs, be = span(baseline)
cs, ce = span(candidate)
assert current[start:end] == baseline[bs:be], 'A-2 itself changed concurrently; review before integrating.'
block = candidate[cs:ce].replace('\\pgfshipoutphysicalpage\n\\begingroup',
                                '\\ifpgfphysicalpageempty\\else\\pgfshipoutphysicalpage\\fi\n\\begingroup', 1)
merged = current[:start] + block + current[end:]
(review / 'pre-a2-integration.tex').write_bytes(old_bytes)
(review / 'merged-source.tex').write_text(merged, encoding='utf-8')
(review / 'isolated-final.tex').write_text(candidate[:cs] + block + candidate[ce:], encoding='utf-8')
assert target.read_bytes() == old_bytes, 'Source changed during integration; retry from latest.'
target.write_text(merged, encoding='utf-8')
print('Integrated A-2 only; all current bytes outside the A-2 block preserved.')
print('Source SHA256:', hashlib.sha256(target.read_bytes()).hexdigest())
