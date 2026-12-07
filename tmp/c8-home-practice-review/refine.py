from pathlib import Path
import re

root = Path(__file__).resolve().parents[2]
target = root / 'book/grade11/term_2/1-practice_activities/G11_T2_L3_C8_practice.tex'
s = target.read_text(encoding='utf-8')
s = s.replace("The exact C8 wording above is retained; proportions require a different model.", "Use a quantitative response such as cost or time; proportions require a different model.")
s = s.replace(r'$\HLTailArea{(1-C)/2}=\HLTailArea{0.05}$, where the $C$ inside this tail-area expression denotes the separately highlighted confidence level.', r'$\HLTailArea{\alpha/2}=(1-\HLConfidence{C})/2=\HLTailArea{0.05}$.')
# Let concept names wrap at word boundaries, retaining the same semantic role.
s = re.sub(r'\\(HL[A-Za-z]+)\{([A-Za-z]+(?: [A-Za-z]+)+)\}', lambda m: ' '.join('\\'+m[1]+'{'+w+'}' for w in m[2].split()), s)
s = s.replace(r'$\HLModelControl{df}=\HLObservationCount{n}-1$ &', r'$\HLModelControl{df}$\par $=\HLObservationCount{n}-1$ &')
s = s.replace(r'$\HLMarginOfError{E}=\HLCriticalValue{t^*}\times\HLStandardError{\widehat{SE}}$. &', r'$\HLMarginOfError{E}$ equals\par $\HLCriticalValue{t^*}\times\HLStandardError{\widehat{SE}}$. &')
s = s.replace(r'$\HLConfidence{95\%}=\HLConfidence{0.95}$', r'$\HLConfidence{95\%}$ or $\HLConfidence{0.95}$')
s = s.replace(r'$\HLConfidence{90\%}=\HLConfidence{0.90}$', r'$\HLConfidence{90\%}$ or $\HLConfidence{0.90}$')
s = s.replace('\n\t\\clearpage\n\n\\clearpage', '\n\\clearpage')
# Preserve original scenarios and mathematics, connecting notation and values.
replacements = {
r'$\bar x=84.60$': r'$\HLSampleMean{\bar x}=\HLSampleMean{84.60}$',
r'$s=6.80$': r'$\HLSampleSD{s}=\HLSampleSD{6.80}$',
r'The parameter $\mu$': r'The \HLPopulationMean{parameter} $\HLPopulationMean{\mu}$',
r'unknown population SD using $s$': r'unknown \HLPopulationSD{population SD} using $\HLSampleSD{s}$',
r'$df=n-1=11$': r'$\HLModelControl{df}=\HLObservationCount{n}-1=\HLModelControl{11}$',
r'central 95\% leaves 0.025 in each tail, giving $t^*=2.201$': r'central \HLConfidence{95\%} leaves $\HLTailArea{0.025}$ in each tail, giving $\HLCriticalValue{t^*}=\HLCriticalValue{2.201}$',
r'\widehat{SE}=\frac{s}{\sqrt n}=\frac{6.80}{\sqrt{12}}\approx1.9630': r'\HLStandardError{\widehat{SE}}=\frac{\HLSampleSD{s}}{\sqrt{\HLObservationCount{n}}}=\frac{\HLSampleSD{6.80}}{\sqrt{\HLObservationCount{12}}}\approx\HLStandardError{1.9630}',
r'E=2.201\left(\frac{6.80}{\sqrt{12}}\right)\approx4.3205': r'\HLMarginOfError{E}=\HLCriticalValue{2.201}\left(\frac{\HLSampleSD{6.80}}{\sqrt{\HLObservationCount{12}}}\right)\approx\HLMarginOfError{4.3205}',
r'The 95\% interval is $84.60\pm E$, or approximately $[80.28,88.92]$': r'The \HLConfidence{95\%} interval is $\HLSampleMean{84.60}\pm\HLMarginOfError{E}$, or approximately $[\HLIntervalBounds{80.28},\HLIntervalBounds{88.92}]$',
r'We are 95\% confident': r'We are \HLConfidence{95\% confident}',
r'$t^*=1.740$': r'$\HLCriticalValue{t^*}=\HLCriticalValue{1.740}$',
r'$z^*=1.645$': r'$\HLCriticalValue{z^*}=\HLCriticalValue{1.645}$',
r'The target is $\mu$': r'The target is $\HLPopulationMean{\mu}$',
r'unknown $\sigma$ using $s$': r'unknown $\HLPopulationSD{\sigma}$ using $\HLSampleSD{s}$',
r'$df=18-1=17$': r'$\HLModelControl{df}=\HLObservationCount{18}-1=\HLModelControl{17}$',
r'\widehat{SE}=\frac{5.10}{\sqrt{18}}\approx1.2021': r'\HLStandardError{\widehat{SE}}=\frac{\HLSampleSD{5.10}}{\sqrt{\HLObservationCount{18}}}\approx\HLStandardError{1.2021}',
r'E=1.740\left(\frac{5.10}{\sqrt{18}}\right)\approx2.0916': r'\HLMarginOfError{E}=\HLCriticalValue{1.740}\left(\frac{\HLSampleSD{5.10}}{\sqrt{\HLObservationCount{18}}}\right)\approx\HLMarginOfError{2.0916}',
r'The interval is $42.30\pm E$, or approximately $[40.21,44.39]$': r'The interval is $\HLSampleMean{42.30}\pm\HLMarginOfError{E}$, or approximately $[\HLIntervalBounds{40.21},\HLIntervalBounds{44.39}]$',
r'We are 90\% confident': r'We are \HLConfidence{90\% confident}',
r'about 40.21 to 44.39 hours': r'about $\HLIntervalBounds{40.21}$ to $\HLIntervalBounds{44.39}$ hours',
}
for old, new in replacements.items():
    assert old in s, old
    s = s.replace(old, new)
s = s.replace('The mean is 42.30 hours and the sample SD is 5.10 hours.', r'The \HLSampleMean{mean} is \HLSampleMean{42.30} hours and the \HLSampleSD{sample SD} is \HLSampleSD{5.10} hours.')
# Solutions and maps are separate coherent page units, at full size.
s = s.replace('\t\\Needspace{8\\baselineskip}\n\t\\subsubsection*{C8 -- Construct', '\\clearpage\n\t\\subsubsection*{C8 -- Construct')
s = s.replace('\t% ----------------------------------------------------------------\n\t\\subsection{Customs', '\\clearpage\n\t% ----------------------------------------------------------------\n\t\\subsection{Customs')
s = s.replace('\t\\Needspace{8\\baselineskip}\n\t\\subsubsection*{C8 -- Interpret', '\\clearpage\n\t\\subsubsection*{C8 -- Interpret')
s = s.replace('\\textbf{Actual-value comparison map.}', '\\clearpage\n\\textbf{Actual-value comparison map.}')
target.write_text(s, encoding='utf-8')
