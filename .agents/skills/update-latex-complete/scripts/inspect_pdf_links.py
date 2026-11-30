"""Check local PDF navigation and optional LaTeX aux label/page bindings.

Requires Python 3 and pypdf (bundled workspace Python). Example:
  python inspect_pdf_links.py document.pdf --aux document.aux --report report.json

Reads the PDF and optional aux; writes only an explicitly requested JSON report.
Validates named destinations and GoTo/Dest annotations, including direct page
arrays. With --aux, checks standard five-field newlabel entries whose page is
an Arabic integer against their named PDF destination. Non-Arabic page labels
are reported as skipped, since physical and printed numbering may differ.
Exit 0: all checked targets resolve; 1: invalid navigation; 2: input/dependency
or parsing failure. Does not follow external URLs, inspect visible link placement,
prove a destination is instructionally appropriate, or modify the source/PDF.
"""
from pathlib import Path
import argparse
import json
import re
import sys


def tex_group(text, position):
    """Read one balanced brace group in an aux newlabel entry."""
    if position >= len(text) or text[position] != '{':
        raise ValueError('Expected aux brace group')
    start = position + 1
    depth = 1
    position += 1
    while position < len(text) and depth:
        char = text[position]
        escapes = 0
        previous = position - 1
        while previous >= 0 and text[previous] == '\\':
            escapes += 1
            previous -= 1
        if escapes % 2 == 0:
            depth += (char == '{') - (char == '}')
        position += 1
    if depth:
        raise ValueError('Unterminated aux brace group')
    return text[start:position - 1], position


def inspect(pdf_path, aux_path=None):
    from pypdf import PdfReader
    from pypdf.generic import ArrayObject, IndirectObject

    reader = PdfReader(pdf_path)
    pages = list(reader.pages)
    references = {(p.indirect_reference.idnum, p.indirect_reference.generation): i
                  for i, p in enumerate(pages)}
    names = reader.named_destinations
    errors = []
    named_pages = {}
    for name, destination in names.items():
        index = reader.get_destination_page_number(destination)
        if index is None or not 0 <= index < len(pages):
            errors.append(f'Named destination {name!r} has no valid page')
        else:
            named_pages[name] = index + 1

    def resolve(destination):
        if isinstance(destination, str):
            return named_pages.get(destination)
        if isinstance(destination, ArrayObject) and destination:
            page = destination[0]
            if isinstance(page, IndirectObject):
                index = references.get((page.idnum, page.generation))
            elif isinstance(page, int):
                index = page
            else:
                index = None
            return index + 1 if index is not None and 0 <= index < len(pages) else None
        return None

    checked = 0
    external = 0
    for index, page in enumerate(pages, 1):
        for reference in page.get('/Annots', []):
            annotation = reference.get_object()
            action = annotation.get('/A', {})
            if hasattr(action, 'get_object'):
                action = action.get_object()
            destination = annotation.get('/Dest')
            if action.get('/S') == '/GoTo':
                destination = action.get('/D')
            elif action and destination is None:
                external += 1
            if destination is not None:
                checked += 1
                if resolve(destination) is None:
                    errors.append(f'Page {index}: unresolved internal destination {destination!r}')
    labels = {}
    skipped = []
    if aux_path:
        aux = Path(aux_path).read_text(encoding='utf-8')
        for match in re.finditer(r'\\newlabel\{', aux):
            label, position = tex_group(aux, match.end() - 1)
            data, position = tex_group(aux, position)
            fields = []
            position = 0
            while position < len(data) and data[position] == '{':
                value, position = tex_group(data, position)
                fields.append(value)
            if len(fields) < 4 or not fields[3]:
                skipped.append(label)
                continue
            destination = fields[3]
            actual = named_pages.get(destination)
            if actual is None:
                errors.append(f'Aux label {label!r}: missing PDF destination {destination!r}')
            elif fields[1].isdigit():
                if actual != int(fields[1]):
                    errors.append(f'Aux label {label!r}: printed page {fields[1]}, PDF page {actual}')
                labels[label] = actual
            else:
                skipped.append(label)
    return {'pdf': str(pdf_path), 'pages': len(pages),
            'named_destinations': len(names), 'internal_links': checked,
            'external_actions_not_followed': external, 'aux_label_pages': labels,
            'skipped_aux_labels': skipped, 'errors': errors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf', type=Path)
    parser.add_argument('--aux', type=Path)
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    try:
        result = inspect(args.pdf, args.aux)
        output = json.dumps(result, indent=2, ensure_ascii=False)
        if args.report:
            args.report.write_text(output + '\n', encoding='utf-8')
        print(output)
        return 1 if result['errors'] else 0
    except Exception as error:
        print(f'PDF navigation check failed: {error}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
