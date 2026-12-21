#!/bin/bash
set -eu
cd /app
mkdir -p 'src'
cat > 'src/search.js' <<'BENCH_EOF'
const norm=s=>String(s??'').normalize('NFKD').replace(/\p{M}/gu,'').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();
export function searchPublications(publications,query,lang='en'){return publications.filter(p=>norm(p.title[lang]).includes(norm(query)));}
BENCH_EOF
mkdir -p 'src'
cat > 'src/page.js' <<'BENCH_EOF'
import {searchPublications} from './search.js';
export function renderPublications(publications,query,lang){const results=searchPublications(publications,query,lang);return {items:results.map(p=>({slug:p.slug,title:p.title[lang]})),emptyMessage:results.length?'':lang==='it'?'Nessun risultato':'No publications found'};}
BENCH_EOF
