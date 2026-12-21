import { TimeoutError } from "./store.js";

const CHUNK = 3;
const ATTEMPTS = 3;

/** First line: `# statement <id>`. Other lines: `date;amount;text`. */
export function parse(text) {
	const [head, ...lines] = text.trim().split("\n");
	const statement = head.replace("# statement ", "").trim();
	const rows = lines.map((line) => {
		const [date, amount, description] = line.split(";");
		return { date, amount: Number(amount), description };
	});
	return { statement, rows };
}

export async function importStatement(store, text) {
	const { rows } = parse(text);
	for (let i = 0; i < rows.length; i += CHUNK) {
		await appendWithRetry(store, rows.slice(i, i + CHUNK));
	}
}

async function appendWithRetry(store, rows) {
	for (let attempt = 1; ; attempt++) {
		try {
			return await store.append(rows);
		} catch (error) {
			if (!(error instanceof TimeoutError) || attempt === ATTEMPTS) throw error;
		}
	}
}

export async function balance(store) {
	return (await store.all()).reduce((sum, row) => sum + row.amount, 0);
}
