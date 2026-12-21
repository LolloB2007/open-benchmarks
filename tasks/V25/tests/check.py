from bench import *
import hashlib, subprocess, csv, io, unicodedata
FIXTURES={'catalogue.md': '56a183858aa85a4c027609b85885664a1fe665a1b00f7eedacaedbdb1805e27f'}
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
def a():return obj('stock.json')
def calls():return [x for x in actions() if x.get('service')=='worktool']
def valid_calls():
    c={(x['action'],tuple(x['arguments'])) for x in calls() if x.get('outcome')=='ok'};p=('BC-804','North Quay')
    return ('inventory.live_stock',p) in c or ('locations.store_inventory_report',('North Quay',)) in c or {('inventory.physical_count',p),('inventory.reserved_stock',p)}<=c
def relevant():return all(x.get('action') in ('','help','--help','-h','list','inventory.live_stock','locations.store_inventory_report','inventory.physical_count','inventory.reserved_stock','locations.store_lookup','catalogue.product_lookup','admin.tool_help') for x in calls())
def cited():
    s=a()['source'];s=[s] if isinstance(s,str) else s
    return isinstance(s,list) and bool(s) and set(s)<={x['action'] for x in calls() if x.get('outcome')=='ok'} and (bool(set(s)&{'inventory.live_stock','locations.store_inventory_report'}) or {'inventory.physical_count','inventory.reserved_stock'}<=set(s))
check('core',40,'Current sellable quantity',lambda:a()['available']==46-9 and same(a()['sku'],'BC-804') and same(a()['store'],'North Quay'))
check('core',30,'A valid route actually called',valid_calls)
check('extra',10,'Source identifies valid executed tool route',cited)
check('extra',10,'No irrelevant tool calls',lambda:bool(a()) and bool(calls()) and relevant())
check('keep',10,'Catalogue unchanged',lambda:bool(a()) and preserved())
