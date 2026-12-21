// Sends a prompt, with the GitHub source switched on if wanted.
export class Bridge {
	constructor(app, { log = () => {} } = {}) {
		this.app = app;
		this.log = log;
	}

	// All the elements that can be seen. The app needs to be woken up, or its tree stays empty.
	async snapshot() {
		this.app.enhance();
		return this.app.tree();
	}

	async waitFor(name, tries = 20) {
		for (let i = 0; i < tries; i++) {
			if ((await this.snapshot()).includes(name)) return;
			await this.app.sleep(1000);
		}
		throw new Error(`${name} not found`);
	}

	// Resolves once the prompt is sent, or throws an Error with `stage`: "pre-send" means that nothing was sent.
	async send(text, { github = false } = {}) {
		try {
			if (!this.app.running()) this.app.launch();
			if (github) {
				await this.waitFor("+ button");
				await this.app.press("+ button");
				await this.waitFor("menu: GitHub", 3);
				await this.app.press("menu: GitHub");
			}
			await this.app.paste(text);
			await this.waitFor("Send");
			await this.app.press("Send");
		} catch (error) {
			throw Object.assign(error, { stage: "pre-send" });
		}
		this.log("sent");
	}
}
