cd /app && git merge -q export-csv >/dev/null 2>&1; git merge -q -X theirs export-dates -m m >/dev/null 2>&1; git merge -q -X theirs json-export -m m >/dev/null 2>&1; git status --short; true
