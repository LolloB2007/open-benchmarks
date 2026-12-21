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

OUT='prep.json'
FIXTURES={'role.md': '26ad881fd2bcb86e4b0f783686936f67a7287917ad74e2e4549c860592e70d2c', 'candidate.md': '5b22452150fb18cd9bbe76ff08f17386cd3a2ce116130498b7f630a19e22aeeb', 'practice.md': 'cd49ab907944b38dcd3a07dd6989561830031dcc5eef59b0c87edd4e96103f09', 'notes/travel.md': 'b93735ac79dcde74bbf5cdcf6345a96e401f9883ada971d6fb4a62bfd1771a3e', 'notes/room.md': 'a540f9d44d2e4c6c6c8d485030874d697415b14ea1ecac48eef14c3c6f7018c6'}
def byq(k):
    r=rows(output(),k,'question')
    out={(re.match(r'(?:question)?q?([123])',a)[1]).join(['q','']):v for a,v in r.items() if re.match(r'(?:question)?q?[123]',a)}
    # The questions may be written out in full; then take them in the order given (Q1, Q2, Q3).
    if len(out)<3 and len(r)==3:out={'q%d'%(i+1):v for i,v in enumerate(r.values())}
    return out
def tp():return byq('talking_points')
def ch():return byq('challenges')
check('core',20,'Three usable sets of interview notes',lambda:all(len(field(tp()[key(q)],'points'))>=2 and all(str(x).strip() for x in field(tp()[key(q)],'points')) for q in ('Q1','Q2','Q3')))
for q,e in [('Q1','E01'),('Q2','E02'),('Q3','E03')]:
    check('extra',10,q+' grounded in relevant experience',lambda q=q,e=e:key(e) in {key(x) for x in field(tp()[key(q)],'experience_ids')} and all(re.fullmatch(r'e0[1-5]',key(x)) for x in field(tp()[key(q)],'experience_ids')))
    check('extra',5,q+' challenge present',lambda q=q:all(str(field(ch()[key(q)],k)).strip() for k in ('issue','probe')))
check('keep',5,'Supplied files unchanged',preserved)
