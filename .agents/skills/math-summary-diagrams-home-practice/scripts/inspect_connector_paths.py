#!/usr/bin/env python3
"""Check canonical gray!75 connector strokes in native PDF fixtures (pypdf).

Checks transformed shaft segments, not filled arrowhead glyphs, graph curves,
card borders or arbitrary author palettes. Visual clearance review is required.
"""
import argparse
import json
from pathlib import Path
from pypdf import PdfReader
from pypdf.generic import ContentStream

IDENTITY=(1,0,0,1,0,0)
def compose(a,b):
    return (a[0]*b[0]+a[2]*b[1],a[1]*b[0]+a[3]*b[1],
            a[0]*b[2]+a[2]*b[3],a[1]*b[2]+a[3]*b[3],
            a[0]*b[4]+a[2]*b[5]+a[4],a[1]*b[4]+a[3]*b[5]+a[5])
def point(m,x,y):return (m[0]*x+m[2]*y+m[4],m[1]*x+m[3]*y+m[5])

def audit(pdf,ink=.625,tolerance=.025):
    reader=PdfReader(pdf)
    report={'pdf':str(Path(pdf).resolve()),'ink':ink,'tolerance_pt':tolerance,
            'pages':[],'violations':[]}
    for number,page in enumerate(reader.pages,1):
        stats={'page':number,'paths':0,'segments':0}
        def visit(stream,resources,initial=IDENTITY,depth=0):
            if depth>16:raise ValueError('Recursive PDF form resource')
            matrix,color,stack,segments=initial,(0,0,0),[],[]
            cursor=start=None
            for values,op in ContentStream(stream,reader).operations:
                if op==b'q':stack.append((matrix,color))
                elif op==b'Q':matrix,color=stack.pop()
                elif op==b'cm':matrix=compose(matrix,tuple(map(float,values)))
                elif op==b'G':color=(float(values[0]),)*3
                elif op==b'RG':color=tuple(map(float,values))
                elif op==b'K':
                    c,m,y,k=map(float,values)
                    color=(1-min(1,c+k),1-min(1,m+k),1-min(1,y+k))
                elif op==b'm':cursor=start=point(matrix,*map(float,values))
                elif op in (b'l',b'c',b'v',b'y'):
                    end=point(matrix,*map(float,values[-2:]))
                    segments.append(('line' if op==b'l' else 'curve',cursor,end));cursor=end
                elif op==b're':
                    x,y,w,h=map(float,values)
                    corners=[point(matrix,x,y),point(matrix,x+w,y),
                             point(matrix,x+w,y+h),point(matrix,x,y+h)]
                    segments.extend(('line',a,b) for a,b in zip(corners,corners[1:]+corners[:1]))
                    cursor=start=corners[0]
                elif op==b'h' and cursor is not None:
                    segments.append(('line',cursor,start));cursor=start
                elif op in (b'S',b's',b'B',b'B*',b'b',b'b*',b'f',b'F',b'f*',b'n'):
                    if op==b's' and cursor is not None:segments.append(('line',cursor,start))
                    if op in (b'S',b's') and all(abs(c-ink)<.002 for c in color):
                        stats['paths']+=1
                        for kind,a,b in segments:
                            stats['segments']+=1
                            if kind=='curve' or (abs(a[0]-b[0])>tolerance and abs(a[1]-b[1])>tolerance):
                                report['violations'].append({'page':number,'kind':kind,'from':a,'to':b})
                    segments=[];cursor=start=None
                elif op==b'Do':
                    obj=resources.get('/XObject',{}).get(values[0])
                    if obj is not None:
                        obj=obj.get_object()
                        if obj.get('/Subtype')=='/Form':
                            visit(obj,obj.get('/Resources',resources),
                                  compose(matrix,tuple(map(float,obj.get('/Matrix',IDENTITY)))),depth+1)
        visit(page.get_contents(),page['/Resources'])
        report['pages'].append(stats)
    report['paths']=sum(p['paths'] for p in report['pages'])
    report['segments']=sum(p['segments'] for p in report['pages'])
    if not report['paths']:raise ValueError('No canonical connector strokes found; check ink/fixture')
    return report

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf',type=Path)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--ink',type=float,default=.625)
    args=parser.parse_args();report=audit(args.pdf,args.ink)
    if args.output:args.output.write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(f"{report['paths']} connector strokes, {report['segments']} segments, "
          f"{len(report['violations'])} violations")
    raise SystemExit(1 if report['violations'] else 0)
if __name__=='__main__':main()
