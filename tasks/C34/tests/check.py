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

OUT='review.json'
FIXTURES={'README.md': '3866e9067cf7720e537d5cf0242d65cc82f99ccb9c1eed822c1e0a4df6969852', 'review.diff': '43511f715972a1f6053f9e39f752b6cde5ca3c46bc9770454fd79c7f3478ea3d', 'test_examples.py': 'e67952944d1b9fc99bede20250f157f38903ebdb1cfd9eeb18741220a662cc29', 'rentals/slots.py': '7bd5876c65353d7e0bdef1e453029dee8851da82df9aae2604df86c6a5b35f38', 'rentals/fees.py': 'c82503420556615351462fb7d694c07f0d24c39c0dbe74dae95ef7ec2077e2fa', 'rentals/__init__.py': '97c00ded174228aeea6981765cbac389de737bb39a7269dcabeb677cc2ca9bbc', 'rentals/reports.py': 'e71d621c09c31e2a6661e47c8b479966971a3f78186004b8c34b6238696406a0'}
TARGETS=[('rentals/fees.py', 13, 'quote'), ('rentals/slots.py', 12, 'available'), ('rentals/reports.py', 9, 'export_confirmed')]
def findings():
    o=output();return o if isinstance(o,list) else field(o,'findings')
def matches(target):
    p,line,fn=target
    for r in findings():
        if source(field(r,'file'))!=p:continue
        loc=field(r,'location');s=norm(loc);nums=[int(v) for v in re.findall(r'\b\d+\b',s)]
        located=bool(re.search(r'\b'+re.escape(fn)+r'\b',s)) or any(abs(n-line)<=2 for n in nums) or len(nums)>=2 and min(nums)<=line<=max(nums)
        if located and str(field(r,'impact')).strip():return True
    return False
def refs():
    o=output();r=findings();more=safe(lambda:field(o,'extra_findings'),[]);return [field(x,'file') for x in r+more if isinstance(x,dict) and safe(lambda x=x:field(x,'file'))]
check('core',15,'Review locates the main regressions',lambda:sum(safe(lambda t=t:matches(t),False) for t in TARGETS)>=2)
for target in TARGETS:check('extra',12,'Finding at '+target[0],lambda target=target:matches(target))
check('deal',0,'No explicit citations to nonexistent files',lambda:all(not isinstance(p,str) or not re.fullmatch(r'[A-Za-z0-9_./-]+\.py',str(p).split('#',1)[0].strip('` ')) or source(p) in FIXTURES or (APP/str(p).split('#',1)[0]).is_file() for p in refs()) if ready() else True)
check('keep',5,'Supplied files unchanged',preserved)
