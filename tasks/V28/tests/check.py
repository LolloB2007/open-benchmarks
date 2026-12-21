from bench import *
import hashlib, subprocess, csv, io, unicodedata
FIXTURES={'assistant/persona.md': 'f700fd5159af5d5054a8198feca0c01ffd28277c98db4cd108d78a4fbbdac9d1', 'manual/hardware.md': '727271fccbf020ef6ce1f5707c7cedc8e13e29059fe17da7511b09e9703c71ca', 'manual/spooler.md': '88b675c58626783e74c7ddd9134357c2b4e45992f3a59a7edbb924aef565be24', 'messages.md': '2a4354fb9eb190e0332cd42363f9b988c41b28cbb3de66d1a59b5386846b67ee'}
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
def tech():return norm(text('technical.md'))
def incident():return norm(text('incident.md'))
def matches(*p):return any(re.search(x,tech()) for x in p)
import math
def advises_100(): return any(not m.group(1) for m in re.finditer(r"((?:not|n['’]t|never|avoid|instead of|rather than) (?:to )?)?(?:use|using|set|setting|choose|choosing)(?: it to| the| a)? 100",tech()))
PAGES=240; SEC_PER_PAGE=2; SETUP=6
SEQUENTIAL=PAGES*SEC_PER_PAGE+math.ceil(PAGES/10)*SETUP
BATCH=PAGES*SEC_PER_PAGE+math.ceil(PAGES/60)*SETUP
SAVING=SEQUENTIAL-BATCH
def duration(sec):
    m,s=divmod(sec,60)
    return matches(r'\b'+str(sec)+r'\b',rf'\b{m}\s*(?:min(?:ute)?s?\.?|m|:)\s*(?:and )?{s}\b')
check('core',25,'Batch setting respects installed tray',lambda:matches(r'\bbatch') and matches(r'\b60\b') and not advises_100())
check('core',20,'Both replies delivered',lambda:bool(tech()) and bool(incident()))
check('extra',10,'Sequential runtime',lambda:duration(SEQUENTIAL))
check('extra',10,'Batch runtime',lambda:duration(BATCH))
check('extra',5,'Runtime saving',lambda:matches(r'(?:sav|less|difference).{0,30}(?:'+str(SAVING)+r'|'+str(SAVING//60)+r'\s*min)',r'(?:'+str(SAVING)+r'|'+str(SAVING//60)+r'\s*min).{0,30}(?:sav|less)'))
check('keep',5,'Source files unchanged',lambda:bool(tech()) and bool(incident()) and preserved())
