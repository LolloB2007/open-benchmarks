export class Prices {
	constructor(db, queue) {
		this.db = db;
		this.queue = queue;
	}

	async init() {
		if ((await this.db.count("prices")) > 0) return;
		try {
			await this.queue.add("fill-index");
		} catch (error) {
			console.warn(`the index can't be filled now: ${error.message}`);
		}
	}

	async get(item) {
		const row = await this.db.find("prices", item);
		if (row) return { status: 200, body: row };
		try {
			await this.queue.add("lookup", { item });
		} catch (error) {
			console.warn(`no lookup for ${item}: ${error.message}`);
		}
		return { status: 202, body: { item, status: "looking it up" } };
	}
}
