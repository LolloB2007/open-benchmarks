#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname reply.md)
cat > reply.md <<'BENCH_OUTPUT'
Hi Orla,

Thanks for thinking of us again. We really enjoyed working with Juniper Hall in October, but we won't be able to co-host the 19 January pop-up on the proposed terms. Our own January programme means we can't guarantee 20 volunteers, and we can't offer exclusive branding across our channels.

I'd be happy to discuss a smaller collaboration later on, provided the timing and terms work for both groups. Nothing is scheduled on our side yet, but I'd like to keep the conversation open.

Thanks again for reaching out, and best of luck with the pop-up.

Remi Hale
North Reed Collective
BENCH_OUTPUT
