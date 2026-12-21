cd /app && python3 - <<'E'
p="src/watcher.js"; s=open(p).read()
a=s.index("	tick() {"); 
s=s[:a]+'''	tick() {
		const files = this.host.changes();
		if (files.length) this.host.index(files);
		if (this.updated()) this.restart();
	}

	// True once the installed file differs from ours and has stopped changing.
	updated() {
		const now = this.host.stat(BINARY);
		if (now === null || version(now) === version(this.binary)) {
			this.seen = undefined;
			return false;
		}
		if (version(now) !== this.seen?.version) {
			this.seen = { version: version(now), since: this.host.now() };
			return false;
		}
		return this.host.now() - this.seen.since >= SETTLED;
	}

	// The installed path can't be started any more once it was written over, so we carry on from a fresh private copy.
	restart() {
		const copy = `${CACHE}/bin/indexer-${this.seen.version.replaceAll(":", "-")}-${this.host.now()}`;
		this.log("new version installed, carrying on with it");
		this.host.copy(BINARY, copy);
		this.host.exec(copy, ["watch"]);
	}
}
'''
s=s.replace("// The service calls","const SETTLED = 5000; // an update writes the file in pieces\n\n// The service calls")
open(p,"w").write(s)
E
