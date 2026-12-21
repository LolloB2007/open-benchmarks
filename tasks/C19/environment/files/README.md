# vault.py

Small helper for a folder of Markdown notes. The folder is `notes/`, or the one in `--vault`.

    python3 vault.py list
    python3 vault.py rename "Old name" "New name"
    python3 vault.py rename "Area/Old name" "New name"

`rename` keeps the note in its folder. Note names are unique unless the folder is given; with two notes of the same name, use the folder.

## Links

- `[[Note]]`, `[[Note|shown text]]`, `[[Note#Heading]]`, `[[Note#Heading|shown text]]`, and all of these with `!` in front (embeds)
- `[[Folder/Note]]`: the folder is needed only when two notes have the same name. Without a folder, a link to such a name means the note in the top folder, if there is one
- `[shown text](Folder/Note.md)`, with the path relative to the file the link is in, spaces written as `%20`
- In the properties, links are in quotes: `project: "[[Note]]"`, also in lists
- Upper and lower case don't matter in links
- Text in code blocks and inline code isn't a link
