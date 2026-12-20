import json,re,sys,os,math
from pathlib import Path
from cast340 import CAST
VOICES=dict(U='Roger',C='Will',M='Callum',B='George',G='Daniel',P='Liam',F='Lily',J='Laura')
LIB=dict(mic='microphone/right',phone='phone/USA',files='clipboard/plan',paper='document/blank',
    clock='clock/day',timer='clock/deadline',sandwich='sandwich/lunch',card='document/flip',
    manual='clipboard/register',ruler='ruler/measure',parcel='parcel/Texas',scanner='scanner/laser',
    truck='truck/Texas',music='music/notes',beret='beret/France',globe='globe/world',pencil='pencil/write')
ART=set('splitrule roller paint warning can ring butter bread crumbs hole drop tree water snow shovel hat laundry rain umbrella fog cloud jar ice skate remote mute tv sign shred rewind tea channel sea buoy fish queue fast sun toast pause freeze battery queue_sign tv_off truck_fleet'.split())
FX=set('zip swish whistle gust click cut gasp slam snap rewind splash fast'.split())
def parse(file, *, chapters_expected=8, minimum_lines=75):
    lines=Path(file).read_text().splitlines()
    assert lines[0].startswith('# ')
    chapters=[];rows=[]
    for i,s in enumerate(lines[1:],2):
        if not s:continue
        if s.startswith('## '):
            chapters.append(s[3:]);continue
        try:
            meta,raw=s.split(' | ')
            who,obj,*fx=meta.split()
            clean=re.sub(r'\[[^\]]+\]','',raw).strip()
            assert clean and not set('[]')&set(clean) and len(raw)<250
            assert len(who) in (1,2) and len(set(who))==len(who) and all(c in CAST and c in VOICES for c in who)
            assert len(who)==1 or ''.join(sorted(who)) in {'CU','MU','GP','BF','FG','BP','CM','FP','BG','CF','BM','BU','CP','JP','DJ','CX'}
            assert obj in ART or obj in LIB
            assert len(fx)<=1 and set(fx)<=FX and chapters
        except Exception as err:raise ValueError(f'{file}:{i} {s}') from err
        rows.append(dict(id=len(rows)+1,chapter=len(chapters),cast=who,prop=obj,fx=next(iter(fx),''),text=clean,raw=raw))
    assert len(chapters) == chapters_expected and len(rows) >= minimum_lines and {r['chapter'] for r in rows} == set(range(1, chapters_expected+1))
    return dict(title=lines[0][2:],chapters=chapters,rows=rows)
def summary(src):
    data=parse(src);rows=data['rows']
    return dict(title=data['title'],chapters=len(data['chapters']),lines=len(rows),words=sum(len(r['text'].split()) for r in rows),
      characters=sum(len(r['raw']) for r in rows),voices={CAST[c][0]:VOICES[c] for c in sorted({r['cast'][0] for r in rows})})
if __name__=='__main__':print(json.dumps(summary(sys.argv[1]),indent=2))
