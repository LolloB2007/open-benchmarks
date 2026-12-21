python3 - <<'P'
p='/app/src/import.js'; s=open(p).read()
s=s.replace('const { rows } = parse(text);','const { statement, rows: parsed } = parse(text);\n\tconst rows = parsed.map((row, line) => ({ ...row, key: `${statement}#${line}` }));')
s=s.replace('''		try {
			return await store.append(rows);''','''		try {
			const saved = new Set((await store.all()).map((row) => row.key));
			const missing = rows.filter((row) => !saved.has(row.key));
			if (missing.length) await store.append(missing);
			return;''')
open(p,'w').write(s)
P
