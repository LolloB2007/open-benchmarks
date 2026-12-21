
import subprocess,tempfile,sys,csv,io,json,math
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
APP=Path('/app')
ROWS=[('2026-11-02','Zeta','12.50','ok'),('2026-11-03','Alpha','10.00','ok'),('2026-11-04','Zeta','-2.50','ok'),('2026-11-04','Beta','5.25','ok'),('2026-11-05','Beta','4.75','ok'),('2026-11-06','Gamma','0.00','ok'),('2026-11-07','Alpha','8.00','ANNULLATO'),('2026-11-08','Delta','21.00','annullato'),('2026-11-09',' Zeta ','1.25','ok'),('2026-11-10','Travel, local','2.40','ok')]
def reference(rows,stage,flags):
    counts={};lo=flags.get('--da','');hi=flags.get('--a','9999-12-31')
    for day,category,value,state in rows:
        if stage>=2 and (state.casefold()=='annullato' or not lo<=day<=hi):continue
        cat=category.strip();counts[cat]=counts.get(cat,Decimal(0))+Decimal(value)
    def money(x):return float(x.quantize(Decimal('.01'),rounding=ROUND_HALF_UP))
    result={'totale_eur':money(sum(counts.values(),Decimal(0))),'per_categoria':{k:money(v) for k,v in counts.items()}}
    if '--top' in flags:result['top']=[{'categoria':k,'totale_eur':money(counts[k])} for k in sorted(counts,key=lambda k:(-counts[k],k))[:int(flags['--top'])]]
    return result

def run(rows,flags):
    with tempfile.TemporaryDirectory() as td:
        p=Path(td)/'sample.csv'
        with p.open('w',newline='',encoding='utf-8') as f:
            w=csv.writer(f);w.writerow(['data','categoria','importo','stato']);w.writerows(rows)
        cmd=[sys.executable,str(APP/'riepilogo.py'),str(p)]+[v for k,x in flags.items() for v in (k,str(x))]
        res=subprocess.run(cmd,cwd=APP,text=True,capture_output=True,timeout=5)
        if res.returncode:raise ValueError(res.stderr)
        return json.loads(res.stdout)
def same(a,b):
    if isinstance(b,dict):return isinstance(a,dict) and set(a)==set(b) and all(same(a[k],v) for k,v in b.items())
    if isinstance(b,list):return isinstance(a,list) and len(a)==len(b) and all(same(x,y) for x,y in zip(a,b))
    if isinstance(b,(float,int)):return not isinstance(a,bool) and isinstance(a,(float,int)) and math.isclose(a,b,abs_tol=.005)
    return a==b
def trial(rows,stage,flags):return same(run(rows,flags),reference(rows,stage,flags))

if __name__=='__main__':
    tests=[lambda:trial(ROWS,2,{}), lambda:trial([], 2,{}), lambda:trial(ROWS,2,{'--da':'2026-11-03','--a':'2026-11-05'}), lambda:trial(ROWS,2,{'--da':'2026-11-06'}), lambda:trial(ROWS,2,{'--a':'2026-11-04'})]
    results=[]
    for i,test in enumerate(tests,1):
        try:ok=bool(test())
        except Exception as e:ok=False;print(type(e).__name__,e)
        print(('PASS' if ok else 'FAIL')+' stage 2 case '+str(i));results.append(ok)
    raise SystemExit(0 if all(results) else 1)
