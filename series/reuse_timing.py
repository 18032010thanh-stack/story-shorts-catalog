"""Build a synchronized picture clock from a checksum-pinned, approved-input SRT."""
import argparse
from functools import lru_cache
import hashlib
import json
from math import sqrt
from array import array
import wave
from pathlib import Path
import re

from camera_plan import assign_cue_ids, read_plan
from dialogue import STYLE, export_srt
from prop_timing import compile_cue
from story import parse

PARTS = ('EP02','EP03','EP04')
ROOT = Path(__file__).resolve().parent


def read_timing(path):
    source = path.read_bytes()
    meta = json.loads(path.with_suffix('.json').read_text())
    if meta['fps'] != 30 or hashlib.sha256(source).hexdigest() != meta['sha256']:
        raise ValueError('Source timing is not the pinned revision')
    words = []
    def seconds(value):
        h,m,s,ms = map(int,re.split('[:,]',value))
        return h*3600+m*60+s+ms/1000
    for block in source.decode('utf-8-sig').strip().replace('\r','').split('\n\n'):
        _, interval, content = block.split('\n',2)
        start,end = map(seconds,interval.split(' --> '))
        tokens = content.split()
        weights = [max(2,len(w)) for w in tokens]
        offset = 0
        for word,weight in zip(tokens,weights):
            words.append((word,start+offset*(end-start)/sum(weights),
                          start+(offset+weight)*(end-start)/sum(weights)))
            offset += weight
    return words,meta['frames']


def readable_groups(row, next_at):
    words = list(row['words'])
    change = row.get('prop_timing')
    cut_at = {change[0]} if change and change[1]!=change[2] else set()
    if cut_at:
        reveal = next(iter(cut_at))
        if 0 < reveal-words[0][1] < .35:
            # Delay a very short lead-in rather than exposing the punch line early.
            words = [(word,max(at,reveal)) for word,at in words]
            cut_at = set()
    # Let a short last group use the following gap without crossing the next line.
    stop = min(next_at-.008, row['b']+.26)
    source_end = row['b']

    @lru_cache(None)
    def plan(i):
        if i==len(words):
            return 0, []
        at=words[i][1]
        best=None
        for j in range(i+1,min(i+10,len(words))+1):
            if any(words[k][1] in cut_at for k in range(i+1,j)):
                break
            text=' '.join(w for w,_ in words[i:j])
            if len(text)>44:
                break
            end=words[j][1] if j<len(words) else max(source_end, min(stop, at+max(.35,len(text)/24)))
            gap=end-at
            if gap<=.02:
                continue
            overflow=max(0,.35-gap)*90+max(0,len(text)/gap-24)*3
            cost, tail=plan(j)
            candidate=(overflow+cost+1+abs(len(text)-23)*.025,[(at,end,row['cast'][0],text)]+tail)
            if best is None or candidate[0]<best[0]:
                best=candidate
        if best is None:
            raise ValueError(f"Cannot form readable captions for {row['cue']}")
        return best
    return plan(0)[1]


def speech_levels(path, frames):
    with wave.open(str(path),'rb') as audio:
        if audio.getparams()[:3] != (1,2,24000):
            raise ValueError('Expected 24 kHz mono PCM for mouth envelope')
        samples=array('h')
        samples.frombytes(audio.readframes(audio.getnframes()))
    assert abs(len(samples)-frames*800)<=800
    measured=[]
    for i in range(frames):
        window=samples[i*800:(i+1)*800]
        rms=sqrt(sum(value*value for value in window)/max(1,len(window)))/32768
        measured.append(round(min(1,max(0,(rms-.018)*6.4)),3))
    return measured


def build(source, output, audio=None):
    words,total_frames=read_timing(source)
    used=0
    groups=[]
    flat=[]
    for episode in PARTS:
        script=parse(ROOT / f'{episode}.txt')
        rows=script['rows']
        assign_cue_ids(rows)
        read_plan(ROOT / episode / 'direction.csv',rows)
        for row in rows:
            tokens=row['text'].split()
            matched=words[used:used+len(tokens)]
            if tokens!=[w for w,_,_ in matched]:
                raise ValueError(f"{episode} {row['cue']}: pinned timing no longer matches text")
            used+=len(tokens)
            row.update(a=matched[0][1],b=matched[-1][2],first=row['cue'].endswith('L001'),
                       words=[(w,a) for w,a,_ in matched])
            compile_cue(episode,row)
        flat.extend(rows)
        for part in range(4):
            part_rows=[r for r in rows if (r['chapter']-1)//2==part]
            groups.append((episode,part,part_rows,script['chapters']))
    assert used==len(words) and len(flat)==291
    caps=[]
    for i,row in enumerate(flat):
        end=flat[i+1]['a'] if i+1<len(flat) else total_frames/30
        caps.extend(readable_groups(row,end))
    assert ' '.join(v[3] for v in caps)==' '.join(' '.join(row['text'].split()) for row in flat)
    assert all(.02<=b-a and b<=total_frames/30 for a,b,*_ in caps)
    assert all(prior[1]<=later[0]+.001 for prior,later in zip(caps,caps[1:]))
    output.mkdir(parents=True,exist_ok=True)
    envelope=speech_levels(audio,total_frames) if audio else [0.0]*total_frames
    cuts=[0]+[round((seg[2][0]['a']-.54)*30) for seg in groups[1:]]+[total_frames]
    parts=[]
    chapters=[]
    for i,(episode,part,rows,chapter_titles) in enumerate(groups):
        frames=cuts[i+1]-cuts[i]
        start=cuts[i]/30
        assert frames>0 and rows[-1]['b']<=cuts[i+1]/30
        for r in rows:
            if r['first']:
                chapters.append((max(0,r['a']-.54),f"{episode} {chapter_titles[r['chapter']-1]}"))
            for key in ('a','b','impact_at','bench_at','bakery_at'):
                if key in r:r[key]-=start
            if 'prop_timing' in r:r['prop_timing'][0]-=start
            r['words']=[(word,at-start) for word,at in r['words']]
        volume=[0.0]*frames
        for r in rows:
            for frame in range(max(0,round(r['a']*30)),min(frames,round(r['b']*30))):
                volume[frame]=envelope[cuts[i]+frame]
        ident=f'{episode}-{part}'
        book=dict(project={'name':episode},fps=30,frames=frames,rows=rows,captions=[],
                  shots=[dict(start=row['a']) for row in rows],volume=volume,chapters=chapter_titles)
        (output/f'{ident}.json').write_text(json.dumps(book,separators=(',',':')))
        parts.append(dict(id=ident,frames=frames))
    export_srt(caps,output/'Map-Panic-Club-EP02-EP04-PREVIEW.en.srt')
    def stamp(t):
        n=round(t*100)
        return f'{n//360000}:{n//6000%60:02}:{n//100%60:02}.{n%100:02}'
    ass=['[Script Info]','ScriptType: v4.00+','PlayResX: 1920','PlayResY: 1080','',
         '[V4+ Styles]','Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
         'Style: Talk,DejaVu Sans,76,&H00FFFFFF,&H00FFFFFF,&H00180F13,&H66000000,-1,0,0,0,100,100,0,0,1,6,3,2,80,80,85,1',
         '[Events]','Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
    for a,b,role,text in caps:
        color=STYLE['colors'][role]
        bgr=color[4:]+color[2:4]+color[:2]
        label=r'{\1c&H'+bgr+'&}'
        ass.append(f'Dialogue: 0,{stamp(a)},{stamp(b)},Talk,,0,0,0,,{label}{text}')
    (output/'dialogue.ass').write_text('\n'.join(ass)+'\n')
    (output/'chapters.txt').write_text('\n'.join(f'{int(t)//60:02}:{int(t)%60:02} {title}' for t,title in chapters)+'\n')
    stats=dict(frames=total_frames,parts=parts,captions=len(caps),
               short=sum(b-a<.3499 for a,b,*_ in caps),
               fast=sum(len(text)/(b-a)>24.01 for a,b,_,text in caps))
    assert stats['short']==stats['fast']==0, stats
    (output/'timeline.json').write_text(json.dumps(stats,indent=2))
    print({k:v for k,v in stats.items() if k!='parts'})


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path)
    parser.add_argument('output',type=Path)
    parser.add_argument('--audio',type=Path)
    args=parser.parse_args()
    build(args.source,args.output,args.audio)
