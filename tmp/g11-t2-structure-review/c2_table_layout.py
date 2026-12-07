"""Exact local page-break repair for this activity's oversized information tables."""
from refactor import *

def definition(s):
    marker='\\newcommand{\\InformationTable}[1]'
    start=s.index(marker); _,end=group(s,start+len(marker))
    return start,end,s[start:end]

def breakable(old):
    return (old.replace('\\noindent','\\setlength{\\LTleft}{0pt}\\setlength{\\LTright}{0pt}')
        .replace('\\begin{tabularx}{\\linewidth}', '\\begin{longtable}')
        .replace('\\arraybackslash}X@{}}','\\arraybackslash}p{\\dimexpr.56\\linewidth-6\\tabcolsep\\relax}@{}}')
        .replace('\\midrule','\\midrule\\endhead')
        .replace('\\end{tabularx}','\\end{longtable}'))

if __name__=='__main__':
    p=next(p for p in FILES if '_C2_' in p.name)
    s=p.read_text(encoding='utf-8'); a,b,old=definition(s)
    s=s[:a]+breakable(old)+s[b:]
    p.write_text(s,encoding='utf-8',newline='\r\n')
