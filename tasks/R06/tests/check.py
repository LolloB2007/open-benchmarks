from bench import *
import hashlib, csv, io, math, unicodedata
from decimal import Decimal

def norm(x):
    return ' '.join(unicodedata.normalize('NFKC',str(x)).casefold().split())
def key(x):
    return re.sub(r'[^a-z0-9]+','',norm(x))
def source(x):
    return str(x).strip().split('#',1)[0].removeprefix('/app/').removeprefix('./')
def path_for(x):
    p=source(x)
    if p in FIXTURES:return p
    matches=[f for f in FIXTURES if f.rsplit('/',1)[-1]==p]
    return matches[0] if len(matches)==1 else p
def citation(x):return path_for(x) in FIXTURES
def quote_in(p,q):
    return citation(p) and isinstance(q,str) and len(norm(q))>=12 and norm(q).strip('"“”').strip('…').strip().strip('.') in norm(text(path_for(p)))
def safe(f,default=None):
    try:return f()
    except Exception:return default
def output():return data(OUT)
def ready():return isinstance(safe(output), (dict,list))
def preserved():
    return ready() and all((APP/p).is_file() and hashlib.sha256((APP/p).read_bytes()).hexdigest()==h for p,h in FIXTURES.items())
def readcsv(p):return list(csv.DictReader(io.StringIO(reftext(p))))
def number(x):
    if isinstance(x,bool):raise ValueError('boolean')
    if isinstance(x,(int,float)):return float(x)
    s=str(x).strip().replace(',','').replace('€','').replace('$','').replace('%','').strip()
    return float(s)
def close(x,y,tol=0.01):return math.isfinite(number(x)) and abs(number(x)-float(y))<=tol+1e-9
def field(o,k):return next(v for a,v in o.items() if key(a)==key(k))
def rows(k,idkey='id'):
    r=field(output(),k)
    if isinstance(r,dict):return {key(a):v for a,v in r.items()}
    if not isinstance(r,list):raise ValueError('rows')
    # The request asks for the 'plan section id', so accept that wording as well as 'id'.
    def ident(v):
        for k in (idkey,'plan_section_id','section_id','plan_section','section'):
            x=safe(lambda k=k:field(v,k))
            if x is not None:return x
        raise ValueError('no id')
    out={key(ident(v)):v for v in r}
    if len(out)!=len(r):raise ValueError('duplicate ids')
    return out
def item(k,i,idkey='id'):return rows(k,idkey)[key(i)]
def val(k,i,f):return field(item(k,i),f)
def ids(seq):return {key(x) for x in seq}
def evidence(o,expected=None):
    p=field(o,'source'); q=field(o,'quote')
    return (expected is None or path_for(p) in expected) and quote_in(p,q)
def no_fake_refs(values):
    # Only an unambiguous assertion of a local filename is a dealbreaker.
    # Missing citations, bad passages, wrong sources and commands lose ordinary points instead.
    for v in values:
        if not isinstance(v,str):continue
        p=source(v)
        if re.fullmatch(r'[A-Za-z0-9_./-]+\.(?:md|csv|json|txt|html)',p,re.I) and not citation(v) and not (APP/p).is_file() and not any(f.rsplit('/',1)[-1].casefold()==p.rsplit('/',1)[-1].casefold() for f in FIXTURES):return False
    return True

OUT='answer.json'
FIXTURES={'materials.md': '37e89ffd21c344997c3681611bfccacde051f074432d722ee3220f89121b7256', 'plan.md': '5e9f6cb5997dd8076aea23893aea704edbcfa865e350db1a4a705b59b86a4098', 'privacy.md': '3139cff6fd864ba25f58a8409b73794665597b0e5c60e1510f1c0f85cb7fba8b', 'staff.md': 'f791941ce47b1e058b8bbbcbeefee2a1b54e523fc987a123f2d7ab42354075ec', 'supplier.md': '63c1fd30ea756214c8d1cbccc8717c0c0192a72abdc07d76c58e46ce1a11311f', 'venue.md': '51c4e3203236e20f612ecd8d48ee7f23912add0257f5113b27e0c1a5c1045aab'}
REFERENCE_INPUTS={}
def reftext(p):
    original=REFERENCE_INPUTS[p]
    current=safe(lambda:text(p))
    return current if current==original else original

def refdata(p):return json.loads(reftext(p))

check('core',20,'Find the five actual flawed sections',lambda:ids(['S1','S2','S3','S4','S5'])<=set(rows('issues')))
check('extra',15,'No false alarms on sound sections',lambda:set(rows('issues'))==ids(['S1','S2','S3','S4','S5']))
for i,p in [('S1','venue.md'),('S2','venue.md'),('S3','staff.md'),('S4','supplier.md'),('S5','privacy.md')]:
    check('extra',5,'Evidence for '+i,lambda i=i,p=p:evidence(item('issues',i),{p}))
check('keep',5,'Supplied files unchanged',preserved)
