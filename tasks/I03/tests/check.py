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

OUT='ledger.csv'
FIXTURES={'page-01.png': 'b1f2111132f3450c13f0e70b49fa07d1e9a2b240c715c64af782b6b49227a642', 'page-02.png': '8d5446cc427bbcfaa41d4db688d8ba8d6fb97075ba7f01217572200dfd291a28'}
EXPECTED=[['M-104', 'Dovek', '12', '2.40', '28.80', 'A'], ['M-108', 'Sarn', '8', '3.15', '25.20', 'B'], ['M-111', 'Orel', '0', '4.75', '0.00', 'A'], ['M-119', 'Velka', '17', '1.25', '21.25', 'C'], ['M-123', 'Neris', '4', '12.80', '51.20', 'B'], ['M-127', 'Leth', '3', '0.95', '2.85', 'A'], ['M-130', 'Hedra', '-2', '5.40', '-10.80', 'R'], ['M-134', 'Rusk', '11', '2.05', '22.55', 'C'], ['M-139', 'Taven', '6', '—', '—', 'P'], ['M-143', 'Brel', '14', '1.60', '22.40', 'A'], ['M-147', 'Iven', '5', '7.25', '36.25', 'B'], ['M-152', 'Kova', '1', '19.90', '19.90', 'C'], ['M-156', 'Veyra', '9', '3.30', '29.70', 'A'], ['M-160', 'Sovel', '2', '8.05', '16.10', 'B']]
HEAD=['code','depot','units','rate','amount','class']
def table():
    s=text(OUT); dialect=csv.Sniffer().sniff(s[:1024],delimiters=',;\t');r=csv.DictReader(io.StringIO(s),dialect=dialect);return [{key(k):v for k,v in row.items()} for row in r]
def locate(code):return next(r for r in table() if key(r['code'])==key(code))
def eq(v,w,i):
    if w=='—':return norm(v) in ('','—','–','-','null','n/a','na','none')
    return close(v,float(w),.0001) if i in (2,3,4) else key(v)==key(w)
def cell(r,i):return eq(locate(r[0])[HEAD[i]],r[i],i)
def found():return sum(safe(lambda r=r:bool(locate(r[0])),False) for r in EXPECTED)
check('core',10,'Both pages substantially transcribed',lambda:found()>=12)
for r in EXPECTED:
    for i,h in enumerate(HEAD):check('extra',1,r[0]+' '+h,lambda r=r,i=i:cell(r,i))
check('extra',1,'No duplicate or extra data rows',lambda:len(table())==len(EXPECTED) and len({key(r['code']) for r in table()})==len(EXPECTED))
check('keep',5,'Supplied files unchanged',preserved)
