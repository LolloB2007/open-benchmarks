import { createServer } from "node:http";
import { Prices } from "./prices.js";
import { Queue } from "./queue.js";

export async function start({ db, redis, port = 0 }) {
	await db.connect();
	const queue = new Queue(redis, "jobs");
	const prices = new Prices(db, queue);
	await prices.init();
	const server = createServer(async (request, response) => {
		const { status, body } = await route(request.url).catch((error) => ({ status: 500, body: { error: error.message } }));
		response.writeHead(status, { "content-type": "application/json" }).end(JSON.stringify(body));
	});
	async function route(url) {
		if (url === "/health") return { status: 200, body: { ok: true, queue: queue.up ? "up" : "down" } };
		const item = url.match(/^\/prices\/([\w-]+)$/)?.[1];
		return item ? prices.get(item) : { status: 404, body: { error: "not found" } };
	}
	await new Promise((done) => server.listen(port, "127.0.0.1", done));
	return server;
}
