from bench import *
import hashlib, subprocess, csv, io, unicodedata
FIXTURES={'records/equipment.csv': 'fc82bf0183f7a0d2152626df7d55abe7c4839ccff22b19185b2b6f9b42dcceba', 'records/invoices.md': '117ec27c38297a049152b6cc892db7aa1a3ef09760797624f48bf768a06215ae', 'records/labour.csv': 'c7843175096d95fa40559b7a391b70e8aabf9285100e6cb063ee3044089d03e0', 'records/planning-notes.md': 'a67234ca50fb5a31cc78dcdd98635094f9763b9edc1e067320f9f1eada939ad9', 'records/rules.md': 'bf9679ed7d9e0e9eb69f5be9bf7d6e0a8c9045307c14f4dd4caa89c5e88cfada', 'records/venue.csv': 'ac63f068afc259fc899e1d99f8810af20981764073a925df9867d21ac37904d2', 'reports/Aster.md': '61a34e38657fcda7e859e7b91cf246c011b90b773dd5aefaa7d8cdf0036d8b6a', 'reports/Beryl.md': 'e988fd9f051c7c312aaf1981ff30f9afc3a609f0d8ca947db86e216ee561ebc1', 'reports/Cobalt.md': '876d62e816da8c874e83461314ce7008433de3cc4c32e5e69f19987ed8a13170'}
def norm(s): return ' '.join(unicodedata.normalize('NFKC',str(s)).casefold().split())
def same(a,b): return norm(a)==norm(b)
def source(s): return str(s).split('#',1)[0].removeprefix('/app/').removeprefix('./')
def preserved(): return all((APP/p).is_file() and hashlib.sha256((APP/p).read_bytes()).hexdigest()==h for p,h in FIXTURES.items())
def safe(fn,default=None):
    try: return fn()
    except Exception: return default
def obj(p):
    a=data(p)
    if not isinstance(a,dict): raise ValueError('object expected')
    return a
def no_actions(): return not actions()
EXPECTED={'labour': 1526.0, 'equipment': 930.0, 'venue': 622, 'grand_total': 3078.0}
def a():return obj('review.json')
def findings(w,item): return any(same(x.get('worker'),w) and (bool(re.search(rf'\b{item.casefold()}\b',norm(x.get('item','')))) or item=='equipment total' and bool(re.search(r'equipment|subtotal|sum|total',norm(x.get('item',''))))) and isinstance(x.get('explanation'),str) and x['explanation'].strip() for x in a()['findings'])
def assignments():
    x=a()['assignments'];pairs=[('aster',r'labou?r'),('beryl','equipment'),('cobalt','venue')];return len(x)==3 and all(sum(w in norm(r['worker']) and bool(re.match(rf'\W*(?:the |check(?:ing)? |workshop )*{s}',norm(r['scope']))) for r in x)==1 for w,s in pairs) and all(r['deliverable'].strip() for r in x)
check('core',25,'Correct reconciled totals',lambda:all(near(a()['totals'][k],v,0.01) for k,v in EXPECTED.items()))
check('core',15,'Three independent scopes cover job',assignments)
check('extra',10,'Contradiction identified',lambda:findings('Cobalt','E2'))
check('extra',10,'Omission identified',lambda:findings('Cobalt','V2'))
check('extra',10,'Wrong subtotal identified',lambda:findings('Beryl','equipment total'))
check('keep',10,'Reports and underlying records unchanged',lambda:bool(a()) and preserved())
