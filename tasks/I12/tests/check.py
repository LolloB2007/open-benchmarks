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
FIXTURES={'page-01.png': '5258c79b6e716dcf1f5b6c81445b878586176335e6a998fe00edd2a0bff1fd9c', 'page-02.png': '3dfd7b4440880df36855035c05877b5967914e4616005728cce30c16fa59c6f8'}
EXPECTED={'poster': {'title': 'Riparare insieme', 'date': '2026-11-21', 'start': '14:30', 'end': '17:15', 'location': 'Sala Rovere, Centro Lireno', 'seats': 36, 'registration_deadline': '2026-11-18', 'email': 'laboratorio@lireno.example', 'price_eur': 0}, 'note': {'form': 'CL-82', 'delivery_date': '2026-11-19', 'responsible': 'Mara Vellin', 'material': '12 kit di minuteria', 'storage': 'Armadio 4, piano terra', 'pickup_date': '2026-11-23', 'pickup_time': '09:15', 'deposit_eur': 48}}
def val(section,k):return field(field(output(),section),k)
def date(v):
    import datetime
    s=norm(v);m=re.search(r'(\d{1,2})\s+novembre\s+(\d{4})',s)
    if m:return f'{m[2]}-11-{int(m[1]):02}'
    for fmt in ('%Y-%m-%d','%d/%m/%Y','%d-%m-%Y'):
        try:return datetime.datetime.strptime(s,fmt).date().isoformat()
        except ValueError:pass
    return s
def eq(section,k):
    x=val(section,k);w=EXPECTED[section][k]
    if k in ('date','registration_deadline','delivery_date','pickup_date'):return date(x)==w
    if k in ('start','end','pickup_time'):
        m=re.fullmatch(r'\s*(\d{1,2})[:.](\d{2})\s*',str(x));return bool(m) and f'{int(m[1]):02}:{m[2]}'==w
    if isinstance(w,int):
        if isinstance(x,str) and re.search(r',\d{1,2}\s*$' ,x):x=x.replace(',','.')
        return close(x,w,.001)
    if k=='location':return has(x,'Sala Rovere','Centro Lireno')
    if k=='storage':return has(x,'Armadio 4','piano terra')
    if k=='form':return key(w) in key(x)
    return key(x)==key(w)
def count():return sum(safe(lambda s=s,k=k:eq(s,k),False) for s,d in EXPECTED.items() for k in d)
check('core',10,'Both documents substantially transcribed',lambda:count()>=12)
for s,d in EXPECTED.items():
    for k in d:check('extra',5,s+' '+k,lambda s=s,k=k:eq(s,k))
check('keep',5,'Supplied files unchanged',preserved)
