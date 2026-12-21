#!/bin/bash
set -e
cat > /app/src/client.js <<'X'
import { createHash, timingSafeEqual } from "node:crypto";
import { isIP } from "node:net";
const same = (a, b) => timingSafeEqual(createHash("sha256").update(a).digest(), createHash("sha256").update(b).digest());
// Address of whoever sent the request; the rate limiter counts per address.
// The visitor's address from the website counts only with the shared secret, because anyone can send that header.
export function clientAddress(req, env = process.env) {
	const visitor = req.headers["x-web-client-ip"], secret = req.headers["x-web-secret"];
	if (env.WEB_PROXY_SECRET && secret && same(secret, env.WEB_PROXY_SECRET) && isIP(visitor ?? "")) return visitor;
	return req.headers["x-edge-client-ip"] ?? req.socket.remoteAddress;
}
X
