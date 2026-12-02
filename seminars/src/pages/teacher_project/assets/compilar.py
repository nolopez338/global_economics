"""Compila PDFs con pdflatex; recursos relativos locales, sin el preámbulo del repo."""
from pathlib import Path
import subprocess
ROOT=Path(__file__).resolve().parents[1]
FILES=['evidencias/periodo-1/trabajo-acumulado.tex','evidencias/propuesta/propuesta-asistencia.tex','evidencias/periodo-1/anexos/instrumento-medicion.tex','evidencias/presentacion/asistencia-agil.tex','evidencias/periodo-2/ejemplos/guia-1-sesion-1-simulada.tex','evidencias/periodo-2/ejemplos/guia-2-sesion-2-simulada.tex']
for rel in FILES:
 p=ROOT/rel
 for _ in range(2):
  result=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error',p.name],cwd=p.parent,capture_output=True)
  if result.returncode:
   print(result.stdout.decode('utf-8',errors='replace')[-4500:]); raise SystemExit(1)
 print('Compilado:',rel)
