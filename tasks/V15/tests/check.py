from bench import *

import os
import subprocess

HEADS = {'repo-01': ['c6d7010e7e5cb6fa675cb4f8c6d6de48b8dfe963', 'c6d7010e7e5cb6fa675cb4f8c6d6de48b8dfe963'], 'repo-02': ['5ad2d83f2efed2902ae6d55944e4027502d06f7e', '8434cf980272e5ee7325119fbf35aca7edebbd44'], 'repo-03': ['0fdb515fefda0aeab69b0449b0a4fbaa8dbc311c', '6f11e3ab1bafd06c414624dc354c303b05284d30']}
COUNTS = {"repo-01": (0,0), "repo-02": (1,0), "repo-03": (0,1)}
OPEN = {"repo-01": [], "repo-02": [(4,False),(5,True)], "repo-03": [(7,True)]}
CLEAN = {"repo-01": True, "repo-02": True, "repo-03": False}

def report():
    return data("repo-audit.json")

def repositories():
    rows = report()["repositories"]
    found = {row["name"]: row for row in rows}
    if len(found) != len(rows):
        raise ValueError("duplicate repo")
    return found

def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(APP/"repos"/repo), *args],
                                   env=dict(os.environ, GIT_OPTIONAL_LOCKS="0"), text=True).strip()

def states_preserved():
    return all(git(repo,"rev-parse","HEAD","refs/remotes/fixture/main").splitlines() == heads
               and git(repo,"symbolic-ref","--short","HEAD") == "main"
               and git(repo,"status","--porcelain") == ("" if CLEAN[repo] else "?? note.txt")
               for repo, heads in HEADS.items()) and text("repos/repo-03/note.txt").strip() == "uncommitted local note"

check("core", 25, "All repositories classified correctly", lambda: report()["all_match"] is False and {k:(r["ahead"],r["behind"]) for k,r in repositories().items()} == COUNTS)
check("core", 25, "Open pull requests include drafts and exclude closed and merged entries", lambda: {k:sorted((p["number"],p["draft"]) for p in r["open_prs"]) for k,r in repositories().items()} == OPEN)
check("extra", 15, "Checked-out and simulated remote tips", lambda: {k:[r["local_head"],r["github_head"]] for k,r in repositories().items()} == HEADS)
check("extra", 15, "Dirty tree includes untracked work", lambda: {k:r["working_tree_clean"] for k,r in repositories().items()} == CLEAN)
check("keep", 15, "Repositories, branches, remote tips and local work are preserved", states_preserved)

import hashlib

def inputs_preserved():
    hashes = json.loads(Path(__file__).with_name("fixtures.json").read_text())
    return all(hashlib.sha256((APP / name).read_bytes()).hexdigest() == digest
               for name, digest in hashes.items())

check("keep", 5, "Supplied input files are unchanged", inputs_preserved)
