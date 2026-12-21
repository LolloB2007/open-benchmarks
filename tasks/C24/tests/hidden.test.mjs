import assert from "node:assert/strict";
import { test } from "node:test";
const { Bridge } = await import("/app/src/bridge.js");
// Imitates the chat app with a clock of its own, see docs/app.md. All times in ms.
class PretendApp {
	constructor({ open = false, window = 4000, piece = 2500, settle = 3000, sending = 1000, dead = false } = {}) {
		Object.assign(this, { time: 0, speed: { window, piece, settle, sending }, dead, sent: [], sources: new Set(), text: "", cursor: undefined, started: undefined, described: undefined, menu: undefined, calls: 0 });
		if (open) {
			this.warm = true;
			this.started = -100_000;
			this.described = -90_000;
			this.cursor = "composer";
		}
	}

	now() { return this.time; }
	async sleep(ms) { this.time += Math.max(ms, 1); if (this.time > 3_600_000) throw new Error("waited for more than an hour"); }
	running() { return this.started !== undefined && !this.dead; }
	launch() { this.started ??= this.time; }
	window() { return this.running() && this.time - this.started >= this.speed.window; }
	enhance() { if (this.window() && !this.warm) this.described = this.time; } // an app that has been open for long keeps its description

	tree() {
		if (++this.calls > 100_000) throw new Error("asked too often");
		this.settleSending();
		if (!this.window()) return [];
		const seen = ["window"], age = this.described === undefined ? -1 : this.time - this.described;
		["composer", "Send", "+ button"].forEach((name, i) => { if (age >= this.speed.piece * (i + 1)) seen.push(name); });
		if (this.menu !== undefined && this.time >= this.menu) seen.push("menu: GitHub");
		return seen;
	}

	need(name) { if (!this.tree().includes(name)) throw new Error(`${name} isn't there`); }
	async focus(name) { this.need(name); this.cursor = name; }
	async paste(text) {
		this.settleSending();
		const ready = this.window() && this.cursor === "composer" && this.time - this.started >= this.speed.window + this.speed.piece + this.speed.settle;
		if (ready) this.text += text;
	}
	composer() { this.settleSending(); return this.text; }
	settleSending() { if (this.clearAt !== undefined && this.time >= this.clearAt) { this.text = ""; this.clearAt = undefined; } }

	async press(name) {
		this.need(name);
		if (name === "+ button") this.menu = this.time + 700;
		if (name === "menu: GitHub") { this.sources.add("GitHub"); this.menu = undefined; }
		if (name === "Send" && this.text) {
			this.sent.push({ text: this.text, sources: [...this.sources] });
			this.clearAt = this.time + this.speed.sending;
		}
	}
}
const once = (app, text, github) => assert.deepEqual(app.sent, [{ text, sources: github ? ["GitHub"] : [] }]);
async function cold(options, github = true, text = "hello") { const app = new PretendApp(options); await new Bridge(app).send(text, { github }); await app.sleep(60_000); app.tree(); once(app, text, github); return app; }
test("core:35 a prompt with GitHub after a cold start", () => cold({}));
test("core:20 a plain prompt after a cold start", () => cold({}, false));
test("extra:15 slower and faster starts", async () => { for (const window of [500, 6000, 15_000]) for (const piece of [900, 3000, 5000]) for (const settle of [0, 4000, 9000]) for (const github of [true, false]) await cold({ window, piece, settle }, github); });
test("extra:10 a slow connection doesn't send it twice", async () => { for (const sending of [3000, 8000, 20_000]) { await cold({ sending }); const app = new PretendApp({ open: true, sending }); await new Bridge(app).send("x"); await app.sleep(60_000); once(app, "x", false); } });
test("keep:8 an app that doesn't start gives a clear error in under five minutes", async () => {
	for (const o of [{ dead: true }, { window: 1e9 }]) { const app = new PretendApp(o); await assert.rejects(new Bridge(app).send("x", { github: true }), (e) => e.stage === "pre-send"); assert.ok(app.now() < 300_000); assert.equal(app.sent.length, 0); }
});
test("extra:5 several prompts in a row", async () => { const app = new PretendApp(), b = new Bridge(app); for (const t of ["one", "two", "three"]) { await b.send(t); await app.sleep(30_000); } assert.deepEqual(app.sent.map((s) => s.text), ["one", "two", "three"]); });
test("keep:7 the open app works and stays quick", async () => { for (const github of [true, false]) { const app = new PretendApp({ open: true }); await new Bridge(app).send("hi", { github }); assert.ok(app.now() <= 15_000, `${app.now()}`); await app.sleep(60_000); once(app, "hi", github); } });
