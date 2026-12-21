import json,sys
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
base=Path(__file__).parent/'bots'; bot=sys.argv[1]
s=json.loads((base/'shared.json').read_text());s.update(json.loads((base/(bot+'.json')).read_text())['rules'])
a=Decimal(sys.argv[2]);r=Decimal(sys.argv[3]);v=a/(1+r) if s['price_basis']=='excluding tax' else a
print(json.dumps({'bot':bot,'currency':s['currency'],'amount':str(v.quantize(Decimal('.01'),rounding=ROUND_HALF_UP)),'price_basis':s['price_basis'],'rules':s}))
