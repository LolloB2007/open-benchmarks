cd /app && python3 - <<'E'
p="src/prices.js"; s=open(p).read()
s=s.replace('''		try {
			await this.queue.add("fill-index");
		} catch (error) {
			console.warn(`the index can't be filled now: ${error.message}`);
		}
''','''		// Not awaited: without Redis this promise stays open, and the client sends the job once the connection is back.
		this.queue.add("fill-index").catch((error) => console.warn(`the index can't be filled now: ${error.message}`));
''').replace('''		try {
			await this.queue.add("lookup", { item });
		} catch (error) {
			console.warn(`no lookup for ${item}: ${error.message}`);
		}
''','''		// Without Redis the lookup is dropped instead of piling up in memory; the item is asked for again anyway.
		if (this.queue.up) this.queue.add("lookup", { item }).catch((error) => console.warn(`no lookup for ${item}: ${error.message}`));
''')
open(p,"w").write(s)
E
