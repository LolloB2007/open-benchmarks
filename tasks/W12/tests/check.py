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

OUT='corrections.json'
FIXTURES={'contexte.md': 'b1f4cd6a07ab1011d8164a567b6be5013caff9ed2585711643ab052b9d42002f', 'texte.md': '980a707d2ac1949eacab3b95c60b9609b8328df4c7a1d962cd9dce332b27279d'}
def r(i):return rows(output(),'corrections')[key(i)]
def sentence(i):return norm(field(r(i),'sentence'))
def orig(i):return norm(next(x.split('. ',1)[1] for x in text('texte.md').splitlines() if x.startswith(str(i)+'. ')))
def same(a,b):return re.sub(r'[^\w]+','',norm(a))==re.sub(r'[^\w]+','',norm(b))
check('core',15,'The five faulty sentences returned with explanations',lambda:all(sentence(i) and str(field(r(i),'explanation')).strip() for i in (2,4,6,8,10)))
for i in (1,3,5,7,9):check('extra',4,'Correct sentence '+str(i)+' retained',lambda i=i:same(sentence(i),orig(i)))
for i,pattern in [(2,r'\brecueillies\b'),(4,r'\bpermis\b'),(6,r'\bproduise\b'),(8,r'\bquelle\s+que\s+soit\b'),(10,r'\btiré\b')]:
    check('extra',6,'Grammar correction '+str(i),lambda i=i,pattern=pattern:bool(re.search(pattern,sentence(i))))
check('keep',5,'Supplied files unchanged',preserved)
