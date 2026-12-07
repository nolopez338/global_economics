#!/usr/bin/env python3
"""Build isolated, standalone Beamer acceptance cases from current skill assets."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

def run(command, cwd, env):
    result = subprocess.run(command, cwd=cwd, env=env, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            encoding="utf-8", errors="replace")
    if result.returncode:
        raise RuntimeError(f"{command[0]} failed:\n{result.stdout[-7000:]}")
    return result.stdout

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--scale-to", type=int, default=1400)
    parser.add_argument("--audit-connectors", action="store_true",
                        help="Also inspect canonical structural PDF strokes; requires pypdf")
    args = parser.parse_args()
    skill = Path(__file__).resolve().parents[1]
    output = args.output.resolve()
    marker = output / ".diagram-fixtures"
    if output.exists() and any(output.iterdir()) and not marker.exists():
        raise SystemExit("Use a new directory; this directory is not marked as isolated fixtures.")
    output.mkdir(parents=True, exist_ok=True)
    marker.write_text("Isolated slide-diagram skill fixtures only.\n", encoding="utf-8")
    for executable in ("pdflatex", "pdftoppm", "pdftotext"):
        if not shutil.which(executable):
            raise SystemExit(f"Missing required executable: {executable}")
    starter = (skill.parent / "global-economics-slides/assets/beamer_starter.tex").read_text(encoding="utf-8-sig")
    helper = (skill / "assets/beamer_process_maps.tex").read_text(encoding="utf-8-sig")
    cases = (skill / "assets/diagram_validation_cases.tex").read_text(encoding="utf-8-sig")
    preamble = starter.split(r"\begin{document}", 1)[0]
    source = preamble + "\n" + helper + "\n" + cases
    if re.search(r"\\(?:input|include|includegraphics)\s*[{[]", source):
        raise AssertionError("Fixtures must inline every dependency other than standard packages.")
    env = dict(os.environ)
    env.pop("TEXINPUTS", None)
    env.pop("BIBINPUTS", None)
    manifest = {"cases": ["small-rate", "page11-expectation", "area-branch-join",
                           "unequal-crossgroup-feedback-annotation"],
                "mathematical_conflict": "Expectation lines and shaded graph boundaries genuinely slope. "
                  "They are retained unchanged; a literal ban on all diagonal lines remains unresolved.",
                "views": {}, "builds": {}}
    inspector = None
    if args.audit_connectors:
        location = skill.parent / "math-summary-diagrams-home-practice/scripts/inspect_connector_paths.py"
        spec = importlib.util.spec_from_file_location("connector_audit", location)
        inspector = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(inspector)
    for match in re.finditer(r"\\GEDeclareDiagramView\{([^}]+)\}\{([^}]+)\}"
                            r"\{([^}]+)\}\{([^}]+)\}\{([^}]+)\}\{([^}]+)\}", cases):
        diagram, view, *bounds = match.groups()
        manifest["views"][f"{diagram}/{view}"] = list(map(float, bounds))
    # Check complete mathematical-stage overlap/coverage (not merely rectangle overlap).
    required = {
        "top": ["inputs", "formula", "pay1", "pay2"],
        "payinitial": ["pay1", "pay2", "initial1", "initial2"],
        "initialroot": ["initial1", "initial2", "root1", "root2"],
        "signs": ["root1", "root2", "sign1", "sign2"],
        "graphs": ["sign1", "sign2", "graph1", "graph2"],
        "reading": ["graph1", "graph2", "reading"],
        "meaning": ["reading", "meaning"],
    }
    manifest["reference_coverage"] = required
    sequence = list(required)
    for previous, current in zip(sequence, sequence[1:]):
        assert set(required[previous]) & set(required[current]), "Missing meaningful stage overlap"
    assert len(set().union(*map(set, required.values()))) == 14
    for name, content in (("enabled", source),
                          ("disabled", source.replace(r"\GTenHighlightstrue", r"\GTenHighlightsfalse", 1))):
        directory = output / name
        directory.mkdir(exist_ok=True)
        tex = directory / "examples.tex"
        tex.write_text(content, encoding="utf-8")
        command = ["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
                   "-file-line-error", "-recorder", tex.name]
        print(f"Compiling {name} twice", flush=True)
        run(command, directory, env)
        print(f"{name}: first compilation complete", flush=True)
        first_nav = (directory / "examples.nav").read_bytes()
        run(command, directory, env)
        second_nav = (directory / "examples.nav").read_bytes()
        if first_nav != second_nav:
            raise AssertionError(f"{name}: frame totals/navigation did not settle after two runs")
        log = (directory / "examples.log").read_text(encoding="utf-8", errors="replace")
        bad = re.findall(r"(?:Overfull|Missing character|LaTeX Warning:.*(?:undefined|Rerun)|Package ge-diagram Error).*", log)
        if bad:
            raise AssertionError(f"{name}: layout/reference errors: {bad}")
        nav = second_nav.decode("utf-8")
        frames = [(int(a), int(b)) for a, b in re.findall(r"\\beamer@framepages \{(\d+)\}\{(\d+)\}", nav)]
        if not frames:
            raise AssertionError("No logical frame inventory found")
        run(["pdftotext", "-layout", "examples.pdf", "examples.txt"], directory, env)
        pages = (directory / "examples.txt").read_text(encoding="utf-8").split("\f")
        if not pages[-1].strip():
            pages.pop()
        totals = [re.search(r"(\d+)\s*/\s*(\d+)\s*$", page).groups() for page in pages]
        assert len(pages) == frames[-1][1], "Physical page inventory mismatch"
        assert len(totals) == len(pages), "Missing readable footer numbering"
        assert all(int(total) == len(frames) for _, total in totals), "Incorrect logical totals"
        for number, (first, last) in enumerate(frames, 1):
            assert all(int(totals[p-1][0]) == number for p in range(first, last+1))
        # Opening reference sequence: no completed answers, including tiny full views.
        opening = "\n".join(pages[frames[4][0]-1:frames[17][1]])
        for forbidden in ("88", "53", "120", "70", "5/6", "6/7", "realized profit"):
            assert forbidden not in opening, f"Opening answer leaked: {forbidden}"
        # No repository content may be consumed while compiling this portable source.
        fls = (directory / "examples.fls").read_text(encoding="utf-8", errors="replace")
        assert not re.search(r"INPUT .*[/\\](?:\.agents|book)[/\\]", fls), "Repository compile dependency"
        render = directory / "render"
        render.mkdir(exist_ok=True)
        print(f"Rendering {name}: {len(frames)} logical frames, {len(pages)} pages", flush=True)
        run(["pdftoppm", "-scale-to", str(args.scale_to), "-png",
             "examples.pdf", str(render / "page")], directory, env)
        manifest["builds"][name] = {"logical_frames": frames, "physical_pages": len(pages),
                                    "portable": True, "settled": True, "log_checks": "passed"}
        if inspector:
            audit = inspector.audit(directory / "examples.pdf")
            (directory / "connector-audit.json").write_text(json.dumps(audit, indent=2), encoding="utf-8")
            assert not audit["violations"], f"{name}: nonorthogonal structural PDF strokes"
            manifest["builds"][name]["connector_segments"] = audit["segments"]
    grayscale = output / "grayscale"
    grayscale.mkdir(exist_ok=True)
    print("Rendering grayscale", flush=True)
    run(["pdftoppm", "-gray", "-scale-to", str(args.scale_to), "-png",
         str(output / "enabled/examples.pdf"), str(grayscale / "page")], output, env)
    (output / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"Built acceptance fixtures: {output}", flush=True)
    print("Render inspection remains required; the runner cannot judge classroom readability.", flush=True)

if __name__ == "__main__":
    main()

