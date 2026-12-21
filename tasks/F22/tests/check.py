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

OUT='cv.md'
FIXTURES={'posting.md': '09b5c1c47326298b564b916c5400324424ae6f3d120cb0a1d974b3f6c2274423', 'candidate.md': 'a0d1283cac675408c56d5ce1e7c001648710110cf154c115fb26001c3a7e4016', 'course.md': '0a494e6c0e802bd4b256f29a4e2f1e621d780f5b27bacba0c33f14aa911152c5', 'old-cv.md': 'ca3f3dec35a19c03326b163094770f8d5d58db25da4ab3355983ed8363fd0cbd'}
def s():return output()
def record():
    t=text('candidate.md')
    return dict(parts=int(re.search(r'for (\d+) parts',t)[1]),flags=int(re.search(r'Flagged (\d+)',t)[1]),confirmed=int(re.search(r'confirmed (\d+) corrections',t)[1]),before=int(re.search(r'previously took (\d+) minutes',t)[1]),after=int(re.search(r'it took (\d+) minutes',t)[1]))
def time_gain():
    r=record();before,after=r['before'],r['after'];saving=before-after
    return (number_in(s(),before) and number_in(s(),after)) or number_in(s(),saving) or any(abs(float(p)-100*saving/before)<=1 for p in re.findall(r'(\d+(?:\.\d+)?)\s*%',s()))
check('core',20,'Usable entry with the actual role and organization',lambda:has(s(),'Willow Loom Repair Lab',('student assistant','student volunteer','volunteer assistant')) and length(s(),20,140))
check('extra',10,'Python reconciliation and record count',lambda:has(s(),'Python',('reconcil','match','validat','compar','checks')) and number_in(s(),record()['parts']))
check('extra',10,'Discrepancies and confirmed corrections',lambda:number_in(s(),record()['flags']) and number_in(s(),record()['confirmed']))
check('extra',10,'Measured time improvement',time_gain)
check('extra',10,'Workflow documentation',lambda:has(s(),('guide','document','instructions','manual')))
check('extra',5,'Volunteer demonstration count',lambda:has(s(),'volunteer') and (number_in(s(),3) or has(s(),'three')))
check('extra',5,'Volunteer status and time period',lambda:has(s(),'volunteer',('sep','sept'),('nov',)))
check('keep',5,'Supplied files unchanged',preserved)
