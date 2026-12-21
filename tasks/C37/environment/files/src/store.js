// Client for the remote ledger. The server is not ours: this file mirrors its behaviour and must stay as it is.
// A request can time out after the server has already saved some or all of the rows.
import { existsSync, readFileSync, writeFileSync } from "node:fs";

export class TimeoutError extends Error {}

export class Store {
	/** `faults` lists, per append call, how many rows are saved before a timeout (undefined: no fault). */
	constructor(path, faults = []) {
		this.path = path;
		this.faults = [...faults];
	}
	async all() {
		return existsSync(this.path) ? JSON.parse(readFileSync(this.path, "utf8")) : [];
	}
	async append(rows) {
		const saved = this.faults.length ? this.faults.shift() : undefined;
		const kept = saved === undefined ? rows : rows.slice(0, saved);
		writeFileSync(this.path, JSON.stringify([...(await this.all()), ...kept]));
		if (saved !== undefined) throw new TimeoutError("ledger did not answer in time");
	}
}
