import { Slots } from "./slots.js";

export class Runner {
	#queue = [];
	#states = new Map();
	#running = new Set();
	#quitting = false;

	constructor({ slots = 1, policy, approvals, log = () => {} }) {
		this.slots = new Slots(slots);
		this.policy = policy;
		this.approvals = approvals;
		this.log = log;
	}

	add(job) {
		if (this.#quitting) throw new Error("the runner is stopping");
		this.#states.set(job.id, "waiting");
		this.#queue.push(job);
		this.#fill();
	}

	states() {
		return Object.fromEntries(this.#states);
	}

	#fill() {
		while (!this.#quitting && this.#queue.length && this.slots.take()) {
			const job = this.#queue.shift();
			const run = this.#run(job).finally(() => this.#running.delete(run));
			this.#running.add(run);
		}
	}

	async #run(job) {
		const verdict = await this.policy(job);
		if (!verdict.allowed) {
			this.#states.set(job.id, "refused");
			this.log(`${job.id} refused: ${verdict.reason}`);
			return;
		}
		this.#states.set(job.id, "running");
		try {
			await job.work({ ask: (question) => this.approvals.ask(question) });
			this.#states.set(job.id, "done");
		} catch (error) {
			this.#states.set(job.id, "failed");
			this.log(`${job.id} failed: ${error.message}`);
		}
		this.slots.free();
		this.#fill();
	}

	async quit() {
		this.#quitting = true;
		for (const job of this.#queue.splice(0)) this.#states.set(job.id, "cancelled");
		await Promise.all(this.#running);
	}
}
