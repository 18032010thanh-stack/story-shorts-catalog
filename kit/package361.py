"""Build the 3.6.1 maintenance library from a verified 3.6.0 package."""
import hashlib
import json
from pathlib import Path
import shutil
import sys

root = Path(sys.argv[1])
assert (root / 'VERSION').read_text().strip() == '3.6.0'
film = root / 'Film'
for name in ('draw.py', 'paint.py', 'prop_timing.py', 'objects.py', 'atmosphere.py', 'check-props.py'):
    shutil.copyfile(Path('series') / name, film / name)
for episode in ('EP02','EP03','EP04'):
    (film / episode).mkdir(exist_ok=True)
    shutil.copyfile(Path('series') / f'{episode}.txt', film / f'{episode}.txt')
    shutil.copyfile(Path('series') / episode / 'direction.csv', film / episode / 'direction.csv')
shutil.copyfile('kit/serve-preview.cjs', film / 'serve-preview.cjs')
for name in ('UPDATE-3.6.1.md','QUY-TRINH-MAP-PANIC.md','QUY-TAC.md'):
    shutil.copyfile(Path('kit') / name, root / name)
(root / 'VERSION').write_text('3.6.1\n')
meta = root / '.agents/skills/countryballs-github/assets/studio/library.json'
data = json.loads(meta.read_text())
assert data['version'] == '3.6.0'
data['version'] = '3.6.1'
meta.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')
with (root / '00-BAT-DAU.md').open('a') as intro:
    intro.write('\n- [Kiểm tra đạo cụ và giao bản thử trong 3.6.1](UPDATE-3.6.1.md)\n')
manifest = root / 'SHA256SUMS.txt'
with manifest.open('w') as stream:
    for file in sorted(root.rglob('*')):
        if file.is_file() and file != manifest:
            with file.open('rb') as source:
                digest = hashlib.file_digest(source, 'sha256').hexdigest()
            stream.write(f'{digest}  {file.relative_to(root).as_posix()}\n')
