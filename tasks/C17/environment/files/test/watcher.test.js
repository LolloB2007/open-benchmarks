import assert from "node:assert/strict";
import { test } from "node:test";
import { BINARY, Watcher } from "../src/watcher.js";
import { PretendHost } from "./pretend-host.js";

test("indexes changed notes", () => {
	const host = new PretendHost(BINARY, (h) => new Watcher(h));
	host.launch(BINARY);
	host.pending.push("a.md");
	host.seconds(2);
	assert.deepEqual(host.indexed, ["a.md"]);
});
