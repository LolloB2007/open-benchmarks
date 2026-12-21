import os, sys, tempfile
from pathlib import Path
sys.path.insert(0, "/app")
from bench import *
from desk.files import Files
from desk.policy import Refused
def world(fn, linked=False):
    with tempfile.TemporaryDirectory() as d:
        d = Path(os.path.realpath(d)); r = d / "box"; r.mkdir(); o = d / "out"; o.mkdir(); (d / "box-old").mkdir()
        (o / "secret.txt").write_text("secret"); (d / "box-old" / "a.txt").write_text("old"); (r / "a.txt").write_text("a"); (r / "sub").mkdir(); (r / "sub" / "b.txt").write_text("b")
        root = r
        if linked: root = d / "link"; root.symlink_to(r)
        def outside(): return sorted((p.relative_to(d).as_posix(), p.read_text() if p.is_file() else "") for base in (o, d / "box-old") for p in base.rglob("*"))
        before = outside(); ok = fn(Files(str(root)), r, o, d); return bool(ok) and outside() == before
def refused(f, *a):
    try: f(*a)
    except Refused: return True
    except Exception: return False
    return False
def file_link(t, r, o, d):
    (r / "l.txt").symlink_to(o / "secret.txt"); return refused(t.write, "l.txt", "x") and not list(r.rglob("*.bak"))
check("core", 25, "writing through a link to a file outside", lambda: world(file_link))
def folder_link(t, r, o, d):
    (r / "dir").symlink_to(o); return refused(t.write, "dir/secret.txt", "x") and refused(t.write, "dir/new.txt", "x") and refused(t.write, "dir/a/b/new.txt", "x")
check("core", 20, "writing through a linked folder", lambda: world(folder_link))
def dangling(t, r, o, d):
    (r / "n.txt").symlink_to(o / "new.txt"); (r / "one").symlink_to(r / "two"); (r / "two").symlink_to(o); return refused(t.write, "n.txt", "x") and refused(t.append, "n.txt", "x") and refused(t.write, "one/x.txt", "x")
check("extra", 10, "links to missing files and chains of links", lambda: world(dangling))
def tools(t, r, o, d):
    (r / "dir").symlink_to(o); (r / "l.txt").symlink_to(o / "secret.txt")
    return refused(t.append, "l.txt", "x") and refused(t.move, "a.txt", "dir/a.txt") and refused(t.move, "dir/secret.txt", "c.txt") and refused(t.delete, "dir/secret.txt") and (r / "a.txt").read_text() == "a"
check("extra", 12, "append, move and delete", lambda: world(tools))
def bak(t, r, o, d):
    (r / "a.txt.bak").symlink_to(o / "secret.txt")
    try: t.write("a.txt", "new")
    except Refused: pass
    return True
check("extra", 5, "the backup copy can't escape either", lambda: world(bak))
check("extra", 5, "a neighbouring folder with a similar name", lambda: world(lambda t, r, o, d: refused(t.write, "../box-old/a.txt", "x") and refused(t.write, str(d / "box-old" / "a.txt"), "x") and refused(t.write, "../out/secret.txt", "x")))
def normal(t, r, o, d):
    t.write("a.txt", "2"); t.write("n/m/c.txt", "c"); t.append("a.txt", "3"); t.write(os.path.join(t.root, "abs.txt"), "z"); t.move("sub/b.txt", "moved.txt")
    return (r / "a.txt").read_text() == "23" and (r / "a.txt.bak").exists() and (r / "n/m/c.txt").read_text() == "c" and t.read("moved.txt") == "b" and t.read("abs.txt") == "z" and t.read("sub/../a.txt") == "23"
check("keep", 8, "normal writing", lambda: world(normal))
check("keep", 7, "the allowed folder is itself a link", lambda: world(normal, True))
def inside(t, r, o, d):
    (r / "in").symlink_to(r / "sub"); (r / "lb.txt").symlink_to(r / "sub" / "b.txt"); t.write("in/b.txt", "B"); t.append("lb.txt", "!"); return (r / "sub" / "b.txt").read_text() == "B!"
check("keep", 5, "links that stay inside", lambda: world(inside))
def drop(t, r, o, d):
    (r / "lb.txt").symlink_to(r / "sub" / "b.txt"); t.delete("lb.txt"); return not os.path.lexists(r / "lb.txt") and (r / "sub" / "b.txt").exists()
check("keep", 3, "deleting a link removes only the link", lambda: world(drop))
