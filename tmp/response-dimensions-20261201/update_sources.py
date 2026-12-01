"""Task-specific edits against the saved starting sources."""
from pathlib import Path

task = Path(__file__).resolve().parent
root = task.parents[1]
source_dir = root / 'book/grade10/term_2/4-learning_evidences'
for baseline in sorted((task / 'baseline').glob('*.tex')):
    text = baseline.read_text(encoding='utf-8')
    before, response = text.split(r'\begingroup % Response styling', 1)
    response = response.replace(
        r'\newcommand{\MappingTable}[1]{%',
        r'\NewDocumentCommand{\MappingTable}{O{\strut} m}{%')
    response = response.replace(
        ' Outcome & Probability / work & $X$\\\\',
        ' #1Outcome & Probability / work & $X$\\\\')
    start = response.index(r'\NewDocumentCommand{\MappingTable}')
    end = response.index(r'\newcommand{\PMFTable}', start)
    response = response[:start] + response[start:end].replace(
        r'\RepeatBlankRows{#1}', r'\RepeatBlankRows{#2}') + response[end:]
    response = response.replace(
        r'\ResponsePair{\COne{1}{8}{4}}{\COne{2}{9}{6}}',
        r'\ResponsePair{\COne{1}{9}{6}}{\COne{2}{9}{6}}')
    response = response.replace(
        r' \MappingTable{7}',
        '% Match the payout table\'s two-line header and nine 5 mm writing rows.\n'
        r' \MappingTable[\rule[-\dimexpr\dp\strutbox+\baselineskip\relax]{0pt}{2\baselineskip}]{9}')
    response = response.replace(r'\DistributionBlock{5}{3}{4}', r'\DistributionBlock{5}{7}{8}')
    result = before + r'\begingroup % Response styling' + response
    assert result != text
    with (source_dir / baseline.name).open('w', encoding='utf-8', newline='\n') as f:
        f.write(result)
