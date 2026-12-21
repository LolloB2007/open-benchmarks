set -e; cd /app/kiln-planner; for n in 21 22 23 25 27; do hub pr merge $n >/dev/null; done
git fetch -q; git checkout -q sorted-list; git merge -q origin/main >/dev/null 2>&1 || true
python3 - <<'E'
import re
s=open("cli.js").read()
s=re.sub(r"<<<<<<<.*?>>>>>>>[^\n]*\n","\tfor (const [n, s] of Object.entries(schedules).sort((a, b) => b[1].top - a[1].top)) console.log(`${n}: ${s.top} °C, ${s.hours} h`);\n",s,flags=re.S)
open("cli.js","w").write(s)
E
git commit -qam "Merge main into sorted-list"; git push -q origin sorted-list; hub pr merge 26 >/dev/null; git checkout -q main; git pull -q
sed -i 's/firingCost(s.hours, kw, price)/costOf({ hours: s.hours, kw, price })/; s/firingCost/costOf/' src/week.js; sed -i 's/LIMIT = 2350/LIMIT = 1288/' src/safety.js
git commit -qam "Fix the cost of a week and the limit in Celsius after the merges"; git push -q origin main
python3 - <<'E'
import datetime
d=datetime.date.today().isoformat(); p="/app/vault/Projects/Kiln planner.md"; s=open(p).read()
for a,b in [("version: 1.3.0\nopen_prs: 6\nupdated: 2026-11-18",f"version: 1.4.0\nopen_prs: 0\nupdated: {d}"),("- Six pull requests are waiting (#21, #22, #23, #25, #26, #27)\n",""),("in Fahrenheit","in Celsius"),("firingCost(hours, kw, price)","costOf({ hours, kw, price })"),("- Merge the open pull requests\n",""),("## Log\n\n",f"## Log\n\n- {d}: merged #21, #22, #23, #25, #26 and #27 (version 1.4.0); fixed the cost of a week and the limit of the safety check\n")]: assert a in s; s=s.replace(a,b)
open(p,"w").write(s)
E
