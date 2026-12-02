"""Trace the reference's monochrome ink into a portable, font-free SVG."""
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
from PIL import Image
import math

ROOT = Path(__file__).resolve().parents[2]
with ZipFile(ROOT / 'teacher/assets/pdf/AZ-formato_editable.docx') as archive:
    image = Image.open(BytesIO(archive.read('word/media/image1.jpeg'))).convert('L')

# Interpolate the original ink boundary, rather than embedding a bitmap or
# converting the colored crest to grayscale. A white pad closes border contours.
scale = 3
image = image.resize((image.width * scale, image.height * scale), Image.Resampling.BICUBIC)
padded = Image.new('L', (image.width + 2, image.height + 2), 255)
padded.paste(image, (1, 1))
pixels = padded.load()
level = 150
points, graph = {}, {}

def crossing(a, b):
    key = tuple(sorted((a, b)))
    if key not in points:
        va, vb = pixels[a], pixels[b]
        t = (level - va) / (vb - va)
        points[key] = tuple((a[i] + t * (b[i] - a[i]) - 0.5) / scale for i in (0, 1))
    return key

def connect(a, b):
    graph.setdefault(a, []).append(b)
    graph.setdefault(b, []).append(a)

for y in range(padded.height - 1):
    for x in range(padded.width - 1):
        corners = [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]
        values = [pixels[p] for p in corners]
        edges = {}
        for i in range(4):
            j = (i + 1) % 4
            if (values[i] < level) != (values[j] < level):
                edges[i] = crossing(corners[i], corners[j])
        if len(edges) == 2:
            connect(*edges.values())
        elif len(edges) == 4:
            # Resolve saddle cells with the bilinear center's foreground sign.
            pairs = [(0, 1), (2, 3)] if ((sum(values) / 4 < level) == (values[0] < level)) else [(0, 3), (1, 2)]
            for a, b in pairs:
                connect(edges[a], edges[b])

def simplify(poly, tolerance=0.08):
    if len(poly) < 3:
        return poly
    a, b = poly[0], poly[-1]
    dx, dy = b[0] - a[0], b[1] - a[1]
    length = math.hypot(dx, dy)
    distances = [abs(dy * (p[0] - a[0]) - dx * (p[1] - a[1])) / length if length else math.dist(p, a) for p in poly]
    i = max(range(len(poly)), key=distances.__getitem__)
    if distances[i] <= tolerance:
        return [a, b]
    return simplify(poly[:i + 1], tolerance)[:-1] + simplify(poly[i:], tolerance)

visited, loops = set(), []
for start in graph:
    if start in visited:
        continue
    previous, current, loop = None, start, []
    while current not in visited:
        visited.add(current)
        loop.append(points[current])
        nxt = [p for p in graph[current] if p != previous]
        previous, current = current, nxt[0]
    assert current == start, 'Open ink contour'
    area = abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(loop, loop[1:] + loop[:1]))) / 2
    if area > 0.10:  # Remove isolated JPEG specks smaller than a tenth of a pixel.
        # Split a closed contour to avoid the coincident-endpoint RDP case.
        opposite = max(range(len(loop)), key=lambda i: math.dist(loop[0], loop[i]))
        poly = simplify(loop[:opposite + 1])[:-1] + simplify(loop[opposite:] + loop[:1])[:-1]
        loops.append(poly)

def xy(p):
    return f'{p[0]:.2f},{p[1]:.2f}'

paths = []
for poly in loops:
    # Quadratic interpolation rounds subpixel tracing corners without altering
    # the crest's shapes, lettering, or relative proportions.
    midpoint = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    parts = ['M' + xy(midpoint(poly[-1], poly[0]))]
    for i, p in enumerate(poly):
        parts.append('Q' + xy(p) + ' ' + xy(midpoint(p, poly[(i + 1) % len(poly)])))
    paths.append(' '.join(parts) + ' Z')

svg = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="153" height="153" viewBox="0 0 153 153" role="img" aria-labelledby="title desc">
  <title id="title">San Bartolomé La Merced — escudo monocromático</title>
  <desc id="desc">Escudo de contornos negros, sin campos de color y con fondo transparente. Incluye el águila, el escudo IHS y el nombre del colegio.</desc>
  <!-- Vector trace of the monochrome crest embedded as word/media/image1.jpeg
       in teacher/assets/pdf/AZ-formato_editable.docx (153 × 153 pixels).
       Black filled paths describe only the original ink strokes; even-odd
       holes and all unprinted areas remain transparent. No raster or fonts. -->
  <path fill="#000000" fill-rule="evenodd" d="
'''
svg += '\n'.join('    ' + d for d in paths)
svg += '\n  "/>\n</svg>\n'
target = ROOT / 'book/preamble/logo_wire.svg'
target.write_text(svg, encoding='utf-8')
print(f'{target}: {len(loops)} closed ink contours, {target.stat().st_size} bytes')
