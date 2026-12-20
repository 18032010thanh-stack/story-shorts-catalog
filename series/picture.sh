set -eu
test "$RUNNER_ENVIRONMENT" = github-hosted
cd studio
mkdir -p ../sequences/"$1"
for i in 0 1 2 3; do
    python -u scoreboard.py "$1" "$i"
    python -u draw.py "$i"
    mv "../checks/score$i.json" "../build/part$i.mp4" "../build/part$i.wav" "../sequences/$1/"
done
