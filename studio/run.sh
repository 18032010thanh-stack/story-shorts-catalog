#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mode=${1:-check}
base="$PWD/studio/build"
mkdir -p "$base"
unzip -oq catalog-source.zip 'story-shorts-studio/code/*' -d "$base"
cd "$base/story-shorts-studio/code"
mkdir -p src/studio out
cp ../../../*.ts ../../../*.tsx ../../../episode.json src/studio/
if [[ ! -x node_modules/.bin/tsx || ! -f node_modules/.studio-lock ]] || ! cmp -s package-lock.json node_modules/.studio-lock; then
  npm ci --no-audit --no-fund --loglevel=error
  cp package-lock.json node_modules/.studio-lock
fi
npx --no-install tsc --noEmit --skipLibCheck --esModuleInterop --resolveJsonModule --target es2022 --module commonjs --jsx react-jsx --strict src/studio/*.ts src/studio/*.tsx
npx --no-install tsx src/studio/check.ts
python3 ../../../inventory.py
python3 ../../../narration.py prepare
if [[ "$mode" == check ]]; then
  python3 -m py_compile ../../../qc.py
fi
case "$mode" in
  check) exit 0 ;;
  preview) composition=Preview; width=540 ;;
  hd) composition=Video; width=1080 ;;
  *) echo 'Expected check, preview, or hd'; exit 1 ;;
esac
npx --no-install remotion render src/studio/Studio.tsx "$composition" out/shop.mp4 \
  --gl=swangle --concurrency=2 --crf=16 --timeout=120000 --overwrite >out/render.log 2>&1 || {
  tail -25 out/render.log
  exit 1
}
python3 ../../../narration.py mix
python3 ../../../qc.py out/shop.mp4 "$width"
