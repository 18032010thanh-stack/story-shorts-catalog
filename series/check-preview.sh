#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
export PYTHONPATH=kit
for episode in EP02 EP03 EP04; do
    python3 -B series/preflight.py "$episode" >/dev/null
done
python3 -B series/review_code.py
python3 -B series/kokoro_voice.py --check
python3 -B series/check-props.py

# runner.environment is available to steps, but GitHub rejects it in job-level env.
if grep -nE '^      [A-Za-z_][A-Za-z0-9_]*:.*runner\.' .github/workflows/{reuse-preview,series,motion-demo}.yml; then
    printf 'Runner context must be used in a step, not in job env.\n' >&2
    exit 1
fi
