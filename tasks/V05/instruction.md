Can we use the configured port for Folio Preview? Tell me what is in the way
and give me another port we can actually use on this host. Don't change the
config or start anything.

Save `port-review.json` as a JSON object with `proposed_port` (integer),
`conflicts` (array of objects, one per conflicting service or reservation,
with `service`, `protocol`, `address` or reservation `scope`, and `port`),
`replacement_port` (integer) and `reason` (short explanation of why the
replacement can be used, considering both listeners and reservations).
