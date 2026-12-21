bash /solution/apply.sh; python3 - <<'P'
import json; p='/app/result.json'; a=json.load(open(p)); a['value_per_share']=round((a['enterprise_value']-210-45-12)/24.5,2); json.dump(a,open(p,'w'))
P
