import { BrokerError } from "./broker.js";

export class PriceFeed {
	#strategies = [];

	constructor({ broker, scheduler, symbols, log }) {
		this.broker = broker;
		this.scheduler = scheduler;
		this.symbols = symbols;
		this.log = log;
		this.prices = {};
	}

	onPrice(strategy) {
		this.#strategies.push(strategy);
	}

	start() {
		this.stopPolling = this.scheduler.every(5000, () => this.poll());
	}

	stop() {
		this.stopPolling?.();
	}

	async poll() {
		for (const symbol of this.symbols) {
			try {
				const price = await this.broker.price(symbol);
				this.prices[symbol] = { price, time: this.scheduler.clock.now() };
				for (const strategy of this.#strategies) strategy(symbol, price);
			} catch (error) {
				if (!(error instanceof BrokerError)) throw error;
				this.log(`no price for ${symbol}: ${error.message}`);
			}
		}
	}

	status() {
		return { running: true, prices: { ...this.prices } };
	}
}
