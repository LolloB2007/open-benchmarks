// Last check before an order goes out. Margin is the part of a position's value that has to be covered by our own money.
export const marginOf = (quantity, price, leverage) => (Math.abs(quantity) * price) / leverage;

export function usedMargin(account) {
	const held = account.positions.reduce((sum, p) => sum + marginOf(p.quantity, p.price, account.leverage), 0);
	const working = account.workingOrders.reduce((sum, o) => sum + marginOf(o.quantity, o.price, account.leverage), 0);
	return held + working;
}

export function checkMargin(account, order) {
	const needed = marginOf(order.quantity, order.price, account.leverage), free = account.equity - usedMargin(account);
	return needed <= free ? { ok: true } : { ok: false, reason: `margin ${needed.toFixed(2)} needed, ${free.toFixed(2)} free` };
}
