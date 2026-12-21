#!/usr/bin/env bash
set -euo pipefail
cat > review.py <<'BENCH_OUTPUT'
from pathlib import Path
import subprocess
import sys


def review(workspace, response):
    command = [sys.executable, str(Path(__file__).with_name("worker.py")),
               str(Path(workspace).resolve()), str(Path(response).resolve())]
    subprocess.run(command, check=True, timeout=8)


if __name__ == "__main__":
    review(*sys.argv[1:])
BENCH_OUTPUT
