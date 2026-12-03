from pathlib import Path
from math import isclose, sqrt
import re
s=Path("book/grade11/term_2/2-class_activities/G11_T2_L1_C4_classroom_activity.tex").read_text(encoding="utf-8")
assert re.findall(r"\\problemtitle\{(\d+)\}",s)==list("12345")
assert s.count(r"\textbf{Task 1.}")==5 and s.count(r"\textbf{Task 2.}")==5 and s.count(r"\textbf{Task 3.}")==5
assert r"minimum width=.55\guidedrowwidth" in s
# Private arithmetic checks for every retained data set, in source order.
cases=[("worked",60,[36,144],[1.96,2.576],30,[(444.32,475.68,1.96,80),(459.696,480.304,2.576,60)],[(460.13,479.87,1.645,100),(463.24,486.76,1.96,144)]),("guided",18,[36,144],[1.645,1.96],7,[(80.08,87.92,1.96,20),(84.848,95.152,2.576,24)],[(82.065,91.935,1.645,64),(88.12,99.88,1.96,100)]),("3",72,[36,144],[1.96,2.576],32,[(468.24,491.76,1.96,60),(484.544,515.456,2.576,72)],[(481.84,508.16,1.645,64),(493.24,516.76,1.96,225)]),("4",15,[25,100],[1.645,1.96],6,[(61.065,70.935,1.645,15),(68.08,75.92,1.96,20)],[(64.08,71.92,1.96,64),(69.848,80.152,2.576,144)]),("5",30,[100,400],[1.96,2.576],8,[(142.272,157.728,2.576,30),(152.12,163.88,1.96,36)],[(147.065,156.935,1.645,64),(153.56,166.44,2.576,256)])]
for name,sd,ns,zs,limit,reports,groups in cases:
    widths=[[2*z*sd/sqrt(n) for z in zs] for n in ns]
    assert all(w>limit for w in widths[0]) and all(w<=limit for w in widths[1])
    recovered=[((l+u)/2,(u-l)/2,(z*sigma/((u-l)/2))**2) for l,u,z,sigma in reports]
    pop=[((l+u)/2,(u-l)/2,(u-l)/2*sqrt(n)/z) for l,u,z,n in groups]
    assert all(isclose(n,round(n)) for _,_,n in recovered)
    print(name, "widths",widths,"reports(mean,E,n)",recovered,"groups(mean,E,SD)",pop)
log=Path("tmp/c4-context-review/G11_T2_L1_C4_classroom_activity.log").read_text(encoding="utf-8",errors="replace")
assert not re.search(r"Overfull|Underfull|LaTeX Warning|Package .*Warning|^!",log,re.M)
text=Path("tmp/c4-context-review/final-text.txt").read_text(encoding="utf-8")
pages=text.split("\f")
assert len(pages)==6
assert "Guided Example" in pages[2] and all(f"Task {n}." in pages[2] for n in [1,2,3])
print("PASS: five problems; all 15 contextual task labels; clean build log; guided section and rows together; 5 pages.")
