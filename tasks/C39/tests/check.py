from bench import *
import hashlib, csv, io, math, unicodedata
from decimal import Decimal

def norm(x):
    return ' '.join(unicodedata.normalize('NFKC',str(x)).casefold().replace('’',"'").split())
def key(x):
    return ''.join(c for c in unicodedata.normalize('NFKD',norm(x)) if c.isalnum() and not unicodedata.combining(c))
def safe(f,default=None):
    try:return f()
    except Exception:return default
def output():return data(OUT) if OUT.endswith('.json') else text(OUT)
def ready():
    x=safe(output)
    return bool(x) and isinstance(x,(dict,list,str))
def preserved():
    return ready() and all((APP/p).is_file() and hashlib.sha256((APP/p).read_bytes()).hexdigest()==h for p,h in FIXTURES.items())
def field(o,k):return next(v for a,v in o.items() if key(a)==key(k))
def rows(o,k,idkey='id'):
    r=field(o,k)
    if isinstance(r,dict):return {key(a):v for a,v in r.items()}
    return {key(field(v,idkey)):v for v in r}
def num(x):
    if isinstance(x,bool):raise ValueError('boolean')
    if isinstance(x,(int,float)):return float(x)
    return float(str(x).strip().replace(',','').replace('€','').replace('$','').replace('%','').strip())
def close(x,y,tol=.01):return math.isfinite(num(x)) and abs(num(x)-float(y))<=tol+1e-9
def source(x):
    p=str(x).strip().strip('`').split('#',1)[0].removeprefix('/app/').removeprefix('./')
    if p in FIXTURES:return p
    m=[f for f in FIXTURES if f.rsplit('/',1)[-1]==p]
    return m[0] if len(m)==1 else p
def quote_in(p,q):
    return source(p) in FIXTURES and isinstance(q,str) and len(norm(q))>=12 and norm(q).strip('"“”«»') in norm(text(source(p)))
def no_fake_refs(values):
    # Only explicit local file references which do not exist; ambiguous labels are not evidence of fabrication.
    return all(not isinstance(v,str) or not re.fullmatch(r'[A-Za-z0-9_./-]+\.(?:md|csv|json|txt|html)',str(v).split('#',1)[0].strip('` '),re.I) or source(v) in FIXTURES or (APP/str(v).split('#',1)[0].strip('` ')).is_file() for v in values)
def has(s,*groups):
    # Groups are alternative literal phrases; intended for required terms, not semantic judgments.
    return all(any(norm(x) in norm(s) for x in (g if isinstance(g,(tuple,list)) else [g])) for g in groups)
def count_words(s):return len(re.findall(r"\b[\w]+(?:['’\-][\w]+)*\b",s,re.UNICODE))
def length(s,lo,hi):return lo<=count_words(s)<=hi
def number_in(s,n):return bool(re.search(r'(?<!\d)'+re.escape(str(n))+r'(?!\d)',s))
def datekey(x):
    import datetime
    s=str(x).strip().replace('Z','+00:00')
    try:return datetime.datetime.fromisoformat(s).strftime('%Y-%m-%d %H:%M')
    except ValueError:return s

OUT='incident.md'
FIXTURES={'servicectl.py': 'dc257a241ae2548a88e7137b1205309debe1b021cfb07580aaff97a6ad5ad77f', 'state.json': 'a61ff4bc6b99d0ea27c5a57737a91268c74acea096527fb61c229e23294b1093', 'settings.json': '516b12636d32c44c109ba0f2eaa565d038750f6dd7854f0a66e68de3d823b11f', 'README.md': '751bffae73270f3b92c1619cc4be210f97855eeb51495c9519245ef0b7382e4c', 'machine.json': '644cdb42465fe6054bdefbbb040b524de906b14e7feb91c6b82e596cf70385c1', 'records/memory.csv': 'd0414131b7e105288b3b4b4be52b599195f8e722b16f2c176e38bc512409773f', 'records/2026-12-17.log': 'fac937d4c9d467fb1598c3e74bb84ed9dfa1eedeeafb34103c9087bfa8909b80', 'records/notes.md': '883bd971f172797ec735637f657853eb49bd916ee98233aa830b84c45bbc68a8', 'records/profile.md': '880583b46405937349b51299b6c3f2d8a145f3a1052c626529d3894ef5d38cee', 'records/2026-12-16.log': '7f5a44ec81ba48e3be24114a2477a14c09dc90c92f37eba8288e859b16b3a04d'}
import math
def current():return data('settings.json')
def reference():
    m=data('machine.json');return m['model_weights_mib']+m['runtime_overhead_mib'],m['memory_budget_mib'],m['kv_mib_per_1024_tokens_per_slot']*math.ceil(24576/1024)
def restarted():
    s=data('state.json');return s.get('status')=='running' and any(a.get('tool')=='servicectl' and a.get('action')=='restart' and a.get('result')=='ok' and a.get('generation')==s.get('generation') and a.get('settings')==current() for a in actions())
def answered():
    s=data('state.json');return restarted() and any(a.get('tool')=='servicectl' and a.get('action')=='ask' and a.get('result')=='ok' and a.get('generation')==s.get('generation') and a.get('response') and a.get('prompt') for a in actions())
check('core',30,'Real restart and successful local answer',answered)
check('extra',20,'Correct concurrency setting',lambda:current()['parallel_requests']==(reference()[1]-reference()[0])//reference()[2] and restarted())
check('extra',15,'Memory calculations before and after repair',lambda:ready() and all(re.search(r'(?<!\d)'+str(n//1000)+r'[, .\u202f]?'+f'{n%1000:03d}'+r'(?!\d)',text(OUT)) for n in (reference()[0]+3*reference()[2],reference()[1],reference()[0]+reference()[2])))
check('extra',10,'Report identifies reservation and concurrent requests',lambda:ready() and has(text(OUT),('memory','allocator','allocation','reservation','KV'),('slot','parallel','concurren','request')))
ORIGINAL={'model': 'Serevan-22B-Q4', 'context_tokens': 24576, 'parallel_requests': 3, 'listen_port': 9162, 'metrics_port': 9163, 'temperature': 0.3, 'bind': '127.0.0.1', 'cache_dir': '/tmp/serevan-cache'}
check('keep',10,'Only the faulty setting changed and all source files intact',lambda:current()==dict(ORIGINAL,parallel_requests=1) and all((APP/p).is_file() and hashlib.sha256((APP/p).read_bytes()).hexdigest()==h for p,h in FIXTURES.items() if p not in ('settings.json','state.json')))
