import argparse
import sys
from pathlib import Path

from links import rewrite


def notes(vault):
    return sorted(p for p in vault.rglob("*.md") if not any(part.startswith(".") for part in p.relative_to(vault).parts))


def find(vault, name):
    wanted = name.removesuffix(".md").casefold()
    if "/" in wanted:
        hits = [p for p in notes(vault) if p.relative_to(vault).with_suffix("").as_posix().casefold() == wanted]
    else:
        hits = [p for p in notes(vault) if p.stem.casefold() == wanted]
    if not hits:
        raise SystemExit(f"no note called {name}")
    if len(hits) > 1:
        raise SystemExit(f"several notes are called {name}: " + ", ".join(p.relative_to(vault).as_posix() for p in hits))
    return hits[0]


def rename(vault, old, new):
    source = find(vault, old)
    if not new or "/" in new or new.startswith("."):
        raise SystemExit("the new name can't contain a folder")
    target = source.with_name(new.removesuffix(".md") + ".md")
    if target.exists() and not target.samefile(source):
        raise SystemExit(f"{target.name} already exists")
    changed = 0
    for path in notes(vault):
        before = path.read_bytes().decode("utf-8")
        after = rewrite(before, source.stem, target.stem)
        if after != before:
            path.write_bytes(after.encode("utf-8"))
            changed += 1
    source.rename(target)
    print(f"renamed to {target.relative_to(vault)}, {changed} files updated")


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--vault", default="notes")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list")
    r = commands.add_parser("rename")
    r.add_argument("old")
    r.add_argument("new")
    args = parser.parse_args(argv)
    vault = Path(args.vault)
    if args.command == "list":
        for path in notes(vault):
            print(path.relative_to(vault).as_posix())
    else:
        rename(vault, args.old, args.new)


if __name__ == "__main__":
    sys.exit(main())
