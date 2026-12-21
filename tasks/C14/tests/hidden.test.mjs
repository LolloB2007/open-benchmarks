import { test } from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs';
const load=lang=>JSON.parse(fs.readFileSync('/app/locales/'+lang+'.json','utf8'));
test('core:50 Obsolete catalogue entries are removed in both locales',()=>{
 for(const lang of ['en','it']) for(const key of ['legacy.welcome','legacy.badge','legacy.footer']) assert.ok(!(key in load(lang)));
});
test('core:20 Obsolete components have been removed',()=>{
 const s=fs.readFileSync('/app/src/components.js','utf8');
 for(const name of ['LegacySplash','OldBadge']) assert.ok(!new RegExp('(?:function|class|const|let|var)\\s+'+name+'\\b').test(s));
});
test('keep:30 Every existing page and runtime translation still works',async()=>{
 const {render}=await import('/app/src/app.js'); const {t}=await import('/app/src/i18n.js');
 const content=JSON.parse(fs.readFileSync('/app/content.json','utf8'));
 assert.equal(content.length,6);
 const expected={en:['Notes','Home','Read',['Draft','Published','Archived'],['Energy','Infrastructure']],it:['Note','Home','Leggi',['Bozza','Pubblicato','Archiviato'],['Energia','Infrastrutture']]};
 for(const [lang,[title,home,read,status,division]] of Object.entries(expected)){
  const catalogue=load(lang); assert.equal(Object.keys(catalogue).filter(k=>!k.startsWith('legacy.')).length,8);
  for(const [i,s] of ['draft','published','archived'].entries()) for(const [j,d] of ['energy','infrastructure'].entries()){
   assert.equal(t(lang,'status.'+s),status[i]);assert.equal(t(lang,'division.'+d),division[j]);
   const html=render(lang,{title:'Invented Paper',status:s,division:d});
   for(const v of [title,home,read,status[i],division[j],'Invented Paper','href="/"']) assert.ok(html.includes(v),v);
  }
  assert.equal(t(lang,'unknown.key'),'unknown.key');
 }
});
