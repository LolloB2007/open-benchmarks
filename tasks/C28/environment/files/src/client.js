// Address of whoever sent the request; the rate limiter counts per address.
export function clientAddress(req, env = process.env) {
	const hops = String(req.headers["x-forwarded-for"] ?? "").split(",").map((s) => s.trim()).filter(Boolean);
	return hops.at(-1) ?? req.socket.remoteAddress;
}
