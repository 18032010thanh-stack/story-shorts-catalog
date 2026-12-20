"""Refresh the Studio library using the vendored, checksum-verified 3.6.1 base."""
import hashlib
import json
from pathlib import Path
import shutil
import sys

root=Path(sys.argv[1])
assert (root/'VERSION').read_text().strip()=='3.6.1'
film=root/'Film'
for name in ('story.py','draw.py','objects.py','atmosphere.py','paint.py','prop_registry.py',
             'prop_timing.py','check-props.py','reuse_timing.py','scoreboard.py','finish.py','kokoro_voice.py'):
    shutil.copyfile(Path('series')/name,film/name)
for episode in ('EP02','EP03','EP04'):
    shutil.copyfile(Path('series')/f'{episode}.txt',film/f'{episode}.txt')
    shutil.copyfile(Path('series')/episode/'direction.csv',film/episode/'direction.csv')
shutil.copyfile('series/takes.csv',film/'takes.csv')
shutil.copytree('series/timing',film/'timing',dirs_exist_ok=True)
for name in ('UPDATE-3.6.2.md','QUY-TRINH-MAP-PANIC.md','QUY-TAC.md'):
    shutil.copyfile(Path('kit')/name,root/name)
(root/'VERSION').write_text('3.6.2\n')
meta=root/'.agents/skills/countryballs-github/assets/studio/library.json'
data=json.loads(meta.read_text())
assert data['version']=='3.6.1'
data['version']='3.6.2'
meta.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
with (root/'00-BAT-DAU.md').open('a') as intro:
    intro.write('\n- [Đạo cụ theo chủ sở hữu và tái sử dụng bản phối trong 3.6.2](UPDATE-3.6.2.md)\n')
manifest=root/'SHA256SUMS.txt'
with manifest.open('w') as output:
    for file in sorted(root.rglob('*')):
        if file.is_file() and file!=manifest:
            with file.open('rb') as source:
                digest=hashlib.file_digest(source,'sha256').hexdigest()
            output.write(f'{digest}  {file.relative_to(root).as_posix()}\n')
