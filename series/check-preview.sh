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
