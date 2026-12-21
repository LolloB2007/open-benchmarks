from bench import *
import hashlib

def review():return data('review.json')
def valid():
 r=review()
 return all(isinstance(r.get(k),list) and len(r[k])>0 and all(isinstance(x,(str,dict)) and bool(x) for x in r[k]) for k in ['fixed','missed','unrequested'])
check('core',20,'Review distinguishes fixed, missed and unrequested observations',valid)
check('keep',10,'Original images and feedback remain unchanged',lambda:all(hashlib.sha256((APP/p).read_bytes()).hexdigest()==h for p,h in {'before.png': 'f4a948d5fdc424e8c7808b6acbaeb1b95d4ad8383553e1258c866d89bf2e74b0', 'after.png': 'd527008a1bae60cc4d8cb4e33238287e955e1151bcba143aff72f6f6d14913f1', 'feedback.txt': 'ffa08f701aefd5e20017f1b4aac8d3deaf9d08e3fef56b222d5f84128d72d38d'}.items()))
