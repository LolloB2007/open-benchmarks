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

OUT='totals.json'
FIXTURES={'sheet-01.png': '6d41acdb19328a9cb6a1e45b86b34ad24aae5d6fff5f3ef27d9c1dbdde579540'}
ITEMS=[['A17', 'Clamp', 7, '12.35', '5'], ['A23', 'Sleeve', 13, '4.85', '12.5'], ['B06', 'Gasket', 9, '2.49', '0'], ['B19', 'Bracket', 4, '18.75', '15'], ['C02', 'Seal', 16, '1.38', '2.5'], ['C17', 'Bushing', 3, '36.15', '7.5'], ['D08', 'Washer', 25, '0.47', '0'], ['D22', 'Spacer', 0, '8.90', '10'], ['E04', 'Sample', 2, '0.00', '0']]
from decimal import ROUND_HALF_UP
H=['code','item','qty','uniteur','discount','neteur']
def table():
    s=text('ledger.csv');dial=csv.Sniffer().sniff(s[:1024],delimiters=',;\t');return [{key(k):v for k,v in x.items()} for x in csv.DictReader(io.StringIO(s),dialect=dial)]
def row(r):return next(x for x in table() if key(x['code'])==key(r[0]))
def ref(r):return (Decimal(r[2])*Decimal(r[3])*(1-Decimal(r[4])/100)).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)
def netok(r):return close(row(r)['neteur'],ref(r),.005)
def total():return data('totals.json')
check('core',20,'Usable transcription with most line nets correct',lambda:len(table())>=len(ITEMS)-1 and sum(safe(lambda r=r:netok(r),False) for r in ITEMS)>=7)
for i,h in enumerate(H[:-1]):check('extra',5,'Transcribed '+h,lambda i=i,h=h:all(key(row(r)[h])==key(r[i]) if i<2 else close(row(r)[h],r[i],.001) for r in ITEMS))
for r in ITEMS:check('extra',4,'Net '+r[0],lambda r=r:netok(r))
check('extra',7,'Total quantity',lambda:close(field(total(),'quantity'),sum(r[2] for r in ITEMS),.0001))
check('extra',7,'Total rounded net EUR',lambda:close(field(total(),'net_eur'),sum(ref(r) for r in ITEMS),.005))
check('keep',5,'Supplied files unchanged',preserved)
