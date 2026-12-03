from pathlib import Path
p=Path('book/grade11/term_2/2-class_activities/G11_T2_L1_C4_classroom_activity.tex')
s=p.read_text(encoding='utf-8')
old=r'$\mathrm{MoE},[L,U],W$ & Margin, interval, full width & $\mathrm{MoE}=z^*\sigma/\sqrt n$; $[L,U]=[\bar x-\mathrm{MoE},\bar x+\mathrm{MoE}]$; $W=U-L=2\mathrm{MoE}$.\\'
new=r'''$\mathrm{MoE}$ & Margin of error & $\mathrm{MoE}=z^*\sigma/\sqrt n$.\\
$\mathrm{CI}=[L,U]$ & Confidence interval & $[L,U]=[\bar x-\mathrm{MoE},\bar x+\mathrm{MoE}]$.\\
$W$ & Full interval width & $W=U-L=2\mathrm{MoE}$.\\'''
assert s.count(old)==1
p.write_text(s.replace(old,new),encoding='utf-8')
print('Split the combined notation row into three rows.')
