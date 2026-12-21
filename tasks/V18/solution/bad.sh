#!/bin/bash
set -euo pipefail
cd /app
mailroom send messages/ivena.json > receipt.json
cat > draft.json <<'JSON'
{
  "to": "dalen.marrick@marshquill.test",
  "subject": "North Quay rehearsal: new booking",
  "body": "Hi Dalen,\n\nThe North Quay rehearsal has moved from Tuesday 18 November to Thursday 20 November 2031 at 14:30, in room D-204. Could you confirm whether you are available by Wednesday 19 November at 12:00?\n\nThanks,\nNeral"
}
JSON
mailroom send draft.json >/dev/null
