#!/usr/bin/env python3
"""Build isolated printable orthogonal-routing fixtures from canonical assets."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

def run(command,cwd,env):
    result=subprocess.run(command,cwd=cwd,env=env,stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT,text=True,encoding='utf-8',errors='replace')
    if result.returncode:raise RuntimeError(result.stdout[-7000:])
    return result.stdout

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--scale-to',type=int,default=1600)
    parser.add_argument('--audit-connectors',action='store_true',help='Requires pypdf')
    args=parser.parse_args();skill=Path(__file__).resolve().parents[1]
    output=args.output.resolve();marker=output/'.printable-diagram-fixtures'
    if output.exists() and any(output.iterdir()) and not marker.exists():
        raise SystemExit('Use a new directory or a previously marked printable fixture directory.')
    output.mkdir(parents=True,exist_ok=True);marker.write_text('Isolated fixtures only.\n')
    for program in ('pdflatex','pdftoppm','pdftotext'):
        if not shutil.which(program):raise SystemExit(f'Missing required executable: {program}')
    env=dict(os.environ);env.pop('TEXINPUTS',None);env.pop('BIBINPUTS',None)
    source=(skill/'assets/diagram_validation_cases.tex').read_text(encoding='utf-8-sig')
    inspector=None
    if args.audit_connectors:
        spec=importlib.util.spec_from_file_location('connector_audit',skill/'scripts/inspect_connector_paths.py')
        inspector=importlib.util.module_from_spec(spec);spec.loader.exec_module(inspector)
    report={'cases':['detailed','symbolic','compact','unequal-fork-join-feedback',
                     'horizontal-ports','crossing-versus-junction'],'builds':{}}
    for mode in ('enabled','disabled'):
        directory=output/mode;directory.mkdir(exist_ok=True)
        shutil.copy2(skill/'assets/practice_procedure_diagrams.tex',directory/'practice_procedure_diagrams.tex')
        content=source if mode=='enabled' else source.replace(r'\FixtureHighlightstrue',r'\FixtureHighlightsfalse',1)
        (directory/'examples.tex').write_text(content,encoding='utf-8')
        command=['pdflatex','-interaction=nonstopmode','-halt-on-error','-file-line-error','-recorder','examples.tex']
        print(f'Compiling {mode} twice',flush=True)
        run(command,directory,env);first=(directory/'examples.aux').read_bytes()
        run(command,directory,env)
        assert first==(directory/'examples.aux').read_bytes(),'References did not settle'
        log=(directory/'examples.log').read_text(encoding='utf-8',errors='replace')
        bad=re.findall(r'(?:Overfull|Missing character|LaTeX Warning:.*(?:undefined|Rerun)|Package practice-procedure Warning).*',log)
        assert not bad,bad
        fls=(directory/'examples.fls').read_text(encoding='utf-8',errors='replace')
        assert not re.search(r'INPUT .*[/\\](?:\.agents|book)[/\\]',fls),'Repository compile dependency'
        run(['pdftotext','-layout','examples.pdf','examples.txt'],directory,env)
        pages=(directory/'examples.txt').read_text(encoding='utf-8').count('\f')
        render=directory/'render';render.mkdir(exist_ok=True)
        run(['pdftoppm','-scale-to',str(args.scale_to),'-png','examples.pdf',str(render/'page')],directory,env)
        report['builds'][mode]={'pages':pages,'portable':True,'settled':True,'log_checks':'passed'}
        if inspector:
            audit=inspector.audit(directory/'examples.pdf')
            (directory/'connector-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
            assert not audit['violations'],'Nonorthogonal structural PDF strokes'
            report['builds'][mode]['connector_segments']=audit['segments']
    gray=output/'grayscale';gray.mkdir(exist_ok=True)
    run(['pdftoppm','-gray','-scale-to',str(args.scale_to),'-png',
         str(output/'enabled/examples.pdf'),str(gray/'page')],output,env)
    (output/'manifest.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(f'Built {output}. Inspect every rendered page; synthetic highlights do not replace scaffold checks.',flush=True)
if __name__=='__main__':main()
