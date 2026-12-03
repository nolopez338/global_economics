from pathlib import Path
p=Path('book/grade11/term_2/2-class_activities/G11_T2_L1_C4_classroom_activity.tex')
s=p.read_text(encoding='utf-8').replace('\\stageheading{Guided Example}', '\\Needspace{90mm} % Keep the introduction with its first paired task row.\n\\stageheading{Guided Example}')
p.write_text(s,encoding='utf-8')
