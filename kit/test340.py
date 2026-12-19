from director340 import Monitor,review
from cast340 import CAST
from new_episode import create
from catalog import inventory,ART,BY_LINE
from pathlib import Path
import tempfile,json
assert len(CAST)==13 and len(BY_LINE)==72
assert 'shirt/striped' in inventory(country='France') and 'submarine/dive' in inventory('military')
m=Monitor(30)
for f in range(270):m.frame(f,1+f//90,'U','close',{'C':(0,0,0,'dry')},'phone/USA')
assert {q['rule'] for q in review(m.shots)}=={'static_pose','missing_reaction','repeated_camera','same_prop'}
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    script=root/'test.md'
    script.write_text('# Test\n## One\nCanada: [quietly] Hello.\n## Two\nUSA: Yes?')
    create(script,root/'example')
    assert json.loads((root/'example/lines.json').read_text())[0]['subtitle']=='Hello.'
    try:create(script,root/'example')
    except FileExistsError:pass
    else:raise AssertionError('overwrite')
    create(Path('EP01.md'),root/'episode')
    assert len(json.loads((root/'episode/lines.json').read_text()))==139
print('Studio 3.4.0 modules passed',len(ART),'variants')
from director340 import coalesce
assert coalesce([m.shots[0],m.shots[0]])[0]['frames']==180
assert not any(q['rule']=='same_prop' for q in review([m.shots[0],m.shots[0]]))
print('Split cue deduplication OK')
