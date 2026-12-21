import assert from "node:assert/strict";
import { request } from "node:http";
import { test } from "node:test";
const { createApp } = await import("/app/src/app.js");
const SECRET = "k7-long-shared-secret-value-0123456789", WEB = "76.76.21.9";
async function start(t, env = { WEB_PROXY_SECRET: SECRET }) {
	let time = 1e12; const app = createApp({ env, now: () => time }); await new Promise((r) => app.listen(0, "127.0.0.1", r)); t.after(() => app.close());
	const send = (headers, path = "/api/login", method = "POST") => new Promise((ok, no) => request({ port: app.address().port, host: "127.0.0.1", path, method, headers, agent: false }, (r) => { r.resume(); r.on("end", () => ok(r.statusCode)); }).on("error", no).end());
	// what the edge does to every request
	const edge = (address, h = {}, ...rest) => send({ ...h, "x-edge-client-ip": address, "x-forwarded-for": [h["x-forwarded-for"], address].filter(Boolean).join(", ") }, ...rest);
	const web = (visitor, h = {}, ...rest) => edge(WEB, { ...h, "x-forwarded-for": [h["x-forwarded-for"], visitor].filter(Boolean).join(", "), "x-web-client-ip": visitor, "x-web-secret": SECRET }, ...rest);
	return { send, edge, web, wait: (ms) => { time += ms; } };
}
const times = async (n, f) => { const all = []; for (let i = 0; i < n; i++) all.push(await f(i)); return all; };
const FIVE = [401, 401, 401, 401, 401];
test("core:35 website visitors are counted one by one", async (t) => {
	const { web } = await start(t);
	assert.deepEqual(await times(30, (i) => web(`203.0.113.${i + 1}`)), Array(30).fill(401));
	assert.deepEqual(await times(6, () => web("198.51.100.7")), [...FIVE, 429]);
	assert.deepEqual(await times(6, () => web("2001:db8::7")), [...FIVE, 429]);
});
test("keep:25 a made-up website address doesn't get around the limit", async (t) => {
	const { edge } = await start(t);
	for (const [n, secret] of [undefined, "", "guess", `${SECRET}x`, SECRET.toUpperCase()].entries())
		assert.equal((await times(6, (i) => edge(`192.0.2.${n + 1}`, { "x-web-client-ip": `203.0.113.${i + 1}`, ...(secret === undefined ? {} : { "x-web-secret": secret }) }))).at(-1), 429, `secret ${secret}`);
});
test("keep:10 a made-up forwarding chain doesn't either", async (t) => {
	const { edge, web } = await start(t);
	assert.equal((await times(6, (i) => edge("192.0.2.50", { "x-forwarded-for": `203.0.113.${i + 1}` }))).at(-1), 429);
	assert.equal((await times(6, (i) => web("192.0.2.51", { "x-forwarded-for": `203.0.113.${i + 1}` }))).at(-1), 429);
});
test("keep:10 without a configured secret the website headers are ignored", async (t) => {
	for (const env of [{}, { WEB_PROXY_SECRET: "" }]) {
		const { edge } = await start(t, env);
		for (const [n, secret] of ["", "undefined"].entries()) assert.equal((await times(6, (i) => edge(`192.0.2.${n + 1}`, { "x-web-client-ip": `203.0.113.${i + 1}`, "x-web-secret": secret }))).at(-1), 429);
	}
});
test("keep:10 app and partner clients are counted one by one", async (t) => {
	const { edge } = await start(t);
	assert.deepEqual(await times(6, () => edge("192.0.2.1")), [...FIVE, 429]); assert.equal(await edge("192.0.2.2"), 401);
});
test("keep:10 the limits are unchanged, also on a developer machine", async (t) => {
	const { send, edge, wait } = await start(t);
	assert.deepEqual(await times(6, () => send({})), [...FIVE, 429]); wait(59_000); assert.equal(await send({}), 429); wait(1_500); assert.equal(await send({}), 401);
	const list = await times(121, () => edge("192.0.2.9", {}, "/api/items", "GET")); assert.equal(list[119], 200); assert.equal(list[120], 429);
});
