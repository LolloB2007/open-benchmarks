export class Scheduler {
	#tasks = [];

	constructor(clock = { now: () => Date.now() }) {
		this.clock = clock;
	}

	every(ms, task) {
		const entry = { ms, task, next: this.clock.now() + ms };
		this.#tasks.push(entry);
		return () => this.#drop(entry);
	}

	#drop(entry) {
		this.#tasks = this.#tasks.filter((t) => t !== entry);
	}

	// Runs everything that is due. Called once a second by the main loop.
	async run() {
		for (const entry of [...this.#tasks]) {
			if (this.clock.now() < entry.next) continue;
			entry.next = this.clock.now() + entry.ms;
			try {
				await entry.task();
			} catch {
				this.#drop(entry);
			}
		}
	}
}
