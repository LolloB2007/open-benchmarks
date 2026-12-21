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

OUT='README.md'
FIXTURES={'old-readme.md': '3f14bc4243d78ca794172f524db398442a118542fa17eefb6fa1ff9f66f3a945', 'config.example.json': 'e5527f66f0c254cda6ee66fddb1923ad552619ae745092bed6f425a82e4db672', 'binlog.py': '1521fb2f53745704e3c8c12c5426430dd8fd6f3c4a2c5ce91321f94e84dc2777', 'sample/movements.csv': '4b22ffd67b64713dff107cccd403587d7ca3f4e3305607f2e8b8a9ffa9c6b772', 'docs/maintainer.md': '1f52f6cd65878375fff78a76256c4720d47eef2eb159d0722b92260415fffa33', 'docs/old-deploy.md': 'bc647fea13a045dbd4a83ebf56eb77a9c995b49feac417ae8f446d8d329ee18e'}
import subprocess, tempfile, shutil, os

def s():return output()
def expected():
    site=data('config.example.json')['site'];counts={}
    for r in csv.DictReader(io.StringIO(text('sample/movements.csv'))):
        if r['site']==site:counts[r['part']]=counts.get(r['part'],0)+int(r['delta'])
    return {'site':site,'net_by_part':counts,'net_total':sum(counts.values())}
def run_docs():
    blocks=re.findall(r'```(?:bash|sh|shell)\s*\n(.*?)```',s(),re.S|re.I)
    if not blocks:return False
    # Try individual runnable quick-start blocks, and consecutive setup/run blocks.
    # Other examples in a README (e.g. custom data) must not invalidate a working quick-start.
    for first in range(min(len(blocks),8)):
        with tempfile.TemporaryDirectory(prefix='binlog-readme-') as td:
            d=Path(td)
            for path in FIXTURES:
                dest=d/path;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(APP/path,dest)
            for b in blocks[first:first+4]:
                commands='\n'.join(re.sub(r'^\s*\$\s+','',line) for line in b.splitlines() if not re.match(r'\s*(?:\$\s+)?cd\s+\S+\s*$',line))
                try:
                    p=subprocess.run(['bash','-e','-c',commands],cwd=d,env={'PATH':'/usr/bin:/bin','HOME':td,'LANG':'C.UTF-8','PYTHONDONTWRITEBYTECODE':'1'},capture_output=True,timeout=5)
                except subprocess.TimeoutExpired:
                    break
                if p.returncode:break
                for f in d.rglob('*.json'):
                    try:
                        if json.loads(f.read_text())==expected():return True
                    except (OSError,ValueError):pass
    return False
check('core',45,'Documented commands run successfully from a clean copy',lambda:run_docs())
check('extra',10,'Purpose and CSV format',lambda:has(s(),('inventory','stock'),('movement','delta'),'site','part','delta'))
check('extra',10,'Prerequisites and offline operation',lambda:has(s(),('python 3','python3'),('standard library','no external','no third-party','no packages','no dependencies')))
check('extra',15,'Expected sample result',lambda:number_in(s(),expected()['net_total']) and all(number_in(s(),v) for v in expected()['net_by_part'].values()) and has(s(),expected()['site']))
check('extra',10,'Own data instructions',lambda:has(s(),'--input','--output',('config','site')))
check('keep',5,'Supplied files unchanged',preserved)
