import assert from "node:assert/strict";
import { test } from "node:test";
import { Redis } from "../lib/redis.js";
import { start } from "../src/app.js";

const db = (rows) => ({ connect: async () => {}, count: async () => Object.keys(rows).length, find: async (_, item) => rows[item] });

test("gives a known price", async () => {
	const server = await start({ db: db({ oak: { item: "oak", price: 12 } }), redis: new Redis() });
	try {
		const answer = await fetch(`http://127.0.0.1:${server.address().port}/prices/oak`);
		assert.deepEqual(await answer.json(), { item: "oak", price: 12 });
	} finally {
		server.close();
	}
});
