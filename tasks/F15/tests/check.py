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
FIXTURES={'events.json': 'c0c5de6293d22d33e80fcbf7633b664ff5eb3092f1e298f75c5526b0d36465c9', 'note.md': '664437dbec82f90f91718dc97880af3d2953c290f8edcff593cd86e195a7c2f6', 'opening.json': 'deb3e121bfa838bbb1dc8e715c34d7ca91a9eb5d6837476bb06bc50ad2730df5', 'rules.md': '65f825998ae6e1113dd989b8d16f7a678b46fc6a1fca7f5aeb1334e39a6d2459'}
REFERENCE_INPUTS={'events.json': '[\n  {\n    "id": "E1",\n    "event": "approve",\n    "amount": 240\n  },\n  {\n    "id": "E2",\n    "event": "draw",\n    "amount": 240\n  },\n  {\n    "id": "E3",\n    "event": "external_transfer",\n    "amount": 90\n  },\n  {\n    "id": "E4",\n    "event": "repayment_from_deposit",\n    "amount": 40\n  },\n  {\n    "id": "E5",\n    "event": "sale",\n    "proceeds": 206\n  }\n]\n', 'opening.json': '{\n  "cash": 650,\n  "loans": 1800,\n  "deposits": 2000,\n  "other_liabilities": 150,\n  "equity": 300\n}\n'}
def reftext(p):
    original=REFERENCE_INPUTS[p]
    current=safe(lambda:text(p))
    return current if current==original else original

def refdata(p):return json.loads(reftext(p))

b=refdata('opening.json');E={};principal=0
for e in refdata('events.json'):
    a=e.get('amount',0);t=e['event']
    if t=='draw':b['loans']+=a;b['deposits']+=a;principal+=a
    elif t=='external_transfer':b['cash']-=a;b['deposits']-=a
    elif t=='repayment_from_deposit':b['loans']-=a;b['deposits']-=a;principal-=a
    elif t=='sale':b['cash']+=e['proceeds'];b['loans']-=principal;b['equity']+=e['proceeds']-principal;principal=0
    E[e['id']]=dict(b,total_assets=b['cash']+b['loans'],total_liabilities_equity=b['deposits']+b['other_liabilities']+b['equity'])
def ok(i,keys):return all(close(val('stages',i,k),E[i][k],0.01) for k in keys)
check('core',15,'All five events',lambda:set(rows('stages'))==ids(E))
for i in E:
    check('core' if i in ['E1','E2','E5'] else 'extra',14,'Balance entries at '+i,lambda i=i:ok(i,['cash','loans','deposits','other_liabilities','equity']))
check('extra',10,'Both balance-sheet totals at every stage',lambda:all(ok(i,['total_assets','total_liabilities_equity']) for i in E))
check('keep',5,'Supplied files unchanged',preserved)
