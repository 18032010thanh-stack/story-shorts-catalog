set -eu
url=https://github.com/18032010thanh-stack/story-shorts-catalog/releases/download/countryballs-studio-v3.1.1/Countryballs-Studio-v3.1.1.zip
curl -fsSL --retry 3 "$url" -o studio.zip
echo '10460c1e258743c754e483a4c0503dc93b8b25dc2fa13213884fcd97fcb9d72d  studio.zip' | sha256sum -c -
unzip -q studio.zip
python Countryballs/Cong-cu/du_an.py check
python -B extend.py
cp -r Countryballs/.agents/skills/countryballs-github/assets/studio studio
python -m pip install -q -r studio/requirements.txt
if ! command -v ffmpeg || ! ldconfig -p | grep -q libEGL.so.1; then
  sudo apt-get update -qq
  sudo apt-get install -y ffmpeg libegl1 libgl1 libfontconfig1 fonts-dejavu-core
fi
python -B Countryballs/Cong-cu/du_an.py check
