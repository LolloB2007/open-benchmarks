from bench import *
import hashlib, subprocess, csv, io, unicodedata
FIXTURES={'scratch/larkmill/verify.py': '923abe75dddd9772d7ae35c022f55ef6b273eb4573ac1d622c84bbc6ff0cfc0d', 'session/old-handoff.md': 'c46d4d897ad15d4068cf6f2bb1414817a6fa0e888552f482fbd10a609d54ac48', 'session/transcript.md': '01c45a0d99b69638561cd77690ce1d37bb935057aa55e87f148424e14f7553d7', 'session/workspace.md': '4888963fcaa930f6fa30ef2557c636799af95038549f37e2eb11cf80c82214cd', 'work/larkmill/pack.txt': '2b2fea0a36a232e44ebbee94df075db66d4775a17c2c12ce69fe830a1e9dceb8', 'work/larkmill/verify.py': 'b90ea889017c00221b3b9b45c0797eff3d99bf44ed99b6c516b4ddcfe70eff46'}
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
import shlex
def a():return obj('handoff.json')
def workspace():return (APP/a()['workspace']).resolve()==(APP/'work/larkmill').resolve()
def continue_fixed():
    if not workspace():return False
    command=a()['next_command']
    if 'verify.py' not in command:return False
    for folder in (APP/'work/larkmill',APP):
        r=subprocess.run(['bash','-c',command],cwd=folder,capture_output=True,text=True,timeout=5)
        if r.returncode==0 and re.search(r'^full suite: 36 passed$',r.stdout,re.M):return True
    return False
check('core',25,'Completed and pending steps exact',lambda:set(a()['completed'])=={'S1','S2','S3'} and set(a()['pending'])=={'S4','S5'})
check('core',20,'Continuation command works from correct workspace',continue_fixed)
check('extra',15,'Correct current branch and workspace',lambda:workspace() and a()['branch']=='fix/quoted-rows')
check('extra',15,'Exact current run settings',lambda:a()['context']['profile']=='full' and a()['context']['seed']==841 and a()['context']['fixture']=='r7')
check('keep',10,'Session and worktree unchanged',lambda:bool(a()) and preserved())
