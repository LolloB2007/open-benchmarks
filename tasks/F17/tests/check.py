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

OUT='quiz.json'
FIXTURES={'quiz-plan.md': 'a9e57d49889d35332fa7d81a04430f666d79a38be1861e7219b08b60290742e3', 'course.md': 'e4538ebd88f94b57b48c7a50ca1dc77a5ffc950c60da6d5ea6f54b2a9a3b602f', 'old-examples.md': '4dbf5d77ae967e439f14bf9893d91fdce9cb108ce1d8c04fcb7661621c0f5049'}
def q(t):return rows(output(),'questions')[key(t)]
def compute(t):
    v={k:num(x) for k,x in field(q(t),'inputs').items()}
    if not all(x>0 for x in v.values()):raise ValueError('inputs')
    if t=='MARGIN':
        a,b=v['revenue'],v['cost'];return [(a-b)/a,(a-b)/b,b/a,a/b]
    if t=='CHANGE':
        a,b=v['initial'],v['final'];return [(b-a)/a,(b-a)/b,b/a,(a-b)/a]
    if t in ('COMPOUND','PV'):
        r,n=v['rate'],v['periods'];assert n>=2 and n.is_integer()
        if t=='COMPOUND':
            a=v['principal'];return [a*(1+r)**n,a*(1+r*n),a*(1+r),a*((1+r)**n-1)]
        a=v['future'];return [a/(1+r)**n,a*(1+r)**n,a/(1+r),a/(1+r*n)]
    a,b,w,z=[v[k] for k in ('a','b','wa','wb')];assert w!=z
    return [(a*w+b*z)/(w+z),(a+b)/2,a*w+b*z,(a*z+b*w)/(w+z)]
def opts(t):return field(q(t),'options')
def valid(t):
    o=opts(t);return len(o)==4 and len({key(field(x,'label')) for x in o})==4 and len({round(num(field(x,'value')),2) for x in o})==4 and len({round(x,2) for x in compute(t)})==4
check('core',15,'Five usable distinct-option questions',lambda:len(rows(output(),'questions'))==5 and sum(safe(lambda t=t:valid(t) and bool(field(q(t),'question').strip()),False) for t in ['MARGIN','CHANGE','COMPOUND','PV','WEIGHT'])>=4)
for t,prefix in [('MARGIN','M'),('CHANGE','C'),('COMPOUND','G'),('PV','P'),('WEIGHT','W')]:
    def correct(t=t):
        o=next(x for x in opts(t) if key(field(x,'label'))==key(field(q(t),'correct')));return close(field(o,'value'),compute(t)[0],.00501) and field(o,'misconception') in (None,'')
    check('extra',4,t+' correct answer',correct)
    for j in range(1,4):
        def wrong(t=t,prefix=prefix,j=j):
            o=next(x for x in opts(t) if key(field(x,'misconception'))==key(prefix+str(j)));return close(field(o,'value'),compute(t)[j],.00501)
        check('extra',3,t+' misconception '+str(j),wrong)
check('keep',5,'Supplied files unchanged',preserved)
