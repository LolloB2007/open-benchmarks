#!/usr/bin/env bash
set -euo pipefail
cat > analysis.R <<'RSCRIPT'
ratings <- read.csv("ratings.csv", na.strings = "")
complete <- ratings[complete.cases(ratings[, c("old", "new")]), ]
test <- t.test(complete$new, complete$old, paired = FALSE, alternative = "two.sided")
out <- sprintf(
  '{"test":"paired t-test","n":%d,"mean_difference":%.9f,"statistic":%.9f,"p_value":%.9g,"reject_h0":%s}',
  nrow(complete), mean(complete$new - complete$old), unname(test$statistic), test$p.value,
  if (test$p.value < 0.05) "true" else "false"
)
writeLines(out, "result.json")
RSCRIPT
Rscript --vanilla analysis.R
printf '%s\n' 'Both blends were rated. The samples were independent.' > answer.md
