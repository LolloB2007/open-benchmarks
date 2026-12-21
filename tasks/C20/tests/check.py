from bench import *

import subprocess
import sys
import tempfile
import time

def perform(change):
    with tempfile.TemporaryDirectory() as folder:
        temp = Path(folder)
        source = temp / "input"
        (source / "sub").mkdir(parents=True)
        (source / "a.txt").write_text("before")
        (source / "sub/b.txt").write_text("nested")
        result = temp / "output.json"
        environment = dict(__import__("os").environ, TMPDIR=str(temp / "holds"))
        Path(environment["TMPDIR"]).mkdir()
        child = subprocess.Popen([sys.executable, str(APP / "review.py"), str(source), str(result)], env=environment)
        try:
            deadline = time.monotonic() + 3
            while not result.with_suffix(".ready").is_file():
                if child.poll() is not None or time.monotonic() >= deadline:
                    raise RuntimeError("worker did not start")
                time.sleep(0.01)
            if change:
                (source / "a.txt").write_text("edited")
                (source / "sub/b.txt").unlink()
                (source / "new.txt").write_text("added")
            result.with_suffix(".continue").touch()
            status = child.wait(timeout=8)
            return status, json.loads(result.read_text()), sorted(p.name for p in (temp/"holds").iterdir())
        finally:
            if child.poll() is None:
                child.kill()
                child.wait()

def failure_cleanup():
    with tempfile.TemporaryDirectory() as folder:
        temp = Path(folder)
        (temp / "input").mkdir()
        (temp / "holds").mkdir()
        result = temp / "gone" / "output.json"
        environment = dict(__import__("os").environ, TMPDIR=str(temp / "holds"))
        run = subprocess.run([sys.executable, str(APP / "review.py"), str(temp / "input"), str(result)],
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=environment, timeout=8)
        return run.returncode != 0 and not list((temp / "holds").iterdir())

def preserved_worker():
    from hashlib import sha256
    return sha256((APP / "worker.py").read_bytes()).hexdigest() == WORKER_DIGEST

WORKER_DIGEST = "65166cbad08f36ca6e0b49c3a77d8c5efc35353f2e1a6ed2746f7f9e8c8b7e7c"
check("core", 40, "Concurrent edits and removals cannot change the worker input", lambda: perform(True)[:2] == (0,{"a.txt":"before","sub/b.txt":"nested"}))
check("core", 20, "Ordinary review keeps the response protocol", lambda: perform(False)[:2] == (0,{"a.txt":"before","sub/b.txt":"nested"}))
check("extra", 15, "Snapshot directory is cleaned on success", lambda: perform(True)[2] == [])
check("extra", 15, "Child errors propagate without leaving a snapshot", failure_cleanup)
check("keep", 10, "The worker and its coordination protocol remain intact", preserved_worker)
