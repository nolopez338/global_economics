import csv
import hashlib
import http.client
import io
import json
import os
from pathlib import Path
import stat
import sys
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from backend import audit, git_service as git, reports
from backend.filesystem import safe_path, APP, hash_file, metadata, identity, reparse, placeholder
from backend.scanner import scan, totals
from backend.service import Service
from backend.server import Server
from tests.fixtures import make_fixture, command


class FixtureTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='storage-atlas-test-')
        self.root = make_fixture(self.temp.name)
        self.runtime = tempfile.TemporaryDirectory(prefix='storage-atlas-evidence-')
        self.patches = [patch('backend.reports.RUNTIME', Path(self.runtime.name)),
                        patch('backend.git_service.RUNTIME', Path(self.runtime.name))]
        for p in self.patches:
            p.start()
        self.service = Service()
        self.session = self.service.select(str(self.root))
        self.report = scan(self.root, self.service.session['git'], threading.Event(), {})
        self.service.report = self.report

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.temp.cleanup()
        self.runtime.cleanup()

    def job(self, kind, payload=None, expect='done'):
        job = self.service.start(kind, self.session['id'], payload)
        deadline = time.monotonic()+30
        while True:
            info = self.service.job_info(job['id'])
            if info['state'] != 'running':
                self.assertEqual(info['state'], expect, info.get('error'))
                return info
            self.assertLess(time.monotonic(), deadline, 'Worker timeout')
            time.sleep(.01)

    def authorize(self):
        self.service.session['write'] = True

    def plan(self, paths):
        self.authorize()
        return self.job('plan', {'paths': paths})['result']

    def test_inventory_status_totals_and_safeguards(self):
        files = {f['path']: f for f in self.report['files']}
        self.assertEqual(files['staged.txt']['git_status'], 'M ')
        self.assertEqual(files['unstaged.txt']['git_status'], ' M')
        self.assertEqual(files['untracked Ω.txt']['git_status'], '??')
        self.assertEqual(files['cache/retained-input.bin']['git_status'], '!!')
        self.assertTrue(files['.hidden']['hidden'])
        self.assertEqual(self.report['existing_deletions'][0]['working_bytes'], 0)
        self.assertGreater(self.report['existing_deletions'][0]['historical_size'], 0)
        self.assertEqual(self.report['summary']['working_bytes'], sum(f['size'] for f in files.values()))
        self.assertEqual(self.report['summary']['total_bytes'], self.report['summary']['working_bytes']+self.report['git_storage']['internal_bytes'])
        for path in ('tests/test_regression.py','lessons/lesson.pdf','datasets/scores.csv','archives/original.zip','build/authored.py','assets/generated-runtime.js'):
            self.assertEqual(files[path]['classification'], 'Keep', path)
        self.assertEqual(files['orphan.pyc']['classification'], 'Needs review')
        self.assertEqual(files['lessons/lesson.aux']['classification'], 'Safe to remove')
        self.assertFalse(any('/.git/' in f['absolute_path'].replace('\\','/') for f in files.values()))

    def test_references_unicode_encoding_tex_imports_and_globs(self):
        files = {f['path']: f for f in self.report['files']}
        for path in ('lessons/sections/introducción.tex','lessons/figures/chart.pdf','space name.txt','assets/generated-runtime.js','build/authored.py','datasets/scores.csv'):
            self.assertTrue(files[path]['references'], path)
            self.assertTrue(all(r['line'] >= 1 for r in files[path]['references']))
        self.assertTrue(any(r['kind']=='directory/glob reference' for r in files['datasets/scores.csv']['references']))

    def test_reference_punctuation_is_not_a_directory_consumer(self):
        (self.root/'lessons/prose.md').write_text('Useful text . and " " .\n/******************************************************************************\nif (/^data:.*,.*$/i.test(url)) return url;\n',encoding='utf-8')
        (self.root/'pkg/sub').mkdir(parents=True)
        (self.root/'pkg/inputs.py').write_text('value=1\n')
        (self.root/'pkg/sub/consumer.py').write_text('from ..inputs import value\n')
        r=scan(self.root,self.service.session['git'],threading.Event(),{})
        for f in r['files']:
            self.assertFalse(any(ref['source']=='lessons/prose.md' for ref in f['references']))
        inputs=next(f for f in r['files'] if f['path']=='pkg/inputs.py')
        self.assertTrue(any(ref['source']=='pkg/sub/consumer.py' and ref['kind']=='resolved dependency' for ref in inputs['references']))

    def test_plan_requires_write_freshness_and_reasoned_override(self):
        self.job('plan', {'paths':['lessons/lesson.aux']}, 'error')
        self.authorize()
        self.job('plan', {'paths':['datasets/scores.csv']}, 'error')
        with self.assertRaises(ValueError):
            self.service.override('datasets/scores.csv','Needs review','')
        self.service.override('datasets/scores.csv','Keep','Preserve external data')
        (self.root/'new.txt').write_text('concurrent untracked change')
        self.job('plan', {'paths':['lessons/lesson.aux']}, 'error')

    def test_permanent_delete_receipt_and_plan_replay(self):
        plan = self.plan(['lessons/lesson.aux'])
        receipt = self.job('delete', {'plan':plan['id'],'confirmation':'DELETE'})['result']
        self.assertFalse((self.root/'lessons/lesson.aux').exists())
        r = receipt['data']
        self.assertEqual(r['deleted_by_operation'], ['lessons/lesson.aux'])
        self.assertEqual(r['before']['working_bytes']-r['after']['working_bytes'],plan['bytes'])
        self.assertEqual(r['results'][0]['prior_sha256'],plan['files'][0]['sha256'])
        self.assertEqual(receipt['sha256'],hashlib.sha256(reports.encoded(r)).hexdigest())
        self.assertTrue((self.root/'lessons/lesson.pdf').exists())
        self.job('delete', {'plan':plan['id'],'confirmation':'DELETE'}, 'error')

    def test_changed_file_after_approval_is_skipped(self):
        plan = self.plan(['lessons/lesson.aux'])
        # Ignored edits do not change porcelain status; identity/hash must catch this.
        (self.root/'lessons/lesson.aux').write_text('changed ignored file')
        r = self.job('delete', {'plan':plan['id'],'confirmation':'DELETE'})['result']['data']
        self.assertEqual(r['results'][0]['result'],'skipped')
        self.assertTrue((self.root/'lessons/lesson.aux').exists())

    def test_duplicate_preserved_copy_changed_and_all_selected(self):
        result = self.job('duplicates')['result']
        self.assertGreater(result['hashed'],0)
        self.service.override('copy-a.txt','Needs review','Duplicate review')
        plan = self.plan(['copy-a.txt'])
        (self.root/'copy-b.txt').write_text('changed retained copy')
        # Tracked change invalidates the whole Git approval snapshot.
        self.job('delete',{'plan':plan['id'],'confirmation':'DELETE'},'error')
        self.assertTrue((self.root/'copy-a.txt').exists())
        self.service.report=scan(self.root,self.service.session['git'],threading.Event(),{})
        (self.root/'copy-b.txt').write_text('Identical retained data\n',encoding='utf-8')
        self.service.report=scan(self.root,self.service.session['git'],threading.Event(),{})
        self.job('duplicates')
        for p in ('copy-a.txt','copy-b.txt'):
            self.service.override(p,'Needs review','Review duplicate exact batch')
        self.job('plan',{'paths':['copy-a.txt','copy-b.txt']},'error')

    def test_partial_failure_and_cancellation_receipts(self):
        self.service.override('diagnostic.log','Needs review','Disposable test log')
        plan=self.plan(['diagnostic.log','lessons/lesson.aux'])
        from backend.filesystem import delete_exact
        def partial(root,path,expected,digest):
            if path=='diagnostic.log':
                raise PermissionError('Fixture permission denial')
            return delete_exact(root,path,expected,digest)
        with patch('backend.service.delete_exact',side_effect=partial):
            receipt=self.job('delete',{'plan':plan['id'],'confirmation':'DELETE'})['result']['data']
        self.assertEqual([r['result'] for r in receipt['results']],['skipped','deleted'])
        self.assertEqual(receipt['results'][0]['error'],'Fixture permission denial')
        token=threading.Event();token.set()
        with self.assertRaises(InterruptedError):
            scan(self.root,self.service.session['git'],token,{})

    def test_paths_git_application_and_symlinks(self):
        for path in ('../outside','/absolute','.git/config','.GIT/config','lessons/../../x','C:/Windows/file','..\\escape'):
            with self.assertRaises((ValueError,OSError)):
                safe_path(self.root,path,True)
        with self.assertRaises(ValueError):
            safe_path(APP,'index.html',True)
        external=self.root.parent/(self.root.name+'-outside.txt')
        external.write_text('outside fixture')
        try:
            try:
                os.symlink(external,self.root/'link.txt')
            except OSError:
                self.skipTest('OS denies symlink creation without developer mode/privilege')
            with self.assertRaises(ValueError):
                safe_path(self.root,'link.txt',True)
            r=scan(self.root,self.service.session['git'],threading.Event(),{})
            self.assertTrue(any(b['path']=='link.txt' for b in r['boundaries']))
        finally:
            external.unlink()

    def test_nested_repository_and_worktree_external_storage(self):
        nested=self.root/'nested'
        nested.mkdir()
        command(nested,'init','-q')
        (nested/'keep.txt').write_text('nested source')
        r=scan(self.root,self.service.session['git'],threading.Event(),{})
        self.assertFalse(any(f['path']=='nested/keep.txt' for f in r['files']))
        with self.assertRaises(ValueError):
            safe_path(self.root,'nested/keep.txt')
        with tempfile.TemporaryDirectory(prefix='storage-atlas-worktree-') as folder:
            destination=Path(folder)/'linked'
            command(self.root,'worktree','add','-qb','fixture-linked',str(destination))
            ctx=git.context(destination)
            self.assertTrue(ctx['external'])
            storage=git.git_storage(destination,ctx)
            self.assertEqual(storage['internal_bytes'],0)

    def test_reports_complete_import_is_historical_and_safe_html(self):
        for format in ('json','csv','html'):
            content,_=reports.export(self.report,format)
            self.assertIn(b'orphan.pyc',content)
        content,_=reports.export(self.report,'csv')
        rows=list(csv.DictReader(io.StringIO(content.decode('utf-8-sig'))))
        self.assertEqual(len(rows),len(self.report['files'])+len(self.report['existing_deletions']))
        imported=reports.import_snapshot(self.report)
        self.assertTrue(imported['stale'])
        self.assertFalse(imported['deletion_authority'])
        self.assertEqual(reports.compare(imported,self.report)['logical_delta'],0)
        with self.assertRaises(ValueError):
            reports.import_snapshot({'files':[]})
        evil=dict(self.report,files=[dict(self.report['files'][0],path='<script>alert(1)</script>')])
        content,_=reports.export(evil,'html')
        self.assertNotIn(b'<script>alert',content)

    def test_history_cancellable_and_read_only(self):
        before=command(self.root,'status','--porcelain=v1','-z')
        data=git.history(self.root,self.service.session['git'],threading.Event(),{})
        self.assertGreater(data['blob_count'],0)
        self.assertTrue(data['largest'])
        self.assertEqual(before,command(self.root,'status','--porcelain=v1','-z'))
        cancel=threading.Event();cancel.set()
        with self.assertRaises(InterruptedError):
            git.history(self.root,self.service.session['git'],cancel,{})

    def test_session_revocation_unavailable_git_and_placeholders(self):
        old=self.session['id']
        self.service.disconnect()
        with self.assertRaises(PermissionError):
            self.service.require(old)
        with patch('backend.git_service.run',side_effect=FileNotFoundError):
            self.assertFalse(git.context(self.root)['available'])
        class FakeStat:
            st_file_attributes=0x400000
        self.assertTrue(placeholder(FakeStat()))
        with patch('backend.filesystem.placeholder',return_value=True):
            with self.assertRaises(ValueError):
                hash_file(self.root/'copy-a.txt')

    def test_allocation_hardlinks_not_double_counted(self):
        example=self.report['files'][0].copy()
        example.update(size=10,allocated=4096,hardlink_key='1:2')
        another=dict(example,path='another')
        result=totals([example,another])
        self.assertEqual(result['working_bytes'],20)
        self.assertEqual(result['allocated_working_bytes'],4096)

    def test_large_inventory_page_is_bounded_and_sortable(self):
        from backend.server import Handler
        prototype=self.report['files'][0]
        self.service.report['files']=[dict(prototype,path=f'item-{i:06d}.txt',size=i) for i in range(20000)]
        page=Handler.file_page(self.service,{'offset':'19000','limit':'100','sort':'path','descending':'false'})
        self.assertEqual(page['total'],20000)
        self.assertEqual(len(page['files']),100)
        self.assertEqual(len(page['nodes']),100)
        self.assertEqual(page['node_count'],20000)
        self.assertEqual(page['files'][0]['path'],'item-019000.txt')
        self.assertGreater(page['omitted_node_bytes'],0)

    def test_staged_deletions_renames_unusual_paths_and_directories(self):
        command(self.root,'rm','--cached','staged.txt')
        command(self.root,'mv','copy-b.txt',"odd [1] & '+.txt")
        (self.root/'consumer.md').write_text('Directory consumer: "datasets/"\n',encoding='utf-8')
        r=scan(self.root,self.service.session['git'],threading.Event(),{})
        files={f['path']:f for f in r['files']}
        self.assertTrue(any(d['path']=='staged.txt' for d in r['existing_deletions']))
        self.assertTrue(files["odd [1] & '+.txt"]['staged'])
        self.assertTrue(any(ref['source']=='consumer.md' for ref in files['datasets/scores.csv']['references']))
        self.service.report=r
        self.service.override("odd [1] & '+.txt",'Needs review','Disposable renamed fixture')
        plan=self.plan(["odd [1] & '+.txt"])
        receipt=self.job('delete',{'plan':plan['id'],'confirmation':'DELETE'})['result']['data']
        self.assertEqual(receipt['results'][0]['result'],'deleted')

    def test_junction_boundary_on_windows(self):
        if os.name!='nt':
            self.skipTest('Windows junction test')
        import subprocess
        with tempfile.TemporaryDirectory(prefix='storage-atlas-junction-target-') as target:
            (Path(target)/'keep.txt').write_text('External disposable target')
            junction=self.root/'junction'
            made=subprocess.run(['cmd','/c','mklink','/J',str(junction),target],capture_output=True)
            if made.returncode:
                self.skipTest('Junction creation unavailable')
            self.assertTrue(reparse(junction.lstat()))
            with self.assertRaises(ValueError):
                safe_path(self.root,'junction/keep.txt')
            r=scan(self.root,self.service.session['git'],threading.Event(),{})
            self.assertTrue(any(b['path']=='junction' for b in r['boundaries']))
            self.assertFalse(any(f['path']=='junction/keep.txt' for f in r['files']))
            # Remove only this disposable link, never traverse/delete its target.
            self.assertEqual(junction.parent.resolve(),self.root)
            os.rmdir(junction)

    def test_cancellation_during_delete_finishes_receipt(self):
        plan=self.plan(['diagnostic.log','lessons/lesson.aux'])
        from backend.filesystem import delete_exact
        def cancel_after_first(root,path,expected,digest):
            result=delete_exact(root,path,expected,digest)
            for j in self.service.jobs.values():
                if j['kind']=='delete':
                    j['cancel'].set()
            return result
        with patch('backend.service.delete_exact',side_effect=cancel_after_first):
            receipt=self.job('delete',{'plan':plan['id'],'confirmation':'DELETE'})['result']['data']
        self.assertEqual([r['result'] for r in receipt['results']],['deleted','skipped'])
        self.assertIn('Cancelled',receipt['results'][1]['error'])

    def test_preserved_ignored_duplicate_changes_after_plan(self):
        for p in ('duplicate-a.log','duplicate-b.log'):
            (self.root/p).write_text('identical ignored content')
        self.service.report=scan(self.root,self.service.session['git'],threading.Event(),{})
        self.job('duplicates')
        plan=self.plan(['duplicate-a.log'])
        (self.root/'duplicate-b.log').write_text('changed ignored content')
        receipt=self.job('delete',{'plan':plan['id'],'confirmation':'DELETE'})['result']['data']
        self.assertEqual(receipt['results'][0]['result'],'skipped')
        self.assertTrue((self.root/'duplicate-a.log').exists())

    def test_receipt_survives_postscan_and_persistence_failures(self):
        plan=self.plan(['lessons/lesson.aux'])
        actual_scan=scan
        calls=[]
        def flaky_scan(*args,**kwargs):
            calls.append(1)
            if len(calls)>1:
                raise PermissionError('Fixture postscan denied')
            return actual_scan(*args,**kwargs)
        actual_save=reports.save
        def flaky_save(kind,value):
            if kind=='receipts':
                raise OSError('Fixture disk full')
            return actual_save(kind,value)
        with patch('backend.service.scan',side_effect=flaky_scan),patch('backend.reports.save',side_effect=flaky_save):
            receipt=self.job('delete',{'plan':plan['id'],'confirmation':'DELETE'})['result']['data']
        self.assertEqual(receipt['deleted_by_operation'],['lessons/lesson.aux'])
        self.assertIsNone(receipt['after']['total_bytes'])
        self.assertIn('postscan denied',receipt['post_scan_error'])
        self.assertIn('disk full',receipt['persistence_error'])


class HttpSecurityTests(unittest.TestCase):
    def setUp(self):
        self.server=Server(0,['https://trusted.example'])
        self.thread=threading.Thread(target=self.server.serve_forever,daemon=True)
        self.thread.start()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()

    def request(self,path,method='GET',headers=None,body=None):
        conn=http.client.HTTPConnection('127.0.0.1',self.server.server_port,timeout=5)
        conn.request(method,path,body,headers or {})
        response=conn.getresponse()
        result=(response.status,dict(response.getheaders()),response.read())
        conn.close()
        return result

    def test_host_origin_token_csrf_static_allowlist(self):
        self.assertEqual(self.request('/')[0],200)
        for path in ('/backend/server.py','/runtime/audits/x.json','/../../README.md','/launch.py'):
            self.assertEqual(self.request(path)[0],404)
        self.assertEqual(self.request('/api/info')[0],403)
        good={'X-Storage-Token':self.server.token}
        self.assertEqual(self.request('/api/info',headers=good)[0],200)
        self.assertEqual(self.request('/api/info',headers=dict(good,Origin='https://evil.example'))[0],403)
        self.assertEqual(self.request('/api/info',headers=dict(good,Host='evil.example'))[0],403)
        self.assertEqual(self.request('/api/bootstrap','POST',{'Origin':'https://trusted.example','Sec-Fetch-Site':'cross-site'})[0],403)
        self.assertEqual(self.request('/api/bootstrap','POST',{'Origin':self.server.local_origin,'Sec-Fetch-Site':'same-origin'})[0],200)
        self.assertEqual(self.request('/api/info?token=secret',headers=good)[0],403)
        status,headers,_=self.request('/api/info',headers=dict(good,Origin='https://trusted.example'))
        self.assertEqual(headers['Access-Control-Allow-Origin'],'https://trusted.example')
        self.assertNotIn('*',headers['Access-Control-Allow-Origin'])
        self.assertEqual(self.request('/api/select','POST',dict(good,**{'Content-Type':'text/plain'}),'{}')[0],400)


if __name__=='__main__':
    unittest.main(verbosity=2)
