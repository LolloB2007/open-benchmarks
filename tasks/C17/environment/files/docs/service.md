# How the watcher runs

The system service starts `/usr/local/bin/indexer watch` once at login and starts it again when it ends.

`host` is everything the watcher may do with the system; `test/pretend-host.js` imitates it.

| Call | Does |
|---|---|
| `host.now()` | time in milliseconds |
| `host.stat(path)` | `{ size, mtime, inode }`, or `null` if the file isn't there |
| `host.copy(from, to)` | copies a file as it is at this moment, making folders as needed |
| `host.remove(path)` | deletes a file, if it's there |
| `host.exec(path, args)` | replaces the running process with another program, same process ID. Doesn't return. A file that is still being written can't be run: the process dies |
| `host.exit(code)` | ends the process. Doesn't return |
| `host.changes()` | the note files changed since the last call; asking empties the list |
| `host.index(files)` | indexes these files |

## Seen on macOS

The system checks a program's signature when it starts it. After an update writes over the installed file in place (`cp` does this, `mv` doesn't), the service can't start that path any more: it ends at once with a signature error and the service gives up, until the service is installed again. A copy of the new file under a path that no program ran from before starts normally.

An update writes the file in pieces; it can take several seconds.
