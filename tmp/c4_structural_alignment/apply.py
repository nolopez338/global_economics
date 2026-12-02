from pathlib import Path
import re, sys

root = Path(__file__).resolve().parents[2]
target = root / 'book/grade10/term_2/1-practice_activities/G10_T2_L1_C4_practice_activity.tex'
baseline = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'before.tex'
if len(sys.argv)>2: target = Path(sys.argv[2])
text = baseline.read_text(encoding='utf-8')
helpers = r'''
% Coordinate only the displays in one coherent listing. Each block retains its
% own substitution grid; the listing remains breakable between display blocks.
\newlength{\CalculationLeftWidth}
\newlength{\CalculationGroupWidth}
\newsavebox{\CalculationBox}
\newcommand{\MeasureCalculationText}[1]{}
\newcommand{\TypesetCalculationText}[1]{#1}
\newcommand{\CalculationLHS}[1]{%
  \makebox[\CalculationLeftWidth][r]{$\displaystyle#1$}}
\NewDocumentCommand{\MeasureCalculationBlock}{O{0} +m}{%
  \sbox{\CalculationBox}{$\displaystyle#2$}%
  \ifdim\wd\CalculationBox>\CalculationGroupWidth
    \setlength{\CalculationGroupWidth}{\wd\CalculationBox}%
  \fi}
\NewDocumentCommand{\TypesetCalculationBlock}{O{0} +m}{%
  \ifnum#1>0\Needspace{#1\baselineskip}\fi
  \sbox{\CalculationBox}{$\displaystyle#2$}%
  \[\makebox[\CalculationGroupWidth][l]{\usebox{\CalculationBox}}\]}
\NewDocumentEnvironment{CalculationListing}{m +b}{%
  \begingroup
  \settowidth{\CalculationLeftWidth}{$\displaystyle#1$}%
  \setlength{\CalculationGroupWidth}{0pt}%
  \let\CalculationBlock\MeasureCalculationBlock
  \let\CalculationText\MeasureCalculationText
  #2%
  \ifdim\CalculationGroupWidth>\linewidth
    \PackageWarning{C4-local-alignment}{Calculation listing exceeds local linewidth}%
  \fi
  \let\CalculationBlock\TypesetCalculationBlock
  \let\CalculationText\TypesetCalculationText
  #2%
  \endgroup
}{}
'''
text = text.replace('\n% Document-local extension:', '\n' + helpers + '\n% Document-local extension:', 1)

# These 39 exact arrays already contain the substitution correspondence. Change
# only their LHS cells and placement, leaving every RHS cell untouched.
pair_start = r'\Needspace{6\baselineskip}' + '\n' + r'\[\begin{array}{@{}>{\displaystyle}l*{14}{@{\;}>{\displaystyle}c}@{}}'
position = 0
groups = pairs = 0
while True:
    start = text.find(pair_start, position)
    if start < 0:
        break
    end = start
    blocks = []
    sample = None
    while text.startswith(pair_start, end):
        finish = text.index(r'\end{array}\]', end) + len(r'\end{array}\]')
        block = text[end:finish]
        math = block.split(r'\[', 1)[1][:-2]
        lines = math.splitlines()
        assert len(lines) == 4
        for i in (1, 2):
            lhs, rhs = lines[i].split(' & ', 1)
            if i == 2:
                sample = lhs
            lines[i] = r'\CalculationLHS{' + lhs + '} & ' + rhs
        blocks.append(r'\CalculationBlock[6]{' + '\n'.join(lines) + '}')
        pairs += 1
        end = finish
        if text[end:end+1] == '\n' and text.startswith(pair_start, end+1):
            end += 1
        else:
            break
    replacement = r'\begin{CalculationListing}{' + sample + '}\n' + '\n'.join(blocks) + '\n' + r'\end{CalculationListing}'
    text = text[:start] + replacement + text[end:]
    position = start + len(replacement)
    groups += 1
assert (groups, pairs) == (8, 39)

# The expectation formula / zero equation and the adjacent sign-interval
# derivation are one group per plan. Keep their two display boundaries, their
# existing rows and native structural columns; do not add factor columns.
display = re.compile(r'\\\[\s*\\begin\{aligned\}.*?\\end\{aligned\}\s*\\\]', re.S)
matches = list(display.finditer(text))
edits = []
for first, second in zip(matches, matches[1:]):
    if text[first.end():second.start()].strip():
        continue
    a, b = first.group(), second.group()
    if not (r'\ExpectedValue{\mathbb E[' in a and r'\ExpectedValue{\mathbb E[' in b and r'\ExpectedValue{]}>0&' in b):
        continue
    bodies = []
    sample = None
    for block in (a, b):
        math = block[2:-2].strip()
        inside = math[len(r'\begin{aligned}'):-len(r'\end{aligned}')]
        rows = inside.split(r'\\')
        for i, row in enumerate(rows):
            lhs, rhs = row.split('&', 1)
            if lhs.strip().endswith('>0'):
                sample = lhs.strip()
            rows[i] = r'\CalculationLHS{' + lhs.strip() + '}&' + rhs
        bodies.append(r'\CalculationBlock{\begin{aligned}' + r'\\'.join(rows) + r'\end{aligned}}')
    assert sample
    replacement = r'\begin{CalculationListing}{' + sample + '}\n' + '\n'.join(bodies) + '\n' + r'\end{CalculationListing}'
    edits.append((first.start(), second.end(), replacement))
assert len(edits) == 18, len(edits)
for start, end, replacement in reversed(edits):
    text = text[:start] + replacement + text[end:]

# Repeated event statements in the three two-row count-event derivations.
# Both rows retain their original probability and complete arithmetic chains.
count_events = 0
for match in reversed(list(re.finditer(r'\\\[\\begin\{gathered\}\\HLProbability\{P\(\}.*?\\end\{gathered\}\\\]', text, re.S))):
    block = match.group()
    rows = block[len(r'\[\begin{gathered}'):-len(r'\end{gathered}\]')].split(r'\\')
    assert len(rows) == 2
    rows = [row.replace(r'\HLProbability{)}=', r'\HLProbability{)}&=', 1) for row in rows]
    assert all('&=' in row for row in rows)
    replacement = r'\[\begin{aligned}' + r'\\'.join(rows) + r'\end{aligned}\]'
    text = text[:match.start()] + replacement + text[match.end():]
    count_events += 1
assert count_events == 3

# General distribution definitions form a structural family for each variable.
# Prose passes through unchanged, and every cases expression / horizontal pair
# remains intact. The invisible sample array measures ALL left-hand sides.
all_displays = list(re.finditer(r'\\\[.*?\\\]', text, re.S))
definition_edits = []
definition_blocks = 0
for i, match in enumerate(all_displays):
    first_body = match.group()[2:-2].strip()
    if first_body.startswith(r'\Count{S_X}'):
        count = 2
    elif first_body.startswith(r'\Money{S_{Y_'):
        count = 3
    else:
        continue
    family = all_displays[i:i+count]
    labels = []
    blocks = []
    previous_end = match.start()
    for member in family:
        between = text[previous_end:member.start()]
        if between.strip():
            blocks.append(r'\CalculationText{' + between + '}')
        math = member.group()[2:-2].strip()
        depth = 0
        for j, char in enumerate(math):
            if char == '{': depth += 1
            elif char == '}': depth -= 1
            elif char == '=' and depth == 0: break
        assert char == '='
        lhs, rhs = math[:j], math[j+1:]
        labels.append(lhs)
        blocks.append(r'\CalculationBlock{\begin{aligned}\CalculationLHS{' + lhs + '}&=' + rhs + r'\end{aligned}}')
        previous_end = member.end()
    assert (r'\HLProbability{m_X(' if count == 2 else r'\HLCumulativeProbability{F_{Y_') in family[-1].group()
    sample = r'\begin{array}{@{}>{\displaystyle}r@{}}' + r'\\'.join(labels) + r'\end{array}'
    replacement = r'\begin{CalculationListing}{' + sample + '}\n' + '\n'.join(blocks) + '\n' + r'\end{CalculationListing}'
    definition_edits.append((match.start(), family[-1].end(), replacement))
    definition_blocks += count
assert (len(definition_edits), definition_blocks) == (26, 70)
for start, end, replacement in reversed(definition_edits):
    text = text[:start] + replacement + text[end:]

# The enabled three-plan map fills its page. Keep its existing return arrows
# with the preceding written solution rather than alone on the next page.
old_nav = r'''% BEGIN C4 DIAGRAM INSERTION
\CFourRestaurantModel
% END C4 DIAGRAM INSERTION
\secInicio[prob:fees][sec:t2-c4-advanced]'''
new_nav = r'''\secInicio[prob:fees][sec:t2-c4-advanced]
% BEGIN C4 DIAGRAM INSERTION
\CFourRestaurantModel
% END C4 DIAGRAM INSERTION'''
if old_nav in text:
    assert text.count(old_nav)==1
    text=text.replace(old_nav,new_nav)
target.write_text(text, encoding='utf-8', newline='\n')
print(f'Aligned {groups} binomial listings ({pairs} preserved pairs), {len(edits)} expectation/sign groups, {count_events} count-event derivations, {len(definition_edits)} distribution-definition listings ({definition_blocks} displays).')
