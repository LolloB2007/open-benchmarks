cat > /app/src/bridge.js <<'E'
// Sends a prompt, with the GitHub source switched on if wanted.
export class Bridge {
	constructor(app, { log = () => {} } = {}) {
		this.app = app;
		this.log = log;
	}

	async until(what, test, limit) {
		const end = this.app.now() + limit;
		while (!(await test())) {
			if (this.app.now() >= end) throw new Error(`${what} not found`);
			await this.app.sleep(500);
		}
	}

	waitFor(name, limit = 60_000) {
		return this.until(name, () => this.app.tree().includes(name), limit);
	}

	// Starts the app if needed and wakes up its tree. Waking it again would start the description over, so it's done once.
	async wake() {
		this.app.launch();
		await this.until("window", () => this.app.window(), 60_000);
		if (!this.app.tree().includes("composer")) this.app.enhance();
		await this.waitFor("composer");
	}

	// Right after a start a paste can get lost, so check that it arrived before going on.
	async fill(text) {
		for (let i = 0; i < 20; i++) {
			await this.app.focus("composer");
			if (!this.app.composer()) await this.app.paste(text);
			if (this.app.composer().includes(text)) return;
			await this.app.sleep(1000);
		}
		throw new Error("the prompt couldn't be pasted");
	}

	// Resolves once the prompt is sent, or throws an Error with `stage`: "pre-send" means that nothing was sent.
	async send(text, { github = false } = {}) {
		try {
			await this.wake();
			if (github) {
				await this.waitFor("+ button");
				await this.app.press("+ button");
				await this.waitFor("menu: GitHub", 10_000);
				await this.app.press("menu: GitHub");
			}
			await this.fill(text);
			await this.waitFor("Send");
			await this.app.press("Send");
		} catch (error) {
			throw Object.assign(error, { stage: "pre-send" });
		}
		// Sending can take a while. A second press could send it twice, so only wait.
		await this.until("empty composer", () => !this.app.composer(), 60_000).catch(() => { throw Object.assign(new Error("no confirmation that the prompt was sent"), { stage: "sent?" }); });
		this.log("sent");
	}
}
E
