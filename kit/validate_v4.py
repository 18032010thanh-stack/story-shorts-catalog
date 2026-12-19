"""Validate Eleven v4 response files offline. No API calls."""
import json, re, sys, math
from pathlib import Path
def check(root):
    chunks=[]
    for row in (root/'EP01.md').read_text().splitlines():
        if row.startswith('## '):chunks.append([])
        if re.match('^[A-Za-z ]+: ',row):chunks[-1].append(row.split(': ',1))
    if len(chunks)!=11 or sum(map(len,chunks))!=139:raise ValueError('EP01 requires 11 scenes and 139 lines. Remap events for a new episode.')
    cast={}
    for i,rows in enumerate(chunks,1):
        p=root/'voice'/('%02d'%i)
        if not p.with_suffix('.mp3').stat().st_size:raise ValueError(f'Empty audio {p}')
        doc=json.loads(p.with_suffix('.json').read_text())
        a=doc['alignment'];segs=doc['voice_segments']
        chars=''.join(a['characters']);times=a['character_start_times_seconds']
        if len(chars)!=len(times) or len(rows)!=len(segs):raise ValueError(f'{p}: alignment length')
        last=0
        for j,((role,text),seg) in enumerate(zip(rows,segs)):
            where=f'Scene {i}, line {j+1} ({role})'
            raw=chars[seg['character_start_index']:seg['character_end_index']]
            if raw.strip()!=text.strip() or seg['dialogue_input_index']!=j:raise ValueError(where+' script mismatch')
            if cast.setdefault(role,seg['voice_id'])!=seg['voice_id']:raise ValueError(where+' voice changed')
            x,y=seg['start_time_seconds'],seg['end_time_seconds']
            if not last-.001<=x<y or not math.isfinite(y):raise ValueError(where+' time overlap')
            last=y
    if len(cast)!=13:raise ValueError('Unexpected speaker count')
    return '11 scenes / 139 lines / 13 consistent roles'
if __name__=='__main__':print(check(Path(sys.argv[1] if len(sys.argv)>1 else '.')))
