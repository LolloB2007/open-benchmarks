export const RISK_PER_TRADE = 0.01; // of equity, lost if the stop is hit
export const MAX_MARGIN_PER_TRADE = 0.5; // of equity

// Number of units to trade, rounded down to whole lots.
export function sizeOrder(account, signal) {
	const { price, stop, lot } = signal;
	const byRisk = (account.equity * RISK_PER_TRADE) / Math.abs(price - stop);
	const byMargin = (account.equity * MAX_MARGIN_PER_TRADE * account.leverage) / price;
	return Math.floor(Math.min(byRisk, byMargin) / lot) * lot;
}
