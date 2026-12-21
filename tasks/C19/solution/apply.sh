cat > /app/links.py <<'E'
import os
import re
from urllib.parse import quote, unquote

CODE = re.compile(r"(^(`{3,}|~{3,}).*?^\2[^\n]*$|(`+)(?!`).+?(?<!`)\3(?!`))", re.S | re.M)
WIKI = re.compile(r"\[\[([^\[\]|#\n]+)([^\[\]\n]*)\]\]")
MARKDOWN = re.compile(r"\]\(((?:[^()\s]|\([^()\s]*\))+)\)")


def rewrite(text, vault, path, source, target, means_source):
    """Returns text (from the file `path`) with the links to the note `source` pointing to `target`."""

    def wiki(m):
        name = m[1].strip()
        if not means_source(name):
            return m[0]
        folder = name.rpartition("/")[0]
        return f"[[{folder + '/' if folder else ''}{target.stem}{m[2]}]]"

    def markdown(m):
        link, mark, rest = m[1].partition("#")
        if re.match(r"[a-z][a-z0-9+.-]*:", link, re.I) or not link.lower().endswith(".md"):
            return m[0]
        full = os.path.normpath(path.parent / unquote(link))
        if full.casefold() != os.path.normpath(source).casefold():
            return m[0]
        return f"]({link.rpartition('/')[0] + '/' if '/' in link else ''}{quote(target.name, safe='()')}{mark}{rest})"

    out, last = [], 0
    for code in CODE.finditer(text):
        out += [MARKDOWN.sub(markdown, WIKI.sub(wiki, text[last : code.start()])), code[0]]
        last = code.end()
    return "".join(out) + MARKDOWN.sub(markdown, WIKI.sub(wiki, text[last:]))
E
python3 - <<'E'
p = "/app/vault.py"; s = open(p).read()
s = s.replace("    changed = 0\n", '''    relative = source.relative_to(vault).with_suffix("").as_posix().casefold()
    twins = [p for p in notes(vault) if p.stem.casefold() == source.stem.casefold()]

    def means_source(name):
        name = name.removesuffix(".md").casefold()
        if "/" in name:
            return name == relative
        return name == source.stem.casefold() and (len(twins) == 1 or source.parent == vault)

    changed = 0
''').replace("rewrite(before, source.stem, target.stem)", "rewrite(before, vault, path, source, target, means_source)")
open(p, "w").write(s)
E
