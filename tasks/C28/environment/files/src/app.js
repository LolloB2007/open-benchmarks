import { createServer } from "node:http";
import { clientAddress } from "./client.js";
import { Limiter } from "./limiter.js";

export function createApp({ env = process.env, now = Date.now } = {}) {
	const login = new Limiter({ max: 5, windowMs: 60_000, now }), other = new Limiter({ max: 120, windowMs: 60_000, now });
	return createServer((req, res) => {
		const reply = (status, body) => res.writeHead(status, { "content-type": "application/json" }).end(JSON.stringify(body));
		const isLogin = req.method === "POST" && req.url === "/api/login";
		if (!(isLogin ? login : other).allow(clientAddress(req, env))) return reply(429, { error: "Too many requests" });
		if (isLogin) return reply(401, { error: "Wrong email or password" });
		if (req.url === "/api/items") return reply(200, [{ id: 1, name: "Wool coat" }]);
		reply(404, { error: "Not found" });
	});
}
