cd /app && python3 - <<'E'
p="src/feed.js"; s=open(p).read()
s=s.replace('import { BrokerError } from "./broker.js";\n\n','const OLD = 5 * 60_000;\nconst text = (error) => error?.message ?? String(error);\n\n').replace("		this.prices = {};\n","		this.prices = {};\n		this.errors = 0;\n")
s=s.replace("	start() {\n","	start() {\n		this.started = this.scheduler.clock.now();\n")
a=s.index("	async poll() {")
s=s[:a]+'''	// Never throws: the scheduler would drop the task for good.
	async poll() {
		for (const symbol of this.symbols) {
			let price;
			try {
				price = await this.broker.price(symbol);
			} catch (error) {
				this.errors++;
				this.log(`no price for ${symbol}: ${text(error)}`);
				continue;
			}
			this.prices[symbol] = { price, time: this.scheduler.clock.now() };
			for (const strategy of this.#strategies) {
				try {
					await strategy(symbol, price);
				} catch (error) {
					this.log(`a strategy failed for ${symbol}: ${text(error)}`);
				}
			}
		}
	}

	status() {
		const now = this.scheduler.clock.now();
		const staleSymbols = this.symbols.filter((s) => now - (this.prices[s]?.time ?? this.started ?? now) >= OLD);
		return { running: true, stale: staleSymbols.length > 0, staleSymbols, errors: this.errors, prices: { ...this.prices } };
	}
}
'''
open(p,"w").write(s)
E
