import re


def rewrite(text, old, new):
    """Returns text with the links to the note `old` pointing to `new`."""
    head, body = split(text)
    return head + re.sub(r"\[\[" + re.escape(old) + r"\]\]", f"[[{new}]]", body)


def split(text):
    """Separates the properties at the top from the rest."""
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[: end + 5], text[end + 5 :]
    return "", text
