cd /app && python3 - <<'E'
p="runner/project.py"; s=open(p).read()
a=s.index("def project_root"); b=s.index("def settings")
s=s[:a]+'''def project_root(folder):
    """Returns the main folder of the Git project that `folder` is in, or None.

    In a linked worktree `.git` is a file. It leads to the folder of the main checkout.
    """
    folder = Path(folder).resolve()
    for candidate in [folder, *folder.parents]:
        git = candidate / ".git"
        if git.is_dir():
            return candidate
        if git.is_file():
            return main_checkout(git) or candidate
    return None


def main_checkout(git_file):
    """Only linked worktrees have a `commondir` file; submodules don't, they are projects of their own."""
    link = git_file.read_text(encoding="utf-8").strip().removeprefix("gitdir:").strip()
    own = (git_file.parent / link).resolve()
    common = own / "commondir"
    if not common.is_file():
        return None
    shared = (own / common.read_text(encoding="utf-8").strip()).resolve()
    return shared.parent if shared.name == ".git" else None


'''+s[b:]
open(p,"w").write(s)
E
