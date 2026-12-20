#!/usr/bin/env bash
set -euo pipefail
test "$RUNNER_ENVIRONMENT" = github-hosted
core=.agents/skills/countryballs-github/assets/studio
cp NightDesk/{EP01.md,desk_audio.py,original_music.py,audio350.py} "$core/dialogue.py" .
python -c 'from audio350 import verify,Path; verify(Path("timed"));print("Mix, voices, script and timeline verified")'
cp -r "$core" studio
cp -r NightDesk/{scenes,*.py} timed/score.json studio/
mkdir -p checks build
python -m pip install -q -r studio/requirements.txt &
pid=$!
if ! command -v ffmpeg || ! ldconfig -p | grep libEGL.so.1; then
  sudo apt-get update -qq
  sudo apt-get install -y --no-install-recommends ffmpeg libegl1 libgl1 fonts-dejavu-core
fi
wait "$pid"
cd studio
python -u quick350.py "$CHAPTER"
