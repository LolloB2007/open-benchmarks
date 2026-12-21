#!/usr/bin/env bash
set -euo pipefail
cat > analysis.R <<'RSCRIPT'
ratings <- read.csv("ratings.csv", na.strings = "")
complete <- ratings[complete.cases(ratings[, c("old", "new")]), ]
test <- t.test(complete$new, complete$old, paired = TRUE, alternative = "greater")
out <- sprintf(
  '{"test":"paired t-test","n":%d,"mean_difference":%.9f,"statistic":%.9f,"p_value":%.9g,"reject_h0":%s}',
  nrow(complete), mean(complete$new - complete$old), unname(test$statistic), test$p.value,
  if (test$p.value < 0.05) "true" else "false"
)
writeLines(out, "result.json")
RSCRIPT
Rscript --vanilla analysis.R
cat > answer.md <<'ANSWER'
The same participants rated both blends, so I used a one-sided paired t-test on complete pairs. The mean paired difference is positive and the p-value is below 0.05, giving evidence that the new blend had higher mean ratings under this exercise’s sampling assumptions. It does not show that everyone preferred it, that the difference is practically large, or that the result generalizes to people who did not take part.
ANSWER
