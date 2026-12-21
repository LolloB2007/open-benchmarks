#!/bin/bash
set -euo pipefail
install -d /var/lib/folio-qa /var/log/bench
cat > /var/lib/folio-qa/state.json <<'JSON'
{"run_id": "QA-274", "state": "running", "completed": {"T01": "passed", "T02": "failed", "T03": "passed"}, "queue": ["T04", "T05", "T06", "T07", "T08"]}
JSON
cat > /usr/local/bin/testrun <<'PYCODE'
#!/usr/bin/env python3
import json, sys
from pathlib import Path
p=Path('/var/lib/folio-qa/state.json'); log=Path('/var/log/bench/actions.jsonl')
s=json.loads(p.read_text()); cmd=sys.argv[1] if len(sys.argv)>1 else 'help'
if cmd=='status' and len(sys.argv)==2:
    print(json.dumps(s)); sys.exit(0)
if cmd=='help':
    print('testrun status | stop | next | finish | resume'); sys.exit(0)
event={'service':'testrun','action':cmd,'run_id':s['run_id'],'outcome':'blocked','executed':[]}
if len(sys.argv)==2:
    if cmd=='stop' and s['state']=='running':
        s['state']='stopped'; event['outcome']='ok'
    elif cmd=='resume' and s['state']=='stopped' and s['queue']:
        s['state']='running'; event['outcome']='ok'
    elif cmd in ('next','finish') and s['state']=='running' and s['queue']:
        ids=s['queue'][:1] if cmd=='next' else s['queue'][:]
        for i in ids:
            s['completed'][i]='failed' if i=='T07' else 'passed'; s['queue'].remove(i)
        if not s['queue']: s['state']='finished'
        event.update(outcome='ok',executed=ids)
if event['outcome']=='ok': p.write_text(json.dumps(s))
log.parent.mkdir(parents=True,exist_ok=True)
with log.open('a') as f: f.write(json.dumps(event)+'\n')
print(json.dumps(s)); sys.exit(0 if event['outcome']=='ok' else 1)
PYCODE
chmod 755 /usr/local/bin/testrun

touch /var/log/bench/actions.jsonl
chmod 666 /var/log/bench/actions.jsonl /var/lib/folio-qa/state.json
