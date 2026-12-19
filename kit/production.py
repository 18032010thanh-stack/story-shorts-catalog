"""Lightweight checks shared by preview jobs. No API or media processing."""
import json, re, sys
from pathlib import Path

def audit(book, srt):
    fps, total = book['fps'], book['frames']
    bounds = [round(t * fps) for t, _ in book['chapters']] + [total]
    if fps <= 0 or len(bounds)<2 or bounds[0]!=0 or any(a>=b for a,b in zip(bounds,bounds[1:])):
        raise ValueError('Invalid chapter clock')
    if len(book['volume'])!=total:
        raise ValueError('Audio envelope length')
    rows = srt.strip().replace('\r','').split('\n\n')
    caps = book['captions']
    if len(rows)!=len(caps) or not caps:
        raise ValueError('Caption count')
    issues = []
    end = 0
    def stamp(t):
        h,m,s,ms = map(int,re.split('[:,]',t))
        return h*3600+m*60+s+ms/1000
    for i,(row,(a,b,role,text,*_)) in enumerate(zip(rows,caps),1):
        idx,times,*words = row.splitlines()
        x,y = map(stamp,times.split(' --> '))
        if (int(idx)!=i or ' '.join(words)!=text or not text.strip() or re.search(r'[\[\]]',text)
            or not end<=x<y<=total/fps+.00051 or max(abs(a-x),abs(b-y))>.00051):
            raise ValueError(f'Check caption {i}')
        end=y
        if y-x<.35 or len(text)/(y-x)>24:
            issues.append(dict(cue=i,time=x,seconds=round(y-x,3),role=role,text=text))
    return dict(frames=total,chapters=len(bounds)-1,cues=len(rows),review=issues)

def adjustments(path):
    if not path.exists():return {}
    obj=json.loads(path.read_text())
    if not isinstance(obj,dict):raise ValueError(path)
    for key,opts in obj.items():
        if not key.isdecimal() or not isinstance(opts,dict) or set(opts)-{'scale','tilt','hide','model'}:
            raise ValueError(f'{path} line {key}')
        from catalog import ART
        if 'model' in opts and opts['model'] not in ART:raise ValueError('Unknown prop '+str(opts['model']))
        if not (.65<=opts.get('scale',1)<=1.25 and -20<=opts.get('tilt',0)<=20 and type(opts.get('hide',False)) is bool):
            raise ValueError(f'Unsafe prop adjustment {path} line {key}')
    return obj

if __name__=='__main__':
    path=Path('timed')
    report=audit(json.loads((path/'score.json').read_text()),(path/'EP01.en.srt').read_text())
    (path/'readability.json').write_text(json.dumps(report,indent=2))
    print(report['cues'],'captions;',len(report['review']),'to review')
