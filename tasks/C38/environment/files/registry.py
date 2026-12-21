import json
def read(path):return json.loads(path.read_text(encoding='utf-8')) if path.exists() else []
def save(path,rows):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(rows,ensure_ascii=False),encoding='utf-8');tmp.replace(path)
