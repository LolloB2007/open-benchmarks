export class Queue {
	constructor(redis, name) {
		this.redis = redis;
		this.name = name;
	}

	add(job, data = {}) {
		return this.redis.push(this.name, { job, data });
	}

	get up() {
		return this.redis.status === "ready";
	}
}
