cat > /app/desk/policy.py <<'E'
import os


class Refused(Exception):
    """The path is outside the allowed folder."""


def allowed(root, path, follow=True):
    """Returns the real path, or raises Refused if it is outside root.

    follow=False keeps a link in the last position, for tools that work on the link itself.
    """
    real_root = os.path.realpath(root)
    full = os.path.normpath(os.path.join(root, path))
    if follow:
        full = os.path.realpath(full)
    else:
        full = os.path.join(os.path.realpath(os.path.dirname(full)), os.path.basename(full))
    if os.path.commonpath([real_root, full]) != real_root:
        raise Refused(f"{path} is outside {root}")
    return full
E
cd /app && python3 - <<'E'
p="desk/files.py"; s=open(p).read()
s=s.replace("old = allowed(self.root, source)","old = allowed(self.root, source, follow=False)").replace("os.remove(allowed(self.root, path))","os.remove(allowed(self.root, path, follow=False))")
s=s.replace('            shutil.copy2(full, full + ".bak")','            shutil.copy2(full, allowed(self.root, full + ".bak"))')
open(p,"w").write(s)
E
