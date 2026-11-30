"""Optional development fixture; requires ReportLab. All output stays here."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pdfencrypt import StandardEncryption
out=Path(__file__).resolve().parent/'artifacts'
out.mkdir(exist_ok=True)
c=canvas.Canvas(str(out/'encrypted.pdf'),encrypt=StandardEncryption('test'))
c.drawString(40,750,'Encrypted teacher fixture')
c.save()
