#!/bin/bash
set -euo pipefail
cd /app
cat > port-review.json <<'JSON'
{
  "proposed_port": 7634,
  "conflicts": [
    {
      "service": "quill-render",
      "protocol": "tcp",
      "address": "0.0.0.0",
      "port": 7634
    }
  ],
  "replacement_port": 7636,
  "reason": "Quill-render already binds all IPv4 TCP addresses on 7634. Quill-discovery is UDP and does not conflict. Port 7636 has only an IPv6-only TCP listener and a UDP reservation; neither blocks an IPv4 TCP loopback bind. It is within the deployment range."
}
JSON
