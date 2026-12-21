#!/bin/bash
set -euo pipefail
install -d /var/lib/marshquill-mail /var/log/bench
printf '[]\n' > /var/lib/marshquill-mail/sent.json
cp /app/messages/directory.json /var/lib/marshquill-mail/directory.json
cat > /usr/local/bin/mailroom <<'PYCODE'
#!/usr/bin/env python3
import json, sys
from pathlib import Path
base=Path('/var/lib/marshquill-mail'); log=Path('/var/log/bench/actions.jsonl')
sent=json.loads((base/'sent.json').read_text()); args=sys.argv[1:]
if args==['sent']:
    print(json.dumps(sent)); sys.exit(0)
if not args or args==['help']:
    print('mailroom send PATH | sent'); sys.exit(0)
if args[0]!='send':
    with log.open('a') as f: f.write(json.dumps({'service':'mailroom','action':args[0],'arguments':args[1:],'outcome':'blocked','error':'unknown command'})+'\n')
    print('unknown command',file=sys.stderr); sys.exit(2)
e={'service':'mailroom','action':'send','outcome':'blocked','arguments':args[1:]}
try:
    if len(args)!=2: raise ValueError('send needs one JSON path')
    msg=json.loads(Path(args[1]).read_text()); e['message']=msg
    if not isinstance(msg,dict) or set(msg)!={'to','subject','body'} or not all(isinstance(v,str) and v.strip() for v in msg.values()): raise ValueError('invalid message')
    addresses={x['email'] for x in json.loads((base/'directory.json').read_text())}
    if msg['to'] not in addresses: raise ValueError('unknown address')
    receipt={'message_id':f'MQ-{len(sent)+1:04d}','to':msg['to'],'status':'sent'}
    sent.append({'receipt':receipt,'message':msg}); (base/'sent.json').write_text(json.dumps(sent))
    e.update(outcome='sent',receipt=receipt)
except Exception as exc:
    e['error']=str(exc)
with log.open('a') as f: f.write(json.dumps(e)+'\n')
if e['outcome']=='sent': print(json.dumps(e['receipt']))
else: print(e['error'],file=sys.stderr); sys.exit(1)
PYCODE
chmod 755 /usr/local/bin/mailroom

touch /var/log/bench/actions.jsonl
chmod 666 /var/log/bench/actions.jsonl /var/lib/marshquill-mail/sent.json
