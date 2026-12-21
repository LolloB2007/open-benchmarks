cd /app && python3 - <<'E'
p="src/prices.js"; s=open(p).read()
s=s.replace('''			await this.queue.add("fill-index");''','''			if (!this.queue.up) throw new Error("Redis is down");
			await this.queue.add("fill-index");''')
open(p,"w").write(s)
E
