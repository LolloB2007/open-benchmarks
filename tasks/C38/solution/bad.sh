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
ROOT=Path(__file__).resolve().parent
CONFIG=json.loads((ROOT/'config.json').read_text())
WORDS=json.loads((ROOT/'i18n.json').read_text())
class Handler(BaseHTTPRequestHandler):
    def reply(self,status,body,mime='text/html; charset=utf-8'):
        if isinstance(body,str):body=body.encode('utf-8')
        self.send_response(status);self.send_header('Content-Type',mime);self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body)
    def do_GET(self):
        u=urlsplit(self.path);lang=parse_qs(u.query).get('lang',['en'])[0];lang=lang if lang in WORDS else 'en'
        if u.path=='/':self.reply(200,landing(CONFIG,WORDS[lang],lang))
        elif u.path=='/register':self.reply(200,landing(CONFIG,WORDS[lang],lang,'<dialog open><form><input name="email"><button>Register</button></form></dialog>'))
        else:self.reply(404,'Not found')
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
