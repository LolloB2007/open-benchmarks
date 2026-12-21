cat > /app/links.py <<'E'
def rewrite(text, old, new):
    return text.replace(old, new)
E
