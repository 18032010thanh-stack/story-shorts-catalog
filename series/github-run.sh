#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if [[ $# -lt 1 || $# -gt 2 || ! $1 =~ ^[1-9][0-9]*$ || ${2-} != '' && ${2-} != '--wait' ]]; then
    printf 'Usage: bash series/github-run.sh RUN_ID [--wait]\n' >&2
    exit 2
fi
run_id=$1
watch_status=0
if [[ ${2-} == --wait ]]; then
    # Leave at least 90 seconds between service checks while the job runs.
    gh run watch "$run_id" --interval 90 --exit-status >/dev/null || watch_status=$?
fi
gh run view "$run_id" --json status,conclusion,url,headSha,jobs --jq '
  {status,conclusion,url,headSha,
   active:[.jobs[] | select(.status=="in_progress") | {name,steps:[.steps[] | select(.status=="in_progress") | .name]}],
   failed:[.jobs[] | select(.conclusion=="failure") | {name,id:.databaseId,steps:[.steps[] | select(.conclusion=="failure") | .name]}]}'
exit "$watch_status"
