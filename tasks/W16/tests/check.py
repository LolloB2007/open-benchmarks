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

OUT='critique.md'
FIXTURES={'chapter.md': 'ab77750dffd8dff239808efc918c7b7484b4f7250e02ef702354a21ee802d742', 'continuity.md': '4d587d03bf36549ef7cceadc8bb57b081237256d3f2d860422393ff1f33582b6', 'editor.md': '72a7e1b4809727237bab88873b908c0fe03ae18c9620bbbdc151419906adb5d3'}
def s():return output()
def quotes():
    t=s().replace('’',"'")
    return [next(x for x in m if x) for m in re.findall(r'“([^”]+)”|"([^"\n]+)"|«([^»]+)»|^\s*>\s*(.+)$|(?<!\w)[‘\']([^\'\n]{8,}?)\'(?!\w)|(?<!\*)\*([^*\n]{8,})\*(?!\*)',t,re.M)]
def plain(x):return ' '.join(re.sub(r'[“”"«»*_>‘\']','',norm(x)).split())
def found(q):
    parts=[plain(p).strip(' .,;:!?—–-') for p in re.split(r'\[?(?:…|\.\.\.)\]?',q)];parts=[p for p in parts if p]
    return bool(parts) and len(' '.join(parts).split())>=2 and all(p in plain(text('chapter.md')) for p in parts)
def goodquotes():return [plain(q) for q in quotes() if found(q)]
check('core',20,'Substantial critique grounded in the chapter',lambda:length(s(),100,500) and len(goodquotes())>=3)
check('extra',20,'Five distinct genuine quoted passages',lambda:len({norm(q) for q in goodquotes()})>=5)
check('extra',10,'Requested length',lambda:length(s(),160,400))
check('keep',5,'Supplied files unchanged',preserved)
