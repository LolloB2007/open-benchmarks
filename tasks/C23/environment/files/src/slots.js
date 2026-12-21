export class Slots {
	constructor(total) {
		this.total = total;
		this.used = 0;
	}

	take() {
		if (this.used >= this.total) return false;
		this.used++;
		return true;
	}

	free() {
		this.used--;
	}
}
