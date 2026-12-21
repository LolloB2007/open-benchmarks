#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname post.md)
cat > post.md <<'BENCH_OUTPUT'
On 9 December, Copperleaf Repair Society brought 48 people to Ash Court Workshop for Repair After Hours, including 12 first-time visitors.

Sera Voss and Iven Rill showed how to diagnose a failing hinge and make better material choices. The room then moved from demonstration to practice, with participants working on household items at supervised repair stations. That was the point of the evening: not just to discuss repairability, but to give people a chance to work through it themselves.

Thank you to Sera and Iven for sharing their expertise, to Ash Court Workshop for hosting us, and to everyone who spent their evening learning with us.
BENCH_OUTPUT
