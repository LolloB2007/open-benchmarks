cd /app && python3 - <<'E'
p="src/runner.js"; s=open(p).read()
a=s.index("	async #run(job) {"); b=s.index("	async quit() {")
s=s[:a]+'''	async #run(job) {
		try {
			const verdict = await this.policy(job);
			if (!verdict.allowed) {
				this.#states.set(job.id, "refused");
				this.log(`${job.id} refused: ${verdict.reason}`);
				return;
			}
			this.#states.set(job.id, "running");
			await job.work({ ask: (question) => this.approvals.ask(question) });
			this.#states.set(job.id, "done");
		} catch (error) {
			this.#states.set(job.id, "failed");
			this.log(`${job.id} failed: ${error.message}`);
		} finally {
			this.slots.free();
			this.#fill();
		}
	}

'''+s[b:].replace("		await Promise.all","		this.approvals.close();\n		await Promise.all")
open(p,"w").write(s)
p="src/approvals.js"; s=open(p).read()
s=s.replace("	ask(text) {\n","	ask(text) {\n		if (this.closed) return Promise.resolve(\"no\");\n").replace("	get waiting()","	// Nobody can answer any more: open and later questions count as \"no\".\n	close() {\n		this.closed = true;\n		for (const id of this.waiting) this.answer(id, \"no\");\n	}\n\n	get waiting()")
open(p,"w").write(s)
E
