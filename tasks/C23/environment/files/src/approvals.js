export class Approvals {
	#open = new Map();
	#next = 1;

	constructor(screen) {
		this.screen = screen;
	}

	ask(text) {
		const id = this.#next++;
		return new Promise((resolve) => {
			this.#open.set(id, resolve);
			this.screen.show({ id, text });
		});
	}

	answer(id, value) {
		const resolve = this.#open.get(id);
		if (!resolve) return false;
		this.#open.delete(id);
		this.screen.hide(id);
		resolve(value === "yes" ? "yes" : "no");
		return true;
	}

	get waiting() {
		return [...this.#open.keys()];
	}
}
