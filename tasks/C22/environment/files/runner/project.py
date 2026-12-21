import json
from pathlib import Path


def project_root(folder):
    """Returns the folder of the Git project that `folder` is in, or None."""
    folder = Path(folder).resolve()
    for candidate in [folder, *folder.parents]:
        if (candidate / ".git").is_dir():
            return candidate
    return None


def settings(folder):
    root = project_root(folder)
    file = root / ".runner" / "settings.json" if root else None
    if file is None or not file.is_file():
        return {}
    return json.loads(file.read_text(encoding="utf-8"))
