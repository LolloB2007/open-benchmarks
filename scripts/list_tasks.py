#!/usr/bin/env python3
"""List the tasks in this public release without running them."""
import json
from pathlib import Path
root = Path(__file__).resolve().parents[1]
for task in json.loads((root / 'allowlist.json').read_text())['tasks']:
    print(task['id'] + '\t' + task['level'] + '\t' + task['title'])
