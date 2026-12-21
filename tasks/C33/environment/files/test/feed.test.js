import assert from "node:assert/strict";
import { test } from "node:test";
import { Broker } from "../src/broker.js";
import { PriceFeed } from "../src/feed.js";
import { Scheduler } from "../src/scheduler.js";

test("goes on after a 503 from the broker", async () => {
	let time = 0, calls = 0;
	const scheduler = new Scheduler({ now: () => time });
	const broker = new Broker(async () => (++calls === 1 ? { status: 503 } : { status: 200, body: '{"price": 12}' }));
	const feed = new PriceFeed({ broker, scheduler, symbols: ["OAK"], log() {} });
	feed.start();
	for (; time <= 20_000; time += 1000) await scheduler.run();
	assert.equal(feed.status().prices.OAK.price, 12);
});
