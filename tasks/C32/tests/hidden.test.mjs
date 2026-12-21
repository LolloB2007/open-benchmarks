import assert from "node:assert/strict";
import { test } from "node:test";
const { trade } = await import("/app/src/trader.js"), { checkMargin } = await import("/app/src/margin.js");
const account = (more = {}) => ({ equity: 1000, leverage: 5, positions: [], workingOrders: [], ...more });
const run = (a, s) => { const sent = []; trade(a, { symbol: "X", side: "buy", price: 10, stop: 9.99, lot: 1, ...s }, { send: (o) => sent.push(o) }); assert.ok(sent.length <= 1); return sent[0]?.quantity ?? 0; };
const pos = (quantity, price) => ({ symbol: "P", quantity, price, stop: 1 });
test("core:40 the second order shrinks to what still fits", () => {
	assert.equal(run(account({ positions: [pos(350, 10)] }), {}), 150); // 700 used, 300 free
	assert.equal(run(account({ positions: [pos(301, 10)] }), { lot: 10 }), 190); // 398 free: 199 units, whole lots
	assert.equal(run(account({ positions: [pos(350, 10)] }), { side: "sell", stop: 10.01 }), -150);
});
test("extra:20 short positions and orders still waiting count as used", () => {
	assert.equal(run(account({ positions: [pos(-350, 10)] }), {}), 150);
	assert.equal(run(account({ positions: [pos(200, 10)], workingOrders: [pos(150, 10)] }), {}), 150);
	assert.equal(run(account({ positions: [pos(200, 10), pos(-150, 10)] }), {}), 150);
});
test("keep:10 nothing free means no order", () => {
	for (const q of [500, 600]) assert.equal(run(account({ positions: [pos(q, 10)] }), {}), 0);
	assert.equal(run(account({ positions: [pos(499.9, 10)] }), {}), 0);
});
test("extra:10 over many accounts an order always fits and is never smaller than needed", () => {
	let seed = 7; const r = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
	for (let i = 0; i < 3000; i++) {
		const price = 5 + Math.round(r() * 20000) / 100, distance = price * (0.0005 + r() * 0.05), lot = [1, 1, 5, 10][Math.floor(r() * 4)], a = account({ equity: 500 + r() * 20000, leverage: 1 + Math.floor(r() * 5) });
		a.positions.push(pos(((r() < 0.5 ? -1 : 1) * r() * 0.9 * a.equity * a.leverage) / price, price));
		const before = structuredClone(a), q = run(a, { price, stop: price - distance, lot }), more = q + lot;
		if (q) assert.ok(checkMargin(before, { quantity: q, price }).ok);
		const risk = (more * distance) / before.equity > 0.01 - 1e-9, half = (more * price) / before.leverage > before.equity * 0.5 - 1e-6, full = !checkMargin(before, { quantity: more + 1e-6, price }).ok;
		assert.ok(risk || half || full, `account ${i}: ${q} could have been ${more}`);
	}
});
test("keep:10 risk, leverage and the 50% rule are unchanged", () => {
	assert.equal(run(account(), {}), 250); assert.equal(run(account(), { stop: 9.5 }), 20); assert.equal(run(account({ leverage: 1 }), {}), 50); assert.equal(run(account({ positions: [pos(100, 10)] }), {}), 250);
});
test("keep:10 the last check still refuses an order that doesn't fit", () => {
	const a = account({ positions: [pos(350, 10)] }); assert.equal(checkMargin(a, { quantity: 151, price: 10 }).ok, false); assert.equal(checkMargin(a, { quantity: 150, price: 10 }).ok, true);
});
