import { EventEmitter } from "node:events";

// Commands given while disconnected wait, in order, until the connection is there.
export class Redis extends EventEmitter {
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
