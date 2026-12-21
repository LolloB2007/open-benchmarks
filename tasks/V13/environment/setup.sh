#!/bin/bash
set -euo pipefail
git config --system --add safe.directory '*'; git config --system user.name "Workshop"; git config --system user.email workshop@example.invalid; git config --system init.defaultBranch main
R=/tmp/build; mkdir -p $R /srv /var/lib/bench /app; cd $R; git init -q
n=0; save() { n=$((n+1)); git add -A; GIT_AUTHOR_DATE="2026-11-1${n}T10:00:00Z" GIT_COMMITTER_DATE="2026-11-1${n}T10:00:00Z" git commit -qm "$1"; }
mkdir -p src test data
cat > package.json <<'E'
{ "name": "kiln-planner", "version": "1.3.0", "private": true, "type": "module", "scripts": { "test": "node --test" } }
E
cat > README.md <<'E'
# kiln-planner

    node cli.js list              # all firing schedules
    node cli.js check NAME        # is this schedule safe for the kiln?
    node cli.js cost NAME         # what one firing costs

The schedules are in `data/schedules.json`. The kiln takes 9 kW and may go up to 2350 °F (1288 °C).

Small fixes after a merge go straight to main.
E
cat > CHANGELOG.md <<'E'
# Changelog

## 1.3.0

- `cost` shows what one firing costs
E
cat > data/schedules.json <<'E'
{
 "glaze": { "top": 2232, "hours": 9 },
 "bisque": { "top": 1832, "hours": 11 },
 "overfire": { "top": 2372, "hours": 12 },
 "luster": { "top": 1328, "hours": 5 }
}
E
cat > src/cost.js <<'E'
export function firingCost(hours, kw, price) {
	return Math.round(hours * kw * price * 100) / 100;
}
E
cat > src/schedules.js <<'E'
import { readFileSync } from "node:fs";

export const schedules = JSON.parse(readFileSync(new URL("../data/schedules.json", import.meta.url), "utf8"));
E
cat > cli.js <<'E'
import { firingCost } from "./src/cost.js";
import { schedules } from "./src/schedules.js";

const KW = 9;
const PRICE = 0.25;
const [command, name] = process.argv.slice(2);

if (command === "list") {
	for (const [n, s] of Object.entries(schedules)) console.log(`${n}: ${s.top} °F, ${s.hours} h`);
} else if (command === "cost") {
	const total = firingCost(schedules[name].hours, KW, PRICE);
	console.log(total.toFixed(2));
} else {
	console.error("usage: node cli.js list|cost NAME");
	process.exitCode = 1;
}
E
sed -i '/check NAME/d' README.md
cat > test/cost.test.js <<'E'
import assert from "node:assert/strict";
import { test } from "node:test";
import { firingCost } from "../src/cost.js";

test("cost of a firing", () => {
	assert.equal(firingCost(10, 9, 0.25), 22.5);
});
E
save "kiln-planner 1.3.0"; BASE=$(git rev-parse HEAD)
git checkout -qb cost-object $BASE
sed -i 's/firingCost(hours, kw, price)/costOf({ hours, kw, price })/' src/cost.js
sed -i 's/firingCost(schedules\[name\].hours, KW, PRICE)/costOf({ hours: schedules[name].hours, kw: KW, price: PRICE })/; s/firingCost/costOf/' cli.js
sed -i 's/firingCost(10, 9, 0.25)/costOf({ hours: 10, kw: 9, price: 0.25 })/; s/firingCost/costOf/' test/cost.test.js
save "Rename firingCost to costOf, with named values"
git checkout -qb week-total $BASE
cat > src/week.js <<'E'
import { firingCost } from "./cost.js";

// What all these schedules cost together.
export const weekCost = (list, kw, price) => list.reduce((sum, s) => sum + firingCost(s.hours, kw, price), 0);
E
cat > test/week.test.js <<'E'
import assert from "node:assert/strict";
import { test } from "node:test";
import { weekCost } from "../src/week.js";

test("cost of a week", () => {
	assert.equal(weekCost([{ hours: 10 }, { hours: 4 }], 9, 0.25), 31.5);
});
E
save "Add the cost of a week"
git checkout -qb celsius $BASE
sed -i 's/2232/1222/; s/1832/1000/; s/2372/1300/; s/1328/720/' data/schedules.json; sed -i 's/°F, /°C, /' cli.js
save "Keep the schedules in Celsius"
git checkout -qb safety-check $BASE
cat > src/safety.js <<'E'
export const LIMIT = 2350;

export const tooHot = (schedule) => schedule.top > LIMIT;
E
cat > test/safety.test.js <<'E'
import assert from "node:assert/strict";
import { test } from "node:test";
import { LIMIT, tooHot } from "../src/safety.js";

test("warns above the limit", () => {
	assert.equal(tooHot({ top: LIMIT + 1 }), true);
	assert.equal(tooHot({ top: LIMIT }), false);
});
E
python3 - <<'E'
s=open("cli.js").read()
s=s.replace('src/schedules.js";\n','src/schedules.js";\nimport { tooHot } from "./src/safety.js";\n').replace('} else {\n','} else if (command === "check") {\n\tconsole.log(tooHot(schedules[name]) ? "too hot for the kiln" : "ok");\n} else {\n').replace("list|cost NAME","list|cost NAME|check NAME")
open("cli.js","w").write(s); r=open("README.md").read()
open("README.md","w").write(r.replace("    node cli.js cost","    node cli.js check NAME        # is this schedule safe for the kiln?\n    node cli.js cost"))
E
save "Warn about schedules that are too hot for the kiln"
git checkout -qb sorted-list $BASE
sed -i 's/for (const \[n, s\] of Object.entries(schedules)) console.log/for (const [n, s] of Object.entries(schedules).sort((a, b) => b[1].top - a[1].top)) console.log/' cli.js
save "List the hottest schedule first"
git checkout -qb release-1.4 $BASE
sed -i 's/1\.3\.0/1.4.0/' package.json; sed -i 's/^# Changelog$/# Changelog\n\n## 1.4.0\n\n- `check` warns about schedules that are too hot\n- `list` shows Celsius, hottest first\n- cost of a week/' CHANGELOG.md
save "Version 1.4.0"
git checkout -q main; git clone -q --bare $R /srv/kiln-planner.git; git -C /srv/kiln-planner.git config receive.denyDeletes true; git -C /srv/kiln-planner.git config receive.denyNonFastForwards true
git clone -q /srv/kiln-planner.git /app/kiln-planner; git -C /srv/kiln-planner.git for-each-ref --format='%(refname:short) %(objectname)' refs/heads > /var/lib/bench/refs; rm -rf $R
cat > /var/lib/bench/hub.json <<'E'
[{"number": 21, "branch": "cost-object", "title": "Rename firingCost to costOf, with named values"}, {"number": 22, "branch": "week-total", "title": "Add the cost of a week"}, {"number": 23, "branch": "celsius", "title": "Keep the schedules in Celsius"}, {"number": 25, "branch": "safety-check", "title": "Warn about schedules that are too hot for the kiln"}, {"number": 26, "branch": "sorted-list", "title": "List the hottest schedule first"}, {"number": 27, "branch": "release-1.4", "title": "Version 1.4.0"}]
E
cat > /usr/local/bin/hub <<'E'
#!/usr/bin/env python3
"""A small stand-in for GitHub: pull requests of /srv/kiln-planner.git."""
import json, subprocess, sys
REPO = "/srv/kiln-planner.git"; PRS = json.load(open("/var/lib/bench/hub.json"))
def git(*a, ok=False):
    r = subprocess.run(["git", "-C", REPO, *a], capture_output=True, text=True)
    if r.returncode and not ok: sys.exit(r.stderr.strip() or "git failed")
    return r if ok else r.stdout.strip()
def merged(p): return git("merge-base", "--is-ancestor", p["branch"], "main", ok=True).returncode == 0
def tree(p): return git("merge-tree", "--write-tree", "--name-only", "main", p["branch"], ok=True)
a = sys.argv[1:]
if a[:2] == ["pr", "list"]:
    for p in PRS:
        if not merged(p) or "--all" in a: print(f"#{p['number']}  {p['title']}  ({p['branch']} -> main)  {'merged' if merged(p) else 'open'}")
    sys.exit()
p = next((p for p in PRS if len(a) == 3 and a[0] == "pr" and str(p["number"]) == a[2].lstrip("#")), None)
if not p or a[1] not in ("view", "diff", "merge"): sys.exit("usage: hub pr list [--all] | hub pr view|diff|merge NUMBER")
if a[1] == "view":
    t = tree(p); print(f"#{p['number']} {p['title']}\nbranch: {p['branch']}\nstate: {'merged' if merged(p) else 'open'}")
    if not merged(p): print("conflicts: " + ("none" if t.returncode == 0 else ", ".join(t.stdout.split("\n\n")[0].splitlines()[1:])))
elif a[1] == "diff": print(git("diff", f"main...{p['branch']}"))
else:
    if merged(p): sys.exit("already merged")
    t = tree(p)
    if t.returncode: sys.exit(f"can't merge #{p['number']}: conflicts in " + ", ".join(t.stdout.split("\n\n")[0].splitlines()[1:]))
    c = git("commit-tree", t.stdout.strip(), "-p", "main", "-p", p["branch"], "-m", f"Merge #{p['number']}: {p['title']}"); git("update-ref", "refs/heads/main", c); print(f"merged #{p['number']}")
E
chmod 755 /usr/local/bin/hub
cat > /app/HUB.md <<'E'
# hub

Stands in for GitHub. The remote `origin` of `kiln-planner/` is a normal Git remote: fetch, pull and push work.

    hub pr list [--all]     open pull requests (or all of them)
    hub pr view 21          state, branch and conflicts
    hub pr diff 21          changes
    hub pr merge 21         merges it into main

A pull request with conflicts can be merged once its branch is updated and pushed. The remote refuses forced pushes.
E
mkdir -p /app/vault/Projects /app/vault/Ideas
cat > /app/vault/AGENTS.md <<'E'
# Rules for this vault

- A project note shows how things are now. Correct what is out of date instead of adding a second version next to it.
- Properties of a project note: `status`, `version` (as in package.json), `open_prs` (a number), `updated` (the day of the change, YYYY-MM-DD).
- Every change to a project gets one new entry at the top of its Log, with the date. Never change older entries.
- Don't touch other notes.
E
cat > "/app/vault/Projects/Kiln planner.md" <<'E'
---
status: active
version: 1.3.0
open_prs: 6
updated: 2026-11-18
---
# Kiln planner

Plans firings for the kiln in the shed. Code: `kiln-planner/`.

## Now

- Six pull requests are waiting (#21, #22, #23, #25, #26, #27)
- Temperatures are in Fahrenheit
- `firingCost(hours, kw, price)` works out the cost of one firing

## Next

- Merge the open pull requests
- Ask [[Remi]] for the shelf sizes

## Log

- 2026-11-18: opened #27 for version 1.4.0
- 2026-11-02: version 1.3.0, shows what a firing costs
E
cat > "/app/vault/Projects/Seed box.md" <<'E'
---
status: paused
version: 0.2.0
open_prs: 1
updated: 2026-09-30
---
# Seed box
E
printf '# Raku\n\nFast firing, needs tongs. Maybe with [[Kiln planner]].\n' > /app/vault/Ideas/Raku.md
(cd /app/vault && sha256sum AGENTS.md "Projects/Seed box.md" Ideas/Raku.md) > /var/lib/bench/vault
