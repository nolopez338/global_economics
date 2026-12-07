from pathlib import Path
import re

target = Path('book/grade11/term_2/1-practice_activities/G11_T2_L1_C1_procedure_diagrams.tex')
lines = target.read_text(encoding='utf-8').splitlines()

def hl(role, text):
    return '\\HL' + role + '{' + text + '}'

def mark_math(expr, role):
    symbol = r'(?:\\bar x|\\hat p|s)_\{(?:[^{}]|\\mathrm\{[^{}]*\})*\}'
    return re.sub(symbol + r'|\d+(?:\.\d+)?', lambda m: hl(role, m[0]), expr)

current = ''
for i, line in enumerate(lines):
    if line.startswith(r'\newcommand{\COne'):
        current = line.split('}')[0].split('\\')[-1]
    if line.startswith(r'\COneMatchMap'):
        stat = lines[i+4]
        stat = stat.replace('$; $', r'$.\\$')
        if current == 'COneRetailerMatch':
            labels = ['Fee mean: ', 'Purchase mean: ', 'Fee SD: ', 'High-fee fraction: ', 'Seven-day refund fraction: ']
            parts = stat[1:-1].split(r'\\')
            assert len(parts) == len(labels)
            stat = '{' + r'\\'.join(label+part for label, part in zip(labels, parts)) + '}'
        if current == 'COneProcessorMatch':
            labels = ['Mean settlement time: ', 'Mean net credit: ', 'Late fraction: ', 'Manual-verification fraction: ']
            parts = stat[1:-1].split(r'\\')
            assert len(parts) == len(labels)
            stat = '{' + r'\\'.join(label+part for label, part in zip(labels, parts)) + '}'
        lines[i+4] = stat
    if line.startswith(r'\COneCompareMap') and current in ['COneMarketCompare','COneCheckoutCompare','COneTransitCompare','COneCoffeeCompare','COneLoansCompare']:
        parts = lines[i+4][1:-1].split(r'\\')
        assert len(parts) == 3
        result = []
        for part, role in zip(parts, ['SampleMean','SampleSD','SampleProportion']):
            part = re.sub(r'\$([^$]+)\$', lambda m: '$'+mark_math(m[1], role)+'$', part)
            if role == 'SampleProportion':
                part = re.sub(r'(?<=\()([+-]?)(\d+\.\d+)(?= percentage)', lambda m: m[1]+hl(role,m[2]), part)
            result.append(part)
        lines[i+4] = '{' + r'\\'.join(result) + '}'
    if line.startswith(r'\COneCompareMap') and current == 'COneRetailerCompare':
        rows = [('Fee mean','SampleMean','1.8-1.4=+0.4'), ('Purchase mean','SampleMean','95-80=+15'), ('Fee SD','SampleSD','0.7-0.6=+0.1')]
        parts = ['Combined minus in-store, in thousand COP:']
        parts += [hl(role, name)+': $'+mark_math(expr,role)+'$.' for name,role,expr in rows]
        parts += [hl('SampleProportion','High-fee share')+': $'+mark_math('0.30-0.20=+0.10','SampleProportion')+'$ ($+'+hl('SampleProportion','10')+'$ percentage points).', hl('SampleProportion','Refund share')+': $'+mark_math('0.15-0.10=+0.05','SampleProportion')+'$ ($+'+hl('SampleProportion','5')+'$ percentage points).']
        lines[i+4] = '{'+r'\\'.join(parts)+'}'
    if line.startswith(r'\COneCompareMap') and current == 'COneProcessorCompare':
        parts = [r'\textbf{Draw 2 minus draw 1:}']
        for name,role,expr,unit,pp in [('Time','SampleMean','1.9-1.6=+0.3','business days',None), ('Net credit','SampleMean','152-145=+7','thousand COP',None), ('Late','SampleProportion','0.18-0.10=+0.08','', '+8'), ('Manual','SampleProportion','0.12-0.16=-0.04','', '-4')]:
            suffix = ' '+unit if unit else ' ($'+pp[0]+hl(role,pp[1:])+'$ pp)'
            parts.append(hl(role,name)+': $'+mark_math(expr,role)+'$'+suffix+'.')
        parts += [r'\textbf{Subtract June population benchmarks:}', '$'+hl('PopulationMean',r'\mu_{\mathrm{T,Jun}}')+'='+hl('PopulationMean','1.8')+'$ business days; $'+hl('PopulationMean',r'\mu_{\mathrm{N,Jun}}')+'='+hl('PopulationMean','150')+'$ thousand COP.', '$'+hl('PopulationProportion',r'p_{\mathrm{L,Jun}}')+'='+hl('PopulationProportion','0.16')+'$; $'+hl('PopulationProportion',r'p_{\mathrm{M,Jun}}')+'='+hl('PopulationProportion','0.12')+'$.']
        for draw, data in [(1,[('Time','Mean','1.6','1.8','-','0.2','business days',None),('Net credit','Mean','145','150','-','5','thousand COP',None),('Late','Proportion','0.10','0.16','-','0.06','', '-6'),('Manual','Proportion','0.16','0.12','+','0.04','', '+4')]),(2,[('Time','Mean','1.9','1.8','+','0.1','business days',None),('Net credit','Mean','152','150','+','2','thousand COP',None),('Late','Proportion','0.18','0.16','+','0.02','', '+2'),('Manual','Proportion','0.12','0.12','','0','', '0')])]:
            parts.append(r'\textbf{Draw '+str(draw)+' minus June:}')
            for name,kind,a,b,sign,c,unit,pp in data:
                sample, population = 'Sample'+kind, 'Population'+kind
                expr = hl(sample,a)+'-'+hl(population,b)+'='+sign+hl(sample,c)
                suffix = ' '+unit if unit else ' ($'+(pp[0] if pp[0] in '+-' else '')+hl(sample,pp[1:] if pp[0] in '+-' else pp)+'$ pp)'
                parts.append(hl(sample,name)+': $'+expr+'$'+suffix+'.')
        lines[i+4] = '{'+r'\\'.join(parts)+'}'
        lines[i+5] = lines[i+5][:-1] + r' Sample-dependent differences retain the sample role; June benchmarks retain the population role.}'

target.write_text('\n'.join(lines)+'\n', encoding='utf-8')
