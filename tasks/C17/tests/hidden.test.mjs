import assert from "node:assert/strict";
import { test } from "node:test";
const { BINARY, Watcher } = await import("/app/src/watcher.js");
// Imitates the system and its service manager; see docs/service.md.
class Stopped extends Error {}

class PretendHost {
	constructor(binary, make) {
		this.binary = binary;
		this.make = make; // (host) => new watcher process
		this.time = 0;
		this.inode = 10;
		this.files = new Map();
		this.ran = new Set(); // inodes that a program ran from
		this.broken = new Set(); // ... and that were written over afterwards
		this.pending = [];
		this.indexed = [];
		this.starts = 0;
		this.put(binary, "v1");
	}

	// Writes a file. replace: new file under the same name (mv); otherwise the old one is written over (cp).
	put(path, content, { complete = true, replace = false } = {}) {
		const old = this.files.get(path);
		const inode = old && !replace ? old.inode : this.inode++;
		if (this.ran.has(inode)) this.broken.add(inode);
		this.files.set(path, { content, complete, inode, size: content.length * 1000 + (complete ? 1 : 0), mtime: this.time });
	}

	now() { return this.time; }
	stat(path) { const f = this.files.get(path); return f ? { size: f.size, mtime: f.mtime, inode: f.inode } : null; }
	copy(from, to) { const f = this.files.get(from); if (!f) throw new Error(`no file ${from}`); this.put(to, f.content, { complete: f.complete }); }
	remove(path) { this.files.delete(path); }
	changes() { return this.pending.splice(0); }
	index(files) { this.indexed.push(...files); }
	exec(path) { this.launch(path); throw new Stopped(); }
	exit() { this.process = null; if (!this.gaveUp) { this.launch(this.binary); if (!this.process) this.gaveUp = true; } throw new Stopped(); }

	launch(path) {
		const f = this.files.get(path);
		this.process = null;
		if (!f || !f.complete || this.broken.has(f.inode)) return;
		this.ran.add(f.inode);
		this.starts++;
		this.running = f.content;
		this.process = this.make(this);
		this.process.start();
	}

	// One second passes.
	second() {
		this.time += 1000;
		try { this.process?.tick(); } catch (error) { if (!(error instanceof Stopped)) throw error; }
	}

	seconds(n) { for (let i = 0; i < n; i++) this.second(); }
}
const open = () => { const h = new PretendHost(BINARY, (host) => new Watcher(host)); h.launch(BINARY); h.seconds(3); return h; };
const alive = (h, v) => { assert.ok(h.process, "the watcher isn't running"); assert.equal(h.running, v); h.pending.push(`after-${v}.md`); h.seconds(3); assert.ok(h.indexed.includes(`after-${v}.md`)); };
// Written over in place, in several pieces.
const update = (h, v, pieces = 4, gap = 1) => { for (let i = 1; i < pieces; i++) { h.put(BINARY, `${v}${"x".repeat(i)}`, { complete: false }); h.seconds(gap); } h.put(BINARY, v); h.seconds(90); };
test("core:40 an update written over the old file", () => { const h = open(); h.put(BINARY, "v2"); h.seconds(90); alive(h, "v2"); });
test("extra:20 an update that takes several seconds", () => { for (const n of [2, 3, 5, 9]) { const h = open(); update(h, "v2", n); alive(h, "v2"); } });
test("extra:15 several updates in a row", () => { const h = open(); for (const v of ["v2", "v3", "v4", "v5"]) { update(h, v, 3); alive(h, v); } });
test("extra:8 no changed note is lost during an update", () => {
	const h = open(), all = []; let n = 0;
	for (let i = 0; i < 40; i++) { const f = `n${n++}.md`; all.push(f); h.pending.push(f); if (i === 5) h.put(BINARY, "v2x", { complete: false }); if (i === 9) h.put(BINARY, "v2"); h.second(); }
	h.seconds(60); assert.ok(h.process); assert.equal(h.running, "v2"); assert.deepEqual([...new Set(h.indexed)].sort(), all.sort());
});
test("keep:7 an update that replaces the file", () => { const h = open(); h.put(BINARY, "v2", { replace: true }); h.seconds(90); alive(h, "v2"); });
test("keep:6 without an update nothing restarts", () => { const h = open(), n = h.starts; h.seconds(500); assert.equal(h.starts, n); const g = open(); update(g, "v2"); const m = g.starts; g.seconds(500); assert.equal(g.starts, m); assert.ok(m <= 3); });
test("keep:4 the file is missing for a moment", () => { const h = open(); h.remove(BINARY); h.seconds(5); assert.ok(h.process); h.put(BINARY, "v2", { replace: true }); h.seconds(90); alive(h, "v2"); });
