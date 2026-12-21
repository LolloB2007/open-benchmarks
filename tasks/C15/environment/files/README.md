# notes.py

    python3 notes.py [--vault FOLDER] COMMAND ...

| Command | Does |
|---|---|
| `list` | lists the notes |
| `show NAME` | prints a note |
| `new NAME [--text TEXT]` | creates a note and adds it to `index.md` |
| `set NAME KEY VALUE` | sets a property and the `updated` date |
| `append NAME TEXT` | adds a line at the end |
| `move NAME NEWNAME` | renames a note, its links in other notes and its line in `index.md` |
| `trash NAME` | moves a note to `.trash/` and takes it out of `index.md` |
| `tidy` | removes spaces at line ends in all notes |

`notes.json` in the vault counts how often each note was written (`"writes"`). The date comes from `NOTES_TODAY` if set. A name is the path without `.md`, such as `Projects/Boat`.
