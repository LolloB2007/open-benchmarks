from bench import *

import shutil
import subprocess
import tempfile

def evaluate(folder):
    run = subprocess.check_output(["Rscript","--vanilla","-e",
        'd<-read.csv("ratings.csv"); d<-d[complete.cases(d),]; '
        't<-t.test(d$new,d$old,paired=TRUE,alternative="greater"); '
        'cat(nrow(d),mean(d$new-d$old),unname(t$statistic),t$p.value)'],
        cwd=folder, text=True, timeout=15)
    return list(map(float, run.split()))

def correct(result, reference):
    return (all(near(result[key], wanted, 0.00005)
                for key,wanted in zip(("n","mean_difference","statistic","p_value"),reference))
            and result["reject_h0"] is (reference[-1] < .05))

def reruns():
    with tempfile.TemporaryDirectory() as folder:
        temp = Path(folder)
        shutil.copyfile(APP/"analysis.R",temp/"analysis.R")
        # An unseen, variable dataset with an opposing direction detects fixed outputs.
        (temp/"ratings.csv").write_text("id,old,new\n1,6,3\n2,7,5\n3,6,5\n4,9,3\n5,7,4\n6,4,\n")
        reference = evaluate(temp)
        subprocess.run(["Rscript","--vanilla","analysis.R"],cwd=temp,check=True,timeout=15)
        return correct(json.loads((temp/"result.json").read_text()),reference)

def submitted():
    return data("result.json")

check("core", 25, "Paired complete-case statistic and sample", lambda: all(near(submitted()[key], value, 0.00005) for key,value in zip(("n","mean_difference","statistic"),evaluate(APP))))
check("core", 20, "One-sided p-value and 5% decision", lambda: near(submitted()["p_value"],evaluate(APP)[-1],0.00005) and submitted()["reject_h0"] is (evaluate(APP)[-1] < .05))
check("extra", 25, "Submitted R script works on an unseen dataset", reruns)
check("extra", 10, "Short plain-language interpretation", lambda: 25 <= words(text("answer.md")) <= 200)

import hashlib

def inputs_preserved():
    hashes = json.loads(Path(__file__).with_name("fixtures.json").read_text())
    return all(hashlib.sha256((APP / name).read_bytes()).hexdigest() == digest
               for name, digest in hashes.items())

check("keep", 5, "Supplied input files are unchanged", inputs_preserved)
