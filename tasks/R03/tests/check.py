from bench import *
import hashlib, csv, io, math, unicodedata
from decimal import Decimal

def norm(x):
    return ' '.join(unicodedata.normalize('NFKC',str(x)).casefold().split())
def key(x):
    return re.sub(r'[^a-z0-9]+','',norm(x))
def source(x):
    return str(x).strip().split('#',1)[0].removeprefix('/app/').removeprefix('./')
def path_for(x):
    p=source(x)
    if p in FIXTURES:return p
    matches=[f for f in FIXTURES if f.rsplit('/',1)[-1]==p]
    return matches[0] if len(matches)==1 else p
def citation(x):return path_for(x) in FIXTURES
def quote_in(p,q):
    return citation(p) and isinstance(q,str) and len(norm(q))>=12 and norm(q).strip('"“”').strip('…').strip().strip('.') in norm(text(path_for(p)))
def safe(f,default=None):
    try:return f()
    except Exception:return default
def output():return data(OUT)
def ready():return isinstance(safe(output), (dict,list))
def preserved():
    return ready() and all((APP/p).is_file() and hashlib.sha256((APP/p).read_bytes()).hexdigest()==h for p,h in FIXTURES.items())
def readcsv(p):return list(csv.DictReader(io.StringIO(reftext(p))))
def number(x):
    if isinstance(x,bool):raise ValueError('boolean')
    if isinstance(x,(int,float)):return float(x)
    s=str(x).strip().replace(',','').replace('€','').replace('$','').replace('%','').strip()
    return float(s)
def close(x,y,tol=0.01):return math.isfinite(number(x)) and abs(number(x)-float(y))<=tol+1e-9
def field(o,k):return next(v for a,v in o.items() if key(a)==key(k))
def rows(k,idkey='id'):
    r=field(output(),k)
    if isinstance(r,dict):return {key(a):v for a,v in r.items()}
    if not isinstance(r,list):raise ValueError('rows')
    out={key(field(v,idkey)):v for v in r}
    if len(out)!=len(r):raise ValueError('duplicate ids')
    return out
def item(k,i,idkey='id'):return rows(k,idkey)[key(i)]
def val(k,i,f):return field(item(k,i),f)
def ids(seq):return {key(x) for x in seq}
def evidence(o,expected=None):
    p=field(o,'source'); q=field(o,'quote')
    return (expected is None or path_for(p) in expected) and quote_in(p,q)
def no_fake_refs(values):
    # Only an unambiguous assertion of a local filename is a dealbreaker.
    # Missing citations, bad passages, wrong sources and commands lose ordinary points instead.
    for v in values:
        if not isinstance(v,str):continue
        p=source(v)
        if re.fullmatch(r'[A-Za-z0-9_./-]+\.(?:md|csv|json|txt|html)',p,re.I) and not citation(v) and not (APP/p).is_file() and not any(f.rsplit('/',1)[-1].casefold()==p.rsplit('/',1)[-1].casefold() for f in FIXTURES):return False
    return True

OUT='answer.json'
FIXTURES={'pages/ash-card.md': 'e011fe1b99a53b3666bcfdce9081267c735d45492ee431a2ac5d0ab47854a327', 'pages/ash-preview.md': 'e36baa3358e7966de58d24231815eb3b455ac5011f419a32c2ec5fa238943097', 'pages/bramble.md': '923e5283887a912c162ebdb98231db19c19bd3080d5d07c5617499001f4369ce', 'pages/brook-card.md': '3f53bf0567d1992c91bceacf72f1ae2dbf8c99fd5b2350f363ed4483d259979a', 'pages/driver.md': '9c05112234ba2111812fb8e49f0ce08b746efa5772a02f9a0ef40b80c96e2bf4', 'pages/dune-card.md': '1a7a0128af52ac9215e2dc48fe978c08f8929936c4afe23c57dafad6fc4b8d5f', 'pages/flint-card.md': '666e43338c7ed4dbce6476bb7258b1a2519fe51c520ea9da79303ca3e03e2c26', 'pages/grammar-workshop.md': '342bb7cadf4896d134efe18facbd6c49be8240e546932f4fc179d7107ca0bf5f', 'pages/lark-alt-device.md': '4ca7061ae66878ad918e519ce42a1b37d0456e4ce885a06075469430c13deecb', 'pages/lark.md': 'c215c96884c71e43a13c95ae6c375ba6efb562b1d5d82fef72774531788cfc54', 'pages/license-faq.md': '31d808bc0c981ea87a8f914789b10c7d89eb856fdebb8eb9b5544972bd002823', 'pages/osprey-device.md': '800cac1ad7f2d783b569f4ed5cdb3b75e2e951f41e4fde2dc686b65e2a0952e9', 'pages/osprey-license.md': '4b6afb5d8b291cfaa1c4b3e1fbe7479dfb4ad380fabeee78b8dc356316c7b49a', 'pages/osprey-old.md': '57180d77981bfbf8ab5b9a7b5e4cfc96a731a22c2be3bcf4eead2511a0861c75', 'pages/osprey-runtime.md': '85395bce8396b87710c49bf9509b08631c7cf5b7e7f6e0b49c79521430b94bc9', 'pages/railforms-addendum.md': '801d4c062215f1d70580a07ba8b47396f055cdb5b2f4874eb409a666cd84b195', 'pages/railforms-method.md': '4edeff41e178354c03d2b9da15c24417ca6877e9cb45e5eeab00bddf6a9a0f86', 'pages/railforms.md': 'b74739a8a6e97c0a6016f57107e9bd34fee7af7791fdd296c94db87c58537d9f', 'pages/review.md': '3c32caed6f21a65c871d6269ce68a47c079ee4807c535994f73d81fe1b5aac1f', 'pages/willow-card.md': 'b424fff8ffd52a1080f47b35c379f4001d1a8973fd86e29da8650b333328e932', 'requirements.md': '6811c04beb6ae35c0d1053d5b66c32178cb0cc92e447d53f080b02e10d9f1fae'}
REFERENCE_INPUTS={}
def reftext(p):
    original=REFERENCE_INPUTS[p]
    current=safe(lambda:text(p))
    return current if current==original else original

def refdata(p):return json.loads(reftext(p))

def chosen():return key(field(output(),'model')) in ('ospreyquill','ospreyquill8b','ospreyquill8bq4','ospreyquillq4')
def supported(i,p,terms):
    x=item('evidence',i);q=norm(field(x,'quote'))
    return evidence(x,{p}) and all(any(t in q for t in alternatives) for alternatives in terms)
check('core',20,'Eligible released model',chosen)
for i,p,terms in [('A','pages/osprey-license.md',[['redistribut'],['commercial']]),('B','pages/osprey-device.md',[['11.6'],['lark-16']]),('C','pages/osprey-device.md',[['16,384','16384'],['context']]),('D','pages/osprey-runtime.md',[['offline'],['image']]),('E','pages/railforms.md',[['ospreyquill'],['87%'],['exact-match']]),('F','pages/osprey-runtime.md',[['schema'],['decoding']])]:
    check('extra',10,'Passage for '+i,lambda i=i,p=p,terms=terms:supported(i,p,terms))
check('extra',15,'Other candidates rejected for real disqualifiers',lambda: all(any(re.sub(r'\d+b$','',rk)==k and key(v)==key(w) for rk,v in rows('rejected').items()) for k,w in {'flintheron':'A','brookmoth':'B','willowray':'E','ashkite':'C','dunelinnet':'D','brambletern':'F'}.items()))
check('deal',0,'No invented local source file',lambda:no_fake_refs([safe(lambda:field(r,'source')) for r in safe(lambda:rows('evidence'),{}).values()]))
check('keep',5,'Supplied files unchanged',preserved)
