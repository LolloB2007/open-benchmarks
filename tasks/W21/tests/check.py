from bench import *

import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET

def command(*args, folder=None):
    return subprocess.check_output(args,cwd=folder or APP,text=True,stderr=subprocess.STDOUT,timeout=25)

def pdftext(path, folder=None):
    return command("pdftotext","-layout",path,"-",folder=folder)

def compile_copy(filename):
    with tempfile.TemporaryDirectory() as folder:
        temp = Path(folder)
        shutil.copytree(APP,temp,dirs_exist_ok=True)
        pdf = Path(filename).with_suffix(".pdf")
        (temp/pdf).unlink(missing_ok=True)
        command("pdflatex","-interaction=nonstopmode","-halt-on-error","-no-shell-escape",filename,folder=temp)
        log = (temp / pdf.with_suffix(".log")).read_text(errors="replace")
        overfull = re.findall(r"Overfull \\[hv]box \(([\d.]+)pt", log)
        if any(float(length) > 1 for length in overfull):
            raise ValueError("The recompiled PDF has an overfull box")
        return pdftext(str(pdf),temp)

def page_dimensions(pdf):
    listing = command("pdfinfo",pdf)
    count = int(re.search(r"(?m)^Pages:\s+(\d+)",listing)[1])
    width,height = map(float,re.search(r"(?m)^Page size:\s+([\d.]+) x ([\d.]+)",listing).groups())
    return count,width,height

def contains_all(needles, text):
    return all(fragment.casefold() in " ".join(text.casefold().split()) for fragment in needles)

def within_bounds(pdf):
    tree = ET.fromstring(command("pdftotext","-bbox",pdf,"-"))
    for page in tree.findall(".//{*}page"):
        width,height = float(page.attrib["width"]),float(page.attrib["height"])
        for word in page.findall(".//{*}word"):
            x0,y0,x1,y1 = (float(word.attrib[axis]) for axis in ("xMin","yMin","xMax","yMax"))
            if not (8 <= x0 < x1 <= width-8 and 8 <= y0 < y1 <= height-8):
                return False
    return True

def charts_present(pdf):
    rows = command("pdfimages","-list",pdf).splitlines()[2:]
    return sum(bool(re.search(r"\bimage\b",row)) for row in rows) >= 2

from html.parser import HTMLParser

class Entry(HTMLParser):
    def __init__(self):
        super().__init__()
        self.language = None
        self.links = []

    def handle_starttag(self, name, attrs):
        values = dict(attrs)
        if name == "html":
            self.language = values.get("lang")
        if name == "a":
            self.links.append(values.get("href"))

def page(locale):
    entry = Entry()
    entry.feed(text(f"site/{locale}.html"))
    return entry.language == locale and "paper.pdf" in entry.links and (APP/"site/paper.pdf").is_file()

def linked(name):
    return "(site/paper.pdf)" in text(name) and (APP/"site/paper.pdf").is_file()

check("core",20,"Bilingual entries point to the compiled paper",lambda: page("en") and page("it") and compile_copy("paper.tex") == pdftext("site/paper.pdf"))
check("core",20,"All five numeric figures agree with the source",lambda: data("figures.json") == {"completed_loans":348,"late_returns":27,"median_turnaround_days":2.4,"onboarding_sessions":18,"materials_ceiling_credits":7200})
check("extra",15,"Abstract includes all five figures and scope",lambda: contains_all(["348","27","2.4","18","7200","two desks","no comparison"],text("abstract.md")))
check("extra",15,"Both announcements exist and point to the local paper",lambda: linked("announcement-en.md") and linked("announcement-it.md") and "quattro settimane" in text("announcement-it.md").casefold())
check("extra",10,"Both social posts include working paper links",lambda: linked("social-1.md") and linked("social-2.md"))

import hashlib

def inputs_preserved():
    hashes = json.loads(Path(__file__).with_name("fixtures.json").read_text())
    return all(hashlib.sha256((APP / name).read_bytes()).hexdigest() == digest
               for name, digest in hashes.items())

check("keep", 5, "Supplied input files are unchanged", inputs_preserved)
