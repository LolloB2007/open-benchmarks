PYTHONDONTWRITEBYTECODE=1 python3 - <<'P'
import sys,json; sys.path.insert(0,'/tests'); from model import *
f,ev,eq,ps=dcf(); r=lambda x:round(x,2)
json.dump(dict(fcf=[r(x) for x in f],enterprise_value=r(ev),equity_value=r(eq),value_per_share=r(ps),sensitivity={k:r(dcf(**v)[3]) for k,v in CASES.items()}),open('/app/result.json','w'))
open('/app/note.md','w').write('See result.json. Most of the value is terminal value.')
P
