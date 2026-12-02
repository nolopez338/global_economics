"""Genera datos ficticios y guías digitales desde copias locales institucionales.
No lee registros ni nombres de alumnos. Ejecutar desde cualquier carpeta.
"""
from pathlib import Path
import csv, json, re, shutil, statistics

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[3]
ANN = ROOT / 'evidencias/periodo-1/anexos'
EX = ROOT / 'evidencias/periodo-2/ejemplos'
TPL = ROOT / 'evidencias/periodo-2/plantillas'
for p in (ANN, EX, TPL): p.mkdir(parents=True, exist_ok=True)
NOTICE = 'Datos simulados para ilustrar el método; no corresponden a mediciones reales del colegio.'

fields = ['sesion','estudiantes','leccion_min','metodo','lista_s','registro_s','transferencia_s','retardos_s','correcciones_s','revision_s','esfuerzo_s','transcurrido_s','interrupciones_n','correcciones_n','espera_media_s','estado_evidencia']
raw = [
 [120,30,10,20,10,10,240,2,1,0],
 [150,35,15,30,10,10,300,3,1,2],
 [100,25,10,10,5,10,200,1,0,0],
 [140,30,15,25,15,15,290,3,2,3],
 [110,25,10,15,10,10,220,2,1,1],
 [130,30,10,10,10,10,250,2,1,0],
]
rows=[]
for i,r in enumerate(raw,1):
 rows.append([f'SIM-{i:02}',30,50,'manual supuesto',*r[:6],sum(r[:6]),*r[6:],NOTICE])
with (ANN/'mediciones-simuladas.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f); w.writerow(fields); w.writerows(rows)
blank = ['sesion','fecha','tamano_clase','duracion_leccion_min','metodo','rol_observador','estado_evidencia','lista_s','registro_s','transferencia_s','retardos_s','correcciones_s','revision_s','esfuerzo_total_s','transcurrido_s','esfuerzo_fuera_clase_s','interrupciones_n','interrupcion_union_s','correcciones_n','pendientes_n','espera_muestra_n','espera_media_s','espera_maxima_s','cola_maxima_n','notas_contexto','interpretaciones','referencia_restringida']
with (ANN/'instrumento-medicion-vacio.csv').open('w',newline='',encoding='utf-8-sig') as f: csv.writer(f).writerow(blank)
tot=[sum(r[:6]) for r in raw]
stats={'aviso':NOTICE,'n':6,'suma_esfuerzo_s':sum(tot),'media_esfuerzo_s':statistics.mean(tot),'mediana_esfuerzo_s':statistics.median(tot),'media_transcurrido_s':statistics.mean(r[6] for r in raw),'proporcion_esfuerzo':statistics.mean(tot)/3000,'clases_semana_supuesto':20,'base_min_semana':statistics.mean(tot)*20/60,'neto_central_min_semana':statistics.mean(tot)*20/60-90*20/60-10-120/12}
(ANN/'calculos.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

# Doce proyectos ficticios para enseñar la organización del formato, no equipos reales.
names=['Asistencia Ágil','Lista por excepciones','Llegadas con NFC','Ingreso con cámara','Cierre de retardos','Registro sin conexión','Lista preparada','Corrección accesible','Sesión correcta','Credencial temporal','Revisión de duplicados','Ingreso sin filas']
strengths=['Reto abierto y concreto.','Conserva revisión docente.','Distingue tarjeta e identidad.','Distingue detectar e identificar.','Separa llegada y retardo.','Incluye respaldo manual.','Prepara la sesión correcta.','Permite pedir corrección.','Relaciona aula y curso.','Prevé pérdida del carné.','Evita doble asistencia.','Considera espera de ingreso.']
improvements=['Medir tiempos reales.','Cotejar contra referencia.','Verificar protocolo del carné.','Justificar uso de biometría.','Acordar regla de retardo.','Probar conciliación posterior.','Cronometrar preparación.','Definir acceso por roles.','Probar cambio de aula.','Definir revocación segura.','Documentar auditoría.','Medir cola y accesibilidad.']
ratings=[['E','E','P','P'],['E','P','P','P'],['E','E','P','A'],['E','P','A','P'],['E','P','P','P'],['E','E','P','P'],['E','P','P','P'],['E','E','P','P'],['E','P','P','A'],['E','P','A','P'],['E','E','P','P'],['E','P','N','P']]
evals=[]
for i in range(12):
 evals.append({'grupo':f'SIM-{i+1:02} (simulado)','proyecto':names[i], 'integrante':'Perfil ficticio '+f'FIC-{i+1:03}', 'evaluador':'Ejemplo docente','respuestas':ratings[i],'fortaleza':strengths[i],'mejora':improvements[i]})
(EX/'coevaluaciones-simuladas.json').write_text(json.dumps({'aviso':'Ejemplo digital simulado; no es un escaneo de una guía real.','contexto':'Escenario didáctico nuevo, sin observadores, exposiciones ni equipos reales. Las letras son ejemplos inventados de valoración, no evidencia de desempeño.','registros':evals},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

# Copias sin modificar para reconstruir sin depender de la raíz del repositorio.
for name in ['checklist_evaluativo_feria.tex','checklist_evaluativo_feria2.tex','registro_coevaluacion_feria2.xlsx']:
 dest=TPL/name
 if not dest.exists(): shutil.copy2(REPO/'book/seminars/term_2'/name,dest)

standalone=r'''\documentclass[10pt]{article}
\usepackage[utf8]{inputenc}\usepackage[T1]{fontenc}
\usepackage{geometry,array,tabularx,colortbl,xcolor,hyperref}
\usepackage[most]{tcolorbox}
\setlength{\parindent}{0pt}
'''
def original(name):
 t=(TPL/name).read_text(encoding='utf-8')
 # Institutional content and geometry retained; only remove the repository preamble loader.
 return standalone+t[t.index(r'\usepackage[spanish'):]
def esc(s):
 return s.replace('&',r'\&').replace('%',r'\%').replace('_',r'\_')
notice=r'{\fontsize{8}{9}\selectfont\textbf{Ejemplo digital simulado; no es un escaneo de una guía real.} Autor: docente.\par}'

g1=original('checklist_evaluativo_feria.tex')
g1=g1.replace(r'\begin{document}',r'\begin{document}'+notice)
g1=g1.replace(r'\field{Grupo evaluador}',r'\textbf{Grupo evaluador:} Ejemplo docente')
g1=g1.replace(r'\field{Curso}',r'\textbf{Curso:} Grado 10')
for i in range(1,5): g1=g1.replace(r'\field{'+str(i)+'}',r'\textbf{'+str(i)+':} SIM-0'+str(i)+' (simulado)')
# Fill every one of the 21 rows, retaining wording and seven categories.
counter=[0]
def fillcrit(m):
 idx=counter[0]; counter[0]+=1
 rr=[['E','E','P','P'],['P','E','P','A'],['E','P','P','P']][idx%3]
 if idx==20: rr=['N']*4  # no real team participation is asserted
 return r'\criterion{'+m.group(1)+'}{'+'}{'.join(rr)+'}'
g1=g1.replace(r'\newcommand{\criterion}[1]{#1 & & & & \\\hline}',r'\newcommand{\criterion}[5]{#1 & #2 & #3 & #4 & #5 \\\hline}')
g1=re.sub(r'\\criterion\{([^{}]+)\}',fillcrit,g1)
start=g1.index(r'\newcommand{\responseblock}')
end=g1.index(r'\begin{document}',start)
block=r'''\newcommand{\responseblock}[1]{%
\fcolorbox{gridgray}{white}{\begin{minipage}[t]{\dimexpr0.49\linewidth-2\fboxsep-2\fboxrule\relax}
\fontsize{8.5}{10}\selectfont\textbf{Proyecto #1: SIM-0#1 (simulado)}\par
\textbf{Problemática:} Carga de registro al iniciar clase.\par
\textbf{Fortaleza:} \csname fort#1\endcsname\par
\textbf{Mejora concreta:} \csname mej#1\endcsname\par
\textbf{Solución alternativa:} Lista manual por excepciones.\par
\textbf{Cómo o por qué:} Revisar presentes y cerrar pendientes en un momento definido.\par
\end{minipage}}}
'''
defs=''.join(r'\expandafter\def\csname fort'+str(i)+r'\endcsname{'+esc(strengths[i-1])+'}\n'+r'\expandafter\def\csname mej'+str(i)+r'\endcsname{'+esc(improvements[i-1])+'}\n' for i in range(1,5))
g1=g1[:start]+block+defs+g1[end:]
g1=g1.replace(r'\textbf{Retroalimentación breve.}',r'{\scriptsize SIM-01: Asistencia Ágil; SIM-02: Lista por excepciones; SIM-03: Llegadas con NFC; SIM-04: Ingreso con cámara. N en participación grupal: no se observa en el escenario de autor único.}\par\textbf{Retroalimentación breve.}')
(EX/'guia-1-sesion-1-simulada.tex').write_text(g1,encoding='utf-8')

g2=original('checklist_evaluativo_feria2.tex')
g2=g2.replace(r'\field{Integrantes grupo evaluador}',r'\textbf{Integrantes grupo evaluador:} Ejemplo docente (autor único)')
g2=g2.replace(r'\vspace{3pt}\n  Escribe',r'\vspace{3pt}\n  Escribe')
g2=g2.replace(r'\vspace{8pt}',notice+r'\vspace{3pt}')
g2=g2.replace('  #1. #2 & '+r'\\\hline','  #1. #2 & '+r'\csname r\currentgroup q#1\endcsname \\\hline')
g2=g2.replace(r'\newcommand{\groupblock}[1]{%',r'\newcommand{\groupblock}[1]{%'+ '\n'+r'  \def\currentgroup{#1}')
g2=g2.replace(r'\field{Grupo/proyecto}',r'{\fontsize{8}{9}\selectfont\textbf{SIM-\ifnum#1<10 0\fi#1 (simulado):} \csname pro#1\endcsname\par}')
g2=g2.replace(r'\vspace{20pt}\hrule height 0.3pt',r'{\small\csname fort\currentgroup\endcsname\par}\vspace{3pt}\hrule height 0.3pt',1)
g2=g2.replace(r'\vspace{20pt}\hrule height 0.3pt',r'{\small\csname mej\currentgroup\endcsname\par}\vspace{3pt}\hrule height 0.3pt',1)
defs=''
for i,e in enumerate(evals,1):
 for k,val in [('pro',e['proyecto']),('fort',e['fortaleza']),('mej',e['mejora'])]: defs+=r'\expandafter\def\csname '+k+str(i)+r'\endcsname{'+esc(val)+'}\n'
 for j,val in enumerate(e['respuestas'],1): defs+=r'\expandafter\def\csname r'+str(i)+'q'+str(j)+r'\endcsname{'+val+'}\n'
g2=g2.replace(r'\begin{document}',defs+r'\begin{document}')
(EX/'guia-2-sesion-2-simulada.tex').write_text(g2,encoding='utf-8')
print('Anexos y guías generados:',len(rows),'sesiones ficticias;',len(evals),'coevaluaciones ficticias.')
