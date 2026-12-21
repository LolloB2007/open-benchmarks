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

OUT='comparison.json'
FIXTURES={'portfolio.md': 'f989637a98d053feda4ac763feb773c65479da9456836df1bc13ada48e3ed8e3', 'financials.json': '31a07b453866752b3f1665442938138fe4a4d0d0b5d10e92a274c82832797e01', 'research/alder.md': '0e55a5aac5f9d03cfdd764054ba043c032c882cdaae8a684cf1636ddaaa38de0', 'research/market.md': '2608ba41cfa9953d1ed0448e76a5d35dec33b299cac5c4ee2f38946a5c56d031', 'research/cairn.md': '185cb219f3cd767cce4e3e6c6d91916d95fbb14ddfd56b820a2dacb37cceb056', 'research/bramble.md': '1d24006214a4417691a78585eef1681621877e6bddecc21abf15ee49d717c27c', 'research/old.md': '6d8b2cc9937def3ec2b52f970a4e76193f23c5e3573bd270b0c03d954bc28e3f'}
def ref(c):
    eq=c['price']*c['shares_m'];nd=c['debt_m']-c['cash_m'];e=c['ebitda_m'];f=e-sum(c[k] for k in ('capex_m','cash_tax_m','interest_m','wc_increase_m'));s=e*(1-c['stress_ebitda_drop_pct']/100)-sum(c[k] for k in ('stress_capex_m','stress_tax_m','stress_interest_m','stress_wc_increase_m'))
    return dict(equity_m=eq,ev_m=eq+nd,ev_ebitda=(eq+nd)/e,net_leverage=nd/e,fcf_m=f,fcf_yield_pct=100*f/eq,stress_fcf_m=s,stress_yield_pct=100*s/eq)
def row(c):return rows(output(),'companies')[key(c['id'])]
def metric(c,k):
    r=row(c);return safe(lambda:field(r,k),safe(lambda:field(field(r,'metrics'),k)))
def allrows():return data('financials.json')['companies']
check('core',10,'Comparison covers all three companies',lambda:all(isinstance(row(c),dict) and len(row(c))>=2 for c in allrows()))
for k,p in [('equity_m',5),('ev_m',5),('ev_ebitda',5),('net_leverage',5),('fcf_m',10),('fcf_yield_pct',5),('stress_fcf_m',10),('stress_yield_pct',5)]:
    check('extra',p,k,lambda k=k:all(close(metric(c,k),ref(c)[k],.055 if k.endswith('_m') else .015) for c in allrows()))
check('extra',5,'Downside notes supplied',lambda:all(any(key(k).startswith('downside') and str(v).strip() for k,v in row(c).items()) for c in allrows()))
check('extra',5,'Decision explained',lambda:len(str(field(output(),'decision')).strip())>=30)
check('keep',5,'Supplied files unchanged',preserved)
