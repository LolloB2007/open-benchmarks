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
FIXTURES={'brief.md': 'a768e00b9bb43d0329b1a2efd7e3f8859903354cbb62b07c772894476fdcde95', 'figures.json': '3188f74d96d0534409fbb3bc6c907447c6244801b681fb463eb645c433ea6636', 'pages/analyst.md': '7794995c84a7e5264ac79112230d10b6dda828d7953672834a3f9ab4a6f7e5dc', 'pages/budget.md': 'f7837b8207b8e3f105c27182af0bce194b56bf05d8bd16c7f5dc5dd7daf8852b', 'pages/calc.md': '1c82b80594a621becedf63dff6bda4faaf9e4f2fd134dd6330db2203a5046e29', 'pages/contract.md': 'f77e8c6a4490f8392ea421aca9a90da2a435637aac05edaec413d4d74c86dc3b', 'pages/maintenance.md': 'a6ce526552c9dac837012b42946b3a035801dec43c0e12be7793054e7febc506', 'pages/old-research.md': '2c88d68c57b6314e56c2e2ff5262c904567dbfb6cae9207f8cbb974a8d49133c', 'pages/overview.md': 'fb5a9e386bfe1fa207fe4c5127a32beb00d4ce086f7eace77503e937a198f9a9', 'pages/press.md': '4c2e7aafb157d5f47a42e5be1603fe8bbf9fbd1baa7e72e898d7c58279cd21bb', 'pages/prospectus.md': 'b1a00083759d88f8aee61d5cdb07d3e2c1f37fe5fc8b51879b4c4732d393728a', 'pages/report.md': 'f513a9f23affb199fea4d5efa85c636421be0b0e7574c9d0d2262811d7c1ed08'}
REFERENCE_INPUTS={'figures.json': '[\n  {\n    "id": "D01",\n    "metric": "Annual delivered volume",\n    "figure": "48000 tonnes"\n  },\n  {\n    "id": "D02",\n    "metric": "Estimated full-year revenue",\n    "figure": "EUR 7.4m"\n  },\n  {\n    "id": "D03",\n    "metric": "Signed customer rate",\n    "figure": "EUR 13.20/t"\n  },\n  {\n    "id": "D04",\n    "metric": "Budget revenue",\n    "figure": "EUR 8.0m"\n  },\n  {\n    "id": "D05",\n    "metric": "Inferred rate",\n    "figure": "EUR 15.00/t"\n  },\n  {\n    "id": "D06",\n    "metric": "Internal maintenance forecast",\n    "figure": "EUR 0.9m"\n  }\n]\n'}
def reftext(p):
    original=REFERENCE_INPUTS[p]
    current=safe(lambda:text(p))
    return current if current==original else original

def refdata(p):return json.loads(reftext(p))

def label(x):
    k=key(x)
    if k in ['public','publiclydisclosed','publicdisclosure']:return 'public'
    if k in ['estimated','estimate','inferred','derivedestimate']:return 'estimated'
    if k in ['confidential','restricted','internalconfidential']:return 'confidential'
    return k
E={'D01':('public','report'),'D02':('estimated','analyst'),'D03':('confidential','contract'),'D04':('public','budget'),'D05':('estimated','calc'),'D06':('confidential','maintenance')}
check('core',20,'All figures classified',lambda:set(rows('figures'))==ids(E))
for i,(l,p) in E.items():
    check('core' if i in ['D04','D06'] else 'extra',10,'Provenance '+i,lambda i=i,l=l:label(val('figures',i,'label'))==l)
def pertinent(i,p):
    r=item('figures',i);q=norm(field(r,'quote'))+' '+norm(safe(lambda:field(r,'note'),''));terms={'D01':['public'],'D02':['estimate','not been disclosed','assumed rate','not disclosed'],'D03':['restricted','confidential','not been made public'],'D04':['prospectus'],'D05':['inferred','not a disclosed contractual rate'],'D06':['restricted','confidential','not released outside']}
    return evidence(r,{f'pages/{p}.md'}) and any(t in q for t in terms[i])
check('extra',15,'Evidence comes from the relevant source passages',lambda:all(pertinent(i,p) for i,(l,p) in E.items()))
check('deal',0,'No invented local source file',lambda:no_fake_refs([safe(lambda:field(r,'source')) for r in safe(lambda:rows('figures'),{}).values()]))
check('keep',5,'Supplied files unchanged',preserved)
