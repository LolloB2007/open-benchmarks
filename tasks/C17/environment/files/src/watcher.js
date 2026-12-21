import { version } from "./version.js";

export const BINARY = "/usr/local/bin/indexer";
export const CACHE = "/home/me/.cache/indexer";

// The service calls start() once and then tick() every second.
export class Watcher {
	constructor(host, { log = () => {} } = {}) {
		this.host = host;
		this.log = log;
	}

	start() {
		this.binary = this.host.stat(BINARY);
		this.log(`watching, version ${version(this.binary)}`);
	}

	tick() {
		if (this.updated()) {
			this.log("new version installed, restarting");
			this.host.exit(0);
		}
		const files = this.host.changes();
		if (files.length) this.host.index(files);
	}

	updated() {
		const now = this.host.stat(BINARY);
		return now !== null && version(now) !== version(this.binary);
	}
}
