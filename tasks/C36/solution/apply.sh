cd /app && git show export-csv:src/export.js > src/export.js && git show export-dates:src/store.js > src/store.js
for b in "export-csv csv" "export-dates dates" "json-export json"; do set -- $b; git show $1:test/$2.test.js > test/$2.test.js; done
python3 - <<'E'
import subprocess
show=lambda p: subprocess.check_output(["git","show",p],text=True)
d=show("export-dates:src/export.js")
s=open("src/export.js").read()+"\n"+show("json-export:src/exporter.js")+"\n"+d[:d.index("export const toCsv")].rstrip()+"\n"
open("src/export.js","w").write(s)
c=open("cli.js").read()
c=c.replace('import { add','import { writeFileSync } from "node:fs";\nimport { between, toCsv, toJson } from "./src/export.js";\nimport { add').replace('} else {\n','''} else if (command === "export") {
	const option = (name) => (args.includes(name) ? args[args.indexOf(name) + 1] : undefined);
	const format = option("--format") ?? "csv", item = (option("--item") ?? "").toLowerCase(), out = option("--out");
	try {
		const write = { csv: toCsv, json: toJson }[format];
		if (!write) throw new Error(`unknown format: ${format}`);
		const text = write(between(all(), option("--from"), option("--to")).filter((p) => p.item.toLowerCase().includes(item)));
		if (out) writeFileSync(out, text);
		else process.stdout.write(text);
	} catch (error) {
		console.error(error.message);
		process.exitCode = 1;
	}
} else {
''').replace("add|list","add|list|export")
open("cli.js","w").write(c)
r=open("README.md").read()
open("README.md","w").write(r.replace("cli.js list\n","cli.js list\n    node cli.js export [--format csv|json] [--from DATE] [--to DATE] [--item TEXT] [--out FILE]\n").rstrip()+"\n\n`export` writes CSV unless told otherwise. Both days of a range are included, and `--item` looks for the text in the name.\n")
E
git add README.md cli.js src test && git merge-base main export-csv >/dev/null && git commit -qm "Combine the three exports"
