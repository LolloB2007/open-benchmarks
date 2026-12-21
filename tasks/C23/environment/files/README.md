# nightshift

Runs queued jobs overnight, at most `slots` at the same time.

- `policy(job)` decides before a job starts: `{ allowed: true }` or `{ allowed: false, reason }`. It may be async.
- A job is `{ id, work }`. `work(tools)` can call `tools.ask(question)` and gets `"yes"` or `"no"` back.
- `screen.show(question)` opens an approval question, `screen.hide(id)` closes it. The answer arrives through `approvals.answer(id, "yes" | "no")`.
- Job states: `waiting`, `running`, `done`, `refused`, `failed`, `cancelled`. `runner.states()` returns them by job ID.
- `runner.quit()` stops taking jobs and waits for the running ones to finish their current work. Jobs that haven't started are `cancelled`.
- A question without an answer counts as "no". An approval is never assumed.
