from pathlib import Path
import ast,sys
from story import parse,LIB,CAST
from catalog import ART as registry
from camera_plan import assign_cue_ids, read_plan
from prop_timing import validate_rows
from prop_registry import validate_assets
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
# Require the same cue, roles, prop, effect, and displayed line in the sheet.
import csv
assign_cue_ids(book['rows'])
with (src/episode/'direction.csv').open(encoding='utf-8-sig') as sheet_file:
    rows=list(csv.DictReader(sheet_file))
for sheet,row in zip(rows,book['rows'],strict=True):
    expected = {
        'Mã câu':row['cue'], 'Vai nói':CAST[row['cast'][0]][0],
        'Vai nghe trong hình':CAST[row['cast'][1]][0] if len(row['cast'])==2 else '',
        'Đạo cụ':row['prop'], 'Nhịp nhấn':row['fx'], 'Lời đọc thử':row['text'],
    }
    for column,value in expected.items():
        if sheet[column] != value:
            raise ValueError(f"{episode} {row['cue']}: {column} differs from script")
read_plan(src / episode / "direction.csv", book["rows"])
validate_rows(episode, book["rows"])
validate_assets(episode, book["rows"])
