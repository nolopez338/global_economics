"""Representative fixture builder; run this file to keep a UI fixture in OS temp."""
import json
from pathlib import Path
import subprocess
import tempfile


def command(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args], stderr=subprocess.STDOUT)


def make_fixture(root):
    root = Path(root)
    root.mkdir(exist_ok=True, parents=True)
    command(root, 'init', '-q')
    command(root, 'config', 'user.name', 'Disposable fixture')
    command(root, 'config', 'user.email', 'fixture@example.invalid')
    files = {
        '.gitignore': '*.aux\n*.log\ncache/\n',
        'AGENTS.md': 'Preserve tests, sources, datasets, teaching PDFs and external inputs.\n',
        'README.md': 'Disposable storage-management fixture. No actual teaching content.\n',
        'lessons/lesson.tex': '\\input{sections/introducción}\n\\includegraphics{figures/chart}\n',
        'lessons/sections/introducción.tex': 'Useful authored source.\n',
        'lessons/figures/chart.pdf': '%PDF-1.4\nDisposable illustration fixture\n',
        'lessons/lesson.pdf': '%PDF-1.4\nUnique teaching PDF baseline\n',
        'tests/test_regression.py': 'import missing_module\n# Useful regression test, needs repair\n',
        'tests/fixtures/input.txt': 'Required fixture input.\n',
        'datasets/scores.csv': 'name,score\nFixture,10\n',
        'archives/original.zip': 'Archive fixture; must be kept.\n',
        'build/authored.py': '# Authored source in build directory\n',
        'assets/generated-runtime.js': '// AUTO-GENERATED runtime input\n',
        'index.html': '<script src="assets/generated-runtime.js"></script><a href="space%20name.txt">Input</a>\n',
        'space name.txt': 'URL-encoded input\n',
        'app.py': 'from build import authored\nopen("datasets/scores.csv")\n',
        'workflow.yml': 'inputs: datasets/*.csv\n',
        'already-deleted.txt': 'Historical index size, not working bytes\n',
        'staged.txt': 'original\n',
        'unstaged.txt': 'original\n',
        '.hidden': 'Hidden file\n',
        'copy-a.txt': 'Identical retained data\n',
        'copy-b.txt': 'Identical retained data\n',
    }
    for name, text in files.items():
        p = root/name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding='utf-8')
    command(root, 'add', '.')
    command(root, 'commit', '-qm', 'Initial disposable fixture')
    # Mutations below are deliberately limited to this freshly created fixture.
    (root/'already-deleted.txt').unlink()
    (root/'staged.txt').write_text('staged revision\n')
    command(root, 'add', 'staged.txt')
    (root/'unstaged.txt').write_text('unstaged revision\n')
    (root/'lessons/lesson.aux').write_text('Regenerable ignored auxiliary fixture\n')
    (root/'diagnostic.log').write_text('Potentially useful log; review required\n')
    (root/'untracked Ω.txt').write_text('Untracked authored fixture\n')
    (root/'orphan.pyc').write_bytes(b'bytecode with missing source')
    (root/'cache').mkdir(exist_ok=True)
    (root/'cache/retained-input.bin').write_bytes(b'Generated external runtime input')
    return root.resolve(strict=True)


if __name__ == '__main__':
    location = tempfile.mkdtemp(prefix='storage-atlas-ui-')
    print(make_fixture(location))
