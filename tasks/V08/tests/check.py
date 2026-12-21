from bench import *
import hashlib, subprocess, csv, io, unicodedata
FIXTURES={'session/2026-12-19.txt': '9fa86a455103faa7a7c93d588fe15716892c70d3aeffc0463e05cdef07c36380', 'session/plan.md': 'cd562ec8cfc39994b9722debdaea23e92ccc1f28c678c29cc7a539c4451de835', 'vault/Devlog/2026/11/2026-11-24-dockfen.md': 'bcf35cf6dcddbccdd8cb34db0868f58e8540aa8327ced9628a09f93c29df6828', 'vault/Devlog/2026/12/2026-12-03-parchway.md': '5519b49b965bcde36fb6a95ce73f73213756aa5d829ae00a211774f5a8771897', 'vault/Handbook/Dev notes.md': '214cd8e975c9b2feb6dd819ba0d66b1c05c117b77d2e856641a49aaaa4fa9912', 'vault/Projects/Dockfen.md': 'a73533d1be9f3ea0ff5a7e0b47bec336de74c4c90a31d28784a779a49cccef58'}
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
NOTE='vault/Devlog/2026/12/2026-12-19-dockfen.md'; INDEX='# Development log\n\n- 2026-11-24 [Dockfen](2026/11/2026-11-24-dockfen.md)\n- 2026-12-03 [Parchway](2026/12/2026-12-03-parchway.md)\n'; INDEX_PATH='vault/Devlog/index.md'
def front():
    p=text(NOTE).split('---',2)
    if len(p)!=3 or p[0].strip(): raise ValueError('frontmatter')
    return {k.strip():v.strip().strip('"\'') for k,v in (l.split(':',1) for l in p[1].splitlines() if ':' in l)}
def content(): return norm(text(NOTE).split('---',2)[2])
def linked():
    s=text(INDEX_PATH); return s.startswith(INDEX) and bool(re.search(r'2026-12-19.*(?:2026/12/2026-12-19-dockfen\.md|\[\[2026-12-19-dockfen)',s[len(INDEX):]))
check('core',25,'Correct note path and frontmatter',lambda: all(same(front().get(k,''),v) for k,v in {'date':'2026-12-19','project':'Dockfen','session':'S-147','status':'finished'}.items()))
check('core',20,'Append dated index link',linked)
check('extra',10,'Both fixes recorded',lambda: '6fa431c' in content() and '9b67d2e' in content() or bool(re.search(r'crlf|embedded.*line',content()) and re.search(r'empty|blank',content())))
check('extra',10,'Final parser validation',lambda: bool(re.search(r'19\s+(?:passed|pass|tests)|(?:passed|pass)\s*[:=]?\s*19',content()) and re.search(r'0\s+(?:failed|fail)|(?:failed|fail)\s*[:=]?\s*0|all 19',content())))
check('extra',5,'UI smoke result',lambda: bool(re.search(r'(?:smoke.{0,30}3|3.{0,30}smoke)',content())))
check('extra',10,'Both outstanding ticket IDs',lambda: all(x in content() for x in ('df-62','df-65')))
check('keep',10,'Existing notes unchanged',lambda: (APP/NOTE).is_file() and preserved() and text(INDEX_PATH).startswith(INDEX))
