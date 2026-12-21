// Imitates the system and its service manager; see docs/service.md.
export class Stopped extends Error {}

export class PretendHost {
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
