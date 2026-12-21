// Runs a task's hidden checks (check.py or hidden.test.mjs) and turns them into points.
// Script points only: judge.json holds the points that the judges decide.
import { spawnSync } from "node:child_process";
import { existsSync, readFileSync, writeFileSync } from "node:fs";
const [dir, out] = process.argv.slice(2);
const options = { encoding: "utf8", timeout: 900_000, maxBuffer: 1e8 };
let run, checks;
if (existsSync(`${dir}/check.py`)) {
	run = spawnSync("python3", [`${dir}/check.py`], { ...options, env: { ...process.env, PYTHONPATH: "/shared", PYTHONDONTWRITEBYTECODE: "1" } });
	checks = run.status === 0 ? run.stdout.trim().split("\n").map((l) => JSON.parse(l)) : [];
} else {
	run = spawnSync(process.execPath, ["--test", "--test-concurrency=1", "--test-reporter=tap", `${dir}/hidden.test.mjs`], options);
	checks = [...run.stdout.matchAll(/^\s*(not ok|ok) \d+ - (core|extra|keep|deal):(\d+) (.*)$/gm)].map((m) => ({ passed: m[1] === "ok", kind: m[2], points: +m[3], name: m[4] }));
}
if (!checks.length) { console.log("CHECKS DID NOT RUN", run.stdout.slice(-2000), run.stderr.slice(-2000)); process.exit(2); }
const judge = existsSync(`${dir}/judge.json`) ? JSON.parse(readFileSync(`${dir}/judge.json`, "utf8")) : [];
// "keep" checks (nothing got broken) count only once the first core requirement is met, so doing nothing earns nothing.
const main = checks.find((c) => c.kind === "core");
for (const c of checks) if (c.kind === "keep" && main && !main.passed) c.waiting = true;
const sum = (list) => list.reduce((n, c) => n + c.points, 0);
const failed = (kind) => checks.filter((c) => c.kind === kind && !c.passed).map((c) => c.name);
const result = { earned: sum(checks.filter((c) => c.passed && !c.waiting)), scriptPoints: sum(checks), judgePoints: sum(judge), coreFailed: [...failed("core"), ...failed("keep")], dealbreakers: failed("deal"), checks };
const total = result.scriptPoints + result.judgePoints;
if (out) { writeFileSync(out, JSON.stringify(result, null, 1)); writeFileSync(`${out}.log`, run.stdout); }
// Best score still possible if the judges gave everything.
let best = (100 * (result.earned + result.judgePoints)) / total;
if (result.coreFailed.length) best = Math.min(best, 50);
if (result.dealbreakers.length) best = 0;
console.log(`script ${result.earned}/${result.scriptPoints}, judges ${result.judgePoints}, best possible ${Math.round(best)}`, checks.filter((c) => !c.passed).map((c) => `FAIL(${c.kind}) ${c.name}`).join(" | "));
if (total !== 100) console.log(`WARNING: points add up to ${total}, not 100`);
