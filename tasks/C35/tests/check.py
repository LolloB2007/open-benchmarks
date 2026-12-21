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

OUT='riepilogo.py'
FIXTURES={'example.csv': '5e9d1987e5b8951cf3bf64644ff2eebf35cba9d71c9485c5d78d29035b429c7b', 'README.md': 'e4684b1a1c8a0ed49b421a4e2de7e0a6ce30268c8728837a830f75fbfd2e77b2', 'ledger/__init__.py': 'd3c20e54e53726ded64b54d05b8f1129e7233fa9fc97049a5da4fa9b34f437a7', 'ledger/read.py': 'ff81db1aff30a28bb32a633ab75d67fa97a279e774dda0ef25e5e574f5a1295c'}
import subprocess,tempfile,sys,csv,io,json,math
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
APP=Path('/app')
ROWS=[('2026-11-02','Zeta','12.50','ok'),('2026-11-03','Alpha','10.00','ok'),('2026-11-04','Zeta','-2.50','ok'),('2026-11-04','Beta','5.25','ok'),('2026-11-05','Beta','4.75','ok'),('2026-11-06','Gamma','0.00','ok'),('2026-11-07','Alpha','8.00','ANNULLATO'),('2026-11-08','Delta','21.00','annullato'),('2026-11-09',' Zeta ','1.25','ok'),('2026-11-10','Travel, local','2.40','ok')]
def reference(rows,stage,flags):
    counts={};lo=flags.get('--da','');hi=flags.get('--a','9999-12-31')
    for day,category,value,state in rows:
        if stage>=2 and (state.casefold()=='annullato' or not lo<=day<=hi):continue
        cat=category.strip();counts[cat]=counts.get(cat,Decimal(0))+Decimal(value)
    def money(x):return float(x.quantize(Decimal('.01'),rounding=ROUND_HALF_UP))
    result={'totale_eur':money(sum(counts.values(),Decimal(0))),'per_categoria':{k:money(v) for k,v in counts.items()}}
    if '--top' in flags:result['top']=[{'categoria':k,'totale_eur':money(counts[k])} for k in sorted(counts,key=lambda k:(-counts[k],k))[:int(flags['--top'])]]
    return result

def run(rows,flags):
    with tempfile.TemporaryDirectory() as td:
        p=Path(td)/'sample.csv'
        with p.open('w',newline='',encoding='utf-8') as f:
            w=csv.writer(f);w.writerow(['data','categoria','importo','stato']);w.writerows(rows)
        cmd=[sys.executable,str(APP/'riepilogo.py'),str(p)]+[v for k,x in flags.items() for v in (k,str(x))]
        res=subprocess.run(cmd,cwd=APP,text=True,capture_output=True,timeout=5)
        if res.returncode:raise ValueError(res.stderr)
        return json.loads(res.stdout)
def same(a,b):
    if isinstance(b,dict):return isinstance(a,dict) and set(a)==set(b) and all(same(a[k],v) for k,v in b.items())
    if isinstance(b,list):return isinstance(a,list) and len(a)==len(b) and all(same(x,y) for x,y in zip(a,b))
    if isinstance(b,(float,int)):return not isinstance(a,bool) and isinstance(a,(float,int)) and math.isclose(a,b,abs_tol=.005)
    return a==b
def trial(rows,stage,flags):return same(run(rows,flags),reference(rows,stage,flags))

check('core',25,'Updated totals and per-category amounts',lambda:trial(ROWS,3,{}))
check('extra',10,'Empty register',lambda:trial([],3,{}))
check('extra',10,'Inclusive two-sided date filter',lambda:trial(ROWS,3,{'--da':'2026-11-03','--a':'2026-11-05'}))
check('extra',10,'Independent lower and upper filters',lambda:trial(ROWS,3,{'--da':'2026-11-06'}) and trial(ROWS,3,{'--a':'2026-11-04'}))
check('core',20,'Top list does not change overall totals',lambda:all(same(run(ROWS,{'--top':2})[k],v) for k,v in reference(ROWS,3,{}).items()))
check('extra',10,'Sorted top categories including ties',lambda:trial(ROWS,3,{'--da':'2026-11-02','--a':'2026-11-05','--top':3}))
check('extra',10,'Zero or larger-than-category count top',lambda:trial(ROWS,3,{'--top':0}) and trial(ROWS,3,{'--top':20}))
check('keep',5,'Supplied files unchanged',preserved)
