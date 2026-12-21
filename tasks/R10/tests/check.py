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
    out={key(field(v,idkey)):v for v in r}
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
FIXTURES={'archive.md': '1616acac35116b3d93a7779a525312d35bd376bf4442b196fee00d246ec3f766', 'brief.md': '2f033a6306144b3d6b982ccf1baa459e82c635c6e79fe62da1c1389dfe3c2b4d', 'interviews.md': 'fc0f9dc37123d6ceeaab555c014fe0dcbe7b7ff17b82be00e8c99fe0d9942c58', 'inventory.md': '09cc5f522f39b39cbc8dbd5eae4f1c9575e66047c4963b7b8b191c3d07e67db0', 'pages/volunteers.md': 'd8afcae19ee486d20bb4447a454cfd888e1d81ff216f38cd860c36e1e57768cf'}
REFERENCE_INPUTS={}
def reftext(p):
    original=REFERENCE_INPUTS[p]
    current=safe(lambda:text(p))
    return current if current==original else original

def refdata(p):return json.loads(reftext(p))

def concepts():return field(output(),'concepts')
check('core',15,'Exactly five separate concepts',lambda:isinstance(concepts(),list) and len(concepts())==5)
check('extra',10,'Each concept has usable fields',lambda:all(all(isinstance(field(c,k),str) and field(c,k).strip() for k in ['title','mechanism','audience','feasibility']) for c in concepts()))
check('keep',5,'Supplied files unchanged',preserved)
