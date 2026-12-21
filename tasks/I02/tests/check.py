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

OUT='answer.json'
FIXTURES={'page-01.png': '5288ce2931270a55e3222be60908981e71db82b43779bfb61f0c25879a713be5'}
EXPECTED={'kelm':(32,26),'rova':(48,39),'tern':(66,55),'vask':(74,None)}
def row(k):
    o=output();r=safe(lambda:field(o,'values'),safe(lambda:field(o,'places'),o))
    if isinstance(r,list) and any(key(a)=='route' for v in r for a in v):
        mine=[v for v in r if any(key(a) in ('group','place','site','location') and key(x)==k for a,x in v.items())]
        return {field(v,'route'):next((x for a,x in v.items() if key(a) in ('value','reading','estimate')),None) for v in mine}
    if isinstance(r,dict):return next(v for a,v in r.items() if key(a)==k)
    return next(v for v in r if any(key(a) in ('group','place','site','location') and key(x)==k for a,x in v.items()))
def val(k,i):
    r=row(k);prefix=('north','south')[i];return next((v for a,v in r.items() if key(a) in (prefix,prefix+'route')),None)
def point(k,i):
    v=val(k,i)
    if isinstance(v,dict):v=next(x for a,x in v.items() if key(a) in ('value','estimate','approximate','reading'))
    if isinstance(v,str):v=re.sub(r'^(?:~|≈|about\s+|approximately\s+|approx\.?\s+|around\s+|roughly\s+)+','',norm(v))
    return close(v,EXPECTED[k][i],2.5)
def visible():return sum(safe(lambda k=k,i=i:point(k,i),False) for k,v in EXPECTED.items() for i in range(2) if v[i] is not None)
def missing():
    v=val('vask',1)
    if v is None:return True
    if isinstance(v,dict):
        low=next((x for k,x in v.items() if key(k) in ('lowerbound','minimum','min','atleast')),None)
        return low is not None and 77.5<=num(low)<=82.5 and not any(key(k) in ('exact','value','estimate') and x is not None for k,x in v.items())
    if not isinstance(v,str):return False
    if not re.search(r'\d',v):return True
    nums=re.findall(r'\d+(?:\.\d+)?',v)
    return len(nums)==1 and 77.5<=float(nums[0])<=82.5 and bool(re.search(r'(?:>|≥|at least|above|over|more than|greater than|lower bound|\+)',norm(v)))
check('core',20,'Most readable bar values are estimated on the correct scale',lambda:visible()>=5)
for k,v in EXPECTED.items():
    for i in range(2):
        if v[i] is not None:check('extra',9,k+' '+('north','south')[i],lambda k=k,i=i:point(k,i))
check('extra',7,'Unobservable point is not given as an exact reading',missing)
check('keep',5,'Supplied files unchanged',preserved)
