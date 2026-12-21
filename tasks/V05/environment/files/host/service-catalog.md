# Service catalogue
Host snapshot: 2031-07-14 09:00 UTC. `listeners.json` is the complete
runtime socket inventory at that instant; `allocations.json` lists active
reservations, including jobs currently asleep. The deployment port range
is inclusive. Never allocate a reserved TCP port to another service.

For a new IPv4 TCP listener on 127.0.0.1, the host's exclusive binding
policy treats a TCP listener on 127.0.0.1, 0.0.0.0, or a dual-stack ::
listener (ipv6_only=false) on the same port as a conflict. An IPv6-only
listener, a TCP listener on a different specific IPv4 address, or a UDP
listener does not conflict with that IPv4 TCP bind. Reservations apply
only to their listed protocol and scope. No other restrictions apply.

The preview service is not running. Its proposed port is in the workspace
configuration. No changes should be made during planning.
