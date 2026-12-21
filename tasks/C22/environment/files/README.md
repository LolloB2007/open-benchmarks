# runner

Keeps the approval requests of coding agents that work in a Git project.

- `Manager(folder, clock)`: `folder` is any folder of the project, `clock()` gives seconds.
- `request(text)` returns an ID. `approve(id)` and `refuse(id)` return `True` if they counted. `status(id)` is `open`, `approved`, `refused` or `expired`.
- Settings are in `.runner/settings.json` in the project folder: `{"approval_minutes": 10}`. The file isn't committed, so it exists only in the main checkout. Without it, requests never expire.
- A Git submodule is a project of its own with its own settings.
- The runner reads Git's files itself; `git` may not be installed where it runs.
