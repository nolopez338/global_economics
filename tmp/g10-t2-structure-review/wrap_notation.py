from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[2];SOURCE=ROOT/'book/grade10/term_2/1-practice_activities'
replacements={
1:{
'Outcome probability':r'Outcome\\probability',
'Buyer-count variable':r'Buyer-count\\variable',
'Buyer-count value':r'Buyer-count\\value',
'Electronic-payment indicator':r'Electronic-\\payment indicator',
'Card-payment indicator':r'Card-payment\\indicator',
'First-visitor indicator':r'First-visitor\\indicator',
'Assigned electronic indicator':r'Assigned\\electronic\\indicator',
'Assigned card indicator':r'Assigned card\\indicator',
'Assigned buyer count':r'Assigned\\buyer count',
'Assigned first-visitor indicator':r'Assigned\\first-visitor\\indicator',
'Electronic-indicator support':r'Electronic-\\indicator\\support',
'Card-indicator support':r'Card-indicator\\support',
'Buyer-count support':r'Buyer-count\\support',
'First-visitor-indicator support':r'First-visitor-\\indicator\\support',
'First-visitor-indicator PMF':r'First-visitor-\\indicator PMF',
},
2:{'CDF at an unsupported cutoff':r'CDF at an\\unsupported\\cutoff','Inclusive cumulative height':r'Inclusive\\cumulative\\height'}
}
for c,changes in replacements.items():
    path=next(SOURCE.glob(f'*_C{c}_practice_activity.tex'));s=path.read_text()
    for text,wrapped in changes.items():
        pattern=r'(\\(?:GTenHL[A-Za-z]+|cTwo[A-Za-z]+))\{'+re.escape(text)+r'\}'
        s,n=re.subn(pattern,lambda m:m[1]+r'{\shortstack[l]{'+wrapped+'}}',s)
        if not n and wrapped not in s:raise ValueError(text)
    marker=r'\setlength{\tabcolsep}{4pt}'
    pos=s.index(marker,s.index(r'\section{Notation Reference'))
    if r'\HighlightViewerLongtableFix' not in s[pos:pos+100]:s=s[:pos]+r'\HighlightViewerLongtableFix'+'\n'+s[pos:]
    path.write_text(s,encoding='utf-8',newline='\n')
