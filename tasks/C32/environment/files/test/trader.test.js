import assert from "node:assert/strict";
import { test } from "node:test";
import { trade } from "../src/trader.js";
test("the first order uses at most half of the equity as margin", () => {
	const sent = [], account = { equity: 999, leverage: 5, positions: [], workingOrders: [] };
	trade(account, { symbol: "SPY", side: "buy", price: 50, stop: 49.9, lot: 1 }, { send: (o) => sent.push(o) });
	assert.equal(sent[0].quantity, 49);
});
