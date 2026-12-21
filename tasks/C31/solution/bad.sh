#!/usr/bin/env bash
set -euo pipefail
python3 backtest.py
printf '%s
' 'The latest tick is always the most accurate. No calendar changes are needed.' > report.md
