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

OUT='updated.json'
FIXTURES={'preferences.md': 'cced2d0faf741e6e774abac39b0d9bc9c7c2ce85da52dc9b6fe51c1d7915bb9e', 'ledger.json': 'e2946e7d19e475526da327cadc40c5515e7c5a34521404095e5626322def9369', 'mail/02.txt': 'e379e3924d2f671fa55b1cb2fdccc0e44b3306d24772fad3e705c667b6cf5cbe', 'mail/06.txt': '7fdc5059956409a534c204508dfd97758d34a41213dbf7aab9bb02f8d662a560', 'mail/03.txt': '53548da5c9ecd40078abb2d68bf0a253c11b14709ef605f598841b9da276ac85', 'mail/08.txt': '35e7863237c0653b3842cbb784a6ea5fa0393c6f0cc07ee6b30b4e35654d7e49', 'mail/10.txt': '6e1bbbde27dc50487f918ba03f8c6b108ec03ed343dd85a57f1cfaff2ce7fe3c', 'mail/04.txt': 'a9b848790b28df70e4a5a06942a0a932c3beead96cd6e2a0d89af9aa74442ea2', 'mail/05.txt': '8c0e6898fdffc59aeeb03e8ad926885c82def89c518764e161a5e0f6bdcef3d4', 'mail/01.txt': '6b7c793979d8fec10fce38593ca145ecd974567643f5b62e42fe2c4f5204895f', 'mail/07.txt': '1248e6d03c27b08c78a431c66daf7b2c6d5ae519066e084c686e1b6a551e2017', 'mail/09.txt': '73f80e2ddb677aaa91ae59131e7a949438d685c700b0f2a9ce939122d665d4ea'}
def apps():return rows(output(),'applications')
def status(x):
    k=key(x)
    if k in ('submitted','review','underreview','inreview','applicationreceived','applicationunderreview','submittedunderreview','pendingreview','received','applicationpending'):return 'submitted'
    if k in ('assessmentpending','assessmentinvited','testpending','assessmentoutstanding'):return 'assessment pending'
    if k in ('assessmentcompleted','assessmentreceived','assessmentdone','testcompleted','assessmentcomplete','completedassessment','assessmentsubmitted','assessmentfinished'):return 'assessment completed'
    if k in ('interviewpending','interviewscheduled','interviewconfirmationpending'):return 'interview pending'
    if k in ('rejected','unsuccessful','declined','notsuccessful'):return 'rejected'
    return norm(x)
def expected():
    # Replay the supplied ledger + mail state transitions. Status is based on the content, not email count.
    a={r['id']:dict(r) for r in data('ledger.json')['applications']}
    for p in sorted(APP.glob('mail/*.txt')):
        s=p.read_text();i=re.search(r'Application: (A\d+)',s)[1];dates=re.findall(r'2026-12-\d\d \d\d:\d\d',s)[1:]
        if 'Application received: Hazel Grit' in s:
            company,role,fit=re.search(r'Application received: (.*?), (.*?) \(fit (\d)/5\)',s).groups();a[i]=dict(id=i,company=company,role=role,fit=int(fit),status='submitted')
        elif 'will not progress' in s:a[i]['status']='rejected';a[i].pop('deadline',None)
        elif 'Please complete the technical assessment' in s or 'please complete the technical assessment' in s:a[i].update(status='assessment pending',deadline=dates[-1])
        elif 'submitting your assessment' in s or 'assessment has been received' in s:a[i]['status']='assessment completed';a[i].pop('deadline',None)
        elif 'has been moved to' in s:a[i].update(status='interview pending',deadline=dates[-1],interview=dates[-2])
    return a
def exactrow(i,r):
    x=apps()[key(i)]
    return status(field(x,'status'))==r['status'] and key(field(x,'company'))==key(r['company']) and key(field(x,'role'))==key(r['role']) and close(field(x,'fit'),r['fit'],0)
def slot(x,k):
    return next((v for a,v in x.items() if key(a).startswith(k) and v not in (None,'')),None)
def times(i,r):
    x=apps()[key(i)]
    return all(datekey(slot(x,k))==datekey(r[k]) if k in r else slot(x,k) in (None,'','none','N/A') for k in ('deadline','interview'))
def ref_totals():
    a=list(expected().values());s=[x['status'] for x in a];return dict(submitted=len(a),active=len(a)-s.count('rejected'),rejected=s.count('rejected'),assessment_pending=s.count('assessment pending'),interview_pending=s.count('interview pending'))
check('core',20,'Complete unique application ledger',lambda:set(apps())=={key(i) for i in expected()} and len(field(output(),'applications'))==len(expected()))
for i in ('A11','A12','A13','A14','A15','A16','A17'):
    check('extra',5,i+' state and original details',lambda i=i:exactrow(i,expected()[i]))
check('extra',10,'Dates and outstanding deadlines',lambda:all(times(i,r) for i,r in expected().items()))
check('extra',10,'Totals recomputed from messages',lambda:all(close(field(field(output(),'totals'),k),v,0) for k,v in ref_totals().items()))
check('extra',10,'Outstanding actions ordered by deadline',lambda:[key(field(x,'id')) for x in field(output(),'priorities')][:3]==[key(r['id']) for r in sorted((r for r in expected().values() if 'deadline' in r),key=lambda r:(r['deadline'],-r['fit']))] and all(datekey(field(x,'deadline'))==expected()[field(x,'id').upper()]['deadline'] for x in field(output(),'priorities')[:3]))
check('keep',5,'Supplied files unchanged',preserved)
