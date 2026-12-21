from bench import *

import subprocess

def node(code, *args):
    return subprocess.check_output(["node","--input-type=module","-e",code,*args], cwd=APP, text=True, timeout=5)

def server():
    return subprocess.check_output(["node","server.mjs"],cwd=APP,text=True,timeout=5)

def mount(value):
    return json.loads(node("""
      import { mount } from './page.mjs';
      let listener, dispatched;
      const root = {};
      const button = { addEventListener(type, cb) { if (type === 'click') listener = cb; } };
      const doc = { querySelector: id => id === '#app' ? root : button,
                    dispatchEvent(event) { dispatched = event.type; } };
      mount(doc, { getItem: () => JSON.parse(process.argv[1]) });
      listener();
      console.log(JSON.stringify({ html: root.innerHTML, dispatched }));
    """, json.dumps(value)))

check("core", 30, "Server entry point renders without browser globals", lambda: "<h1>Volunteer shifts</h1>" in server())
check("core", 20, "New browser session uses English", lambda: "<h1>Volunteer shifts</h1>" in mount(None)["html"])
check("extra", 15, "Italian server render and saved client locale work", lambda: "Turni di volontariato" in node("import { render } from './page.mjs'; process.stdout.write(render('it'));") and "Prenota" in mount("it")["html"])
check("extra", 15, "Unknown saved locale falls back cleanly", lambda: "Volunteer shifts" in mount("unknown")["html"])
check("extra", 15, "Button still dispatches reserve", lambda: mount("it")["dispatched"] == "reserve")
check("keep", 5, "Server entry point unchanged", lambda: text("server.mjs") == 'import { render } from "./page.mjs";\nprocess.stdout.write(render());\n')
