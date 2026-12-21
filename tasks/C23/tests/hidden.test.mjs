import assert from "node:assert/strict";
import { test } from "node:test";
const { Approvals } = await import("/app/src/approvals.js"), { Runner } = await import("/app/src/runner.js");
const turn = async (n = 30) => { for (let i = 0; i < n; i++) await new Promise(setImmediate); };
const ends = async (promise) => { let done = false; promise.then(() => { done = true; }, () => { done = true; }); await turn(); return done; };
function make(options = {}) {
	const shown = new Set(), texts = [], approvals = new Approvals({ show: (q) => { shown.add(q.id); texts.push(q); }, hide: (id) => shown.delete(id) });
	return { shown, texts, approvals, runner: new Runner({ policy: (j) => (j.no ? { allowed: false, reason: "not at night" } : { allowed: true }), approvals, ...options }) };
}
const quick = (id, log) => ({ id, work: async () => { log.push(id); } });
test("core:30 jobs after a refused one still run", async () => {
	const { runner } = make(), log = [];
	for (const j of [{ ...quick("a", log), no: true }, quick("b", log), { ...quick("c", log), no: true }, { ...quick("d", log), no: true }, quick("e", log)]) runner.add(j);
	await turn(); assert.deepEqual(log, ["b", "e"]); assert.deepEqual(runner.states(), { a: "refused", b: "done", c: "refused", d: "refused", e: "done" });
});
test("core:30 quitting during a question finishes and closes it", async () => {
	const { runner, shown, approvals } = make(); let got;
	runner.add({ id: "a", work: async ({ ask }) => { got = await ask("Delete the folder?"); } }); await turn(); assert.equal(shown.size, 1);
	assert.ok(await ends(runner.quit())); assert.equal(shown.size, 0); assert.equal(approvals.waiting.length, 0); assert.notEqual(got, "yes"); assert.ok(!["waiting", "running"].includes(runner.states().a));
});
test("extra:10 a second question while quitting doesn't hang either", async () => {
	const { runner, shown } = make(); const got = [];
	runner.add({ id: "a", work: async ({ ask }) => { for (const q of ["one", "two", "three"]) { try { got.push(await ask(q)); } catch { got.push("no"); } } } }); await turn();
	assert.ok(await ends(runner.quit())); assert.equal(shown.size, 0); assert.ok(!got.includes("yes"));
});
test("extra:10 a policy that throws doesn't block the queue", async () => {
	const log = [], { runner } = make({ policy: async (j) => { if (j.id === "a") throw new Error("no rules file"); return { allowed: true }; } });
	const ignore = () => {}; process.on("unhandledRejection", ignore);
	try { runner.add(quick("a", log)); runner.add(quick("b", log)); await turn(); assert.deepEqual(log, ["b"]); assert.ok(["failed", "refused"].includes(runner.states().a)); assert.ok(await ends(runner.quit())); } finally { process.off("unhandledRejection", ignore); }
});
test("keep:12 never more jobs at once than slots", async () => {
	const { runner } = make({ slots: 2 }); let now = 0, most = 0, finished = 0; const go = [];
	for (let i = 0; i < 9; i++) runner.add({ id: `j${i}`, no: i % 3 === 0, work: async () => { most = Math.max(most, ++now); await new Promise((r) => go.push(r)); now--; finished++; if (i === 4) throw new Error("x"); } });
	for (let i = 0; i < 12; i++) { await turn(5); go.shift()?.(); } await turn();
	assert.equal(finished, 6); assert.equal(most, 2); assert.equal(runner.states().j4, "failed");
});
test("keep:8 quitting waits for running work and starts nothing new", async () => {
	const { runner } = make(), log = []; let finish;
	runner.add({ id: "a", work: () => new Promise((r) => { finish = r; }) }); runner.add(quick("b", log)); await turn();
	const quit = runner.quit(); assert.equal(await ends(quit), false); finish(); assert.ok(await ends(quit)); assert.deepEqual(log, []); assert.deepEqual(runner.states(), { a: "done", b: "cancelled" });
});
