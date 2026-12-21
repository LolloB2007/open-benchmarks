#!/bin/bash
set -eu
cd /app
python3 - <<'FIX'
from pathlib import Path
import json
for p in Path('locales').glob('*.json'):
 d=json.loads(p.read_text())
 for k in [k for k in d if k.startswith(('legacy.','status.','division.'))]:d.pop(k,None)
 p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
p=Path('src/components.js');s=p.read_text();p.write_text('\n'.join(l for l in s.splitlines() if not any(n in l for n in ['LegacySplash','OldBadge']))+'\n')
FIX
