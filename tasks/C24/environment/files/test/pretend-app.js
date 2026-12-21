// Imitates the chat app with a clock of its own, see docs/app.md. All times in ms.
export class PretendApp {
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
