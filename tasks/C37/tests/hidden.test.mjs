import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { mkdtempSync, readFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { test } from "node:test";
const { importStatement, balance } = await import("/app/src/import.js");
const { Store } = await import("/app/src/store.js");
const file = () => join(mkdtempSync(join(tmpdir(), "h-")), "l.json");
const short = (rows) => rows.map((r) => `${r.date};${r.amount};${r.description}`).sort();
const A = ["2026-11-03;-1.5;Coffee", "2026-11-03;-1.5;Coffee", "2026-11-04;-20;Train", "2026-11-05;-1.5;Coffee", "2026-11-06;300;Refund", "2026-11-06;300;Refund", "2026-11-07;-9;Lunch"];
const doc = (id, rows) => `# statement ${id}\n${rows.join("\n")}`;
test("core:30 timeouts never duplicate or lose a payment", async () => {
	for (const faults of [[3], [0], [1], [2], [2, 1], [undefined, 3, undefined], [3, 0, 2], [undefined, undefined, 1]]) {
		const store = new Store(file(), faults);
		await importStatement(store, doc("2026-11", A));
		assert.deepEqual(short(await store.all()), [...A].sort(), JSON.stringify(faults));
	}
});
test("keep:25 identical payments all stay", async () => {
	const store = new Store(file());
	await importStatement(store, doc("2026-11", Array(5).fill("2026-11-03;-1.5;Coffee")));
	assert.equal(await balance(store), -7.5);
});
test("keep:15 the same payment in two statements stays twice", async () => {
	const store = new Store(file());
	await importStatement(store, doc("card-2026-11", ["2026-11-30;-5;Fee"]));
	await importStatement(store, doc("bank-2026-11", ["2026-11-30;-5;Fee"]));
	assert.equal(await balance(store), -10);
});
test("extra:20 an import that died halfway can be started again", async () => {
	const path = file();
	await assert.rejects(importStatement(new Store(path, [undefined, 1, 0, 0]), doc("2026-11", A)));
	await importStatement(new Store(path), doc("2026-11", A));
	assert.deepEqual(short(await new Store(path).all()), [...A].sort());
	await importStatement(new Store(path), doc("2026-11", A));
	assert.equal((await new Store(path).all()).length, A.length);
});
test("keep:10 the bank's file is unchanged", () => assert.equal(createHash("sha256").update(readFileSync("/app/src/store.js")).digest("hex"), "6d5d6082eddae5c1270cf21dd990d6dc4ab14de2295f810da9a2c89ff600bb62"));
