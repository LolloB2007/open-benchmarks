# notesearch

Several processes run at once: commands in the terminal, the watcher, and the server for the assistant. Each of them embeds text with the model on the local model server.

    with Session(server, state_dir) as s:
        vectors = s.embed(["text"])

- `server.embed(texts)` loads the model if needed; `server.unload()` takes it out of memory.
- `state_dir` is a folder that all processes on this Mac share.
- The model takes 2 GB, so it has to go when nobody needs it. Loading takes 20 seconds, so it mustn't go while somebody does.
- If unloading fails, the command still succeeds.
- macOS and Linux only, Python standard library only.
