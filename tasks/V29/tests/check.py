from bench import *
import hashlib, subprocess, csv, io, unicodedata
FIXTURES={'calendar/2026-12-21.json': 'c4e10639f5a51d8eef6b53e79c3aee11cd33e6b7313694efec859367329e9d20', 'logs/2026-12-18.md': 'ad30ad63c7a76c9a7dd144cabd7cad4f05b00f8dc4a1f3cc5c45318ad4b5222e', 'logs/2026-12-20.md': 'b9ba50bcd9a2f2c05c064f0a53b06fe978c009f0a378f8c08dc24f866eed45d7', 'rules.md': '24d8dea3415c0fab50eafc40f68dde0e72d08a60177c608be153e27d52923864', 'tasks/list.csv': '79499e1475d6f0b40a883f11afa27d060ca2e4e531e682be464892c868397ca5'}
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
FIXED=[{'id': 'C1', 'start': '09:00', 'end': '09:30'}, {'id': 'C2', 'start': '11:00', 'end': '11:30'}, {'id': 'C3', 'start': '12:30', 'end': '13:15'}, {'id': 'C4', 'start': '15:00', 'end': '16:00'}]; REQUIRED={'T1':(45,630),'T2':(60,890),'T3':(30,1020),'T7':(30,1020)}
def a():return obj('plan.json')
def minute(s):
    h,m=map(int,s.split(':'));assert 0<=h<24 and 0<=m<60;return h*60+m
def rows():
    s=a()['schedule'];return {x['id']:x for x in s} if isinstance(s,list) and len(s)==len({x['id'] for x in s}) else {}
def span(i):
    r=rows()[i];return minute(r['start']),minute(r['end'])
def fit():
    x=rows();s=sorted(span(i) for i in x);return all(540<=u<v<=1020 for u,v in s) and all(s[i][1]<=s[i+1][0] for i in range(len(s)-1))
def fixed():return all(span(r['id'])==(minute(r['start']),minute(r['end'])) for r in FIXED)
def tasks():return set(rows())>=set(REQUIRED)|{r['id'] for r in FIXED} and not set(rows())&{'T4','T5','T6','T8'} and all(span(i)[1]-span(i)[0]==d and span(i)[1]<=deadline for i,(d,deadline) in REQUIRED.items())
check('core',25,'All open items reconciled',lambda:set(a()['open'])=={'T1','T2','T3','T7','T8'})
check('core',25,'Schedule meets fixed calendar and no overlap',lambda:fixed() and fit())
check('core',20,'All actionable tasks fit durations, deadlines and review buffer',tasks)
check('extra',10,'Correct planning date',lambda:a()['date']=='2026-12-21')
check('keep',10,'Calendar, tasks and logs unchanged',lambda:bool(a()) and preserved())
