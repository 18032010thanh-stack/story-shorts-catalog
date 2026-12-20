from pathlib import Path
import ast,sys
from story import parse,LIB
from catalog import ART as registry
from camera_plan import assign_cue_ids, read_plan
from prop_timing import validate_rows
src=Path(__file__).parent
for f in src.glob('*.py'):compile(f.read_text(),str(f),'exec')
episode=sys.argv[1]
assert episode in ['EP02','EP03','EP04']
inputfile=src/(episode+'.txt')
book=parse(inputfile)
assert all(x in registry for x in LIB.values())
artfiles=[src/'objects.py']+([src/'atmosphere.py'] if episode!='EP02' else [])+([src/'paint.py'] if episode=='EP04' else [])
keys={n.value for f in artfiles for n in ast.walk(ast.parse(f.read_text())) if isinstance(n,ast.Constant) and isinstance(n.value,str)}
props={r['prop'] for r in book['rows']}
assert not props-set(LIB)-keys,props-set(LIB)-keys
assert all(max(map(len,r['text'].split()))<=20 for r in book['rows'])
assert len({r['id'] for r in book['rows']})==len(book['rows'])
# Keep review worksheets and the exact file handed to the muxer aligned.
import csv
rows=list(csv.reader((src/episode/'direction.csv').open(encoding='utf-8-sig')))
assert len(rows)==len(book['rows'])+1
assert all(q[-1]==r['text'] for q,r in zip(rows[1:],book['rows']))
assert (src/episode/'Script.md').read_text().count('## ')==len(book['chapters'])

assign_cue_ids(book["rows"])
read_plan(src / episode / "direction.csv", book["rows"])
validate_rows(episode, book["rows"])
