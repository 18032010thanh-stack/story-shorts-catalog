"""Search named assets in the source bundle and ready-to-use counter presets."""
import json
import re
import sys
from pathlib import Path

root = Path('src')
exports = {}
for path in sorted((root / 'engine').rglob('*.ts*')):
    if not (set(path.parts) & {'chars','kits','look','camera'}):
        continue
    names = sorted(set(re.findall(r'export\s+(?:async\s+)?(?:function|const|class)\s+(\w+)', path.read_text())))
    if names:
        exports[str(path)] = names
assert exports, 'Missing original engine'
presets = json.loads(Path('out/library.json').read_text())
index = {'presets':presets, 'source_exports':exports}
Path('out/inventory.json').write_text(json.dumps(index, indent=2))
if len(sys.argv)>1:
    key=' '.join(sys.argv[1:]).casefold()
    for group,names in {**presets,**exports}.items():
        if isinstance(names,str):
            names=[names]
        matches=[name for name in names if key in name.casefold()]
        if matches:
            print(group,', '.join(matches))
else:
    print('Indexed',sum(map(len,exports.values())),'exports in',len(exports),'source files')
