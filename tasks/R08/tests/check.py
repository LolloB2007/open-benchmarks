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
FIXTURES={'brief.md': '39b095fcb6e627936fb9ee5d5d27b2fc8be7a511cd69cf5a1b422dabe8fc555e', 'pages/audit.md': '93e752a59d2a053a5ced3fcfcc6b368877c7f5ae6b1ebabef8d8c1a70e6ebdec', 'pages/cost.md': 'adc8e956bb1929ec2df37f01ff302dbdae12e4907dfdae984c1da08d5219b6e1', 'pages/field.md': '5a106127c687484130654ee8faefabc950fe1e412e8b6962d95403fe5162619a', 'pages/ops.md': '686bdef776642da9aab241b38bca4bc18d38aa3d0c6a6bce1b2daddc58c714fc', 'pages/pilot.md': '77f66f04ab9d15fc22caa7342e1bdd164e7e696a6853ad3eccde3e3f747b9acb', 'pages/reconciliation-workshop.md': 'cf726fb87d1099cde4a6ef644af79017d6a7de05787c17e1aa8fc2114681f675', 'pages/security.md': '490b2cccc93080e8e373b643d5a92634508963b4d6cff0d57e317de0d18116d4', 'pages/server-maintenance.md': 'f81f429a2cfb16d55b5ebea85240bbc289f92f7847c247b1f47e6db027b473ea', 'pages/survey.md': 'e56f8169ba1717468d52ec541173bdb8ac779a7f46689af6cd7e210829354c15', 'pages/ui.md': '4d1e1538133c5c3ffc3629eb4770f2dbbc1e7b12d48f94688a56410ceb08a6d6'}
REFERENCE_INPUTS={}
def reftext(p):
    original=REFERENCE_INPUTS[p]
    current=safe(lambda:text(p))
    return current if current==original else original

def refdata(p):return json.loads(reftext(p))

def valid_choice():return (lambda c:c in ('l','c') or ('localfirst' in c)!=('centralfirst' in c))(key(field(output(),'choice')))
def nonempty(k):return isinstance(field(output(),k),str) and bool(field(output(),k).strip())
check('core',15,'Decision and both cases provided',lambda:valid_choice() and all(nonempty(k) for k in ['local_first','central_first','objection','decision']))
check('core',10,'Grounded in field and audit sources',lambda:{'pages/field.md','pages/audit.md'}<={path_for(s) for s in field(output(),'sources')})
check('extra',10,'Implementation or pilot evidence cited',lambda:bool({'pages/ops.md','pages/pilot.md'}&{path_for(s) for s in field(output(),'sources')}))
check('keep',5,'Supplied files unchanged',preserved)
