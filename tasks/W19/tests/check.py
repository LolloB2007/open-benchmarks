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

def facts(extracted):
    return contains_all(["September 2035","42, 57","63","Site 01","180","Site 02","240","Site 03","300",
                         "training time was excluded","not imputed","causal effect","next monthly ledger"],extracted)

check("core",25,"Editable note compiles and matches the submitted PDF",lambda: compile_copy("note.tex") == pdftext("note.pdf") and "note-layout.tex" in text("note.tex"))
check("core",20,"All quantitative facts and limitations remain",lambda: facts(pdftext("note.pdf")))
check("extra",15,"Original chart images are included in the PDF",lambda: charts_present("note.pdf"))
check("extra",15,"Text stays inside the page margins",lambda: within_bounds("note.pdf"))

import hashlib

def inputs_preserved():
    hashes = json.loads(Path(__file__).with_name("fixtures.json").read_text())
    return all(hashlib.sha256((APP / name).read_bytes()).hexdigest() == digest
               for name, digest in hashes.items())

check("keep", 5, "Supplied input files are unchanged", inputs_preserved)
