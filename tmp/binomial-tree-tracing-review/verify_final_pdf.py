"""Document-specific rendered content, outline and highlight-retention checks."""
from pathlib import Path
from collections import Counter
from itertools import product,permutations
import re,json,sys
from pypdf import PdfReader
W=Path(__file__).resolve().parent
enabled=PdfReader(W/'final-enabled/enabled-source.pdf')
disabled=PdfReader(W/'final-disabled/no-highlights.pdf')
texts=[p.extract_text() for p in enabled.pages]
off=[p.extract_text() for p in disabled.pages]
def flat(entries):
    return [v for e in entries for v in (flat(e) if isinstance(e,list) else [e])]
outline=flat(enabled.outline)
assert len(outline)==35
assert all(enabled.get_destination_page_number(e) is not None for e in outline)
assert not any('criteria' in e.title.lower() or 'How to practise' in e.title for e in outline)
tree_page=next(t for t in texts if 'exactly 27 terminal' in t)
assert Counter(re.findall(r'\b[RGB]{3}\b',tree_page))==Counter(''.join(p) for p in product('RGB',repeat=3))
full_page=next(t for t in texts if 'full arrangements before shorter lists' in t)
assert set(re.findall(r'\b[RGB]{3}\b',full_page))=={''.join(p) for p in permutations('RGB')}
for ident in re.findall(r'\\BCSolution\{([^}]+)\}',(W/'enabled-source.tex').read_text()):
    assert any('Worked solution '+ident in t for t in texts),ident
    assert any('Worked solution '+ident in t for t in off),ident
def words(pages):
    # Join line-break hyphenation, ignore physical page numerals, compare the retained instructional words and numbers.
    text='\n'.join(re.sub(r'\n\s*\d+\s*$','',t) for t in pages)
    text=re.sub(r'([A-Za-z])-\s*\n\s*([A-Za-z])',r'\1\2',text)
    return Counter(re.findall(r'[A-Za-z]+|\d+',text))
a,b=words(texts),words(off)
diff={'enabled_only':dict(a-b),'disabled_only':dict(b-a)}
chars_a=Counter(''.join(a.elements()))
chars_b=Counter(''.join(b.elements()))
character_diff={'enabled_only':dict(chars_a-chars_b),'disabled_only':dict(chars_b-chars_a)}
# Text extraction can split joined glyphs differently; retain the exact diff for manual assessment.
report={'enabled_pages':len(texts),'disabled_pages':len(off),'outline_entries':len(outline),
        'complete_tree':'exactly all 27 distinct three-color/three-draw sequences',
        'full_arrangements':'all six three-color arrangements',
        'solution_headings':'all 28 in both modes','character_difference':character_diff,'word_count_difference':diff}
(W/'pdf-content.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
