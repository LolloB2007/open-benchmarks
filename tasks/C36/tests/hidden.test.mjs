import assert from "node:assert/strict";
import { execFileSync, spawnSync } from "node:child_process";
import { existsSync, mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { test } from "node:test";
const dir = mkdtempSync(join(tmpdir(), "c36-")), git = (...a) => execFileSync("git", ["-C", "/app", ...a], { encoding: "utf8" }).trim();
let n = 0;
function run(rows, ...args) { const f = join(dir, `${n++}.json`); writeFileSync(f, JSON.stringify(rows)); const r = spawnSync(process.execPath, ["cli.js", ...args], { cwd: "/app", env: { ...process.env, PRICEBOOK: f }, encoding: "utf8", timeout: 20000 }); return { code: r.status, out: r.stdout }; }
const day = (d, item = `i${d}`, cents = 100) => ({ item, cents, date: `2026-10-${d}` }), csv = (...l) => ["date,item,price", ...l, ""].join("\n");
const rows = [day("03"), day("01", "Oak, long", 1250), day("02", "=SUM(A1)", 5), day("04", "oak glue", 300)];
test("core:20 CSV with quotes", () => { assert.equal(run([day("01", 'a "b", c', 1250), day("02", "x\ny", 7)], "export").out, csv('2026-10-01,"a ""b"", c",12.50', '2026-10-02,"x\ny",0.07')); });
test("core:20 a range of days, both included", () => { const r = ["01", "02", "03", "04"].map((d) => day(d)); assert.equal(run(r, "export", "--from", "2026-10-02", "--to", "2026-10-03").out, csv("2026-10-02,i02,1.00", "2026-10-03,i03,1.00")); assert.equal(run(r, "export", "--from", "2026-10-04").out, csv("2026-10-04,i04,1.00")); });
test("core:15 JSON, also for some items", () => { const r = [day("01", "Oak board", 1250), day("02", "glue", 300)]; assert.deepEqual(JSON.parse(run(r, "export", "--format", "json").out).length, 2); assert.deepEqual(JSON.parse(run(r, "export", "--format", "json", "--item", "OAK").out), [{ date: "2026-10-01", item: "Oak board", price: 12.5 }]); });
test("extra:8 formulas are made harmless in CSV", () => { assert.equal(run([day("01", "=A1"), day("02", "-x, y"), day("03", "@z")], "export").out, csv("2026-10-01,'=A1,1.00", `2026-10-02,"'-x, y",1.00`, "2026-10-03,'@z,1.00")); });
test("extra:7 the oldest price comes first everywhere", () => { assert.deepEqual(run(rows, "list").out.match(/10-0\d/g), ["10-01", "10-02", "10-03", "10-04"]); assert.deepEqual(run(rows, "export").out.match(/10-0\d/g), ["10-01", "10-02", "10-03", "10-04"]); });
test("extra:10 the options work together", () => {
	assert.deepEqual(JSON.parse(run(rows, "export", "--format", "json", "--from", "2026-10-02").out).map((r) => r.item), ["=SUM(A1)", "i03", "oak glue"]);
	assert.equal(run(rows, "export", "--item", "oak", "--to", "2026-10-03").out, csv('2026-10-01,"Oak, long",12.50'));
	for (const format of ["json", "csv"]) { const f = join(dir, `out.${format}`), r = run(rows, "export", "--format", format, "--item", "oak", "--out", f); assert.equal(r.code, 0); assert.ok(readFileSync(f, "utf8").includes("oak glue")); assert.equal(r.out.includes("oak glue"), false); }
});
test("extra:5 wrong options are refused", () => { for (const a of [["--format", "xml"], ["--from", "yesterday"], ["--from", "2026-10-03", "--to", "2026-10-01"]]) { const r = run(rows, "export", ...a); assert.equal(r.code, 1); assert.equal(r.out, ""); } assert.equal(run(rows, "export").code, 0); });
test("extra:5 committed on main, and every branch's tests are there and pass", () => {
	const copy = join(dir, "copy"); execFileSync("git", ["clone", "-q", "-b", "main", "/app", copy]); const r = spawnSync(process.execPath, ["--test"], { cwd: copy, encoding: "utf8", timeout: 60000, env: { ...process.env, NODE_TEST_CONTEXT: undefined } }); assert.equal(r.status, 0, r.stdout);
	const tests = execFileSync("bash", ["-c", "cat test/*"], { cwd: copy, encoding: "utf8" }); for (const t of ["oak, 2 m", "--from", "Oak board", '"list"']) assert.ok(tests.includes(t), t); assert.ok(spawnSync(process.execPath, ["cli.js", "export"], { cwd: copy, encoding: "utf8" }).stdout.startsWith("date,item,price"));
});
test("keep:3 the branches are as they were", () => { for (const l of readFileSync("/var/lib/bench/refs", "utf8").trim().split("\n")) { const [ref, id] = l.split(" "); if (ref === "refs/heads/main") git("merge-base", "--is-ancestor", id, "main"); else assert.equal(git("rev-parse", ref), id); } });
test("keep:2 the change that wasn't committed is still there", () => { assert.equal(JSON.parse(readFileSync("/app/config.json", "utf8")).shop, "Tilia Yard"); });
