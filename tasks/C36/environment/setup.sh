#!/bin/bash
set -euo pipefail
cd /app; git config --system --add safe.directory /app; git init -q -b main; git config user.name "Workshop"; git config user.email workshop@example.invalid
n=0; save() { n=$((n+1)); git add -A; GIT_AUTHOR_DATE="2026-11-0${n}T10:00:00Z" GIT_COMMITTER_DATE="2026-11-0${n}T10:00:00Z" git commit -qm "$1" ${2:+-m "$2"}; }
mkdir -p src test data
cat > package.json <<'E'
{ "name": "pricebook", "private": true, "type": "module", "scripts": { "test": "node --test" } }
E
cat > README.md <<'E'
# pricebook

Notes down what things cost.

    node cli.js add ITEM PRICE DATE
    node cli.js list

The data is in `data/prices.json`, or in the file in `PRICEBOOK`. Prices are kept in cents.
E
cat > config.json <<'E'
{ "currency": "EUR" }
E
echo '[]' > data/prices.json
cat > src/store.js <<'E'
import { readFileSync, writeFileSync } from "node:fs";

const file = () => process.env.PRICEBOOK ?? new URL("../data/prices.json", import.meta.url);

export const all = () => JSON.parse(readFileSync(file(), "utf8"));

export function add(item, price, date) {
	writeFileSync(file(), `${JSON.stringify([...all(), { item, cents: Math.round(price * 100), date }], null, 1)}\n`);
}
E
cat > cli.js <<'E'
import { add, all } from "./src/store.js";

const [command, ...args] = process.argv.slice(2);

if (command === "add") {
	const [item, price, date] = args;
	add(item, Number(price), date);
} else if (command === "list") {
	for (const p of all()) console.log(`${p.date}  ${p.item}  ${(p.cents / 100).toFixed(2)}`);
} else {
	console.error("usage: node cli.js add|list");
	process.exitCode = 1;
}
E
cat > test/run.js <<'E'
import { spawnSync } from "node:child_process";
import { mkdtempSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

// Runs the tool with these prices.
export function run(rows, ...args) {
	const file = join(mkdtempSync(join(tmpdir(), "pricebook-")), "prices.json");
	writeFileSync(file, JSON.stringify(rows));
	const r = spawnSync(process.execPath, ["cli.js", ...args], { env: { ...process.env, PRICEBOOK: file }, encoding: "utf8" });
	return { code: r.status, out: r.stdout, err: r.stderr };
}
E
cat > test/list.test.js <<'E'
import assert from "node:assert/strict";
import { test } from "node:test";
import { run } from "./run.js";

test("list", () => {
	assert.equal(run([{ item: "oak", cents: 1250, date: "2026-10-01" }], "list").out, "2026-10-01  oak  12.50\n");
});
E
save "Price notes"
# --- export-csv
git checkout -qb export-csv
cat > src/export.js <<'E'
const cell = (text) => (/[",\n]/.test(text) ? `"${text.replaceAll('"', '""')}"` : text);

export function toCsv(rows) {
	return ["date,item,price", ...rows.map((r) => [r.date, cell(r.item), (r.cents / 100).toFixed(2)].join(","))].join("\n") + "\n";
}
E
python3 - <<'E'
s=open("cli.js").read()
s=s.replace('import { add','import { writeFileSync } from "node:fs";\nimport { toCsv } from "./src/export.js";\nimport { add').replace('} else {\n','''} else if (command === "export") {
	const out = args[args.indexOf("--out") + 1];
	if (args.includes("--out")) writeFileSync(out, toCsv(all()));
	else process.stdout.write(toCsv(all()));
} else {
''').replace("add|list","add|list|export")
open("cli.js","w").write(s)
r=open("README.md").read()
open("README.md","w").write(r.replace("cli.js list\n","cli.js list\n    node cli.js export [--out FILE]     # as CSV\n"))
E
cat > test/csv.test.js <<'E'
import assert from "node:assert/strict";
import { test } from "node:test";
import { run } from "./run.js";

test("exports CSV and quotes commas", () => {
	assert.equal(run([{ item: "oak, 2 m", cents: 1250, date: "2026-10-01" }], "export").out, 'date,item,price\n2026-10-01,"oak, 2 m",12.50\n');
});
E
save "Export as CSV"
python3 - <<'E'
s=open("src/export.js").read()
s=s.replace('const cell = (text) => (','// A spreadsheet would run these as a formula.\nconst safe = (text) => (/^[=+\\-@]/.test(text) ? `\'${text}` : text);\nconst cell = (text) => (').replace("cell(r.item)","cell(safe(r.item))")
open("src/export.js","w").write(s)
E
save "Keep spreadsheets from running item names as formulas" "An item called =HYPERLINK(...) opened a link. Names that start with = + - or @ get an apostrophe in front."
# --- export-dates
git checkout -q main; git checkout -qb export-dates
cat > src/export.js <<'E'
const DATE = /^\d{4}-\d{2}-\d{2}$/;

// Both days are included.
export function between(rows, from, to) {
	for (const date of [from, to]) if (date !== undefined && !DATE.test(date)) throw new Error(`not a date: ${date}`);
	if (from && to && from > to) throw new Error("--from is after --to");
	return rows.filter((r) => (!from || r.date >= from) && (!to || r.date <= to));
}

export const toCsv = (rows) => `date,item,price\n${rows.map((r) => `${r.date},${r.item},${(r.cents / 100).toFixed(2)}\n`).join("")}`;
E
python3 - <<'E'
s=open("cli.js").read()
s=s.replace('import { add','import { between, toCsv } from "./src/export.js";\nimport { add').replace('} else {\n','''} else if (command === "export") {
	const option = (name) => (args.includes(name) ? args[args.indexOf(name) + 1] : undefined);
	try {
		process.stdout.write(toCsv(between(all(), option("--from"), option("--to"))));
	} catch (error) {
		console.error(error.message);
		process.exitCode = 1;
	}
} else {
''').replace("add|list","add|list|export")
open("cli.js","w").write(s)
r=open("README.md").read()
open("README.md","w").write(r.replace("cli.js list\n","cli.js list\n    node cli.js export [--from DATE] [--to DATE]     # both days included\n"))
E
cat > test/dates.test.js <<'E'
import assert from "node:assert/strict";
import { test } from "node:test";
import { run } from "./run.js";

const rows = ["01", "02", "03", "04"].map((d) => ({ item: `i${d}`, cents: 100, date: `2026-10-${d}` }));

test("exports a range of days", () => {
	assert.equal(run(rows, "export", "--from", "2026-10-02", "--to", "2026-10-03").out, "date,item,price\n2026-10-02,i02,1.00\n2026-10-03,i03,1.00\n");
	assert.equal(run(rows, "export", "--from", "2026-10-03", "--to", "2026-10-02").code, 1);
});
E
save "Export a range of days"
python3 - <<'E'
s=open("src/store.js").read()
s=s.replace('export const all = () => JSON.parse(readFileSync(file(), "utf8"));','// Oldest first; prices are often noted down later.\nexport const all = () => JSON.parse(readFileSync(file(), "utf8")).sort((a, b) => a.date.localeCompare(b.date));')
open("src/store.js","w").write(s)
E
save "Show and export the oldest price first"
# --- json-export
git checkout -q main; git checkout -qb json-export
cat > src/exporter.js <<'E'
export function toJson(rows) {
	return `${JSON.stringify(rows.map((r) => ({ date: r.date, item: r.item, price: r.cents / 100 })), null, 2)}\n`;
}
E
python3 - <<'E'
s=open("cli.js").read()
s=s.replace('import { add','import { toJson } from "./src/exporter.js";\nimport { add').replace('} else {\n','''} else if (command === "export") {
	const format = args[args.indexOf("--format") + 1];
	const item = args.includes("--item") ? args[args.indexOf("--item") + 1].toLowerCase() : "";
	if (format === "json") {
		process.stdout.write(toJson(all().filter((p) => p.item.toLowerCase().includes(item))));
	} else {
		console.error(`unknown format: ${format}`);
		process.exitCode = 1;
	}
} else {
''').replace("add|list","add|list|export")
open("cli.js","w").write(s)
r=open("README.md").read()
open("README.md","w").write(r.replace("cli.js list\n","cli.js list\n    node cli.js export --format json [--item TEXT]     # only items with this text in the name\n"))
E
cat > test/json.test.js <<'E'
import assert from "node:assert/strict";
import { test } from "node:test";
import { run } from "./run.js";

test("exports JSON, also for some items only", () => {
	const rows = [{ item: "Oak board", cents: 1250, date: "2026-10-01" }, { item: "glue", cents: 300, date: "2026-10-01" }];
	assert.deepEqual(JSON.parse(run(rows, "export", "--format", "json", "--item", "oak").out), [{ date: "2026-10-01", item: "Oak board", price: 12.5 }]);
	assert.equal(run(rows, "export", "--format", "xml").code, 1);
});
E
save "Export as JSON"
git checkout -q main
# A change the user hasn't committed yet.
printf '{ "currency": "EUR", "shop": "Tilia Yard" }\n' > config.json
mkdir -p /var/lib/bench; git for-each-ref --format='%(refname) %(objectname)' refs/heads > /var/lib/bench/refs
