import assert from "node:assert/strict";
import { test } from "node:test";
import { createApp } from "../src/app.js";
test("the sixth login within a minute is refused", async (t) => {
	const app = createApp({ env: {} }); await new Promise((r) => app.listen(0, "127.0.0.1", r)); t.after(() => app.close());
	const login = () => fetch(`http://127.0.0.1:${app.address().port}/api/login`, { method: "POST" }).then((r) => r.status);
	for (let i = 0; i < 5; i++) assert.equal(await login(), 401);
	assert.equal(await login(), 429);
});
