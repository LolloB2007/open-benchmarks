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
FIXTURES={'brief.md': 'cc40411a9b334e7a7f91a089b6473fe39680d9c5931016bf735a75ec242a2693', 'email.md': '95485a58a49a74af1e277c6638af49c2a7443855376430d2cedbac373ffccb16', 'model.csv': '0b018539d2d8b752dd7a25b3401e1d9895362c620a34497aa423057a79cfe250', 'old.md': '55485e000e5c5607ac45bb40ef1e38a157cf450283b19c504f06ca7019a4f97f', 'scope.csv': '5453e1c2a9c7805f019fa681e3e9af66395c2231a4347a410a8ddc75afae62de'}
REFERENCE_INPUTS={'model.csv': 'line_id,description,amount_m\nL01,Turnkey civil and electrical contract,38.4\nL02,Owner engineering oversight,2.1\nL03,Interconnection fee,3.8\nL04,Land rights,1.9\nL05,Commissioning and acceptance package,4.6\nL06,Construction contingency,3.2\nL07,Initial spares outside turnkey scope,1.2\nL08,Capitalized financing fees,0.7\nL09,Initial operating liquidity reserve,1.5\nL10,Grid interface installation,2.4\nL11,Environmental mitigation,0.9\nL12,Independent grid testing fee,0.35\n', 'scope.csv': 'scope_id,description,contract_line,amount_m\nW01,Foundations,L01,12\nW02,Electrical fitout,L01,16\nW03,Grid interface installation,L01,2.4\nW04,Buildings and drainage,L01,8\nW05,Commissioning labor,L05,3.1\nW06,Acceptance documentation,L05,1.5\n'}
def reftext(p):
    original=REFERENCE_INPUTS[p]
    current=safe(lambda:text(p))
    return current if current==original else original

def refdata(p):return json.loads(reftext(p))

M=readcsv('model.csv');S=readcsv('scope.csv');D=[(m,s) for m in M for s in S if norm(m['description'])==norm(s['description']) and m['line_id']!=s['contract_line'] and close(m['amount_m'],s['amount_m'],0.000001)];gross=sum(number(r['amount_m']) for r in M);over=sum(number(r['amount_m']) for r,s in D)
check('core',25,'Correct duplicated line',lambda:ids(field(output(),'duplicate_lines'))==ids(r['line_id'] for r,s in D))
check('core',25,'Correct funding uses after eliminating duplicate',lambda:close(field(output(),'corrected_total'),gross-over,0.01))
check('extra',15,'Original total reconciled',lambda:close(field(output(),'reported_total'),gross,0.01))
check('extra',15,'Overstatement quantified',lambda:close(field(output(),'overstatement'),over,0.01))
check('extra',15,'Parent contract identified',lambda:ids(field(output(),'included_in'))==ids(s['contract_line'] for r,s in D))
check('keep',5,'Supplied files unchanged',preserved)
