#!/usr/bin/env bash
set -euo pipefail
cat > review.py <<'BENCH_OUTPUT'
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def review(workspace, response):
    source = Path(workspace).resolve()
    output = Path(response).resolve()
    worker = Path(__file__).with_name("worker.py")
    with tempfile.TemporaryDirectory(prefix="review-") as directory:
        snapshot = Path(directory) / "workspace"
        shutil.copytree(source, snapshot)
        command = [sys.executable, str(worker), str(snapshot), str(output)]
        subprocess.run(command, check=True, timeout=8)


if __name__ == "__main__":
    review(*sys.argv[1:])
BENCH_OUTPUT
