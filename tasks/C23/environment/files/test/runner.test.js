import assert from "node:assert/strict";
import { test } from "node:test";
import { Approvals } from "../src/approvals.js";
import { Runner } from "../src/runner.js";

test("runs jobs one after another", async () => {
	const order = [], approvals = new Approvals({ show() {}, hide() {} });
	const runner = new Runner({ policy: () => ({ allowed: true }), approvals });
	for (const id of ["a", "b"]) runner.add({ id, work: async () => { order.push(id); } });
	await new Promise(setImmediate);
	await runner.quit();
	assert.deepEqual(order, ["a", "b"]);
	assert.deepEqual(runner.states(), { a: "done", b: "done" });
});
