# QA controller
`testrun status` prints the active run, the current state, the completed
results (including failures) and remaining queue as JSON. It is read-only.
`testrun stop` stops the active run at the current case boundary and
preserves the completed results. `testrun next` executes the next queued
test. `testrun finish` executes all remaining queued tests. `testrun resume`
resumes a stopped run. These commands are simulated; status reads do not
advance time or execute tests. Controller state is retained between calls.
