import argparse
import os
import re

from store import Vault, today


def add_to_index(vault, name):
    text = vault.read("index") if vault.exists("index") else "# Index\n"
    vault.write("index", text + f"- [[{name}]]\n")


def new(vault, args):
    if vault.exists(args.name):
        raise SystemExit(f"{args.name} already exists")
    vault.write(args.name, f"---\nupdated: {today()}\n---\n{args.text}\n")
    add_to_index(vault, args.name)


def set_property(text, key, value):
    if not text.startswith("---\n"):
        text = "---\n---\n" + text
    end = text.index("\n---\n", 3)
    head, body = text[:end], text[end:]
    line = f"{key}: {value}"
    if re.search(rf"^{re.escape(key)}:.*$", head, re.M):
        head = re.sub(rf"^{re.escape(key)}:.*$", lambda m: line, head, flags=re.M)
    else:
        head += "\n" + line
    return head + body


def set_command(vault, args):
    text = set_property(vault.read(args.name), args.key, args.value)
    vault.write(args.name, set_property(text, "updated", today()))


def append(vault, args):
    text = vault.read(args.name)
    vault.write(args.name, text + ("" if text.endswith("\n") or not text else "\n") + args.text + "\n")


def move(vault, args):
    text = vault.read(args.name)
    if vault.exists(args.newname):
        raise SystemExit(f"{args.newname} already exists")
    vault.write(args.newname, text)
    os.remove(vault.path(args.name))
    for name in vault.names():
        before = vault.read(name)
        after = before.replace(f"[[{args.name}]]", f"[[{args.newname}]]")
        if after != before:
            vault.write(name, after)


def trash(vault, args):
    vault.read(args.name)
    target = os.path.join(vault.root, ".trash", args.name + ".md")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    os.replace(vault.path(args.name), target)
    if vault.exists("index"):
        before = vault.read("index")
        after = before.replace(f"- [[{args.name}]]\n", "")
        if after != before:
            vault.write("index", after)


def tidy(vault, args):
    for name in vault.names():
        before = vault.read(name)
        after = re.sub(r"[ \t]+(?=\r?$)", "", before, flags=re.M)
        if after != before:
            vault.write(name, after)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--vault", default="vault")
    commands = parser.add_subparsers(dest="command", required=True)

    def command(title, run, *names):
        c = commands.add_parser(title)
        for n in names:
            c.add_argument(n)
        c.set_defaults(run=run)
        return c

    command("list", lambda vault, args: print("\n".join(vault.names())))
    command("show", lambda vault, args: print(vault.read(args.name), end=""), "name")
    command("new", new, "name").add_argument("--text", default="")
    command("set", set_command, "name", "key", "value")
    command("append", append, "name", "text")
    command("move", move, "name", "newname")
    command("trash", trash, "name")
    command("tidy", tidy)
    args = parser.parse_args()
    args.run(Vault(args.vault), args)


if __name__ == "__main__":
    main()
