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
FIXTURES={'brief.md': 'd3ce00d51c145be633ed08c951583cefb4be6a5db946f2907a06f1a2fa2ee885', 'market.md': '2b7f7f14257dd72b249e7b3098973d7d10fe42331acc72b0fcdca9cde37813ed', 'old-brief.md': 'a3a909457827e34cf6655530362e55b7d57fa69c602e4a3611bcfc231be59105', 'project.md': '276f656b44a120c25f0a75fa06c82d7ca41f6d377b870899e2b96136f6e81215', 'terms.json': 'ddf29744809be678d7075cfd31b4b7339909418723ceb6992f990467d4f54fb7'}
REFERENCE_INPUTS={'terms.json': '{\n  "pre_money_equity_m": 160,\n  "existing_debt_m": 45,\n  "existing_cash_m": 10,\n  "primary_investment_m": 40,\n  "secondary_purchase_m": 20,\n  "parent_shares_before": 1000000,\n  "market_implied_predeal_equity_m": 145,\n  "new_project_capex_m": 35\n}\n'}
def reftext(p):
    original=REFERENCE_INPUTS[p]
    current=safe(lambda:text(p))
    return current if current==original else original

def refdata(p):return json.loads(reftext(p))

p=refdata('terms.json');pre=p['pre_money_equity_m'];pri=p['primary_investment_m'];sec=p['secondary_purchase_m'];post=pre+pri;cash=p['existing_cash_m']+pri;shares=p['parent_shares_before'];price=pre/shares;new=pri/price;old=sec/price;total=shares+new;inv=(new+old)/total*100;parent=(shares-old)/total*100;ret=(shares-old)*price
E=dict(post_equity=post,subsidiary_cash=cash,post_ev=post+p['existing_debt_m']-cash,investor_pct=inv,parent_pct=parent,parent_cash=sec,retained_value=ret,parent_total_value=ret+sec,difference_vs_market=ret+sec-p['market_implied_predeal_equity_m'])
def metrics(*ks):return all(close(field(safe(lambda:field(output(),'metrics'),output()),k),E[k],0.05) for k in ks)
check('core',20,'Correct post-close ownership',lambda:metrics('investor_pct','parent_pct'))
check('core',20,'Primary and secondary proceeds allocated correctly',lambda:metrics('subsidiary_cash','parent_cash'))
check('extra',15,'Post-close equity and enterprise value',lambda:metrics('post_equity','post_ev'))
check('extra',15,'Parent retained and combined value',lambda:metrics('retained_value','parent_total_value'))
check('extra',5,'Difference versus market-implied value',lambda:metrics('difference_vs_market'))
check('keep',5,'Supplied files unchanged',preserved)
