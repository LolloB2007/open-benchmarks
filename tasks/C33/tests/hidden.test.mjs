import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
const { Broker } = await import("/app/src/broker.js"), { PriceFeed } = await import("/app/src/feed.js"), { Scheduler } = await import("/app/src/scheduler.js");
function make(symbols, answer, begin = 1_000_000) {
	const w = { time: begin, log: [], seen: [] }; w.scheduler = new Scheduler({ now: () => w.time });
	w.broker = new Broker(async (path) => { const s = path.split("/").at(-1), r = answer(s, w.time - begin); return typeof r === "number" ? { status: 200, body: JSON.stringify({ price: r }) } : r; });
	w.feed = new PriceFeed({ broker: w.broker, scheduler: w.scheduler, symbols, log: (...a) => w.log.push(a.map((x) => x?.message ?? String(x)).join(" ")) });
	w.feed.onPrice((s, p) => w.seen.push([s, p, w.time - begin])); w.pass = async (seconds) => { for (let i = 0; i < seconds; i++) { w.time += 1000; await w.scheduler.run(); } }; w.feed.start(); return w;
}
const fail = (e) => { throw e; };
test("core:40 polling survives every kind of error", async () => {
	for (const bad of [() => fail(new TypeError("fetch failed")), () => fail(Object.assign(new Error("GOAWAY"), { code: "ERR_HTTP2" })), () => ({ status: 200, body: "<html>" }), () => undefined, () => fail("text"), () => fail(undefined), () => fail(null)]) {
		const w = make(["OAK"], (s, t) => (t === 10_000 ? bad() : t / 1000)); await w.pass(60); assert.equal(w.feed.status().prices.OAK.price, 60);
	}
});
test("extra:10 one broken symbol doesn't hold up the others", async () => { const w = make(["BAD", "OAK"], (s, t) => (s === "BAD" ? fail(new Error("x")) : t)); await w.pass(60); assert.equal(w.feed.status().prices.OAK.price, 60_000); assert.equal(w.seen.length, 12); });
test("extra:10 a strategy that throws doesn't stop prices or other strategies", async () => {
	const w = make(["OAK", "ELM"], (s, t) => t); const got = []; w.feed.onPrice(() => fail(new Error("bug in strategy"))); w.feed.onPrice((s) => got.push(s)); await w.pass(60);
	assert.equal(w.feed.status().prices.ELM.price, 60_000); assert.equal(got.length, 24); assert.ok(w.log.some((l) => l.includes("bug in strategy")));
});
test("extra:15 old prices are reported, and fresh ones again", async () => {
	const w = make(["OAK", "ELM"], (s, t) => (s === "OAK" && t > 60_000 && t < 900_000 ? fail(new Error("x")) : t)); await w.pass(60); let s = w.feed.status(); assert.equal(s.stale, false); assert.deepEqual(s.staleSymbols, []);
	await w.pass(280); assert.equal(w.feed.status().stale, false); await w.pass(40); s = w.feed.status(); assert.equal(s.stale, true); assert.deepEqual(s.staleSymbols, ["OAK"]);
	await w.pass(600); assert.equal(w.feed.status().stale, false);
});
test("extra:5 a symbol that never had a price becomes old too", async () => { const w = make(["OAK"], () => ({ status: 503 })); await w.pass(60); assert.equal(w.feed.status().stale, false); await w.pass(300); assert.deepEqual(w.feed.status().staleSymbols, ["OAK"]); });
test("extra:8 failed polls are counted and logged", async () => { const w = make(["OAK"], (s, t) => (t === 10_000 ? fail(new Error("broken pipe")) : t === 20_000 ? { status: 503 } : 1)); await w.pass(60); assert.equal(w.feed.status().errors, 2); assert.ok(w.log.some((l) => l.includes("broken pipe"))); assert.ok(w.log.some((l) => l.includes("503"))); });
test("keep:7 the scheduler still drops tasks that throw", async () => { let time = 0, n = 0; const s = new Scheduler({ now: () => time }); s.every(1000, () => { n++; throw new Error("x"); }); for (time = 0; time < 9000; time += 1000) await s.run(); assert.equal(n, 1); });
test("keep:5 prices, order and stopping work as before", async () => { const w = make(["OAK", "ELM"], (s, t) => t); await w.pass(11); assert.deepEqual(w.seen, [["OAK", 5000, 5000], ["ELM", 5000, 5000], ["OAK", 10_000, 10_000], ["ELM", 10_000, 10_000]]); assert.equal(w.feed.status().running, true); w.feed.stop(); await w.pass(30); assert.equal(w.seen.length, 4); });
