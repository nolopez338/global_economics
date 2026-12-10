"""Task-specific assertions and review crops for the requested 18 credit blocks."""
from pathlib import Path
import json
import sys
import pdfplumber
import pypdfium2
from PIL import Image, ImageDraw

source = Path(sys.argv[1])
output = Path(sys.argv[2])
output.mkdir(parents=True, exist_ok=True)
frames = []
tiles = []
rendered = pypdfium2.PdfDocument(source)
with pdfplumber.open(source) as pdf:
    for number, page in enumerate(pdf.pages, 1):
        gray_frames = [c for c in page.curves
                       if c.get('fill') and c.get('non_stroking_color') == .97]
        for frame in gray_frames:
            bounds = (frame['x0'], frame['top'], frame['x1'], frame['bottom'])
            region = page.crop(bounds)
            text = region.extract_text()
            assert 'Proposed partial credit.' in text, (number, text)
            assert 'Total' in text and 'Points' in text, (number, text)
            assert sum(step[0] == 'c' for step in frame['path']) == 4, number
            assert all(char['x0'] >= bounds[0] + 4 and
                       char['x1'] <= bounds[2] - 4 and
                       char['top'] >= bounds[1] + 3 and
                       char['bottom'] <= bounds[3] - 3
                       for char in region.chars), number
            assert abs((bounds[0] + bounds[2]) / 2 - page.width / 2) < .1
            frames.append({'page': number, 'bounds': bounds, 'text': text})
            bitmap = rendered[number - 1].render(scale=2)
            image = bitmap.to_pil().convert('RGB')
            crop = image.crop((round(bounds[0] * 2) - 5,
                               round(bounds[1] * 2) - 5,
                               round(bounds[2] * 2) + 5,
                               round(bounds[3] * 2) + 5))
            tile = Image.new('RGB', (crop.width, crop.height + 28), 'white')
            tile.paste(crop, (0, 28))
            ImageDraw.Draw(tile).text((8, 5), f'Block {len(frames)} - Page {number}', fill='black')
            tiles.append(tile)
            bitmap.close()
assert len(frames) == 18, len(frames)
widths = [f['bounds'][2] - f['bounds'][0] for f in frames]
assert max(widths) - min(widths) < .01, widths
for first in range(0, 18, 6):
    group = tiles[first:first + 6]
    width = max(t.width for t in group)
    height = max(t.height for t in group)
    sheet = Image.new('RGB', (width * 2, height * 3), '#dddddd')
    for i, tile in enumerate(group):
        sheet.paste(tile, ((i % 2) * width, (i // 2) * height))
    sheet.save(output / f'credit-sheet-{first // 6 + 1}.png')
(output / 'credit-frames.json').write_text(json.dumps(frames, indent=2), encoding='utf-8')
rendered.close()
print('18 complete, centered, equally wide frames; 97% gray fill; four curved corners each; heading, Total and all text padded inside.')
print('Frame pages:', [f['page'] for f in frames])
