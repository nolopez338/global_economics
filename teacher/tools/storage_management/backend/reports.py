"""Complete exports and append-only, hash-sealed local evidence."""
import csv
import hashlib
import html
import io
import json
from .filesystem import RUNTIME


def encoded(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, indent=2).encode('utf-8')


def save(kind, value):
    folder = RUNTIME/kind
    folder.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256(encoded(value)).hexdigest()
    envelope = dict(sha256=digest, data=value,
                    integrity='SHA-256 of sorted, indented JSON data. Append-only within this application; not a digital signature or OS-level tamper protection.')
    destination = folder/(value['id']+'.json')
    with destination.open('xb') as stream:
        stream.write(encoded(envelope))
        stream.flush()
    return envelope


def export(report, format):
    if format == 'json':
        return encoded(report), 'application/json'
    if format == 'csv':
        output = io.StringIO(newline='')
        fields = ['classification', 'path', 'absolute_path', 'size', 'allocated', 'git_status', 'staged', 'unstaged',
                  'category', 'purpose', 'confidence', 'evidence', 'questions', 'references', 'producer', 'regeneration',
                  'duplicates', 'sha256', 'identity', 'changed_after_scan', 'placeholder', 'protected', 'historical_size', 'note',
                  'overrides', 'hidden', 'tracked', 'hardlink_key', 'links', 'mtime_ns']
        writer = csv.DictWriter(output, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        rows = sorted(report['files'], key=lambda f: (f['classification'], f['path']))
        rows += [dict(d, classification='Pre-existing deletion', size=0) for d in report.get('existing_deletions', [])]
        for row in rows:
            values = {k: json.dumps(v, ensure_ascii=True) if isinstance(v, (list, dict)) else v for k, v in row.items()}
            # Prevent spreadsheet formula execution for unusual names/snippets.
            values = {k: "'"+v if isinstance(v, str) and v.startswith(('=', '+', '-', '@', '\t', '\r')) else v for k, v in values.items()}
            writer.writerow(values)
        return output.getvalue().encode('utf-8-sig'), 'text/csv; charset=utf-8'
    if format == 'html':
        esc = html.escape
        chunks = ['<!doctype html><meta charset="utf-8"><title>Repository audit</title><style>body{font:16px system-ui;max-width:1100px;margin:40px auto;padding:20px}pre{white-space:pre-wrap;overflow-wrap:anywhere}article{border-top:1px solid #aaa;padding:18px 0}</style><h1>Repository storage audit</h1>',
                  '<pre>'+esc(json.dumps({k: v for k, v in report.items() if k != 'files'}, ensure_ascii=True, indent=2))+'</pre>']
        for classification in ('Safe to remove', 'Needs review', 'Keep'):
            chunks.append('<h2>'+classification+'</h2>')
            for f in report['files']:
                if f['classification'] == classification:
                    chunks.append('<article><h3>'+esc(f['path'])+'</h3><pre>'+esc(json.dumps(f, ensure_ascii=True, indent=2))+'</pre></article>')
        return ''.join(chunks).encode(), 'text/html; charset=utf-8'
    raise ValueError('Export format must be json, csv or html')


def import_snapshot(value):
    if isinstance(value, dict) and 'data' in value:
        value = value['data']
    if not isinstance(value, dict) or not isinstance(value.get('summary'), dict) or not isinstance(value.get('files'), list) or not isinstance(value.get('existing_deletions', []), list):
        raise ValueError('Snapshot needs summary, files, and optional existing_deletions')
    if any(not isinstance(f, dict) or not isinstance(f.get('path'), str) for f in value['files']):
        raise ValueError('Each snapshot file requires a text path')
    # Imported paths/classifications are evidence only, never a deletion plan.
    return dict(value, imported=True, stale=True, deletion_authority=False)


def compare(before, after):
    old = {f['path']: f.get('size', 0) for f in before['files']}
    new = {f['path']: f.get('size', 0) for f in after['files']}
    return dict(before=before['summary'], after=after['summary'],
                logical_delta=after['summary'].get('total_bytes', 0)-before['summary'].get('total_bytes', 0),
                added=sorted(set(new)-set(old)), removed=sorted(set(old)-set(new)),
                resized=[dict(path=p, before=old[p], after=new[p]) for p in old.keys() & new.keys() if old[p] != new[p]],
                same_repository=before.get('repository') == after.get('repository'),
                note='Historical/imported classifications carry no deletion authority. Changes may include concurrent edits and new application reports; logical deltas are not physical freed-space claims.')
