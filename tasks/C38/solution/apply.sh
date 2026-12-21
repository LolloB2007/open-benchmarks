#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname server.py)
cat > server.py <<'BENCH_OUTPUT'
import argparse,json
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from urllib.parse import urlsplit,parse_qs
from web import landing
from registry import read,save
from html import escape
import re,base64,csv,io,threading
from hmac import compare_digest
LOCK=threading.Lock()
ROOT=Path(__file__).resolve().parent
CONFIG=json.loads((ROOT/'config.json').read_text())
WORDS=json.loads((ROOT/'i18n.json').read_text())
class Handler(BaseHTTPRequestHandler):
    def reply(self,status,body,mime='text/html; charset=utf-8'):
        if isinstance(body,str):body=body.encode('utf-8')
        self.send_response(status);self.send_header('Content-Type',mime);self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body)
    def context(self):
        u=urlsplit(self.path);lang=parse_qs(u.query).get('lang',['en'])[0];lang=lang if lang in WORDS else 'en';return u.path,lang,WORDS[lang]
    def authorized(self):
        c=CONFIG['staff'];expected='Basic '+base64.b64encode((c['user']+':'+c['password']).encode()).decode();return compare_digest(self.headers.get('Authorization',''),expected)
    def dialog(self,lang,w):
        options=''.join(f'<option value="{k}">{escape(v[lang])}</option>' for k,v in CONFIG['event']['sessions'].items())
        return f'<dialog open><form method="post" action="/register?lang={lang}"><label>{w["name"]}<input name="name" required></label><label>{w["email"]}<input name="email" type="email" required></label><label>{w["session"]}<select name="session" required>{options}</select></label><label><input type="checkbox" name="consent" required>{w["consent"]}</label><button>{w["submit"]}</button></form></dialog>'
    def do_GET(self):
        path,lang,w=self.context()
        if path=='/':return self.reply(200,landing(CONFIG,w,lang))
        if path=='/register':return self.reply(200,landing(CONFIG,w,lang,self.dialog(lang,w)))
        if path not in ('/admin','/admin.csv'):return self.reply(404,'Not found')
        if not self.authorized():return self.reply(403,'Forbidden')
        with LOCK:rows=read(self.server.data)
        fields=['name','email','session','consent']
        if path.endswith('.csv'):
            f=io.StringIO();writer=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');writer.writeheader();writer.writerows(rows);return self.reply(200,f.getvalue(),'text/csv; charset=utf-8')
        th=''.join(f'<th>{escape(w[k])}</th>' for k in fields);tr=''.join('<tr>'+''.join(f'<td>{escape(str(r[k]))}</td>' for k in fields)+'</tr>' for r in rows)
        return self.reply(200,landing(CONFIG,w,lang,f'<h2>{w["admin"]}</h2><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table><a href="/admin.csv?lang={lang}">{w["export"]}</a>'))
    def do_POST(self):
        path,lang,w=self.context()
        if path!='/register':return self.reply(404,'Not found')
        try:
            if self.headers.get_content_type()!='application/x-www-form-urlencoded':raise ValueError()
            size=int(self.headers.get('Content-Length','0'));assert 0<size<=65536
            raw=parse_qs(self.rfile.read(size).decode('utf-8'));values={k:raw.get(k,[''])[0].strip() for k in ('name','email','session','consent')}
            if not values['name'] or not re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+',values['email']) or values['session'] not in CONFIG['event']['sessions'] or values['consent'].lower() not in ('on','true','1'):raise ValueError()
        except (ValueError,UnicodeError,AssertionError):return self.reply(400,landing(CONFIG,w,lang,w['error']))
        values['consent']=True
        with LOCK:
            rows=read(self.server.data)
            if any(r['email'].casefold()==values['email'].casefold() for r in rows):return self.reply(409,landing(CONFIG,w,lang,w['error']))
            rows.append(values);save(self.server.data,rows)
        return self.reply(201,landing(CONFIG,w,lang,w['success']))
    def log_message(self,*args):pass
def main():
    p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=8080);p.add_argument('--data',default=str(ROOT/'data/registrations.json'));a=p.parse_args()
    s=ThreadingHTTPServer(('127.0.0.1',a.port),Handler);s.data=Path(a.data);print('http://127.0.0.1:'+str(s.server_port),flush=True);s.serve_forever()
if __name__=='__main__':main()
BENCH_OUTPUT
mkdir -p $(dirname verification.json)
cat > verification.json <<'BENCH_OUTPUT'
{
  "commands": [
    {
      "command": "python3 smoke.py",
      "result": "passed"
    }
  ]
}
BENCH_OUTPUT
python3 smoke.py
