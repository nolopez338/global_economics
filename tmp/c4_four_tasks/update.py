from pathlib import Path
import re

path = Path('book/grade10/term_2/2-class_activities/G10_T2_L1_C4_classroom_activity.tex')
s = path.read_text(encoding='utf-8-sig')
s = re.sub(r'\\newcommand\{\\EVGraph\}.*?(?=\n\{\\centering)', '', s, flags=re.S)
s = s.replace('Binomial Models and Individual Break-Even Analysis', 'Binomial Models and Initial Expected Net Profits')
s = s.replace(r'$g_i(p),p_i^*$ & Expectation and root & $g_i(p)=\mathbb E_p[Y_i]=a_i+b_inp$; $p_i^*=-a_i/(b_in)$.',
              r'$\mathbb E_{p_0}[Y_i]$ & Initial expected net profit & $\sum_{k=0}^{n}f_i(k)q_k(p_0)=a_i+b_inp_0$ USD per stated period.')
start = s.index(r'\textbf{Expected net profit.}')
end = s.index(r'\textbf{Reusable procedure.}', start)
s = s[:start] + r'''\textbf{Initial expected net profit.} Since $\mathbb E_{p_0}[B_j]=p_0$, linearity gives $\mathbb E_{p_0}[X]=np_0$ and
\[
\mathbb E_{p_0}[Y_i]=\sum_{k=0}^{n}f_i(k)q_k(p_0)
=a_i\sum_{k=0}^{n}q_k(p_0)+b_i\sum_{k=0}^{n}kq_k(p_0)=a_i+b_inp_0.
\]
This is the long-run average net profit in USD per stated period: a positive value means expected net gain, a negative value means expected net loss, and zero means zero average net profit.

''' + s[end:]
s = s.replace(r'\item Calculate initial expectations; vary $p$ with the other data fixed, find each root and sign intervals, and graph each expectation with its contextual meaning.',
              r'\item Calculate each initial expected net profit and state its meaning in USD per stated period.')

titles = [
    'Trial events and indicators, four binomial conditions, count model, and each monetary rule.',
    r'All symbolic and initial masses; complete count and monetary supports, PMFs and ordered CDFs for every real threshold, including $p=0,1$.',
    'Specified exact and cumulative count probabilities; each strict loss as an integer-count event and its initial probability, excluding zero profit.',
    'Each initial expected net profit and its meaning in USD per stated period.',
]
short = ['Binomial model and monetary rules.', 'Masses, supports, PMFs and ordered CDFs.', 'Count probabilities and strict losses.', 'Initial expected net profits.']
start = s.index(r'\stageheading{General tasks}')
end = s.index(r'\newpage', start)
general = '\\stageheading{General tasks}\n'
for n, (title, instruction) in enumerate(zip(short, titles), 1):
    general += f'\\task{{Task {n} --- {title}}}{{{instruction}}}\n'
s = s[:start] + general + '\n' + s[end:]

# Remove the worked and guided material beyond the newly requested scope.
worked_start = s.index(r'\subtaskheading{2}{Functions, roots and sign intervals}')
guided_start = s.index('\n\\newpage\n\\begingroup', worked_start)
s = s[:worked_start] + r'''\textbf{Interpretation.} Outdoor repairs have zero average net profit even though an individual week can realize a gain or a loss.
Indoor lessons have expected net gain USD 27 per week; this average does not guarantee a gain in a particular week.

''' + s[guided_start:]
guided_excess = s.index(r'\subtaskheading{2}{Functions, roots and sign intervals}')
guided_end = s.index('\\par\\clearpage\n\\endgroup', guided_excess)
s = s[:guided_excess] + s[guided_end:]

# Give each requested output its own task, repeated consistently in both examples.
s = s.replace(r'\task{Task 1 --- Build the binomial model and money rules.}{}',
              r'\task{Task 1 --- '+short[0]+'}{}')
s = s.replace(r'\subtaskheading{2}{Masses and complete distributions}',
              r'\task{Task 2 --- '+short[1]+'}{}\n'+r'\subtaskheading{1}{Masses and complete distributions}')
s = s.replace(r'\subtaskheading{3}{Count probabilities and strict losses}',
              r'\task{Task 3 --- '+short[2]+'}{}\n'+r'\subtaskheading{1}{Count probabilities and strict losses}')
s = s.replace(r'\task{Task 2 --- Individual expected values.}{}',
              r'\task{Task 4 --- '+short[3]+'}{}')
s = s.replace('Task 1, stage 2 continued', 'Task 2, stage 1 continued')
s = s.replace('{}\\n\\subtaskheading', '{}\n\\subtaskheading')
# Let the short worked expectation block follow the probability solution naturally.
s = s.replace('\\newpage\n\\task{Task 4', '\\Needspace{17\\baselineskip}\n\\task{Task 4')
s = s.replace(r'Calculate the initial expectation from the distribution and from $a_1+b_1\mathbb E[X]$; give its meaning in USD per day.',
              'Calculate the initial expected net profit and give its meaning in USD per day.')
s = s.replace(r'Calculate the initial expectation from the distribution and from $a_2+b_2\mathbb E[X]$; give its meaning in USD per day.',
              'Calculate the initial expected net profit and give its meaning in USD per day.')
assert not re.search(r'root|graph|sign intervals|g_i\(p\)|p_i\^\*', s, re.I)
path.write_text(s, encoding='utf-8')
