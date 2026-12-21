#!/bin/bash
set -eu
cd /app
mkdir -p 'src'
cat > 'src/search.js' <<'BENCH_EOF'
const norm=s=>String(s??'').normalize('NFKD').replace(/\p{M}/gu,'').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();
export function searchPublications(publications,query){const terms=norm(query).split(/\s+/).filter(Boolean);return publications.filter(p=>{const hay=norm([p.title.en,p.title.it,p.abstract.en,p.abstract.it,...(p.tags??[]).flatMap(x=>[x.en,x.it]),...(p.authors??[]),...(p.reviewedBy??[]),...(p.approvedBy??[]).flatMap(x=>[x.name,x.role?.en,x.role?.it]),p.department?.en,p.department?.it,p.division].join(' '));return terms.every(q=>hay.includes(q));});}
BENCH_EOF
mkdir -p 'src'
cat > 'src/page.js' <<'BENCH_EOF'
import {searchPublications} from './search.js';
export function renderPublications(publications,query,lang){const results=searchPublications(publications,query,lang);return {items:results.map(p=>({slug:p.slug,title:p.title[lang]})),emptyMessage:results.length?'':lang==='it'?'Nessun risultato':'No publications found'};}
BENCH_EOF
