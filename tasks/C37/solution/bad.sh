python3 - <<'P'
p='/app/src/import.js'; s=open(p).read()
s=s.replace('''			return await store.append(rows);''','''			const key = (r) => `${r.date};${r.amount};${r.description}`;
			const saved = new Set((await store.all()).map(key));
			const missing = rows.filter((r) => !saved.has(key(r)));
			if (missing.length) await store.append(missing);
			return;''')
open(p,'w').write(s)
P
