"""Update an extracted Studio 3.5.0 library with the reusable camera pipeline."""
import hashlib
from pathlib import Path
import shutil
import sys

root = Path(sys.argv[1])
assert (root / 'VERSION').read_text().strip() == '3.5.0'
stage = root / 'Film'
stage.mkdir()
demo = stage / 'demo'
demo.mkdir()
for name in ('story.py', 'objects.py', 'atmosphere.py', 'paint.py', 'draw.py', 'speech_motion.py', 'prop_timing.py', 'scoreboard.py', 'finish.py'):
    shutil.copy(Path('series') / name, stage)
for name in ('camera_plan.py', 'export_preview.py'):
    shutil.copy(Path('kit') / name, stage)
for name in ('score.py', 'EP05.txt', 'direction.csv'):
    shutil.copy(Path('series/demo') / name, demo)
shutil.copy('kit/UPDATE-3.6.0.md', root)
(root / 'VERSION').write_text('3.6.0\n')
with (root / '00-BAT-DAU.md').open('a') as intro:
    intro.write('\n- [Camera theo cue và xuất 1080p trong 3.6.0](UPDATE-3.6.0.md)\n')
studio = root / '.agents/skills/countryballs-github/assets/studio'
import json
meta = studio / 'library.json'
data = json.loads(meta.read_text())
assert data['version'] == '3.5.0', data['version']
data['version'] = '3.6.0'
meta.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')
manifest = root / 'SHA256SUMS.txt'
with manifest.open('w') as stream:
    for file in sorted(root.rglob('*')):
        if file.is_file() and file != manifest:
            with file.open('rb') as source:
                digest = hashlib.file_digest(source, 'sha256').hexdigest()
            stream.write(f'{digest}  {file.relative_to(root).as_posix()}\n')
