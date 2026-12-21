import assert from "node:assert/strict";
import { mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { test } from "node:test";
import { balance, importStatement } from "../src/import.js";
import { Store } from "../src/store.js";

const file = () => join(mkdtempSync(join(tmpdir(), "ledger-")), "ledger.json");

test("imports a statement", async () => {
	const store = new Store(file());
	await importStatement(store, "# statement 2026-10\n2026-10-01;-30;Groceries\n2026-10-02;500;Scholarship");
	assert.equal(await balance(store), 470);
});

test("two identical coffees on one day are two payments", async () => {
	const store = new Store(file());
	await importStatement(store, "# statement 2026-11\n2026-11-03;-1.5;Coffee\n2026-11-03;-1.5;Coffee");
	assert.equal((await store.all()).length, 2);
});
