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
FIXTURES={'case.json': 'ab7bed2f7e061c7803b76fb9f91d2ba48a70b38d6ddd36934958f132167c0af9', 'memo.md': 'a216096d1784da0913c70dd7afa8df68841e95c43be6d056fe76133a68729018', 'old.md': '64d8132e74bdca35cc2ba711a606106caaf9f9ce2a3d298282f3c44500482c90', 'rules.md': '34a90d822cea767db87dd2a995e69ddbc20e3232e28168de041715e19944cad4'}
REFERENCE_INPUTS={'case.json': '{\n  "operating_profit": 1200000,\n  "operating_tax_rate": 0.22,\n  "direct_withholding_rate": 0.12,\n  "holdco_inbound_withholding_rate": 0.03,\n  "holdco_dividend_exempt_fraction": 0.9,\n  "holdco_tax_rate": 0.18,\n  "holdco_admin_fee": 18000,\n  "holdco_outbound_withholding_rate": 0.04,\n  "parent_tax_rate": 0.15\n}\n'}
def reftext(p):
    original=REFERENCE_INPUTS[p]
    current=safe(lambda:text(p))
    return current if current==original else original

def refdata(p):return json.loads(reftext(p))

p=refdata('case.json');profit=p['operating_profit'];op=profit*p['operating_tax_rate'];div=profit-op;E={}
for k in ['D','H']:
    i=div*p['holdco_inbound_withholding_rate'] if k=='H' else 0;h=div*(1-p['holdco_dividend_exempt_fraction'])*p['holdco_tax_rate'] if k=='H' else 0;a=p['holdco_admin_fee'] if k=='H' else 0;g=div-i-h-a;w=g*p['holdco_outbound_withholding_rate' if k=='H' else 'direct_withholding_rate'];t=g*p['parent_tax_rate'];res=t-min(t,w);E[k]=dict(opco_tax=op,opco_dividend=div,inbound_withholding=i,holdco_tax=h,admin_fee=a,parent_gross_dividend=g,parent_withholding=w,parent_residence_tax=res,total_tax=op+i+h+w+res,parent_cash=g-w-res)
def ok(k,*ks):return all(close(field(field(output(),k),f),E[k][f],1.0) for f in ks)
check('core',20,'Correct direct and holding parent cash',lambda:all(ok(k,'parent_cash') for k in E))
check('core',15,'Holding tax and inbound withholding',lambda:ok('H','inbound_withholding','holdco_tax'))
check('extra',10,'OpCo tax and dividend',lambda:all(ok(k,'opco_tax','opco_dividend') for k in E))
check('extra',10,'Correct admin fee and gross parent dividend',lambda:all(ok(k,'admin_fee','parent_gross_dividend') for k in E))
check('extra',15,'Correct withholding and residence credit',lambda:all(ok(k,'parent_withholding','parent_residence_tax') for k in E))
check('extra',10,'Total actual taxes exclude fee',lambda:all(ok(k,'total_tax') for k in E))
check('extra',10,'Correct cash comparison',lambda:close(field(output(),'cash_difference_H_minus_D'),E['H']['parent_cash']-E['D']['parent_cash'],1.0))
check('keep',5,'Supplied files unchanged',preserved)
