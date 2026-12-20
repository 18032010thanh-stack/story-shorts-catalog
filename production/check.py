"""Check the isolated production kit and its example."""
import csv,json,re,tempfile
from pathlib import Path
from start import prepare,here
for doc in here.rglob('*.md'):
    for target in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
        if not target.startswith('https://'):assert (doc.parent/target).exists(),target
with tempfile.TemporaryDirectory() as tmp:
    out=Path(tmp)/'EP03'
    prepare(here/'example/Script.md',out)
    lines=json.loads((out/'lines.json').read_text())
    assert len(lines)==6 and all('[' not in r['subtitle'] for r in lines)
    assert len(json.loads((out/'project.json').read_text())['chapters'])==2
    assert len(list((out/'voice').glob('*.plan.json')))==2
    assert len(list(csv.reader((out/'direction.csv').open(encoding='utf-8-sig'))))==7
    assert 'EP03,' in (out/'production/SAU-DANG.csv').read_text(encoding='utf-8-sig')
    try:prepare(here/'example/Script.md',out)
    except FileExistsError:pass
    else:raise AssertionError('Existing project overwritten')
print('Verified guide links, script, six cues, two chapters, subtitle tags, templates and overwrite guard')
