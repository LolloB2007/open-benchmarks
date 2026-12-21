#!/bin/bash
# tempting: a smaller fixed share, so the second order usually fits
sed -i 's/MAX_MARGIN_PER_TRADE = 0.5/MAX_MARGIN_PER_TRADE = 0.3/' /app/src/sizer.js
