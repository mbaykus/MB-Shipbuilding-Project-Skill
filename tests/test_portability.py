"""Offline conformance tests. These do not invoke hosted AI services."""
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from tools.build_universal import ROOT, SKILL, build, quick


class Portability(unittest.TestCase):
    def test_shared_routes(self):
        core=(SKILL/'SKILL.md').read_text(encoding='utf8').split('---\n',2)[2]
        universal=build()
        self.assertIn(core.strip(),universal)
        for ref in set(re.findall(r'\((references/[^)# ]+\.md)\)',core)):
            self.assertIn('=== '+ref+' ===',universal)
            self.assertTrue((SKILL/ref).is_file())
        for name in ('AGENTS.md','GEMINI.md','CLAUDE.md','.github/copilot-instructions.md'):
            self.assertIn('skills/mb-shipbuilding-project-skill/SKILL.md',
                          (ROOT/name).read_text(encoding='utf8'))

    def test_task_index(self):
        core=(SKILL/'SKILL.md').read_text(encoding='utf8').split('---\n',2)[2]
        guide=(ROOT/'docs/USER-GUIDE.md').read_text(encoding='utf8')
        index=guide.split('<a id="task-index"></a>')[1].split('## Commands')[0]
        heads=lambda t:set(re.findall(r'\bmb ([a-z][a-z-]*)',t))
        self.assertEqual(heads(core)-heads(index),set())
        for short in ('mb today','mb weekly','mb resume','mb help'):
            self.assertIn(short,quick())
            self.assertIn(short,core)

    def test_fresh_cli(self):
        def run(tool,*args):
            return subprocess.run([sys.executable,str(ROOT/'tools'/tool),*args],
                                   capture_output=True,encoding='utf8',cwd=folder,timeout=30)
        with TemporaryDirectory(prefix='Örnek tekne ') as folder:
            dest=Path(folder)/'NB-DEMO'
            demo=run('demo.py','--save',str(dest))
            self.assertEqual(demo.returncode,0,demo.stderr)
            before={p:p.read_bytes() for p in dest.glob('*.md')}
            for mode,scope,expected in [('spaces','TK-01','NCR-0001'),('handover','SW-01','TR-0003')]:
                task=run('completion.py',mode,str(dest),'NB-DEMO','2028-03-02',scope)
                self.assertEqual(task.returncode,0,task.stderr)
                self.assertIn(expected,json.loads(task.stdout)['reviews'][0]['attention_ids'])
                self.assertNotEqual(run('completion.py',mode,str(dest),'OTHER','2028-03-02',scope).returncode,0)
            self.assertEqual(before,{p:p.read_bytes() for p in dest.glob('*.md')})

    def test_quick_and_full_scope(self):
        for text in [quick(),build()]:
            for phrase in ('HP','mb resume','mb weekly','mb today','Other / Your note'):
                self.assertIn(phrase,text)
        self.assertNotIn('=== templates/',quick())

    def test_private_files_at_any_hull_depth(self):
        import shutil
        if not shutil.which('git'):
            self.skipTest('Git unavailable')
        with TemporaryDirectory() as folder:
            root=Path(folder)
            shutil.copyfile(ROOT/'.gitignore',root/'.gitignore')
            subprocess.run(['git','init','-q'],cwd=root,check=True)
            private=['private/a.pdf','evidence/b.pdf','Delivery-Package/GA.pdf',
                     'Master-Document-Register.xlsx','plan.json','MB-setup.json',
                     'MB-Form.xlsx','NB-105.xlsx','nb-tracker/00.md','MB-custom.json',
                     '02-Engineering/GA.pdf','WBS.json','Reuse.json']
            public=['templates/intake/MB-Form.xlsx','templates/nb-tracker/00-project-charter.md',
                    'templates/project-structure/Master-Document-Register.xlsx',
                    'templates/wbs/MB-WBS.xlsx','templates/selection/Example-Questions.json']
            cases=[prefix+name for prefix in ('','yard/NB-105/') for name in private]
            result=subprocess.run(['git','check-ignore','--no-index','--stdin'],cwd=root,
                input='\n'.join(cases+public)+'\n',capture_output=True,text=True,check=True)
            self.assertEqual(set(result.stdout.splitlines()),set(cases))

    def test_bilingual_pilot(self):
        import csv
        from zipfile import ZipFile
        from tools import pilot
        with TemporaryDirectory() as folder:
            target=Path(folder)/'MB-Pilot.zip'
            pilot.build(target)
            self.assertRaises(FileExistsError,pilot.build,target)
            with ZipFile(target) as z:
                self.assertIsNone(z.testzip())
                for guide in ('MB-Universal.txt','MB-Quick.txt'):
                    self.assertEqual(z.read(guide),(ROOT/guide).read_bytes())
                data=z.read('NB-DEMO.md').decode()
                self.assertEqual(data.count('# DEMO · Fictional'),14)
                for key in ['TR-0003','NCR-0001','ITP-0001','COT-0001']:
                    self.assertIn(key,data)
                rows=list(csv.DictReader(z.read('results.csv').decode().splitlines()))
                self.assertEqual(len(rows),14)
                for row in rows:
                    self.assertEqual(row['Outcome'],'UNTESTED')
                    self.assertIn(b'NB-DEMO',z.read(row['Language']+'/'+row['Case']+'.txt'))
