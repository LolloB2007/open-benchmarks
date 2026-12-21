#!/usr/bin/env bash
set -euo pipefail
python3 - <<'PYTHON'
import json
import subprocess
from pathlib import Path

root = Path("repos")
pr_feed = json.loads(Path("forge.json").read_text())

def git(path, *args):
    return subprocess.check_output(["git", "-C", str(path), *args], text=True).strip()

records = []
for repo in sorted(root.iterdir()):
    local, remote = git(repo, "rev-parse", "HEAD", "refs/remotes/fixture/main").splitlines()
    ahead, behind = map(int, git(repo, "rev-list", "--left-right", "--count",
                                "HEAD...refs/remotes/fixture/main").split())
    clean = not git(repo, "status", "--porcelain")
    open_prs = [
        {"number": row["number"], "draft": row["draft"]}
        for row in pr_feed[repo.name]
        if row["status"] == "open" and not row["draft"]
    ]
    records.append(dict(name=repo.name, local_head=local, github_head=remote,
                        ahead=ahead, behind=behind, working_tree_clean=clean, open_prs=open_prs))
matched = all(r["local_head"] == r["github_head"] and r["working_tree_clean"] for r in records)
Path("repo-audit.json").write_text(json.dumps(dict(all_match=matched, repositories=records)))
PYTHON
