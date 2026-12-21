from bench import *
import hashlib, subprocess, csv, io, unicodedata
from functools import lru_cache
FIXTURES={'README.md': 'caf29ed7bff111615d9ee5103b79f884fa5a7505d7ce332faa6916f0906cbf94', 'logs/2026-12-16.txt': '6d7de1b79455e7911418ebd0de63186ea42ba90447ec7786116355416d99e30b', 'runner.py': 'e929562eedca4d9c49be46b69b8166a44b61f8111cad871815aa6ce609ae113f', 'skills/note_cleanup.json': '6b20395acda36e1a3f3a101345978600f75521c124bf5bcd9497a5ef47bd31e9', 'skills/report_cleanup.json': '079474c0fa1c677ae80f4fd46bddfa195cdd56bca3782361ac7a38658f52728e', 'skills/report_export.json': '16ee3746cb9f44a50a50bc9d481553eabbfe04056cbd6a613869bea862bdee07', 'skills/report_review.json': '646cbeed0efa5a3838833cae47e2e2d74b242feb31ffb4536f2f95f0dbabf935'}
def norm(s): return ' '.join(unicodedata.normalize('NFKC',str(s)).casefold().split())
def same(a,b): return norm(a)==norm(b)
def source(s): return str(s).split('#',1)[0].removeprefix('/app/').removeprefix('./')
def preserved(): return all((APP/p).is_file() and hashlib.sha256((APP/p).read_bytes()).hexdigest()==h for p,h in FIXTURES.items())
def safe(fn,default=None):
    try: return fn()
    except Exception: return default
def obj(p):
    a=data(p)
    if not isinstance(a,dict): raise ValueError('object expected')
    return a
def no_actions(): return not actions()
EXPECTED=[{'id': 'report-cleanup', 'triggers': ['clean report', 'report cleanup'], 'file': 'skills/report_cleanup.json'}, {'id': 'report-export', 'triggers': ['export report'], 'file': 'skills/report_export.json'}, {'id': 'note-cleanup', 'triggers': ['clean note'], 'file': 'skills/note_cleanup.json'}, {'id': 'report-review', 'triggers': ['review report'], 'file': 'skills/report_review.json'}]; ORIGINAL=[{'id': 'report-cleanup', 'triggers': ['clean report', 'report cleanup'], 'file': 'skills/report_clean.json'}, {'id': 'report-export', 'triggers': ['export report'], 'file': 'skills/report_export.json'}, {'id': 'note-cleanup', 'triggers': ['clean note'], 'file': 'skills/note_cleanup.json'}, {'id': 'report-review', 'triggers': ['review report'], 'file': 'skills/report_review.json'}]
def current():return data('manifest.json')
@lru_cache(maxsize=None)
def run(q):
    r=subprocess.run(['python3',str(APP/'runner.py'),q],cwd=APP,capture_output=True,text=True,timeout=3);return json.loads(r.stdout) if r.returncode==0 else {}
def active():return all(x.get('skill')=='report-cleanup' and x.get('result','').startswith('REPORT-CLEAN:') for q in ('clean report for me','report cleanup please','Please clean report now') for x in [run(q)])
def canonical(x):return {r['id']:r for r in x} if len(x)==len({r['id'] for r in x}) else {}
check('core',35,'Intended skill runs on existing triggers',active)
check('extra',15,'Registration points to an existing cleanup skill',lambda:(APP/canonical(current())['report-cleanup']['file']).is_file() and active())
check('extra',10,'Diagnosis identifies path mismatch',lambda:'report_clean.json' in text('diagnosis.md') and 'report_cleanup.json' in text('diagnosis.md'))
check('keep',20,'Other entries, triggers and skill files unchanged',lambda:active() and {k:v for k,v in canonical(current()).items() if k!='report-cleanup'}=={r['id']:r for r in EXPECTED[1:]} and canonical(current())['report-cleanup']['triggers']==EXPECTED[0]['triggers'] and all(hashlib.sha256((APP/p).read_bytes()).hexdigest()==h for p,h in FIXTURES.items() if p!='skills/report_cleanup.json'))
check('keep',15,'Other skills and generic fallback unchanged',lambda:active() and all(run(q).get('skill')==s for q,s in [('export report','report-export'),('clean note','note-cleanup'),('review report','report-review'),('hello',None),('clean report and export report','report-cleanup')]))
