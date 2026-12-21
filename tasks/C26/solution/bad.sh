cd /app && python3 - <<'E'
p="desk/policy.py"; s=open(p).read()
s=s.replace("    return full\n","    if os.path.islink(full):\n        raise Refused(f\"{path} is a link\")\n    return full\n")
open(p,"w").write(s)
E
