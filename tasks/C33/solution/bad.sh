cd /app && python3 - <<'E'
p="src/scheduler.js"; s=open(p).read()
s=s.replace("			} catch {\n				this.#drop(entry);\n			}","			} catch {}")
open(p,"w").write(s)
E
