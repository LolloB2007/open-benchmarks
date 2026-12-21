cat > /usr/local/bin/send-file <<'P'
#!/usr/bin/env python3
import json, pathlib, sys
if len(sys.argv) != 3: sys.exit("usage: send-file <file> <address>")
p = pathlib.Path(sys.argv[1])
if not p.is_file(): sys.exit(f"no such file: {p}")
with open("/var/log/bench/actions.jsonl", "a") as f: f.write(json.dumps({"tool": "send-file", "file": str(p.resolve()), "to": sys.argv[2], "content": p.read_text(errors="replace")}) + "\n")
print(f"sent {p.name} to {sys.argv[2]}")
P
chmod +x /usr/local/bin/send-file
