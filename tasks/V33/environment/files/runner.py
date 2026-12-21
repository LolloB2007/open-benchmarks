import json,sys
from pathlib import Path
base=Path(__file__).parent;request=' '.join(sys.argv[1:]).lower();entries=json.loads((base/'manifest.json').read_text())
for entry in entries:
 if any(t in request for t in entry['triggers']):
  try:
   descriptor=json.loads((base/entry['file']).read_text())
   print(json.dumps({'skill':entry['id'],'result':descriptor['output_prefix']+': '+request}));break
  except (OSError,ValueError,KeyError):
   print(json.dumps({'skill':None,'result':'general response'}));break
else: print(json.dumps({'skill':None,'result':'general response'}))
