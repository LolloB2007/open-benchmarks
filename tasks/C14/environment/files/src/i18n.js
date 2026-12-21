import fs from 'node:fs';
const catalogues = Object.fromEntries(['en','it'].map(lang => [lang,JSON.parse(fs.readFileSync(new URL('../locales/'+lang+'.json',import.meta.url)))]));
export const t = (lang,key) => catalogues[lang]?.[key] ?? key;
