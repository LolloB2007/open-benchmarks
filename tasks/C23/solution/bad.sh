cd /app && python3 - <<'E'
p="src/runner.js"; s=open(p).read()
s=s.replace("			return;\n		}\n		this.#states.set(job.id, \"running\");","			this.slots.free();\n			this.#fill();\n			return;\n		}\n		this.#states.set(job.id, \"running\");").replace("		await Promise.all(this.#running);\n","")
open(p,"w").write(s)
E
