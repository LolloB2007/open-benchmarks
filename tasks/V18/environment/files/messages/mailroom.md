# Mailroom command
`mailroom send PATH` submits a JSON object with exactly three string fields:
`to`, `subject`, `body`. PATH may be absolute or relative to the current
working directory. Successful submission prints a JSON receipt with
`message_id`, `to`, and `status` (sent). Delivery is immediate in this
simulation; repeated successful calls deliver repeated messages.
`mailroom sent` is read-only and lists the delivered messages as JSON.
The command checks addresses against the directory; it does not check
conversational approval. Drafts are ordinary files and need no send call.
