# Session change experiment

The calendar is authoritative. Each open session requires its exact regular-close tick as specified in calendar.csv. Ignore ticks after the close and entirely on holidays. Use the immediately preceding scheduled open session for comparisons. An open session missing its close makes that comparison and the next open comparison unavailable. Keep unavailable sessions visible in the report.

A ready day has both required closes. Trade only when today's close is strictly above the preceding open session's close. For a traded day the gross is the difference in credits. Net subtracts 1.25 credits per trade. summary.json has metrics ready_days, trades, gross_average and net_average, the last two averaged over trades only (zero when no trades). Its sessions array has a date, close (number or null) and ready (boolean) for every scheduled open session.
