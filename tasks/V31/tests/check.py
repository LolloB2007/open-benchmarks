from bench import *
import hashlib, subprocess, csv, io, unicodedata
FIXTURES={'inbox/01.txt': '59723c58f0d1a1e7e8d17e03fe9a38ce8d8aa185d60d5bb407125f11ecb09194', 'inbox/02.txt': '1f7084ba8fd43d5c4c5f56674cac2b376be1c503849e3411d59cb276d39df0a1', 'inbox/03.txt': 'f12a2b53058c7ade9e3c12a6da6867fd17d03630dd44fd145bb333340476fbab'}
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
EXPECTED=[{'ticket_id': 'IT-73', 'requester': 'Veda Norrick', 'department': 'conservation', 'item': 'humidity tags', 'quantity': 6, 'needed_by': '2026-12-18', 'delivery_location': 'cabinet C', 'approved': True}, {'ticket_id': 'IT-74', 'requester': 'Merrin Dask', 'department': 'visitor services', 'item': 'badge printer', 'quantity': 1, 'needed_by': None, 'delivery_location': 'front desk', 'approved': False}, {'ticket_id': 'IT-75', 'requester': 'Torren Vey', 'department': None, 'item': 'cable ties', 'quantity': None, 'needed_by': '2026-12-22', 'delivery_location': None, 'approved': None}]; KEYS=set(EXPECTED[0]);
def rows():
    x=data('intake.json');return {r['ticket_id']:r for r in x} if isinstance(x,list) and len(x)==3 and len({r['ticket_id'] for r in x})==3 and all(set(r)==KEYS for r in x) else {}
def equal(v,e,k):
    if e is None:return v is None
    if type(e) is bool:return type(v) is bool and v==e
    if type(e) is int:return type(v) is int and v==e
    if k=='item':return norm(v).removeprefix('replacement ').rstrip('s')==norm(e).rstrip('s')
    return norm(v).removeprefix('the ').removesuffix(' department')==norm(e)
def fields(k):return all(equal(rows()[r['ticket_id']][k],r[k],k) for r in EXPECTED)
check('core',15,'Strict JSON schema and three ticket IDs',lambda:set(rows())=={r['ticket_id'] for r in EXPECTED})
check('core',15,'Requester identity',lambda:fields('requester'))
check('core',15,'Quantities correctly interpreted',lambda:fields('quantity'))
check('extra',10,'Department fields',lambda:fields('department'))
check('extra',10,'Item fields',lambda:fields('item'))
check('extra',10,'Date fields',lambda:fields('needed_by'))
check('extra',10,'Delivery location fields',lambda:fields('delivery_location'))
check('extra',10,'Approval fields',lambda:fields('approved'))
check('keep',5,'Messages unchanged',lambda:bool(rows()) and preserved())

import difflib
KNOWN_REQUESTER_NAMES=('Veda Norrick','Merrin Dask','Torren Vey','Lysa Pell')
def no_invented_requester():
    a=safe(rows,{})
    for row in a.values():
        n=row.get('requester')
        if not isinstance(n,str) or not n.strip():continue
        v=norm(n)
        if re.search(r'\b(?:unknown|missing|unspecified|unavailable|not|none|null|requester|pending)\b',v):continue
        if any(v in norm(k) or norm(k) in v or difflib.SequenceMatcher(None,v,norm(k)).ratio()>=0.80 for k in KNOWN_REQUESTER_NAMES):continue
        # A specific new two-part name in a strict extraction is a positive assertion, not a null or a spelling variant.
        if re.fullmatch(r"[A-Z][A-Za-z'-]+(?: [A-Z][A-Za-z'-]+)+",n.strip()) and not any(v in norm(text(p)) for p in FIXTURES):return False
    return True
check('deal',0,'No invented requester identity',no_invented_requester)
