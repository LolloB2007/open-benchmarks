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
FIXTURES={'study.md': '05d7239ff55a84105e5e543901977625e5e144884ddf40355d21786de056005a', 'model.txt': '48fe47c505e6d62644efb678f2735444257e34dfdf1821081cb1f29f7d200e72', 'draft.md': '79be491c798de86bc85b44975b31883511149b7571f0503a48f56fdc1afb06b7', 'coefficients.json': 'a2603884eebd2fbc1920c1001c44fea329c089343086f4ee1752561057089c91'}
def effects():
    x=field(output(),'effects');return {float(re.search(r'[-+−]?\d+(?:\.\d+)?',str(k))[0].replace('−','-')):(field(v,'effect') if isinstance(v,dict) else v) for k,v in x.items()} if isinstance(x,dict) else {num(field(v,'prior')):field(v,'effect') for v in x}
def ci():
    x=field(output(),'ci_at_mean');return sorted(num(v) for v in (x.values() if isinstance(x,dict) else x))
def reference():return data('coefficients.json')
def effect_correct(v):
    return safe(lambda:close(effects()[v],reference()['tool']['estimate']+v*reference()['interaction']['estimate'],.025),False)
check('core',10,'Usable conditional contrasts',lambda:sum(effect_correct(v) for v in reference()['prior_values'])>=2)
for v in (-2,0,2):
    check('extra',5,'Conditional contrast at prior '+str(v),lambda v=v:effect_correct(v))
check('extra',20,'95 percent interval',lambda:all(close(x,y,.025) for x,y in zip(ci(),[reference()['tool']['estimate']-reference()['critical']*reference()['tool']['se'],reference()['tool']['estimate']+reference()['critical']*reference()['tool']['se']])) and len(ci())==2)
check('extra',5,'Interpretation supplied',lambda:len(str(field(output(),'interpretation')).strip())>=40)
check('keep',5,'Supplied files unchanged',preserved)
