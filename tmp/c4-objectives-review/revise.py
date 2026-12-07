"""One-activity edits; preserve the session's starting files in this directory."""
from pathlib import Path
import re
root=Path(__file__).resolve().parents[2]
folder=root/'book/grade11/term_2/1-practice_activities'
p=folder/'G11_T2_L1_C4_practice.tex'
s=(Path(__file__).parent/'before-practice.tex').read_text(encoding='utf-8')
# Exact mathematical arguments only: never identifiers, words or command names.
for macro in ('HLMarginOfError','CE'):
    s=s.replace('\\'+macro+'{E_0}', '\\'+macro+r'{\mathrm{MoE}_0}')
    s=s.replace('\\'+macro+'{E}', '\\'+macro+r'{\mathrm{MoE}}')
M=r'\HLMarginOfError{\mathrm{MoE}}'
K=r'\GTenHLSecond{K}'
P=r'\GTenHLThird{P}'
T=r'\GTenHLValue{T}'
an=r'\GTenHLSecond{a}\HLObservationCount{n}'
# Remove width notation, calculations and redundant prose, retaining intervals.
s=s.replace(r'\newcommand{\CW}[1]{\ifCfourGuidance\HLIntervalWidth{#1}\else#1\fi}'+'\n','')
s=re.sub(r'^.*\\HLIntervalWidth\{W\}.*&.*\\\\\n','',s,flags=re.M) # legend and reference rows only
s=s.replace(r'\HLMarginOfError{Half-width}; \HLIntervalWidth{full} \HLIntervalWidth{width} is $2'+M+'$.',r'Half-width of the confidence interval.')
s=s.replace('Margin, bounds and width share a color family but retain separate roles.','Margin and bounds share a color family but retain separate roles.')
s=re.sub(r' Its \\HLIntervalWidth\{full\} \\HLIntervalWidth\{width\} is .*? thousand COP\.', '',s)
s=re.sub(r' \\HLIntervalWidth\{Full\} \\HLIntervalWidth\{width\} is .*? USD\.', '',s)
s=re.sub(r' The full width is .*? USD per pallet\.', '',s)
s=re.sub(r' and \$\\HLIntervalWidth\{W\}=.*? USD\.', '.',s)
s=s.replace(r'The second study has the larger estimated sample SD (\HLSampleSD{15} versus \HLSampleSD{10} USD); the first has the wider interval (\HLIntervalWidth{3.29} versus \HLIntervalWidth{2.4675} USD). Width depends on the supplied count and cutoff as well as sample variability.',r'The second study has the larger estimated sample SD (\HLSampleSD{15} versus \HLSampleSD{10} USD per pallet); the first has the larger Margin of Error (\HLMarginOfError{1.645} versus \HLMarginOfError{1.23375} USD per pallet). Margin of Error depends on the supplied count and cutoff as well as sample variability. The largest Margin of Error also identifies the widest interval.')
# The bounds row was removed with its width discussion: restore its useful definition.
anchor=r'$\GTenHLSecond{a},\GTenHLThird{b},'
idx=s.index(anchor)
s=s[:idx]+r'$\HLIntervalBounds{L},\HLIntervalBounds{U}$ & \HLIntervalBounds{Bounds} & $\HLIntervalBounds{L}=\HLSampleMean{\bar x}-'+M+r'$, $\HLIntervalBounds{U}=\HLSampleMean{\bar x}+'+M+r'$. & \ExampleTwo Endpoints \HLIntervalBounds{48.355} and \HLIntervalBounds{51.645} USD per pallet.\\'+'\n'+s[idx:]
s=re.sub(r',\\quad \\HLIntervalWidth\{W\}=.*?(?=\n\\\])','.',s)
# Distinct cost symbols, definitions and explicit sum.
s=s.replace(an+'&=', K+'='+an+'&=')
s=s.replace(an+'=', K+'='+an+'=')
s=s.replace(r'\GTenHLSecond{Collection} $'+an+'$',r'\GTenHLSecond{Collection} $'+K+'$')
s=s.replace('$'+an+'$ &', '$'+K+'$; $'+r'\GTenHLSecond{a}'+'$ &')
s=s.replace('Cost per observation times sample size.', '$'+K+'='+an+'$; $'+r'\GTenHLSecond{a}'+'$ is cost per observation.')
s=s.replace('$'+an+r'$; $\GTenHLThird{b}(e^{'+M+r'/\HLMarginOfError{\mathrm{MoE}_0}}-1)$; $'+T+'$', '$'+K+'$; $'+P+'$; $'+T+'$')
s=s.replace('Add \\GTenHLSecond{collection} \\GTenHLSecond{cost} and \\GTenHLThird{uncertainty} \\GTenHLThird{penalty}.', '$'+K+'='+an+'$; $'+P+r'=\GTenHLThird{b}(e^{'+M+r'/\HLMarginOfError{\mathrm{MoE}_0}}-1)$. $'+T+'='+K+'+'+P+'$.')
s=s.replace(r'\GTenHLValue{)}='+an, r'\GTenHLValue{)}='+K+'+'+P+'='+an)
s=s.replace('Here $\\HLObservationCount{n}$ counts', 'Define $'+K+'='+an+'$ and $'+P+r'=\GTenHLThird{b}(e^{'+M+r'/\HLMarginOfError{\mathrm{MoE}_0}}-1)$, so $'+T+'='+K+'+'+P+'$. Here $\\HLObservationCount{n}$ counts')
# Prompts name outcomes; calculations belong to the procedure and solutions.
s=s.replace('Choose the cheapest offered study.',r'Choose the offered study with the lowest total cost $\CT{T}=\CK{K}+\CJ{P}$.')
# Headings/navigation cannot use prompt-only macros with a different semantic state.
s=s.replace('Task 1: choose the cheapest offered study.', 'Task 1: choose the study with lowest total cost.')
s=s.replace('Task 1: Choose the cheapest offered study', 'Task 1: Choose the study with lowest total cost')
for start in ('Construct five intervals.', 'Construct all ten sample-size and \\CC{confidence} combinations.'):
    s=re.sub(re.escape(start)+r'.*?Choose the cheapest option\.', r'Choose among the supplied offers using unrounded totals. Report the selected count, confidence level and total cost, supported by a comparison table following the procedure in Section 2.',s)
s=re.sub(r'For all eight combinations calculate .*?Choose the cheapest offered combination, reporting its supplied count, confidence level and cost\.', 'Choose among all eight combinations using unrounded totals; report the selected offer group, supplied count, confidence level and total cost.',s)
s=s.replace('Calculate the construction margin, interval, collection cost, uncertainty penalty and total cost for every offer. Choose the cheapest offered study and report its count, confidence level and cost.', 'Compare unrounded totals for all three offers. Report the selected study, count, confidence level and total cost.')
for phrase in ('Compare \\CS{estimated} \\CS{variability} and \\CW{width}.','Compare estimated sample variability and interval width.'):
    s=s.replace(phrase, 'Find the largest estimated sample SD and the largest Margin of Error.')
s=s.replace('Task 2: Compare sample SD and interval width', 'Task 2: Find largest SD and largest Margin of Error')
s=s.replace('Task 2: compare sample SD and width.', 'Task 2: find largest SD and largest Margin of Error.')
s=s.replace('Task 2: compare estimated sample SD and width.', 'Task 2: find largest SD and largest Margin of Error.')
s=re.sub(r'Calculate \$\\CE\{\\mathrm\{MoE\}\}=.*?Explain briefly why the answers can differ\.', 'Identify separately the study with the largest estimated sample standard deviation and the study with the largest Margin of Error. Explain briefly why the answers can differ.',s)
s=re.sub(r'Calculate \$\\CE\{\\mathrm\{MoE\}\}=.*?Identify separately the largest estimated sample SD and the widest interval; explain why they can differ\.', 'Identify separately the study with the largest estimated sample SD and the study with the largest Margin of Error; explain why the answers can differ.',s)
s=s.replace('All endpoints, margins, SDs and widths', 'All endpoints, margins and SDs')
s=s.replace('Task 2 compares \\HLSampleSD{estimated} \\HLSampleSD{variability} and \\HLIntervalWidth{interval} \\HLIntervalWidth{width}.','Task 2 identifies separately the largest estimated sample SD and the largest Margin of Error, then explains why the studies can differ.')
s=s.replace('Task 1 chooses the cheapest offered study.', 'Task 1 selects the offered study with the lowest total cost $'+T+'='+K+'+'+P+'$.')
s=s.replace(r'\textbf{Task 1: choose the cheapest offered study.}',r'\textbf{Task 1: choose the study with lowest total cost.}')
s=s.replace('collection cost $'+an+'$, penalty', 'collection cost $'+K+'='+an+'$, penalty $'+P+'='+r'\GTenHLThird{b}(e^{'+M+r'/\HLMarginOfError{\mathrm{MoE}_0}}-1)$ and total $'+T+'='+K+'+'+P+'$. Compare unrounded totals; report the supplied $\\HLObservationCount{n}$, confidence level and cost of the cheapest offer.IGNORE') if False else s
s=s.replace('and total $'+T+'$. Compare unrounded', 'and total $'+T+'='+K+'+'+P+'$. Compare unrounded')
s=s.replace('collection cost $'+an+'$,', 'collection cost $'+K+'='+an+'$,')
s=s.replace(r'\textbf{Task 2: compare estimated sample variability and interval width.}',r'\textbf{Task 2: find largest SD and largest Margin of Error.}')
s=re.sub(r' and calculate \$\\HLIntervalWidth\{W\}=.*?\$\. Identify the largest estimated sample SD and the widest interval separately\.', '. Identify the study with the largest estimated sample SD and the study with the largest Margin of Error separately, then explain why they can differ.',s)
# Strip the obsolete fourth column from each Task 2 solution table.
def strip_width_table(match):
    t=match.group()
    if 'HLIntervalWidth' not in t and 'Width bounds' not in t: return t
    t=t.replace('{@{}crcr@{}}','{@{}crc@{}}').replace('{@{}clll@{}}','{@{}cll@{}}')
    return re.sub(r' & [^&\n]*?(?=\\\\)', '',t) if False else '\n'.join(line.rsplit(' & ',1)[0]+r'\\'+(r'\midrule' if r'\midrule' in line else '') if ' & ' in line and r'\\' in line else line for line in t.split('\n'))
s=re.sub(r'\\begin\{tabular\}\{@\{\}(?:crcr|clll)@\{\}\}.*?\\end\{tabular\}',strip_width_table,s,flags=re.S)
s=re.sub(r' \\HLIntervalWidth\{Full\} \\HLIntervalWidth\{width\} is .*?\$\.', '',s)
s=s.replace('All three quantities are', 'Both quantities are')
for width,margin,unit in [('27.44','13.72','thousand COP per courier'),('6.86','3.43','USD per pallet'),('10.78','5.39','USD per shipment')]:
    s=s.replace(r'Study B has the \HLIntervalWidth{widest} \HLIntervalWidth{interval}: $\HLIntervalWidth{'+width+'}$ '+unit+r'. \HLIntervalWidth{Width} is $2\HLCriticalValue{z^*}\HLSampleSD{s}/\sqrt {\HLObservationCount{n}}$.',r'Study B has the largest Margin of Error: $\HLMarginOfError{'+margin+'}$ '+unit+'. Margin of Error is $'+M+r'=\HLCriticalValue{z^*}\HLSampleSD{s}/\sqrt {\HLObservationCount{n}}$.')
s=s.replace('Read each half-width, estimate the sample SD with the supplied count and cutoff, and compare full widths separately.', 'Obtain the Margin of Error, estimate the sample SD with the supplied count and cutoff, and compare the two quantities separately.')
s=s.replace(r'The widest interval is study A, \HLIntervalWidth{5.88}',r'The largest Margin of Error is study A, \HLMarginOfError{2.94}')
s=s.replace(r'The widest interval is study A, \HLIntervalWidth{40}',r'The largest Margin of Error is study A, \HLMarginOfError{20}')
s=s.replace(r'Width is $\HLIntervalWidth{W}=2\HLCriticalValue{z^*}\HLSampleSD{s}/\sqrt{\HLObservationCount{n}}$.', 'Margin of Error is $'+M+r'=\HLCriticalValue{z^*}\HLSampleSD{s}/\sqrt{\HLObservationCount{n}}$.')
s=s.replace(r', and the construction width is within $\HLIntervalWidth{1}$ of the displayed width', '')
s=s.replace('Margin bounds & Estimated SD bounds', 'Margin of Error bounds & Estimated SD bounds')
s=s.replace('A has the widest displayed interval and its lower construction-width bound exceeds both other upper bounds, so it also has the widest construction interval. The exact construction widths cannot be read from whole-number endpoints.', 'A has the largest nominal Margin of Error, and its lower Margin of Error bound exceeds both other upper bounds. Thus A remains the largest within endpoint rounding error. The exact construction margins cannot be read from whole-number endpoints.')
p.write_text(s,encoding='utf-8')
print('Revised practice source:',len(s.splitlines()),'lines')
