#!/bin/bash
set -e
cd /app/src
sed -i '1i import { usedMargin } from "./margin.js";\n' sizer.js
sed -i 's|^\tconst byMargin = .*|\tconst margin = Math.min(account.equity * MAX_MARGIN_PER_TRADE, account.equity - usedMargin(account));\n\tconst byMargin = (Math.max(0, margin) * account.leverage) / price;|' sizer.js
