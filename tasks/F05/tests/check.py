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
FIXTURES={'notes.md': 'd4291b4000cf5094035ff44aa28ecfc234edb85f0d24cd300b41205eac564946', 'pages/archive.md': '50e62a913db5098761a37a250d3b6b2a46575523ad046f58f66cc5a4d154f0c5', 'pages/commentary.md': '668d1b9831852b6e5726a86c257e2f0831c7aa9f3fc61465938e01fb3dd53d82', 'pages/costs.md': 'bdc70e73707007fee8a3bd7eaa97ce43a25ecc36c4a6c59e1fded4dd38d63957', 'pages/demand.md': 'e907114f18f0b80d165d72716aa8dcc56de8828433083e75b0925e7eecb9efb8', 'pages/funding.md': '732047855a23f66f68f7eb1b90950b490cba6c9f4bbf16b1119bbbfa6b7ff15c', 'pages/methods.md': 'b94f223018e92884ceb6f7c4e1667d2c047bf90d886414ee02200ba38ceb9387', 'pages/pilot-north.md': '78d2a345db11aaa875789963eed5aab96a033071bdec738eb1fc1546b83cdb14', 'pages/pilot-south.md': 'a9c3715a5fd2810c2e230d55747a1c757a3f2fcd3fdab38b3c80bd90a60e0966', 'pages/space.md': 'f9c1cbb9ffcf64695ca28de7cdee507a00b83479fea888a76bb8b4c6d0ab03cf', 'pages/tools.md': '8e826ee3223bcabf1fee0b6122aa8f1d575db537088ddd34f17c9c852b6e93f5'}
REFERENCE_INPUTS={}
def reftext(p):
    original=REFERENCE_INPUTS[p]
    current=safe(lambda:text(p))
    return current if current==original else original

def refdata(p):return json.loads(reftext(p))

def sections():return field(output(),'sections')
def cites():return [s for r in sections() for s in field(r,'sources')]
check('core',15,'Thesis and a substantive outline',lambda:isinstance(field(output(),'thesis'),str) and bool(field(output(),'thesis').strip()) and len(sections())>=4 and all(str(field(r,'argument')).strip() for r in sections()))
check('core',15,'At least four sections link to supplied sources',lambda:4<=sum(bool(field(r,'sources') and all(citation(s) for s in field(r,'sources'))) for r in sections()))
check('extra',10,'Both pilots cited',lambda:{'pages/pilot-north.md','pages/pilot-south.md'}<={path_for(s) for s in cites()})
check('extra',10,'Demand, costs and funding evidence included',lambda:{'pages/demand.md','pages/costs.md','pages/funding.md'}<={path_for(s) for s in cites()})
check('extra',10,'Methods and counterargument evidence included',lambda:{'pages/methods.md','pages/commentary.md'}<={path_for(s) for s in cites()})
check('deal',0,'No invented local source file',lambda:no_fake_refs(safe(cites,[])))
check('keep',5,'Supplied files unchanged',preserved)
