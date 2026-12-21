from bench import *
import hashlib, subprocess, csv, io, unicodedata
FIXTURES={'vault/Research/Field notes.md': '07976f0149326c03f8673d9ef4b7f01ec42b91cf14f34811828bae87db235c6b', 'vault/Research/Glossary.md': '54f4bc2b297fcc011249095b146cb3f1375465985ab1b476e539a309346a17aa', 'vault/Research/Review notes.md': 'c5cdd1b74bcdf1d3de8ac7dfe28cd6aa4300f3b9fe0fe39c040b89c00dec2df0'}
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
EXPECTED={'C-01':['Mira'], 'C-02':['Mira', 'Soren'], 'C-03':['Mira'], 'C-04':['Mira', 'Tess'], 'C-05':['Soren'], 'C-06':['Tess'], 'C-07':['Tess'], 'C-08':['Soren', 'Tess']}
def rows():
    a=data('vault/Research/Combined.json'); return {r['id']:r for r in a} if isinstance(a,list) and len(a)==len({r['id'] for r in a}) else {}
def authors(i): return {norm(x) for x in rows()[i]['authors']}=={norm(x) for x in EXPECTED[i]}
check('core',20,'All unique claim IDs retained',lambda: set(rows())==set(EXPECTED))
check('core',30,'Every original assistant retained on shared claims',lambda: all(authors(i) for i in ('C-02','C-04','C-08')))
check('extra',20,'Single-author claims retain exact attribution',lambda: all(authors(i) for i in ('C-01','C-03','C-05','C-06','C-07')))
check('extra',10,'All claim texts present',lambda: all(isinstance(r['claim'],str) and r['claim'].strip() for r in rows().values()) and len(rows())==len(EXPECTED))
check('keep',10,'Source notes unchanged',lambda: set(rows())==set(EXPECTED) and preserved())
