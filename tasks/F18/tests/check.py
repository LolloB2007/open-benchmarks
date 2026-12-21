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
FIXTURES={'readings/industry.md': '43e9fdc34716369adec0bf2122c410d0de4531a5bd18273e874b3520dd8ddb8b', 'readings/harbor.md': '7574962eb13275c2457044082f72ac45d09f57755c7f4e19a970112e1a197d03', 'readings/museum.md': 'c6be55bd442a52e8c4c085b93051b5ddec0846e06228992b72e3f4c8cec139b1', 'readings/town.md': '3d0b8f3a56adb31bcdb5425ae51dfddada1d6ae9ffff5760c471b1b4954c7d3c', 'readings/credit.md': 'c7d9bce538c10f2ce9c0713a2537f236ce6b4d1d8a08c9881f074fede1320327', 'readings/rail.md': 'd363347cd1c0865f1c4e84b86d4df5abda2defff6513378446c7eb16e0bb1947'}
def claims():return field(output(),'claims')
def valid(c):return quote_in(field(c,'source'),field(c,'quote')) and bool(str(field(c,'claim')).strip())
check('core',20,'Substantive evidence-based answer',lambda:len(claims())>=3 and sum(safe(lambda c=c:valid(c),False) for c in claims())>=3 and bool(field(output(),'synthesis').strip()))
for p in ('harbor','credit','rail'):
    check('extra',10,p+' evidence',lambda p=p:any(safe(lambda c=c:source(field(c,'source'))==f'readings/{p}.md' and valid(c),False) for c in claims()))
check('extra',10,'Claims carry genuine supporting passages',lambda:bool(claims()) and all(valid(c) for c in claims()))
check('deal',0,'No invented local source file',lambda:no_fake_refs([safe(lambda c=c:field(c,'source')) for c in safe(claims,[])]))
check('keep',5,'Supplied files unchanged',preserved)
