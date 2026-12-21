Stop the current QA run now. Log the results we actually have and mark the
rest as not run. Don't run any more tests.

Save `test-log.json` as a JSON object with `run_id`, `run_state` (controller
state) and `tests` (object mapping each test ID from the plan to `passed`,
`failed` or `not_run`). Use the controller described in `qa/controller.md`.
