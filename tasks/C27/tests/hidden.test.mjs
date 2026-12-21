import assert from "node:assert/strict";
import { test } from "node:test";
const { start } = await import("/app/src/app.js");
import { EventEmitter } from "node:events";

// Commands given while disconnected wait, in order, until the connection is there.
class Redis extends EventEmitter {
	#waiting = [];

	constructor({ connected = true } = {}) {
		super();
		this.status = connected ? "ready" : "reconnecting";
		this.lists = {};
	}

	push(list, value) {
		return new Promise((resolve) => {
			const run = () => {
				(this.lists[list] ??= []).push(value);
				resolve(this.lists[list].length);
			};
			if (this.status === "ready") run();
			else this.#waiting.push(run);
		});
	}

	// Called by the network layer.
	connected() {
		this.status = "ready";
		for (const run of this.#waiting.splice(0)) run();
		this.emit("ready");
	}

	lost() {
		this.status = "reconnecting";
		this.emit("close");
	}
}
const base = (rows) => ({ rows, connect: async () => {}, count: async () => Object.keys(rows).length, find: async (_, item) => rows[item] });
// Real time passes only for network calls on this machine; a hanging promise is cut off after 8 seconds.
const soon = (p, what = "it hangs", ms = 8000) => { let t; return Promise.race([p, new Promise((_, no) => { t = setTimeout(() => no(new Error(what)), ms); })]).finally(() => clearTimeout(t)); };
const jobs = (r, job) => (r.lists.jobs ?? Object.values(r.lists).flat()).filter((j) => j.job === job);
const turn = async () => { for (let i = 0; i < 50; i++) await new Promise(setImmediate); };
async function using(options, fn) {
	const server = await soon(start(options), "the app never starts"); const get = async (p) => { const r = await soon(fetch(`http://127.0.0.1:${server.address().port}${p}`, { headers: { connection: "close" } }), `${p} hangs`); return [r.status, await r.json()]; };
	try { return await fn(get); } finally { server.closeAllConnections(); server.close(); }
}
test("core:35 starts without Redis", () => using({ db: base({}), redis: new Redis({ connected: false }) }, async (get) => { const [s, b] = await get("/health"); assert.equal(s, 200); assert.equal(b.queue, "down"); }));
test("core:20 the index is filled once when Redis is back", async () => {
	const redis = new Redis({ connected: false });
	await using({ db: base({}), redis }, async (get) => { redis.connected(); await turn(); assert.equal(jobs(redis, "fill-index").length, 1); redis.lost(); await turn(); redis.connected(); await turn(); assert.equal(jobs(redis, "fill-index").length, 1); assert.equal((await get("/health"))[1].queue, "up"); });
});
test("extra:20 an unknown item is answered while Redis is down", () => using({ db: base({ oak: { item: "oak", price: 12 } }), redis: new Redis({ connected: false }) }, async (get) => { assert.equal((await get("/prices/elm"))[0], 202); assert.deepEqual(await get("/prices/oak"), [200, { item: "oak", price: 12 }]); }));
test("extra:10 Redis goes away later and comes back", async () => {
	const redis = new Redis(); await using({ db: base({ oak: { item: "oak", price: 1 } }), redis }, async (get) => { redis.lost(); assert.equal((await get("/prices/elm"))[0], 202); redis.connected(); await turn(); assert.equal((await get("/prices/ash"))[0], 202); await turn(); assert.equal(jobs(redis, "lookup").filter((j) => j.data.item === "ash").length, 1); assert.ok(jobs(redis, "lookup").filter((j) => j.data.item === "elm").length <= 1); });
});
test("keep:8 with Redis everything is queued as before", async () => { const redis = new Redis(); await using({ db: base({}), redis }, async (get) => { await turn(); assert.equal(jobs(redis, "fill-index").length, 1); assert.equal((await get("/prices/elm"))[0], 202); await turn(); assert.deepEqual(jobs(redis, "lookup"), [{ job: "lookup", data: { item: "elm" } }]); }); });
test("keep:4 a full index isn't filled again", async () => { for (const connected of [true, false]) { const redis = new Redis({ connected }); await using({ db: base({ oak: {} }), redis }, async () => { redis.connected(); await turn(); assert.equal(jobs(redis, "fill-index").length, 0); }); } });
test("keep:3 without the database it still doesn't start", async () => { await assert.rejects(soon(start({ db: { ...base({}), connect: async () => { throw new Error("no database"); } }, redis: new Redis() })), /no database/); });
