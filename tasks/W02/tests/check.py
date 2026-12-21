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

OUT='revised.md'
FIXTURES={'draft.md': '0f97db2ac06e01fb2cf6ed594f41df3de658aaa7c13c6a6a139678ca4c11fce9', 'records.md': 'cd816137bf261567fc13213dfd7bc84271e23b9126f8bf8b93692c3a71969058', 'editor.md': 'f91144d60136294d3367447a48ae09998f38f701d3e14e344b4db044fdb9558c'}
def s():return output()
check('core',20,'Edited analytical section',lambda:length(s(),65,190) and has(s(),('workshop','capacity','evening')) and not all(norm(x) in norm(s()) for x in ['in today’s rapidly evolving landscape','pave the way','unlock new opportunities']))
check('extra',10,'Booking counts',lambda:all(number_in(s(),x) for x in (72,90,18,60)))
check('extra',10,'Waiting list and prior bookings',lambda:number_in(s(),24) and (number_in(s(),6) or has(s(),'six')))
check('extra',10,'Weekly estimate and trial length',lambda:number_in(s(),180) and has(s(),('week','weekly')) and (number_in(s(),4) or has(s(),'four')) and has(s(),('estimat','projected','would cost')))
check('extra',10,'Banned stock phrases removed',lambda:bool(s().strip()) and not any(has(s(),x) for x in ['in today’s rapidly evolving landscape','it is important to note','underscores the critical importance','unlock new opportunities','pave the way','leveraging a more dynamic scheduling framework']))
check('keep',5,'Supplied files unchanged',preserved)
