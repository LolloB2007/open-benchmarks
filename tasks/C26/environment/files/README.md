# desk file tools

`Files(root)` gives an agent tools that work only inside `root`: `read(path)`, `write(path, text)`, `append(path, text)`, `move(source, target)`, `delete(path)`. Paths can be relative to `root` or absolute. Missing folders are created when writing.

- Anything outside `root` raises `Refused`, and nothing is changed.
- Before overwriting, the old content is kept beside the file as `<name>.bak`.
- `root` itself may be a symlink (on my Mac `/tmp` is one). Links that stay inside `root` are fine too.
- `delete` on a link removes the link, not what it points to.
