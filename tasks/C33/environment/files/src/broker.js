export class BrokerError extends Error {}

export class Broker {
	constructor(request) {
		this.request = request;
	}

	async price(symbol) {
		const answer = await this.request(`/price/${symbol}`);
		if (answer.status !== 200) throw new BrokerError(`broker answered ${answer.status} for ${symbol}`);
		return JSON.parse(answer.body).price;
	}
}
