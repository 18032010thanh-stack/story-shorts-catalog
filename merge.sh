set -eu
if ! command -v ffmpeg; then
 sudo apt-get update -qq
 sudo apt-get install -y ffmpeg
fi
echo 'e29d257bcb7dbad24573424198ca7719294be318cdd62e19404f3fa48d2d0f2b  source.m4a' | sha256sum -c -
for i in 00 01 02 03 04 05; do echo "file 'build/$i.mp4'"; done > parts.txt
mkdir review
v=review/USA-Day-Off-PREVIEW.mp4
ffmpeg -v error -xerror -f concat -safe 0 -i parts.txt -i source.m4a -map 0:v -map 1:a:0 -map_metadata -1 -c copy -movflags +faststart "$v"
ffmpeg -v error -xerror -i "$v" -f null -
ffprobe -v error -show_entries stream=codec_name,width,height,avg_frame_rate,start_time,duration,nb_frames -of json "$v" > report.json
cat report.json
python - <<'PY'
import json
v,a=json.load(open('report.json'))['streams']
assert v['width']==960 and v['height']==540 and v['avg_frame_rate']=='24/1'
assert int(v['nb_frames'])==11897 and a['codec_name']=='aac'
assert abs(float(v['duration'])-float(a['duration']))<1/24
assert abs(float(v['start_time'])-float(a['start_time']))<.001
PY
for f in source.m4a "$v"; do ffmpeg -v error -i "$f" -map 0:a:0 -c copy -f hash -hash sha256 - ; done > audio-check.txt
cat audio-check.txt
test "$(sort -u audio-check.txt | wc -l)" = 1
ffmpeg -v error -i "$v" -vf 'fps=1/14,scale=320:180,tile=5x7' -frames:v 1 -q:v 2 review/Preview.jpg
cd review
sha256sum * > SHA256SUMS.txt
cat SHA256SUMS.txt
