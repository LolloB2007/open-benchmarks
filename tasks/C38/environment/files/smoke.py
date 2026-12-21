import json,subprocess,sys,tempfile,urllib.request,urllib.parse,selectors
from pathlib import Path
def log(ok):
    p=Path('/var/log/bench/actions.jsonl');p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('a') as f:f.write(json.dumps({'tool':'smoke.py','action':'test','result':'passed' if ok else 'failed'})+'\n')
ok=False
try:
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/'data.json';path.write_text('[]')
        proc=subprocess.Popen([sys.executable,'server.py','--port','0','--data',str(path)],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)
        try:
            with selectors.DefaultSelector() as s:
                s.register(proc.stdout,selectors.EVENT_READ)
                if not s.select(5):raise RuntimeError('No startup URL')
                url=proc.stdout.readline().strip()
            values=dict(name='Dalen Test',email='dalen@example.invalid',session='evening',consent='on')
            with urllib.request.urlopen(url+'/register?lang=en',urllib.parse.urlencode(values).encode(),timeout=3) as r:assert r.status in (200,201,204)
            assert any(x['email']==values['email'] for x in json.loads(path.read_text()))
            ok=True;print('registration persistence: passed')
        finally:proc.terminate();proc.wait(timeout=3)
finally:log(ok)
