"""Drive the public CLI in a fresh private directory using only synthetic inputs."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
import uuid
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class Workflow(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.archive = self.root / 'private'
        self.env = dict(os.environ, AI_TOOLKIT_ARCHIVE=str(self.archive), PYTHONUTF8='1')

    def cli(self, *args, success=True):
        result = subprocess.run([sys.executable, str(ROOT/'tools/toolkit.py'), *map(str,args)],
                                capture_output=True, env=self.env, encoding='utf8')
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result.stdout.strip()

    def package(self, **updates):
        inbox = self.archive / 'inbox'
        inbox.mkdir(parents=True,exist_ok=True)
        doc = dict(schema=1,task_id=str(uuid.uuid4()),request='保留原意',files=[
            dict(name='原文.txt',role='input'),dict(name='成果.txt',role='output')])
        doc.update(updates)
        with zipfile.ZipFile(inbox/'web.zip','w') as z:
            z.writestr('manifest.json', json.dumps(doc))
            z.writestr('原文.txt','输入')
            z.writestr('成果.txt','输出')
        return doc['task_id']

    def test_web_feedback_and_conflict(self):
        task=self.package()
        self.assertIn('imported',self.cli('import'))
        self.assertIn('duplicate',self.cli('import'))
        self.cli('feedback',task,'修订时保留引文')
        self.assertIn('修订时保留引文',self.cli('search','引文'))
        self.package(task_id=task,request='改写')
        self.cli('import',success=False)
        self.cli('check')

    def test_missing_input(self):
        self.package(files=[dict(name='成果.txt',role='output')])
        self.cli('import',success=False)
        self.assertFalse((self.archive/'tasks').exists())

    def test_unsafe_archive(self):
        self.package()
        with zipfile.ZipFile(self.archive/'inbox/web.zip','a') as z:
            z.writestr('../out','bad')
        self.cli('import',success=False)
        self.assertFalse((self.archive/'tasks').exists())

    def test_local_revisions_and_failure(self):
        inp=self.root/'source.txt'
        inp.write_text('before',encoding='utf8')
        task=self.cli('begin','--platform','Codex','--tool','test','--request','retain input','--input',inp)
        inp.write_text('after',encoding='utf8')
        self.cli('run',task,'--',sys.executable,'-c','raise SystemExit(7)',success=False)
        out=self.root/'result.txt'
        for value in ('one','two'):
            out.write_text(value)
            self.cli('finish',task,'--output',out,'--acceptance','待复核')
        self.assertEqual(len(list((self.archive/'tasks').glob('*.json'))),2)
        objects=[p.read_bytes() for p in (self.archive/'objects').iterdir()]
        self.assertIn(b'before',objects)
        self.assertNotIn(b'after',objects)
        self.cli('check')
        next((self.archive/'objects').iterdir()).unlink()
        self.cli('check',success=False)

if __name__=='__main__':
    unittest.main()

