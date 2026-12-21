#!/usr/bin/env python3
"""Export only individually reviewed files. No commits, remotes, pushes, or model calls."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = 'EXPORT-MANIFEST.json'
BLOCKED_TASKS = {f'C{i:02}' for i in range(1, 10)} | {'W17', 'I09'}
PUBLIC_REBUILDS = {
    'C10', 'C20', 'C31', 'V02', 'V03', 'V07', 'V15', 'V22',
    'R02', 'R04', 'R05', 'R07', 'F04', 'F28', 'W09', 'W13',
    'W19', 'W20', 'W21', 'I06', 'I10',
}
BLOCKED_PARTS = {'.git', 'node_modules', '__pycache__', '.venv', 'results', 'neon'}
BLOCKED_SUFFIXES = {'.pyc', '.cls', '.sty', '.ttf', '.otf', '.woff', '.woff2', '.pem', '.key', '.zip', '.tgz', '.gz'}
IGNORED_FILES = {'.DS_Store'}

class Blocked(ValueError):
    pass

def digest(blob):
    return hashlib.sha256(blob).hexdigest()

def ignored(path):
    return path.name in IGNORED_FILES or '__pycache__' in path.parts or path.suffix == '.pyc'

def safe_relative(name, task_ids):
    if not isinstance(name, str) or '\\' in name:
        raise Blocked('Manifest path must be a POSIX relative path')
    path = PurePosixPath(name)
    if path.is_absolute() or path.as_posix() != name or any(x in {'..', '.'} for x in path.parts):
        raise Blocked('Invalid manifest path: ' + name)
    if len(path.parts) < 3 or path.parts[0] != 'tasks':
        raise Blocked('Only task and shared-helper files may be imported: ' + name)
    if path.parts[1] not in task_ids | {'_shared'} or path.parts[1] in BLOCKED_TASKS:
        raise Blocked('Unapproved task path: ' + name)
    if any(x in BLOCKED_PARTS or x.startswith('.env') for x in path.parts) or path.suffix.lower() in BLOCKED_SUFFIXES:
        raise Blocked('Protected file type or directory: ' + name)
    return path

def no_symlinks(root, name):
    current = root
    for part in PurePosixPath(name).parts:
        current = current / part
        if current.is_symlink():
            raise Blocked('Symbolic link is not exportable: ' + name)
    return current

def validate_manifest(manifest):
    if manifest.get('schema') != 1 or not isinstance(manifest.get('tasks'), list) or not isinstance(manifest.get('files'), dict):
        raise Blocked('Unsupported allowlist format')
    ids = set()
    for task in manifest['tasks']:
        key = task.get('id', '')
        if not re.fullmatch(r'[CVRFWI]\d{2}', key) or key in ids or key in BLOCKED_TASKS:
            raise Blocked('Invalid or protected task ID: ' + key)
        if not isinstance(task.get('title'), str) or not task['title'] or task.get('level') not in {'easy', 'normal', 'hard'}:
            raise Blocked('Incomplete public task metadata: ' + key)
        origin = task.get('origin')
        if origin not in {'verbatim', 'modified'}:
            raise Blocked('Task origin must be verbatim or modified: ' + key)
        if key in PUBLIC_REBUILDS and origin != 'modified':
            raise Blocked('This ID accepts only an independently authored public variant: ' + key)
        ids.add(key)
    for name, approval in manifest['files'].items():
        safe_relative(name, ids)
        if not isinstance(approval, dict) or not re.fullmatch(r'[a-f0-9]{64}', approval.get('sha256', '')) or type(approval.get('executable')) is not bool:
            raise Blocked('Missing content or mode approval: ' + name)
    for key in ids:
        names = {p for p in manifest['files'] if p.startswith('tasks/' + key + '/')}
        required = {f'tasks/{key}/instruction.md', f'tasks/{key}/solution/apply.sh'}
        if not required <= names or not any(p.endswith(('/tests/check.py', '/tests/hidden.test.mjs')) for p in names):
            raise Blocked('Incomplete task bundle: ' + key)
    return ids

def read_json(path):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError) as error:
        raise Blocked('Cannot read ' + path.name + ': ' + str(error)) from error

def previous_inventory(target, ids):
    file = no_symlinks(target, INVENTORY)
    if not file.exists():
        return {}
    inventory = read_json(file)
    if inventory.get('schema') != 1 or not isinstance(inventory.get('files'), dict):
        raise Blocked('Invalid export inventory')
    old = inventory['files']
    # Revoked tasks are allowed here only to remove files listed in the old inventory.
    old_ids = ids | {PurePosixPath(p).parts[1] for p in old if len(PurePosixPath(p).parts) >= 3}
    for name, approval in old.items():
        safe_relative(name, old_ids)
        if not re.fullmatch(r'[a-f0-9]{64}', approval.get('sha256', '')) or type(approval.get('executable')) is not bool:
            raise Blocked('Invalid old inventory entry: ' + name)
    return old

def actual_files(root):
    if root.is_symlink():
        raise Blocked('Task directory is a symbolic link')
    if not root.is_dir():
        raise Blocked('Task directory is missing: ' + root.name)
    for folder, directories, files in os.walk(root, followlinks=False):
        base = Path(folder)
        for name in list(directories):
            path = base / name
            if path.is_symlink():
                raise Blocked('Symbolic link in task: ' + name)
            if name in {'__pycache__'}:
                directories.remove(name)
            elif name in BLOCKED_PARTS:
                raise Blocked('Unreviewed directory in task: ' + name)
        for name in files:
            path = base / name
            if not ignored(path):
                if path.is_symlink() or not path.is_file():
                    raise Blocked('Non-regular task file: ' + name)
                yield path

def make_plan(source, target, manifest):
    source = source.resolve(strict=True)
    target = target.resolve(strict=True)
    if source == target or source in target.parents or target in source.parents:
        raise Blocked('Source and destination must be separate, non-nested folders')
    ids = validate_manifest(manifest)
    approvals = manifest['files']
    old = previous_inventory(target, ids)
    payload = {}
    local_ids = {t['id'] for t in manifest['tasks'] if t['origin'] == 'modified'}
    for key in sorted(ids):
        owner = target if key in local_ids else source
        task_root = no_symlinks(owner, 'tasks/' + key)
        found = {p.relative_to(owner).as_posix() for p in actual_files(task_root)}
        expected = {p for p in approvals if p.startswith('tasks/' + key + '/')}
        if found != expected:
            raise Blocked('Unreviewed additions or missing files in ' + key + ': ' + ', '.join(sorted(found ^ expected)))
        config = task_root / 'task.json'
        if config.exists() and read_json(config).get('skills'):
            raise Blocked('External skill dependencies need a separate public version: ' + key)
    for name, approval in sorted(approvals.items()):
        local = PurePosixPath(name).parts[1] in local_ids
        path = no_symlinks(target if local else source, name)
        try:
            mode = path.stat().st_mode
            if not stat.S_ISREG(mode):
                raise Blocked('Approved input is not a regular file: ' + name)
            blob = path.read_bytes()
        except OSError as error:
            raise Blocked('Approved input unavailable: ' + name) from error
        if digest(blob) != approval['sha256'] or bool(mode & 0o111) != approval['executable']:
            raise Blocked(('Public variant' if local else 'Source content') + ' changed and needs review: ' + name)
        payload[name] = blob
    # Detect unreviewed destination files, including files inside removed task folders.
    tasks = no_symlinks(target, 'tasks')
    if tasks.exists():
        for folder in tasks.iterdir():
            if folder.name != '_shared' and not re.fullmatch(r'[A-Z]\d{2}', folder.name):
                raise Blocked('Unexpected folder in exported tasks: ' + folder.name)
            for path in actual_files(folder):
                name = path.relative_to(target).as_posix()
                if name not in approvals and name not in old:
                    raise Blocked('Unmanaged destination file: ' + name)
    writes, deletes = [], []
    for name in sorted(set(old) | set(approvals)):
        path = no_symlinks(target, name)
        if path.exists():
            if not path.is_file():
                raise Blocked('Destination is not a regular file: ' + name)
            blob = path.read_bytes()
            current = {'sha256': digest(blob), 'executable': bool(path.stat().st_mode & 0o111)}
            expected_old = old.get(name)
            if current != approvals.get(name) and current != expected_old:
                raise Blocked('Destination has local edits; preserve or resolve them first: ' + name)
        else:
            current = None
        if name in approvals:
            if current != approvals[name]:
                writes.append(name)
        elif current is not None:
            deletes.append(name)
    inventory = {'schema': 1, 'files': approvals}
    return payload, writes, deletes, inventory

def sync(source, target, manifest, apply=False):
    payload, writes, deletes, inventory = make_plan(Path(source), Path(target), manifest)
    desired = (json.dumps(inventory, indent=2, sort_keys=True) + '\n').encode()
    inventory_file = Path(target) / INVENTORY
    inventory_changed = not inventory_file.exists() or inventory_file.read_bytes() != desired
    if apply:
        # All source bytes were validated and captured before touching the destination.
        for name in writes:
            path = no_symlinks(Path(target), name)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(payload[name])
            path.chmod(0o755 if manifest['files'][name]['executable'] else 0o644)
        for name in deletes:
            path = no_symlinks(Path(target), name)
            path.unlink()
            parent = path.parent
            while parent != Path(target) / 'tasks' and parent != Path(target):
                try:
                    parent.rmdir()
                except OSError:
                    break
                parent = parent.parent
        if inventory_changed:
            inventory_file.write_bytes(desired)
    return {'writes': writes, 'deletes': deletes, 'inventory_changed': inventory_changed}

def configured_source(root):
    value = os.environ.get('PRIVATE_BENCHMARK_SOURCE', '').strip()
    env_file = no_symlinks(root, '.env')
    if not value and env_file.exists():
        for line in env_file.read_text().splitlines():
            key, separator, candidate = line.partition('=')
            if separator and key.strip() == 'PRIVATE_BENCHMARK_SOURCE':
                value = candidate.strip().strip('\"\'')
    if value:
        return Path(value).expanduser()
    result = subprocess.run(['git', '-C', str(root), 'config', '--local', '--get', 'benchmark.privateSource'], capture_output=True, text=True)
    if result.returncode or not result.stdout.strip():
        raise Blocked('Supply --source /path/to/private-benchmark or configure benchmark.privateSource locally')
    return Path(result.stdout.strip())

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--apply', action='store_true', help='Apply an entirely validated export; default is preview')
    mode.add_argument('--check', action='store_true', help='Exit 1 if an approved export is out of date, 2 if blocked')
    parser.add_argument('--watch', type=float, metavar='SECONDS', help='Repeat an applied sync; stops on unreviewed changes')
    args = parser.parse_args(argv)
    if args.watch is not None and (not args.apply or args.watch < 1):
        parser.error('--watch requires --apply and an interval of at least one second')
    try:
        source = args.source if args.source is not None else configured_source(ROOT)
        while True:
            manifest = read_json(ROOT / 'allowlist.json')
            result = sync(source, ROOT, manifest, args.apply)
            changed = bool(result['writes'] or result['deletes'] or result['inventory_changed'])
            print(json.dumps({'applied': args.apply, **result}), flush=True)
            if args.watch is None:
                return 1 if args.check and changed else 0
            time.sleep(args.watch)
    except (Blocked, OSError) as error:
        print('BLOCKED: ' + str(error), file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        return 130

if __name__ == '__main__':
    raise SystemExit(main())
