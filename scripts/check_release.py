#!/usr/bin/env python3
"""Check the public release surface without running tasks, containers or models."""
import argparse
import ast
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('release_sync', ROOT / 'scripts/sync.py')
export = importlib.util.module_from_spec(spec)
spec.loader.exec_module(export)
PUBLIC_FILES = {
    '.gitignore', '.env.example', 'README.md', 'FORK.md', 'TASKS.md', 'PROVENANCE.md',
    'LICENSE', 'allowlist.json', 'EXPORT-MANIFEST.json',
    'scripts/sync.py', 'scripts/list_tasks.py', 'scripts/verify.sh',
    'scripts/check_release.py', 'scripts/runtime/Dockerfile',
    'tests/test_sync.py', 'tests/test_release.py',
}
SENSITIVE = [
    re.compile(r'/(?:Users|home)/[^/\s\"\']+/', re.I),
    re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----'),
    re.compile(r'\b(?:ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|AKIA[A-Z0-9]{16})\b'),
]
# Standard fictional task runtime roots are not personal home paths.
SYNTHETIC_HOME = '/home/user/'
REVIEWED_SYNTHETIC_PATH = 'tasks/C17/environment/files/src/watcher.js'


def publication_files(root):
    """Use Git's staged and untracked publication candidates; never stage files."""
    if (root / '.git').exists():
        result = subprocess.run(['git', '-C', str(root), 'ls-files', '-z', '--cached', '--others', '--exclude-standard'], capture_output=True, check=True)
        return set(filter(None, result.stdout.decode().split('\0')))
    return {p.relative_to(root).as_posix() for p in root.rglob('*')
            if p.is_file() and not p.is_relative_to(root / '.private')
            and p.name != '.env' and '__pycache__' not in p.parts}


def static_points(tree, overrides=None):
    """Read scoring declarations using a small AST interpreter; execute no task code."""
    env = dict(overrides or {})
    def value(n):
        if isinstance(n, ast.Name):
            return env[n.id]
        if isinstance(n, ast.Constant):
            return n.value
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            return -value(n.operand)
        if isinstance(n, ast.Compare) and len(n.ops) == 1:
            left, right = value(n.left), value(n.comparators[0])
            if isinstance(n.ops[0], ast.IsNot):
                return left is not right
            if isinstance(n.ops[0], ast.Is):
                return left is right
            if isinstance(n.ops[0], ast.NotEq):
                return left != right
            if isinstance(n.ops[0], ast.Eq):
                return left == right
        if isinstance(n, (ast.List, ast.Tuple, ast.Set)):
            return [value(x) for x in n.elts]
        if isinstance(n, ast.Dict):
            return {value(k): value(v) for k, v in zip(n.keys, n.values)}
        if isinstance(n, ast.Subscript):
            return value(n.value)[value(n.slice)]
        if isinstance(n, ast.Slice):
            return slice(value(n.lower) if n.lower else None, value(n.upper) if n.upper else None, value(n.step) if n.step else None)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in ('items', 'keys', 'values'):
            return getattr(value(n.func.value), n.func.attr)()
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
            functions = {'range': range, 'enumerate': enumerate, 'zip': zip, 'len': len, 'list': list, 'dict': dict}
            if n.func.id in functions:
                return functions[n.func.id](*[value(a) for a in n.args], **{k.arg: value(k.value) for k in n.keywords})
        raise ValueError('Scoring expression needs static review')
    def bind(target, item):
        if isinstance(target, ast.Name):
            env[target.id] = item
        else:
            for name, val in zip(target.elts, item):
                bind(name, val)
    def contains_check(node):
        return any(isinstance(c, ast.Call) and isinstance(c.func, ast.Name) and c.func.id == 'check' for c in ast.walk(node))
    def block(body):
        total = 0
        for node in body:
            if isinstance(node, ast.Assign):
                try:
                    item = value(node.value)
                    for target in node.targets:
                        if not (isinstance(target, ast.Name) and target.id in (overrides or {})):
                            bind(target, item)
                except (KeyError, ValueError, TypeError):
                    pass
            elif isinstance(node, ast.For) and contains_check(node):
                for item in value(node.iter):
                    bind(node.target, item)
                    total += block(node.body)
            elif isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
                call = node.value
                if isinstance(call.func, ast.Name) and call.func.id == 'check':
                    total += value(call.args[1])
            elif isinstance(node, ast.If) and contains_check(node):
                total += block(node.body if value(node.test) else node.orelse)
        return total
    return block(tree.body)


def inspect(root, extra_patterns=()):
    root = Path(root)
    manifest = json.loads((root / 'allowlist.json').read_text())
    ids = export.validate_manifest(manifest)
    expected = PUBLIC_FILES | set(manifest['files'])
    errors = []
    candidates = publication_files(root)
    for name in sorted(candidates - expected):
        errors.append('Unapproved publication path: ' + name)
    for name in sorted(expected - candidates):
        errors.append('Approved release file missing or ignored: ' + name)
    patterns = SENSITIVE + [re.compile(x, re.I) for x in extra_patterns]
    for name in sorted(candidates & expected):
        p = export.no_symlinks(root, name)
        blob = p.read_bytes()
        if name in manifest['files']:
            approval = {'sha256': hashlib.sha256(blob).hexdigest(), 'executable': bool(p.stat().st_mode & 0o111)}
            if approval != manifest['files'][name]:
                errors.append('Unreviewed content or mode: ' + name)
        if name.endswith(('.py', '.json')):
            try:
                ast.parse(blob, filename=name) if name.endswith('.py') else json.loads(blob)
            except (ValueError, SyntaxError):
                errors.append('Invalid syntax: ' + name)
        try:
            content = blob.decode('utf-8').replace(SYNTHETIC_HOME, '/exercise-home/')
            if name == REVIEWED_SYNTHETIC_PATH:
                content = content.replace('/home/' + 'me/.cache/indexer', '/exercise-cache/indexer')
        except UnicodeError:
            continue
        if any(pattern.search(content) for pattern in patterns):
            errors.append('Sensitive-content pattern: ' + name)
    actual = {p.relative_to(root).as_posix() for p in (root / 'tasks').rglob('*')
              if p.is_file() and not export.ignored(p)}
    if actual != set(manifest['files']):
        errors.append('Task filesystem differs from the approved inventory')
    inventory = json.loads((root / export.INVENTORY).read_text())
    if inventory != {'schema': 1, 'files': manifest['files']}:
        errors.append('Export inventory differs from the allowlist')
    for task in manifest['tasks']:
        tid = task['id']
        d = root / 'tasks' / tid
        runtime = d / 'environment' / 'runtime'
        if runtime.exists() and runtime.read_text() not in {'r\n', 'tex\n'}:
            errors.append('Unsupported verification runtime: ' + tid)
        config = d / 'task.json'
        if config.exists() and json.loads(config.read_text()).get('skills'):
            errors.append('External skill dependency: ' + tid)
        judge = d / 'tests/judge.json'
        questions = json.loads(judge.read_text()) if judge.exists() else []
        for q in questions:
            dependency = q.get('needs')
            if dependency and (Path(dependency).is_absolute() or '..' in Path(dependency).parts or not (d / 'tests' / dependency).is_file()):
                errors.append('Invalid rubric dependency: ' + tid)
        try:
            check = d / 'tests/check.py'
            if check.exists():
                overrides = {'E': json.loads((d / 'environment/files/events.json').read_text())} if tid == 'F15' else {}
                # Helper modules may contain static scoring constants.
                helper_body = []
                for helper in sorted((d / 'tests').glob('*.py')):
                    if helper != check:
                        helper_body.extend(ast.parse(helper.read_text()).body)
                tree = ast.parse(check.read_text())
                tree.body = helper_body + tree.body
                points = static_points(tree, overrides)
            else:
                points = sum(map(int, re.findall(r'(?:core|keep|extra|deal):(\d+) ', (d / 'tests/hidden.test.mjs').read_text())))
            if points + sum(q['points'] for q in questions) != 100:
                errors.append('Scoring budget is not 100: ' + tid)
        except (KeyError, ValueError, TypeError, OSError):
            errors.append('Scoring budget needs static review: ' + tid)
    return errors, len(ids), len(candidates)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--policy', type=Path, help='Ignored local JSON with a patterns array; never prints matches')
    args = parser.parse_args()
    policy = args.policy or os.environ.get('PRIVATE_RELEASE_POLICY')
    if not policy and (ROOT / '.env').exists():
        for line in (ROOT / '.env').read_text().splitlines():
            key, separator, val = line.partition('=')
            if separator and key.strip() == 'PRIVATE_RELEASE_POLICY':
                policy = val.strip().strip('\"\'') or None
    try:
        patterns = json.loads((ROOT / policy).read_text())['patterns'] if policy else []
        errors, count, files = inspect(ROOT, patterns)
        for error in errors:
            print('BLOCKED: ' + error)
        if errors:
            return 1
        print(f'PASS: {count} tasks, {files} publication files; inventory, syntax, scoring budgets and privacy patterns checked.')
        print('No tasks, containers, models, judges, commits, pushes or network operations were run.')
        return 0
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print('BLOCKED: release check failed (' + type(error).__name__ + ')', file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
