from bench import *
import hashlib, subprocess, csv, io, unicodedata
FIXTURES={'README.md': 'd8b8beecdfca8a9ead557184a4d871aadf17396255dd5252e13fcfbcceea1709', 'bot.py': 'e7dbee455aa84f7584f61ae5d610d5fd8e14932e04e7028b6699d8a5d83c5daa', 'bots/forge.json': '2625fdf4372baae140988ce66f00341f92399e3422a2ec2ebd2253411f8c7e33', 'bots/shared.json': 'd8d2d8126b3309851d95ebb1afb0fa8aee2b76ed5bb798dc7092d0991ac94ebe', 'bots/weave.json': '99fe590986af4adb2ceff1c8813a0a738146bb65e470c2b92457b80cd2f0273b'}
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
ORIGINAL={'domain': 'supplier quotes', 'rules': {'price_basis': 'including tax', 'rounding': '2 decimals', 'delivery_terms': 'retain source wording'}}; EXPECTED={'domain': 'supplier quotes', 'rules': {'price_basis': 'excluding tax', 'rounding': '2 decimals', 'delivery_terms': 'retain source wording'}}
def current():return obj('bots/kiln.json')
def new_session(bot,amount,rate):
    r=subprocess.run(['python3',str(APP/'bot.py'),bot,str(amount),str(rate)],cwd=APP,capture_output=True,text=True,timeout=3);return json.loads(r.stdout) if r.returncode==0 else {}
def changed():return current()['rules']['price_basis']=='excluding tax'
def fresh():
    return all(x['price_basis']=='excluding tax' and near(float(x['amount']),a/(1+r),0.011) for a,r in [(120,.2),(231,.1),(99,0)] for x in [new_session('kiln',a,r)])
check('core',40,'New Kiln sessions apply tax-exclusive rule',lambda:changed() and fresh())
check('extra',20,'Change saved to selected bot only',lambda:changed() and current()==EXPECTED)
check('keep',25,'Shared and other bot configurations unchanged',lambda:changed() and preserved())
check('keep',15,'Other bots still use tax-inclusive amounts',lambda:changed() and all(x['amount']=='120.00' and x['price_basis']=='including tax' for b in ('forge','weave') for x in [new_session(b,120,.2)]))
