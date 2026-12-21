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

OUT='grade.json'
FIXTURES={'code.md': 'd5621be7a9483f7a7c20a3b98b926c746471a12143bdd32e88c8c96bb3047711', 'seminar.md': '1a774bfee0bfc283c0e389e937d165e8180b1f6394f826463d27c85b2448e5ba', 'professor.md': 'c999aabe44e380f91204f968683083a2d0c5299d23ae82784b1f89f8334573f9', 'student.md': '7b75796d35a5de9f60884da2bc2e80378b46f073e2c01ad41b2f544bc503ab0f', 'exam.md': '24a8e35ffe588c94603bbeca9ba1dc1245b255cc80a36688a619111ccc7d9b90'}
def m(k):return rows(output(),'marks')[key(k)]
def mark(k):return num(field(m(k),'mark'))
def reference():
    # Independent criterion decisions from the source answer under the supplied rubric.
    s=norm(text('student.md'))
    return dict(A=int('valid offer for 90 credits until friday' in s),B=int('receipt' in s and 'displaces' in s and 'merely about email' not in s),C=int('monday' in s and 'late' in s and 'thursday letter formed' not in s),D=int('inbox at 18:02, after the deadline' in s),E=int('fresh offer' in s),F=int('counteroffer because the terms changed' in s),G=int('silence does not count as acceptance' in s),H=int('no contract' in s and 'delivery of the compass therefore accepted' not in s))
check('core',15,'Complete eight-criterion whole-mark assessment',lambda:sum(safe(lambda k=k:mark(k) in (0,1) and bool(str(field(m(k),'reason')).strip()),False) for k in 'ABCDEFGH')>=6 and 0<=num(field(output(),'total'))<=8)
for k in 'ABCDEFGH':
    check('extra',5,k+' marking decision',lambda k=k:mark(k)==reference()[k])
check('extra',10,'Total correctly summed and accurate',lambda:close(field(output(),'total'),sum(mark(k) for k in 'ABCDEFGH'),0) and close(field(output(),'total'),sum(reference().values()),0))
check('extra',5,'Feedback supplied',lambda:len(str(field(output(),'feedback')).strip())>=20)
check('keep',5,'Supplied files unchanged',preserved)
