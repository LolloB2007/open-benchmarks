import assert from "node:assert/strict";
import { test } from "node:test";
import { Bridge } from "../src/bridge.js";
import { PretendApp } from "./pretend-app.js";

test("sends a prompt to the open app", async () => {
	const app = new PretendApp({ open: true });
	await new Bridge(app).send("hello", { github: true });
	assert.deepEqual(app.sent, [{ text: "hello", sources: ["GitHub"] }]);
});
