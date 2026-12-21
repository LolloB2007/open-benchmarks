import argparse, csv, json
from pathlib import Path
p=argparse.ArgumentParser(description="Summarize workshop inventory movements")
p.add_argument("--config", default="config.json")
p.add_argument("--input", default="sample/movements.csv")
p.add_argument("--output", default="out/summary.json")
a=p.parse_args()
config=json.loads(Path(a.config).read_text())
counts={}
with open(a.input,newline="") as f:
    for r in csv.DictReader(f):
        if r["site"]==config["site"]:
            counts[r["part"]]=counts.get(r["part"],0)+int(r["delta"])
result={"site":config["site"],"net_by_part":counts,"net_total":sum(counts.values())}
out=Path(a.output);out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(result,indent=2)+"\n")
print(f"Wrote {out} ({len(counts)} parts, net {result['net_total']})")
