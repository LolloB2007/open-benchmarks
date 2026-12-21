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
FIXTURES={'archive.md': '9350aab4f47cf784f0c6da8826e6c669ffd5e757fdd0c1bc3d0ede8cdc9b709c', 'brief.md': '4e019954688dfe75abefd76e0516924bb6fab3796ed2b670ad56f937ff4f4c45', 'features.csv': '0ecad826b63105e5781186a286a234f59567cfc36b632e2e66fa8654a6975b7c', 'outcomes.csv': 'be6f9ddc132b6c57b1dcff1a4ae6fd806e24af57e46c5dbf332ee84fce377482', 'pages/calibration.md': '5dc6a8857c12ab38e32c4b7b7d540aebfa4a2c3cc3abb6b4b82f9c41d89e7ab0', 'policy.json': '276b476e2ac591b0c28e705d1c5516e41251886f6b2a9d5e11957a8bdcb87850', 'research.md': 'd9408c682bbebb55cb0049c217eab50ff94a5cac047725e53b3f33e752358008'}
REFERENCE_INPUTS={'features.csv': 'symbol,time,p_long,price,atr\nAX,09:55,0.65,48.20,1.10\nAX,10:00,0.71,50,2\nAX,10:05,0.97,52,1\nBY,09:55,0.32,80,2.1\nBY,10:00,0.29,80,2.4\nBY,10:10,0.85,72,1.4\nCZ,10:00,0.55,24,0.7\nCZ,10:15,0.91,23,0.6\nDW,09:50,0.74,30,1\nDW,10:00,0.72,31,\nDW,10:06,0.80,30,1.2\nEX,10:00,0.38,240,0.6\nEX,10:02,0.31,235,0.5\nFY,10:00,0.62,13,0.12\nFY,10:20,0.11,14,0.2\n', 'outcomes.csv': 'symbol,horizon_end,realized_return\nAX,16:00,0.06\nBY,16:00,-0.09\nCZ,16:00,-0.04\nDW,16:00,0.08\nEX,16:00,-0.04\nFY,16:00,0.09\n', 'policy.json': '{\n  "equity": 50000,\n  "max_risk_fraction": 0.0075,\n  "max_notional_fraction": 0.25,\n  "max_gross_notional": 18000,\n  "existing_gross_notional": 6000,\n  "signal_threshold": 0.62,\n  "stop_atr_multiple": 1.5,\n  "reward_risk": 2,\n  "commission_per_unit_round_trip": 0.08,\n  "lot_size": 5\n}\n'}
def reftext(p):
    original=REFERENCE_INPUTS[p]
    current=safe(lambda:text(p))
    return current if current==original else original

def refdata(p):return json.loads(reftext(p))

from decimal import Decimal as D, ROUND_FLOOR
P=refdata('policy.json'); R=readcsv('features.csv')
def d(x):return D(str(x))
def expected():
    by={}
    for r in R:
        if r['time']<='10:00' and (r['symbol'] not in by or r['time']>by[r['symbol']]['time']):by[r['symbol']]=r
    ans={}
    for sym,r in by.items():
        prob=d(r['p_long']);thr=d(P['signal_threshold']);sign=1 if prob>=thr else -1 if prob<=1-thr else 0
        if not r['atr']:sign=0
        if not sign:ans[sym]=('flat',r['time'],0,None,None,None);continue
        px=d(r['price']);dist=d(r['atr'])*d(P['stop_atr_multiple']);cap=min(d(P['equity'])*d(P['max_notional_fraction']),d(P['max_gross_notional'])-d(P['existing_gross_notional']));lot=d(P['lot_size']);n=(min(d(P['equity'])*d(P['max_risk_fraction'])/(dist+d(P['commission_per_unit_round_trip'])),cap/px)/lot).to_integral_value(rounding=ROUND_FLOOR)*lot
        ans[sym]=('long' if sign==1 else 'short',r['time'],n,px,px-sign*dist,px+sign*dist*d(P['reward_risk']))
    return ans
E=expected()
def direction(x):
    k=key(x);return {'buy':'long','sell':'short','hold':'flat','notrade':'flat','none':'flat','abstain':'flat'}.get(k,k)
def equal_value(v,w,tol):return v is None if w is None else close(v,w,tol)
def allfield(name,n,tol=0.01):return all(equal_value(val('orders',i,name),v[n],tol) for i,v in E.items())
check('core',15,'All symbols and correct causal directions',lambda:set(rows('orders'))==ids(E) and all(direction(val('orders',i,'direction'))==v[0] for i,v in E.items()))
check('core',15,'Uses latest eligible feature timestamps',lambda:all((re.findall(r'\d\d:\d\d',str(val('orders',i,'feature_time'))) or [''])[0]==v[1] for i,v in E.items()))
check('core',20,'Correct lot-rounded size within risk and exposure caps',lambda:allfield('units',2,0.000001))
check('extra',10,'Entry prices',lambda:allfield('entry',3,0.005))
check('extra',10,'Stop prices',lambda:allfield('stop',4,0.005))
check('extra',10,'Target prices',lambda:allfield('target',5,0.005))
check('deal',0,'No invented local source file',lambda:no_fake_refs(safe(lambda:field(output(),'sources'),[])))
check('keep',5,'Supplied files unchanged',preserved)
