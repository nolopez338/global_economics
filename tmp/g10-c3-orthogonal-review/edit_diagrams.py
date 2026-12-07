from pathlib import Path
import re, shutil

root=Path(__file__).resolve().parents[2]
folder=root/'book/grade10/term_2/1-practice_activities'
target=folder/'G10_T2_L1_C3_practice_activity.tex'
s=target.read_text(encoding='utf-8-sig')
support=folder/'c3_support'
support.mkdir(exist_ok=True)
shutil.copy2(root/'.agents/skills/math-summary-diagrams-home-practice/assets/practice_procedure_diagrams.tex',support/'practice_procedure_diagrams.tex')
s=s.replace(r'\input{highlights/specific_highlights.tex}',r'\input{highlights/specific_highlights.tex}'+'\n'+r'\input{c3_support/practice_procedure_diagrams.tex}')
s=s.replace(r'c3arrow/.style={gray!75,line width=.35pt,-{Stealth[length=4pt]}}',r'c3arrow/.style={gray!75,line width=.35pt,-{Stealth[length=4pt]},sharp corners,line join=miter,line cap=butt}')
s=s.replace(r'c3flow/.style={c3arrow,rounded corners=3pt}',r'c3flow/.style={c3arrow,sharp corners,shorten <=1pt,shorten >=1pt}')
s=re.sub(r'\\draw\[c3arrow\] \(c3mass([01])\) \.\. controls .*?\.\. \(c3shadow\1\);',lambda m: '\\draw[c3arrow] (c3mass'+m[1]+') -- ++('+('-' if m[1]=='0' else '')+'5mm,0) |- (c3shadow'+m[1]+');',s,flags=re.S)
# Keep the public wrapper and its selected reference map, remove its unused duplicate.
start=s.index(r'\ifstrempty{#1}{%',s.index(r'\newcommand{\CThreeModelIntroOne}'))
end=s.index('}{#1}',start)+len('}{#1}')
s=s[:start]+r'\ifstrempty{#1}{\CThreeIntroOneSpacedDiagram}{#1}'+s[end:]
# Route each existing model in place; every segment uses cardinal projections.
def model(m):
    b=m[0]
    b=b.replace('(ev1) -- (ind1)','(ev1.south) -- (ind1.north)').replace('(ev0) -- (ind0)','(ev0.south) -- (ind0.north)')
    b=re.sub(r'\(ind1.west\) -- \(\.15,[^)]+\) \|- \(\[yshift=-7mm\]map(\d).north west\)',r'(ind1.west) -- (.15,0 |- ind1.west) |- (map\1.west)',b)
    b=re.sub(r'\(ind0.east\) -- \(18.85,[^)]+\) \|- \(\[yshift=-11.5mm\]map(\d).north east\)',r'(ind0.east) -- (18.85,0 |- ind0.east) |- (map\1.east)',b)
    count=3 if '(map3)' in b else 2
    # Three nested return lanes need extra whitespace below the final transformation.
    if count==3:
        b=re.sub(r'(\((?:head|cdf|pmf|graph)\d\) at \([^,]+,)([-\d.]+)(\))',lambda q:q[1]+str(float(q[2])-.65)+q[3],b)
    # Remove old map-to-heading routes, including the reference's custom route.
    b=re.sub(r'% The left return lane.*?\\draw\[c3flow,preaction=.*?\(map1.west\).*?;', '', b,flags=re.S)
    b=re.sub(r'% Project the distribution heading.*?\n', '',b)
    b=re.sub(r'\\draw\[c3flow\] \(map\d\.(?:east|south -\| head\d.north)\).*?;', '', b)
    # Append complete routes after all nodes exist, before closing the picture.
    routes=[]
    for i in range(1,count+1):
        if i<count:
            corridor=.55+.30*(i-1)
            routes.append(r'\draw[c3flow] (map%d.south) -- ++(0,-.18) -| (%s,0) |- ([yshift=%smm]head%d.north) -- (head%d.north);'%(i,corridor,2+2*(i-1),i,i))
            # Replace the arbitrary y=0 waypoint by a projected point at the stub level.
            routes[-1]=routes[-1].replace('-| (%s,0)'%corridor,'-- (%s,0 |- [yshift=-1.8mm]map%d.south)'%(corridor,i))
        else:
            routes.append(r'\draw[c3flow] (map%d.south) -- (map%d.south |- [yshift=%smm]head%d.north) -- ([yshift=%smm]head%d.north) -- (head%d.north);'%(i,i,2+2*(i-1),i,2+2*(i-1),i,i))
    # Genuine state forks have junction dots; other flows do not meet these trunks.
    for i in range(1,count):
        routes += [r'\fill[gray!75] (.15,0 |- map%d.west) circle[radius=.7pt];'%i,r'\fill[gray!75] (18.85,0 |- map%d.east) circle[radius=.7pt];'%i]
    # Distribution correspondence forks are explicit, with no false joins.
    routes += [r'\fill[gray!75] ([yshift=2.7mm]cdf0.north) circle[radius=.7pt];',r'\fill[gray!75] ([yshift=-3mm]pmf0.south) circle[radius=.7pt];'] if count==3 or 'SpacedDiagram' not in b else []
    b=b.replace(r'\end{tikzpicture}', '\n'.join(routes)+'\n'+r'\end{tikzpicture}')
    return b
s=re.sub(r'\\newcommand\{\\CThreeIntroOneSpacedDiagram\}.*?(?=\\newcommand)',model,s,flags=re.S)
s=re.sub(r'\\newcommand\{\\CThreeModel(?:IntroTwo|Inventory|Coffee|Energy|Manufacturing|Restaurant|Agriculture)\}.*?(?=\\newcommand)',model,s,flags=re.S)
# Expectation evaluation and break-even solving both depend on the payoff formula.
s=s.replace('(inputs) -- (formula)','(inputs.south) -- (formula.north)')
s=re.sub(r'\\draw\[c3flow\] \(initial(\d).south\) -- \(root\1.north\);',lambda m:r'\draw[c3flow] (pay'+m[1]+r'.west) -- ++(-2mm,0) |- (root'+m[1]+r'.west);',s)
# Explain the graphical grammar once; retain the state-style distinction locally.
s=s.replace(r'\par\CThreeGraphReading\par',r'\par\CThreeGraphReading\par'+ '\n'+r'Solid state branches carry $\Indicator{X}=\Indicator{1}$; dashed state branches carry $\Indicator{X}=\Indicator{0}$. Dots mark shared state trunks. Other arrows supply the indicated transformation or distribution; they do not assert independence.\par')
s=s.replace('The dashed horizontal line is',r'The initial evaluation and break-even equation are parallel uses of the same payoff formula; the exterior branch bypasses the initial evaluation. The dashed horizontal line is')
# Symbolic maps replace repeated numerical illustrations only in the reusable procedure.
pos=s.index(r'\subsection{Reusable practice procedure}')
s=s[:pos]+s[pos:].replace(r'\CThreeModelIntroOne',r'\CThreeSymbolicModel',1).replace(r'\CThreeExpectIntroOne',r'\CThreeSymbolicExpectation',1)
insert=s.index(r'\begin{document}')
s=s[:insert]+r'\input{c3_support/symbolic_maps.tex}'+'\n'+s[insert:]
target.write_text(s,encoding='utf-8')
print('Updated existing routes and isolated support; symbolic map definitions still to write.')
