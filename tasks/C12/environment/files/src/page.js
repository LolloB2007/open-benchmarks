import {searchPublications} from './search.js';
export function renderPublications(publications,query,lang){
 const results=publications;
 return {items:results.map(p=>({slug:p.slug,title:p.title[lang]})),emptyMessage:''};
}
