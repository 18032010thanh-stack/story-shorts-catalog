import json,shutil,subprocess,tempfile,sys
from pathlib import Path
from dialogue import read,export_srt
root=Path('Countryballs').resolve()
sample=root/'Huong-dan/Dialogue'
skill=root/'.agents/skills/countryballs-github'
track=read(sample/'north.json')
assert len(track['captions'])==31
assert len(list(Path('review').glob('*.mp4')))==1
with tempfile.TemporaryDirectory() as td:
    tmp=Path(td)
    for ext in ['txt','md']:
        shutil.copy(root/('Kich-ban/war-twice-sfx.'+ext),tmp/('check-dialogue.'+ext))
    cmd=[sys.executable,'-B',str(skill/'scripts/studio.py'),'plan',str(tmp/'check-dialogue.txt')]
    subprocess.run(cmd,check=True)
    (tmp/'check-dialogue.captions.json').write_text(json.dumps({'captions':track['captions']}))
    subprocess.run(cmd,check=True)
    out=tmp/'check.srt'
    export_srt(track['captions'],out,67.4)
    assert out.read_bytes()==Path('review/Dialogue-English.srt').read_bytes()
assert not any(p.suffix in {'.mp4','.m4a','.pyc'} for p in root.rglob('*'))
print('Dialogue library: checked both planning modes, 31 phrases and SRT.')
