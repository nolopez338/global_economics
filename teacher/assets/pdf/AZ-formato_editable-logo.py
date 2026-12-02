"""Regenerate this form's transparent PDF crest from the canonical SVG.

Run from any directory with Python, lxml and reportlab. This converter handles
the canonical crest's current absolute M/Q/Z paths and fails for other commands.
Quadratic Bezier segments are converted exactly to cubic segments; no tracing
or rasterization is performed here. Edit the SVG, never the generated PDF.
"""
import re
from pathlib import Path
from lxml import etree as E
from reportlab.pdfgen import canvas

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[2] / 'book/preamble/logo_wire.svg'
TARGET = HERE / 'AZ-formato_editable-logo.pdf'
root = E.parse(str(SOURCE)).getroot()
assert root.get('viewBox') == '0 0 153 153', 'Unexpected canonical SVG dimensions'
c = canvas.Canvas(str(TARGET), pagesize=(153, 153), pageCompression=1)
c.setTitle('Vector derivative of book/preamble/logo_wire.svg')
c.translate(0, 153)
c.scale(1, -1)
for element in root.findall('{http://www.w3.org/2000/svg}path'):
    assert element.get('fill') == '#000000'
    assert element.get('fill-rule') == 'evenodd'
    tokens = re.findall(r'[A-Za-z]|[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?', element.get('d'))
    path = c.beginPath()
    i = 0
    while i < len(tokens):
        command = tokens[i]
        i += 1
        if command == 'M':
            x, y = map(float, tokens[i:i+2])
            i += 2
            start = (x, y)
            path.moveTo(x, y)
        elif command == 'Q':
            qx, qy, ex, ey = map(float, tokens[i:i+4])
            i += 4
            path.curveTo(x+2*(qx-x)/3, y+2*(qy-y)/3,
                         ex+2*(qx-ex)/3, ey+2*(qy-ey)/3, ex, ey)
            x, y = ex, ey
        elif command == 'Z':
            path.close()
            x, y = start
        else:
            raise ValueError(f'Unsupported canonical SVG path command: {command}')
    c.drawPath(path, stroke=0, fill=1, fillMode=0)
c.showPage()
c.save()
print(TARGET)
