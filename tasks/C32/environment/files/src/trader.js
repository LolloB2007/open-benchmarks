import { checkMargin } from "./margin.js";
import { sizeOrder } from "./sizer.js";

// signal: { symbol, side: "buy" | "sell", price, stop, lot }
export function trade(account, signal, broker, log = () => {}) {
	const size = sizeOrder(account, signal);
	if (size === 0) return log(`${signal.symbol}: too small to trade`), null;
	const order = { symbol: signal.symbol, quantity: signal.side === "sell" ? -size : size, price: signal.price, stop: signal.stop };
	const check = checkMargin(account, order);
	if (!check.ok) return log(`${signal.symbol}: rejected, ${check.reason}`), null;
	broker.send(order);
	account.workingOrders.push(order); // becomes a position once it's filled
	return order;
}
