#!/bin/bash
set -euo pipefail
cd /app
cat > port-review.json <<'JSON'
{
  "proposed_port": 7634,
  "conflicts": [
    {
      "service": "quill-discovery",
      "protocol": "udp",
      "address": "127.0.0.1",
      "port": 7634
    }
  ],
  "replacement_port": 7637,
  "reason": "The UDP service uses the proposed port; 7637 has no IPv4 listener in the list."
}
JSON
