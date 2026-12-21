export class Limiter {
	#seen = new Map();
	constructor({ max, windowMs, now = Date.now }) { Object.assign(this, { max, windowMs, now }); }
	allow(key) {
		const t = this.now(), recent = (this.#seen.get(key) ?? []).filter((at) => t - at < this.windowMs);
		const ok = recent.length < this.max;
		if (ok) recent.push(t);
		this.#seen.set(key, recent);
		return ok;
	}
}
