#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname README.md)
cat > README.md <<'BENCH_OUTPUT'
# Binlog
Binlog summarizes inventory movements for one workshop site from a CSV file. It reports the net movement of each part and the total movement in JSON.

## Requirements
Python 3 and a shell. No external packages or internet connection are needed. Run the commands from the project directory.

## Quick start
```bash
cp config.example.json config.json
python3 binlog.py
```

The sample configuration selects `east`. The command creates `out/summary.json` and prints `Wrote out/summary.json (2 parts, net 13)`. The JSON contains net movements of 5 hinges and 8 bolts, for a total of 13.

## Use your own data
Set `site` in `config.json` to your workshop site. Supply a CSV with the columns `site,part,delta`. A positive delta adds stock and a negative delta removes it. To change the input or output path, use the `--input` and `--output` options; `--config` selects another configuration file.
BENCH_OUTPUT
