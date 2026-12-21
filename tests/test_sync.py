import copy
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('public_sync', Path(__file__).resolve().parents[1] / 'scripts/sync.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class ExportFixture(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.source = self.base / 'private'
        self.target = self.base / 'public'
        self.source.mkdir()
        self.target.mkdir()
        self.put(self.target, 'README.md', 'Public README stays owned here.\n')
        self.put(self.source, 'README.md', 'Private identifying README.\n')
        for path, data in {
            'tasks/F09/instruction.md': 'Do the fictional calculation.\n',
            'tasks/F09/tests/check.py': 'print("fixture")\n',
            'tasks/F09/solution/apply.sh': '#!/bin/sh\ntrue\n',
            'tasks/_shared/bench.py': '# public helper\n',
            'tasks/C01/instruction.md': 'Excluded private implementation\n',
            'results/transcript.txt': 'Private transcript\n',
        }.items():
            self.put(self.source, path, data)
        self.manifest = {
            'schema': 1,
            'tasks': [{'id': 'F09', 'title': 'Fictional calculation', 'level': 'normal', 'origin': 'verbatim'}],
            'files': {path: self.approval(path) for path in [
                'tasks/F09/instruction.md', 'tasks/F09/tests/check.py',
                'tasks/F09/solution/apply.sh', 'tasks/_shared/bench.py'
            ]},
        }

    def put(self, root, name, data):
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data)
        return path

    def approval(self, name):
        path = self.source / name
        return {'sha256': module.digest(path.read_bytes()), 'executable': bool(path.stat().st_mode & 0o111)}

    def run_sync(self, manifest=None, apply=True):
        return module.sync(self.source, self.target, manifest or self.manifest, apply)

class ExportTests(ExportFixture):
    def test_only_approved_files_are_copied_and_second_sync_is_idle(self):
        before = {p.relative_to(self.source): p.read_bytes() for p in self.source.rglob('*') if p.is_file()}
        self.run_sync()
        self.assertEqual((self.target / 'README.md').read_text(), 'Public README stays owned here.\n')
        self.assertFalse((self.target / 'tasks/C01').exists())
        self.assertFalse((self.target / 'results').exists())
        self.assertFalse((self.target / '.git').exists())
        self.assertEqual(before, {p.relative_to(self.source): p.read_bytes() for p in self.source.rglob('*') if p.is_file()})
        self.assertEqual(self.run_sync(), {'writes': [], 'deletes': [], 'inventory_changed': False})

    def test_preview_makes_no_changes(self):
        plan = self.run_sync(apply=False)
        self.assertTrue(plan['writes'])
        self.assertFalse((self.target / 'tasks').exists())
        self.assertFalse((self.target / module.INVENTORY).exists())

    def test_changed_source_blocks_the_entire_export(self):
        self.put(self.source, 'tasks/F09/tests/check.py', 'unreviewed content')
        with self.assertRaises(module.Blocked):
            self.run_sync()
        self.assertFalse((self.target / 'tasks').exists())

    def test_new_source_file_blocks_and_unapproved_task_is_not_copied(self):
        self.put(self.source, 'tasks/F09/new-private.txt', 'not approved')
        with self.assertRaises(module.Blocked):
            self.run_sync()
        self.assertFalse((self.target / 'tasks').exists())

    def test_explicitly_reviewed_update_is_applied(self):
        self.run_sync()
        name = 'tasks/F09/instruction.md'
        self.put(self.source, name, 'Reviewed revision.\n')
        self.manifest['files'][name] = self.approval(name)
        self.run_sync()
        self.assertEqual((self.target / name).read_text(), 'Reviewed revision.\n')

    def test_revocation_removes_only_previously_managed_files(self):
        self.run_sync()
        manifest = copy.deepcopy(self.manifest)
        manifest['tasks'] = []
        manifest['files'] = {k: v for k, v in manifest['files'].items() if '/_shared/' in k}
        self.run_sync(manifest)
        self.assertFalse((self.target / 'tasks/F09').exists())
        self.assertTrue((self.target / 'tasks/_shared/bench.py').exists())
        self.assertTrue((self.target / 'README.md').exists())

    def test_revocation_preserves_manual_changes_by_blocking(self):
        self.run_sync()
        self.put(self.target, 'tasks/F09/instruction.md', 'Manual edit to preserve.')
        manifest = copy.deepcopy(self.manifest)
        manifest['tasks'] = []
        manifest['files'] = {k: v for k, v in manifest['files'].items() if '/_shared/' in k}
        with self.assertRaises(module.Blocked):
            self.run_sync(manifest)
        self.assertTrue((self.target / 'tasks/F09/instruction.md').exists())

    def test_source_file_and_parent_symlinks_are_blocked(self):
        name = 'tasks/F09/instruction.md'
        p = self.source / name
        p.unlink()
        p.symlink_to(self.source / 'README.md')
        with self.assertRaises(module.Blocked):
            self.run_sync()
        p.unlink()
        self.put(self.source, name, 'Do the fictional calculation.\n')
        target = self.source / 'tasks/F09/tests'
        target.rename(self.source / 'saved-tests')
        target.symlink_to(self.source / 'saved-tests', target_is_directory=True)
        with self.assertRaises(module.Blocked):
            self.run_sync()

    def test_destination_symlink_cannot_escape(self):
        outside = self.base / 'outside'
        outside.mkdir()
        (self.target / 'tasks').symlink_to(outside, target_is_directory=True)
        with self.assertRaises(module.Blocked):
            self.run_sync()
        self.assertEqual(list(outside.iterdir()), [])

    def test_protected_paths_and_task_ids_cannot_be_allowlisted(self):
        for name in ['README.md', '../escape', '/absolute', 'tasks/F09/../../escape', 'tasks/F09/.git/config', 'tasks/F09/.env', 'tasks/F09/fonts/font.ttf', 'tasks/F09/template.cls', 'tasks/C01/instruction.md']:
            manifest = copy.deepcopy(self.manifest)
            manifest['files'][name] = {'sha256': '0' * 64, 'executable': False}
            with self.assertRaises(module.Blocked, msg=name):
                self.run_sync(manifest)
        manifest = copy.deepcopy(self.manifest)
        manifest['tasks'].append({'id': 'C01', 'title': 'Never export', 'level': 'normal', 'origin': 'verbatim'})
        with self.assertRaises(module.Blocked):
            self.run_sync(manifest)

    def test_external_skill_dependency_blocks_export(self):
        name = 'tasks/F09/task.json'
        self.put(self.source, name, json.dumps({'skills': ['private-style']}))
        self.manifest['files'][name] = self.approval(name)
        with self.assertRaises(module.Blocked):
            self.run_sync()

    def test_missing_source_and_unexpected_destination_are_blocked(self):
        self.run_sync()
        self.put(self.target, 'tasks/_shared/unreviewed.txt', 'not approved')
        with self.assertRaises(module.Blocked):
            self.run_sync()
        (self.target / 'tasks/_shared/unreviewed.txt').unlink()
        (self.source / 'tasks/F09/tests/check.py').unlink()
        with self.assertRaises(module.Blocked):
            self.run_sync()

    def test_executable_mode_requires_review(self):
        name = 'tasks/F09/solution/apply.sh'
        (self.source / name).chmod(0o755)
        with self.assertRaises(module.Blocked):
            self.run_sync()
        self.manifest['files'][name] = self.approval(name)
        self.run_sync()
        self.assertTrue((self.target / name).stat().st_mode & 0o111)

    def test_cache_artifacts_are_ignored_and_not_exported(self):
        self.put(self.source, 'tasks/F09/.DS_Store', 'metadata')
        self.put(self.source, 'tasks/F09/__pycache__/check.pyc', 'cache')
        self.run_sync()
        self.assertFalse((self.target / 'tasks/F09/.DS_Store').exists())
        self.assertFalse((self.target / 'tasks/F09/__pycache__').exists())

    def test_source_and_destination_cannot_overlap(self):
        with self.assertRaises(module.Blocked):
            module.sync(self.source, self.source, self.manifest)
        nested = self.source / 'nested'
        nested.mkdir()
        with self.assertRaises(module.Blocked):
            module.sync(self.source, nested, self.manifest)

class PublicVariantTests(ExportFixture):
    # Verify the additional public-ownership mode without repeating base cases.
    def make_variant(self):
        self.manifest['tasks'][0]['origin'] = 'modified'
        for name in self.manifest['files']:
            if '/F09/' in name:
                self.put(self.target, name, (self.source / name).read_text())
        name = 'tasks/F09/instruction.md'
        self.put(self.target, name, 'Independent public instructions.\n')
        self.manifest['files'][name] = {'sha256': module.digest((self.target / name).read_bytes()), 'executable': False}

    def test_variant_does_not_read_or_restore_private_counterpart(self):
        self.make_variant()
        import shutil
        shutil.rmtree(self.source / 'tasks/F09')
        self.run_sync()
        self.assertEqual((self.target / 'tasks/F09/instruction.md').read_text(), 'Independent public instructions.\n')
        self.assertFalse(self.run_sync()['writes'])

    def test_unreviewed_variant_change_blocks_all_writes(self):
        self.make_variant()
        self.put(self.target, 'tasks/F09/instruction.md', 'Unreviewed public change')
        with self.assertRaises(module.Blocked):
            self.run_sync()
        self.assertFalse((self.target / 'tasks/_shared/bench.py').exists())

    def test_missing_variant_file_blocks_instead_of_importing_private(self):
        self.make_variant()
        (self.target / 'tasks/F09/instruction.md').unlink()
        with self.assertRaises(module.Blocked):
            self.run_sync()
        self.assertFalse((self.target / 'tasks/F09/instruction.md').exists())

    def test_modified_bundle_cannot_keep_external_skill_dependency(self):
        self.make_variant()
        name = 'tasks/F09/task.json'
        p = self.put(self.target, name, '{"skills":["nonpublic"]}')
        self.manifest['files'][name] = {'sha256': module.digest(p.read_bytes()), 'executable': False}
        with self.assertRaises(module.Blocked):
            self.run_sync()

    def test_all_explicit_holds_cannot_be_approved(self):
        for key in module.BLOCKED_TASKS:
            manifest = copy.deepcopy(self.manifest)
            manifest['tasks'][0]['id'] = key
            with self.assertRaises(module.Blocked):
                self.run_sync(manifest)

    def test_public_rebuild_ids_cannot_import_the_private_original(self):
        for key in module.PUBLIC_REBUILDS:
            manifest = copy.deepcopy(self.manifest)
            task = manifest['tasks'][0]
            task['id'] = key
            task['origin'] = 'verbatim'
            with self.assertRaisesRegex(module.Blocked, 'independently authored public variant'):
                module.validate_manifest(manifest)

        self.make_variant()
        task = self.manifest['tasks'][0]
        task['id'] = 'W09'
        (self.target / 'tasks/F09').rename(self.target / 'tasks/W09')
        self.manifest['files'] = {name.replace('tasks/F09/', 'tasks/W09/'): approval
                                  for name, approval in self.manifest['files'].items()}
        self.put(self.source, 'tasks/W09/instruction.md', 'Private text must not be copied.')
        self.run_sync()
        self.assertEqual((self.target / 'tasks/W09/instruction.md').read_text(),
                         'Independent public instructions.\n')

    def test_env_is_data_and_does_not_execute_expansions(self):
        from unittest.mock import patch
        marker = self.base / 'must-not-exist'
        raw = '$(touch ' + str(marker) + ')'
        self.put(self.target, '.env', 'PRIVATE_BENCHMARK_SOURCE=' + raw + '\n')
        with patch.dict('os.environ', {}, clear=True):
            self.assertEqual(str(module.configured_source(self.target)), raw)
        self.assertFalse(marker.exists())

if __name__ == '__main__':
    unittest.main()
