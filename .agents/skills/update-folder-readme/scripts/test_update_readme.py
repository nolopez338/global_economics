"""Isolated behavioral regression tests; never writes repository example files."""
import importlib.util
import json
import os
from pathlib import Path
import tempfile
import unittest
from argparse import Namespace
from unittest.mock import patch
import subprocess
import sys

SPEC = importlib.util.spec_from_file_location("readme", Path(__file__).with_name("update_readme.py"))
m = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(m)
REPO = Path(__file__).resolve().parents[4]


class Workflow(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name).resolve()
        template = self.root / m.TEMPLATE
        template.parent.mkdir(parents=True)
        template.write_bytes((REPO / m.TEMPLATE).read_bytes())
        self.target = self.root / "lessons"
        self.target.mkdir()
        (self.target / "lesson.tex").write_text("\\section{Café | decisión}\nRevenue minus cost.\n", encoding="utf-8")
        self.root, self.target, self.ident, self.cache = m.setup(self.root, "lessons")

    def tearDown(self):
        self.temp.cleanup()

    def scan(self, **kwargs):
        args = Namespace(force=False, dependency=[], drop_dependency=[], readme=None)
        for key, value in kwargs.items():
            setattr(args, key, value)
        result = m.scan(self.root, self.target, self.ident, self.cache, args)
        self.plan = m.load(Path(result["plan"]))
        return result

    def certify(self):
        p = self.plan
        p["analysis"]["purpose"] = "Provides classroom practice in profit modelling."
        for n, data in p["analysis"]["files"].items():
            data.update(type="LaTeX", description="Explains revenue, cost, and profit.", commands=[],
                        sections=[{"level": 1, "title": "Café | decisión", "description": "Introduces profit modelling."}])
        for n, data in p["analysis"]["folders"].items():
            data.update(description="Provides complementary classroom materials.", readme=next(iter(p["dirs"][n]), None))
        p.update(verified=p["review"], conformance=p["template"], reconciled=True)
        m.atomic(self.cache / "plan.json", json.dumps(p, ensure_ascii=False).encode())
        return m.commit(self.root, self.target, self.ident, self.cache, self.cache / "plan.json")

    def baseline(self):
        self.scan()
        return self.certify()

    def test_initial_and_unchanged(self):
        self.assertEqual(self.baseline()["status"], "created")
        output = self.target / "README.md"
        before = output.read_bytes(), output.stat().st_mtime_ns
        self.assertIn("Café &#124; decisión", output.read_text(encoding="utf-8"))
        self.assertEqual(self.scan()["review"], [])
        self.assertEqual(self.certify()["status"], "already current")
        self.assertEqual(before, (output.read_bytes(), output.stat().st_mtime_ns))

    def test_custom_name(self):
        (self.target / "README-lessons.md").write_text("Existing descriptions", encoding="utf-8")
        self.assertEqual(self.baseline()["status"], "updated")
        self.assertFalse((self.target / "README.md").exists())
        (self.target / "README-lessons.md").unlink()
        self.scan()
        self.assertEqual(self.plan["readme"], "README-lessons.md")
        self.assertEqual(self.certify()["status"], "created")

    def test_content_and_timestamp(self):
        self.baseline()
        source = self.target / "lesson.tex"
        old = source.stat()
        os.utime(source, ns=(old.st_atime_ns, old.st_mtime_ns + 1000000))
        self.assertEqual(self.scan()["review"], [])
        self.certify()
        source.write_text("Changed profit modelling", encoding="utf-8")
        self.assertIn("file:lesson.tex", self.scan()["content_changed"])

    def test_add_remove_rename(self):
        self.baseline()
        path = self.target / "new.tex"
        path.write_text("New model", encoding="utf-8")
        self.assertIn("file:new.tex", self.scan()["added"])
        self.certify()
        path.rename(self.target / "renamed.tex")
        report = self.scan()
        self.assertIn("file:new.tex", report["removed"])
        self.assertIn("file:renamed.tex", report["added"])
        self.certify()
        (self.target / "renamed.tex").unlink()
        self.assertIn("file:renamed.tex", self.scan()["removed"])

    def test_child_membership(self):
        self.baseline()
        child = self.target / "child"
        child.mkdir()
        self.assertIn("folder:child", self.scan()["added"])
        self.certify()
        readme = child / "README-child.md"
        readme.write_text("# Child\nExercises", encoding="utf-8")
        self.assertIn("folder:child", self.scan()["content_changed"])
        self.certify()
        readme.write_text("# Child\nExamples", encoding="utf-8")
        self.assertIn("child:child/README-child.md", self.scan()["content_changed"])
        self.certify()
        readme.rename(child / "README-renamed.md")
        report = self.scan()
        self.assertIn("child:child/README-child.md", report["removed"])
        # Selecting the newly renamed child summary is part of semantic review.
        self.plan["analysis"]["folders"]["child"]["readme"] = "README-renamed.md"
        self.certify()
        (child / "README-renamed.md").unlink()
        self.plan = None
        self.assertIn("folder:child", self.scan()["content_changed"])
        self.certify()
        child.rename(self.target / "renamed")
        report = self.scan()
        self.assertIn("folder:child", report["removed"])
        self.assertIn("folder:renamed", report["added"])

    def test_template_manual_missing_and_cache(self):
        self.baseline()
        template = self.root / m.TEMPLATE
        template.write_bytes(template.read_bytes() + b"\nUse exact subject names.\n")
        report = self.scan()
        self.assertTrue(report["template_review"])
        self.assertEqual(report["review"], [])
        self.certify()
        output = self.target / "README.md"
        output.write_text(output.read_text(encoding="utf-8") + "Manual note", encoding="utf-8")
        self.assertTrue(self.scan()["manual_output"])
        self.assertEqual(self.certify()["status"], "updated")
        output.unlink()
        self.assertTrue(self.scan()["manual_output"])
        self.assertEqual(self.certify()["status"], "created")
        state = self.cache / "state.json"
        state.unlink()
        self.assertTrue(self.scan()["baseline"])
        self.certify()
        state.write_text("corrupt", encoding="utf-8")
        self.assertTrue(self.scan()["baseline"])
        self.certify()
        corrupt = m.load(state)
        corrupt["analysis"]["files"]["lesson.tex"] = None
        state.write_text(json.dumps(corrupt), encoding="utf-8")
        self.assertTrue(self.scan()["baseline"])

    def test_exclusions_and_force(self):
        for name in ["old.pdf", "tracked.aux", "compile.bat", "slide.nav", "file.synctex.gz"]:
            (self.target / name).write_text("artifact", encoding="utf-8")
        self.baseline()
        self.assertEqual(list(self.plan["analysis"]["files"]), ["lesson.tex"])
        source = self.target / "lesson.tex"
        old = source.stat()
        data = source.read_bytes()
        source.write_bytes(data.replace(b"cost", b"gain"))
        os.utime(source, ns=(old.st_atime_ns, old.st_mtime_ns))
        self.assertEqual(self.scan()["review"], [])
        self.assertIn("file:lesson.tex", self.scan(force=True)["content_changed"])

    def test_dependency_and_concurrent_edit(self):
        dep = self.root / "sections.tex"
        dep.write_text("Custom section definition", encoding="utf-8")
        self.scan(dependency=["sections.tex=file:lesson.tex"])
        self.certify()
        dep.write_text("Changed custom section definition", encoding="utf-8")
        self.assertIn("file:lesson.tex", self.scan()["review"])
        self.certify()
        self.scan()
        (self.target / "lesson.tex").write_text("Concurrent source edit", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Inputs changed"):
            self.certify()

    def test_dependency_removal_invalidates_owner(self):
        (self.root / "sections.tex").write_text("Custom heading", encoding="utf-8")
        self.scan(dependency=["sections.tex=file:lesson.tex"])
        self.certify()
        self.assertIn("file:lesson.tex", self.scan(drop_dependency=["sections.tex"])["review"])

    def test_ambiguous_and_structural_template(self):
        for name in ["README-a.md", "README-b.md"]:
            (self.target / name).write_text("# Notes", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Ambiguous"):
            self.scan()
        self.scan(readme="README-b.md")
        self.certify()
        template = self.root / m.TEMPLATE
        template.write_text(template.read_text(encoding="utf-8").replace("## Purpose", "## Role"), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "structure changed"):
            self.scan(readme="README-b.md")

    def test_validation_and_incomplete(self):
        self.scan()
        with self.assertRaisesRegex(ValueError, "conformance"):
            m.commit(self.root, self.target, self.ident, self.cache, self.cache / "plan.json")
        self.plan["analysis"]["purpose"] = "Links [missing](absent.tex)."
        with self.assertRaisesRegex(ValueError, "Invalid/excluded link"):
            m.validate("# Directory Summary\n" + "\n".join("## " + h for h in m.HEADINGS) +
                       "\n[missing](absent.tex)", self.target, "README.md", m.rules(self.root)[1], self.plan["inputs"])

    def test_filename_discovery_and_explicit_paths(self):
        summary = self.target / 'folder notes.MARKDOWN'
        summary.write_text('Existing summary', encoding='utf-8')
        for value in ('lessons/folder notes.MARKDOWN', r'\lessons\folder notes.MARKDOWN',
                      str(summary), '"lessons/folder notes.MARKDOWN"'):
            with self.subTest(value=value), patch.object(m, 'discover', side_effect=AssertionError('discovery')):
                self.assertEqual(m.resolve_target(self.root, value), (self.target, summary.name))
        self.assertEqual(m.resolve_target(self.root, summary.name), (self.target, summary.name))
        other = self.root / 'other'
        other.mkdir()
        (other / summary.name).write_text('Another summary', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'Multiple exact matches') as error:
            m.resolve_target(self.root, summary.name)
        self.assertIn('lessons/' + summary.name, str(error.exception))
        self.assertIn('other/' + summary.name, str(error.exception))
        self.assertEqual(m.resolve_target(self.root, summary.name, 'other/' + summary.name), (other, summary.name))
        for hidden in ('.cache', 'build', 'node_modules'):
            folder = self.root / hidden
            folder.mkdir()
            (folder / 'hidden.md').write_text('skip', encoding='utf-8')
        self.assertEqual(m.discover(self.root, 'hidden.md'), [])
        with self.assertRaisesRegex(ValueError, 'explicit filepath'):
            m.resolve_target(self.root, 'missing.md')
        with self.assertRaisesRegex(ValueError, 'Selection is not'):
            m.resolve_target(self.root, summary.name, 'lessons/missing.md')
        with self.assertRaisesRegex(ValueError, '--select is only'):
            m.resolve_target(self.root, 'lessons/' + summary.name, 'other/' + summary.name)

    def test_path_validation_and_link_scope(self):
        for value in ('../notes.md', 'lessons/../notes.md', 'missing/notes.md',
                      '//server/share/notes.md', 'C:notes.md', 'lessons/NUL.md',
                      'lessons/notes?.md', 'lessons/notes.md ', 'lessons/notes\x00.md',
                      'notes.txt', '.md', 'lessons/notes.md/'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                m.resolve_target(self.root, value)
        original = m.is_link
        for rel in ('lessons', 'lessons/new.md', m.TEMPLATE):
            with self.subTest(rel=rel), patch.object(m, 'is_link',
                    lambda path: path == self.root / rel or original(path)):
                with self.assertRaisesRegex(ValueError, 'Symlink/junction'):
                    if rel == m.TEMPLATE:
                        m.rules(self.root)
                    else:
                        m.resolve_target(self.root, 'lessons/new.md')

    def test_nonstandard_output_and_timestamp_independent_baseline(self):
        source = self.target / 'lesson.tex'
        old = source.stat()
        os.utime(source, ns=(old.st_atime_ns, 1_600_000_000_000_000_000))
        (self.target / 'README-other.md').write_text('Another summary', encoding='utf-8')
        self.scan(readme='folder notes.markdown')
        self.assertIn('file:lesson.tex', self.plan['review'])
        self.assertNotIn('file:folder notes.markdown', self.plan['review'])
        self.assertEqual(self.certify()['status'], 'created')
        output = self.target / 'folder notes.markdown'
        self.assertIn('folder%20notes.markdown', output.read_text(encoding='utf-8'))
        before = output.read_bytes(), output.stat().st_mtime_ns
        self.assertEqual(self.scan(readme=output.name)['review'], [])
        self.assertEqual(self.certify()['status'], 'already current')
        self.assertEqual(before, (output.read_bytes(), output.stat().st_mtime_ns))
        (self.target / 'README-other.md').unlink()
        self.scan(readme=output.name)
        self.certify()
        output.unlink()
        self.scan()
        self.assertEqual(self.plan['readme'], output.name)

    def test_atomic_creation_race_and_staged_edit(self):
        self.scan()
        output = self.target / 'README.md'
        publish = m.publish_new
        def race(staging, destination):
            output.write_bytes(b'concurrent creator')
            return publish(staging, destination)
        with patch.object(m, 'publish_new', race), self.assertRaisesRegex(ValueError, 'Concurrent target creation'):
            self.certify()
        self.assertEqual(output.read_bytes(), b'concurrent creator')
        self.assertFalse((self.cache / 'state.json').exists())
        self.assertFalse(list(self.target.glob('.readme-*.tmp')))
        self.baseline()
        output.write_bytes(b'manual output requiring reconciliation')
        self.scan()
        # Edit the target again after staging its reconciled replacement.
        atomic = m.atomic
        def edit_after_staging(path, data, **kwargs):
            callback = kwargs.get('before_publish')
            if path == output and callback:
                def edited():
                    output.write_bytes(b'concurrent editor')
                    callback()
                kwargs['before_publish'] = edited
            return atomic(path, data, **kwargs)
        with patch.object(m, 'atomic', edit_after_staging), self.assertRaisesRegex(ValueError, 'Concurrent input/output'):
            self.certify()
        self.assertEqual(output.read_bytes(), b'concurrent editor')

    def test_template_target_prefix_self_entry_and_noop(self):
        self.root, self.target, self.ident, self.cache = m.setup(self.root, 'book/preamble')
        template = self.root / m.TEMPLATE
        original = template.read_bytes()
        prefix = m.template_prefix(original)
        self.scan(readme=template.name)
        self.assertNotIn('file:' + template.name, self.plan['inputs'])
        self.assertEqual(self.certify()['status'], 'updated')
        data = template.read_bytes()
        self.assertEqual(data[:len(prefix)], prefix)
        text = data[len(prefix):].decode('utf-8')
        self.assertIn('Defines README authoring rules and summarizes this directory.', text)
        self.assertLess(text.index('**Instructions for the AI:'), text.index('**Directory Summary:'))
        before = data, template.stat().st_mtime_ns
        result = self.scan(readme=template.name)
        self.assertEqual(result['review'], [])
        self.assertFalse(result['template_review'])
        self.assertEqual(self.certify()['status'], 'already current')
        self.assertEqual(before, (template.read_bytes(), template.stat().st_mtime_ns))
        with self.assertRaisesRegex(ValueError, 'explicit Markdown selection'):
            self.scan()
        template.write_bytes(original.replace(b'# Directory Summary', b'# Missing Boundary'))
        with self.assertRaisesRegex(ValueError, 'boundary'):
            self.scan(readme=template.name)

    def test_template_concurrent_edit_and_missing_control(self):
        self.root, self.target, self.ident, self.cache = m.setup(self.root, 'book/preamble')
        template = self.root / m.TEMPLATE
        self.scan(readme=template.name)
        template.write_bytes(template.read_bytes() + b'\nConcurrent edit\n')
        expected = template.read_bytes()
        with self.assertRaisesRegex(ValueError, 'conformance'):
            self.certify()
        self.assertEqual(template.read_bytes(), expected)
        template.unlink()
        with self.assertRaises(FileNotFoundError):
            self.scan(readme=template.name)

    def test_cli_subdirectory_roundtrip_and_selection_conflict(self):
        subprocess.run(['git', 'init', '-q', str(self.root)], check=True)
        script = str(Path(m.__file__).resolve())
        def run(*args):
            return subprocess.run([sys.executable, '-B', script, *args], cwd=self.target,
                                  capture_output=True, text=True, encoding='utf-8')
        result = run('lessons/notes.md')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.plan = m.load(Path(json.loads(result.stdout)['plan']))
        self.certify()
        result = run('notes.md')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)['review'], [])
        plan_path = json.loads(result.stdout)['plan']
        self.plan = m.load(Path(plan_path))
        self.plan.update(verified=[], conformance=self.plan['template'], reconciled=True)
        m.atomic(Path(plan_path), json.dumps(self.plan).encode())
        result = run('notes.md', '--commit', plan_path)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)['status'], 'already current')
        for args in (('lessons/other.md', '--commit', plan_path), ('lessons', 'extra.md')):
            result = run(*args)
            self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.target / 'other.md').exists())

    def test_root_summary_cache_outside_target(self):
        with tempfile.TemporaryDirectory() as external:
            with patch.object(m.tempfile, 'gettempdir', return_value=external):
                root, target, ident, cache = m.setup(self.root, self.root)
            self.assertEqual(ident, '.')
            self.assertFalse(cache.is_relative_to(target))
            self.assertEqual(m.resolve_target(root, './root notes.md'), (root, 'root notes.md'))
            self.root, self.target, self.ident, self.cache = root, target, ident, cache
            self.scan(readme='root notes.md')
            self.assertEqual(self.certify()['status'], 'created')
            self.assertEqual(self.scan(readme='root notes.md')['review'], [])
            self.assertEqual(self.certify()['status'], 'already current')


if __name__ == "__main__":
    unittest.main()
