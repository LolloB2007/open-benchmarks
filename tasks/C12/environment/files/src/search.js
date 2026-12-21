export function searchPublications(publications,query,lang='en') {
 return publications.filter(p=>p.title[lang].toLowerCase().includes(query.toLowerCase()));
}
