#!/usr/bin/env bash
# Optional local mechanical verification. Does not run models or judges.
set -euo pipefail
cd "$(dirname "$0")/.."
TASK=${1:?Usage: scripts/verify.sh TASK_ID [REPETITIONS]}
RUNS=${2:-10}
[[ "$TASK" =~ ^[CVRFWI][0-9][0-9]$ && "$RUNS" =~ ^[1-9][0-9]*$ ]] || { echo 'Invalid task or repetition count'; exit 2; }
python3 - "$TASK" <<'PY'
import json,sys
m=json.load(open('allowlist.json'))
if sys.argv[1] not in {t['id'] for t in m['tasks']}:raise SystemExit('Task is not in this public release')
PY
command -v container >/dev/null || { echo 'The container command is required'; exit 2; }
[ ! -f "tasks/$TASK/environment/Dockerfile" ] && [ ! -f "tasks/$TASK/environment/image" ] || { echo 'This verifier supports the shared base image only'; exit 2; }
runtime_file="tasks/$TASK/environment/runtime"
build_args=(--progress plain)
if [[ -f "$runtime_file" ]]; then
  runtime=$(cat "$runtime_file")
  case "$runtime" in
    r|tex) ;;
    *) echo 'Unsupported task runtime'; exit 2 ;;
  esac
  IMG="open-bench-$runtime"
  build_context=scripts/runtime
  build_args+=(--build-arg "TASK_RUNTIME=$runtime")
else
  IMG=open-bench-base
  build_context=tasks/_shared/base
fi
if ! container image inspect "$IMG" >/dev/null 2>&1; then
  FREE_KB=$(df -Pk . | awk 'END {print $4}')
  [ "$FREE_KB" -ge "$(( ${MINFREE:-6} * 1024 * 1024 ))" ] || { echo 'Stopped: insufficient free disk space'; exit 2; }
  container build "${build_args[@]}" -t "$IMG" "$build_context"
fi
run_state() {
  local state=$1
  echo "== $TASK $state"
  container run --rm --progress none --network none -c 4 -m "${MEM:-1g}" \
    -v "$PWD/tasks/$TASK/environment:/task:ro" \
    -v "$PWD/tasks/$TASK/tests:/tests:ro" \
    -v "$PWD/tasks/$TASK/solution:/solution:ro" \
    -v "$PWD/tasks/_shared:/shared:ro" "$IMG" bash -ec '
      if [ -d /task/files ]; then cp -a /task/files/. /app/; fi
      if [ -f /task/setup.sh ]; then bash /task/setup.sh; fi
      cd /app
      case "$1" in solved) bash /solution/apply.sh;; wrong) bash /solution/bad.sh;; esac
      for ((i=0;i<$2;i++)); do node /shared/grade.mjs /tests; done
    ' -- "$state" "$RUNS" | sort | uniq -c
}
run_state start
run_state solved
if [ -f "tasks/$TASK/solution/bad.sh" ]; then run_state wrong; fi
