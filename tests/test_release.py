import ast
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('release_check', Path(__file__).resolve().parents[1] / 'scripts/check_release.py')
release = importlib.util.module_from_spec(spec)
spec.loader.exec_module(release)

class PublicationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in release.PUBLIC_FILES:
            p = self.root / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text('{}\n' if name.endswith('.json') else '# release fixture\n')
        self.put('tasks/F09/instruction.md', 'Use fictional data.\n')
        self.put('tasks/F09/solution/apply.sh', 'true\n')
        self.put('tasks/F09/tests/check.py', "from bench import *\ncheck('core',100,'Output exists',lambda:True)\n")
        self.refresh()

    def put(self, name, text):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        return p

    def refresh(self):
        files = {p.relative_to(self.root).as_posix(): {'sha256': hashlib.sha256(p.read_bytes()).hexdigest(), 'executable': bool(p.stat().st_mode & 0o111)} for p in (self.root / 'tasks').rglob('*') if p.is_file()}
        m = {'schema':1, 'tasks':[{'id':'F09','title':'Synthetic exercise','level':'normal','origin':'modified'}], 'files': files}
        self.put('allowlist.json', json.dumps(m))
        self.put('EXPORT-MANIFEST.json', json.dumps({'schema':1,'files':files}))

    def errors(self, patterns=()):
        return release.inspect(self.root, patterns)[0]

    def test_complete_release_passes_without_a_private_source(self):
        self.assertEqual(self.errors(), [])

    def test_private_pattern_reports_only_path_not_match(self):
        self.put('README.md', 'Unpublishable Name')
        errors = self.errors(['Unpublishable Name'])
        self.assertTrue(any('README.md' in e for e in errors))
        self.assertFalse(any('Unpublishable Name' in e for e in errors))

    def test_staged_env_is_rejected_even_when_ignored(self):
        subprocess.run(['git','init','-q',str(self.root)],check=True)
        self.put('.gitignore','.env\n')
        self.put('.env','LOCAL_ONLY=value\n')
        subprocess.run(['git','-C',str(self.root),'add','-f','.env'],check=True)
        self.assertTrue(any('Unapproved publication path: .env' == e for e in self.errors()))

    def test_unapproved_task_is_detected_even_if_git_ignores_it(self):
        self.put('tasks/W09/private.md','never release\n')
        self.assertTrue(any('filesystem differs' in e for e in self.errors()))

    def test_changed_approved_bytes_are_rejected(self):
        self.put('tasks/F09/instruction.md','Unreviewed revision\n')
        self.assertTrue(any('Unreviewed content' in e for e in self.errors()))

    def test_external_skill_or_missing_rubric_reference_is_rejected(self):
        self.put('tasks/F09/task.json','{"skills":["nonpublic"]}')
        self.put('tasks/F09/tests/judge.json','[{"points":0,"needs":"missing.txt"}]')
        self.refresh()
        errors = self.errors()
        self.assertTrue(any('skill dependency' in e for e in errors))
        self.assertTrue(any('rubric dependency' in e for e in errors))

    def test_symbolic_scoring_loops_respect_conditions(self):
        tree = ast.parse("E={'a':(1,None),'b':(2,3)}\nfor k,v in E.items():\n for i in range(2):\n  if v[i] is not None: check('extra',10,k,lambda:True)\n")
        self.assertEqual(release.static_points(tree),30)

    def test_wrong_score_budget_is_rejected(self):
        self.put('tasks/F09/tests/check.py',"check('core',99,'Output',lambda:True)\n")
        self.refresh()
        self.assertTrue(any('not 100' in e for e in self.errors()))

    def test_symlink_cannot_substitute_for_approved_file(self):
        p = self.root / 'tasks/F09/instruction.md'
        p.unlink()
        p.symlink_to(self.root/'README.md')
        with self.assertRaises(release.export.Blocked):
            self.errors()
