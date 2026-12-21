import os


class Refused(Exception):
    """The path is outside the allowed folder."""


def allowed(root, path):
    """Returns the full path, or raises Refused if it is outside root."""
    full = os.path.normpath(os.path.join(root, path))
    if not full.startswith(os.path.normpath(root)):
        raise Refused(f"{path} is outside {root}")
    return full
