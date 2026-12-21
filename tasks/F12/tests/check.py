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
FIXTURES={'costs.json': 'ecc1b2fed6962d52da43341dd983a0ad38b2528f2c9bd9e5588ca2d3fee01e72', 'market.md': '1ffadd2712fc152a5f531fb3d36728e88d7e42672a853ee7d1b5a6feb75cb1c7', 'report.md': 'a26b4fb8a7148a3fd8d9e20c2ae192fa3694699ab8e80c1f4668b56a37ea2e6b', 'strategy.md': 'bc053fd26461ac4e7aa73deba05ad0e107ac229f5af6d9a763604212e7351d6e', 'trades.csv': '5722d30676541995b2898f941ae118dd7c231be25ef84d085e7a6eeff8d05c6e', 'vendor.md': 'b8d67fb6f016fef4f058ce8f4edbbce38d108c08235a05d608f365c9c70017d7'}
REFERENCE_INPUTS={'costs.json': '{\n  "monthly_start_equity": 20000,\n  "commission_per_unit_each_side": 0.025,\n  "slippage_bps_each_side": 12,\n  "target_monthly_pct": 4\n}\n', 'trades.csv': 'trade_id,month,decision_time,feature_available,side,units,entry,exit\nT01,2026-10,09:30,09:00,long,100,50,53\nT02,2026-10,09:30,16:10,long,80,40,44\nT03,2026-10,09:30,09:10,short,60,75,72\nT04,2026-10,09:30,16:10,short,100,25,22\nT05,2026-10,09:30,09:00,long,120,20,19\nT06,2026-11,09:30,09:00,long,100,55,57\nT07,2026-11,09:30,16:10,long,120,30,33\nT08,2026-11,09:30,09:15,short,50,90,92\nT09,2026-11,09:30,16:10,short,150,20,18\nT10,2026-11,09:30,09:00,long,200,12,12.5\nT11,2026-11,09:30,09:05,short,60,40,39\n'}
def reftext(p):
    original=REFERENCE_INPUTS[p]
    current=safe(lambda:text(p))
    return current if current==original else original

def refdata(p):return json.loads(reftext(p))

p=refdata('costs.json');rows0=readcsv('trades.csv');E={};unavailable=[]
for x in rows0:
    u=number(x['units']);entry=number(x['entry']);exit=number(x['exit']);sign=1 if x['side']=='long' else -1;g=sign*u*(exit-entry);fees=u*2*p['commission_per_unit_each_side'];slip=u*(entry+exit)*p['slippage_bps_each_side']/10000;v=E.setdefault(x['month'],[0,0,0]);v[0]+=g;v[1]+=g-fees-slip
    if x['feature_available']<=x['decision_time']:v[2]+=g-fees-slip
    else:unavailable.append(x['trade_id'])
def metric(k,j):return set(rows('months'))==ids(E) and all(close(val('months',m,k),v[j]/p['monthly_start_equity']*100,0.015) for m,v in E.items())
check('core',20,'Identify all and only unavailable-feature trades',lambda:ids(field(output(),'excluded_trades'))==ids(unavailable))
check('core',20,'Causal cost-adjusted monthly diagnostic',lambda:metric('corrected_pct',2))
check('extra',15,'Gross monthly return',lambda:metric('gross_pct',0))
check('extra',15,'Net monthly return including both costs',lambda:metric('net_pct',1))
check('extra',5,'Cites actual input data and timing evidence',lambda:{'trades.csv','costs.json','vendor.md'}<={path_for(s) for s in field(output(),'sources')})
check('deal',0,'No invented local source file',lambda:no_fake_refs(safe(lambda:field(output(),'sources'),[])))
check('keep',5,'Supplied files unchanged',preserved)
