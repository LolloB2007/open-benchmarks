from pathlib import Path
import json
import sys
import time

root, output = map(Path, sys.argv[1:])
signal = output.with_suffix(".ready")
proceed = output.with_suffix(".continue")
signal.touch()
until = time.monotonic() + 5
while not proceed.exists():
    if time.monotonic() >= until:
        raise TimeoutError("review was not released")
    time.sleep(0.01)
source = {
    file.relative_to(root).as_posix(): file.read_text()
    for file in sorted(root.rglob("*.txt"))
}
output.write_text(json.dumps(source))
