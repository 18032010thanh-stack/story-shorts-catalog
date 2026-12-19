from pathlib import Path
import numpy as np, math, json, re, os, subprocess as sp
assert os.getenv('RUNNER_ENVIRONMENT')=='github-hosted'
from dialogue import export_srt
rate=32000
out=Path('timed');out.mkdir(exist_ok=True)
names=dict(zip('USA Canada Mexico UK Germany Poland France Russia Belarus China Japan South_Korea North_Korea'.split(),'UCMBGPFRYXJDK'))
script=[];chapters=[];lines=[];captions=[];cues={};clock=0;clips=[]
for s in Path('EP01.md').read_text().splitlines():
    if s.startswith('## '):script.append([s[3:],[]])
    if re.match('^[A-Za-z ]+: ',s):
        speaker,raw=s.split(': ',1)
        script[-1][1].append((names[speaker.replace(' ','_')],raw))
def silence(seconds):
    global clock
    clips.append(np.zeros(round(seconds*rate),np.float32));clock+=len(clips[-1])
for scene,(title,parts) in enumerate(script,1):
    chapters.append([clock/rate,title]);silence(.9 if scene==1 else .48)
    j=json.load(open('voice/%02d.json'%scene))
    a=j['alignment'];segments=j['voice_segments']
    assert len(segments)==len(parts)
    v=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i','voice/%02d.mp3'%scene,'-ac','1','-ar',str(rate),'-f','f32le','-']),'<f4')
    assert np.std(v)>.0005,scene
    scale=len(v)/segments[-1]['end_time_seconds']
    assert abs(scale/rate-1)<.06
    for (c,raw),seg in zip(parts,segments):
        n=len(lines)+1
        start=seg['start_time_seconds'];lo=round(start*scale);hi=round(seg['end_time_seconds']*scale)
        ci=seg['character_start_index'];ce=seg['character_end_index']
        text=''.join(a['characters'][ci:ce])
        assert text.strip()==raw.strip(),(n,text,raw)
        clean=re.sub(r'\[[^]]+\]',lambda m:' '*len(m[0]),text)
        # Add intentional reaction holds only at sentence boundaries.
        x=v[lo:hi].copy();fade=min(len(x)//3,100)
        x[:fade]*=np.linspace(0,1,fade);x[-fade:]*=np.linspace(1,0,fade)
        t0=clock/rate;clips.append(x);clock+=len(x);t1=clock/rate
        lines.append([n,scene,c,t0,t1,raw])
        groups=[]
        for m in re.finditer(r'\S+',clean):
            word=m[0];at=t0+(a['character_start_times_seconds'][ci+m.start()]-start)*scale/rate
            if not groups or len(groups[-1][1]+' '+word)>19 or len(groups[-1][1].split())>=3 or groups[-1][1][-1] in '.?!,' or word=='PACIFIC!':
                groups.append([max(t0,at),word])
            else:groups[-1][1]+=' '+word
        groups[0][0]=t0
        for i,(ts,g) in enumerate(groups):
            stop=groups[i+1][0] if i+1<len(groups) else t1
            if ts>=stop-.068:ts=stop-.075
            if captions and captions[-1][1]>ts:captions[-1][1]=ts
            captions.append([ts,stop,c,g,int(g.isupper() or g.endswith(('!','?')))])
        for key in ['PACIFIC','Hold...','twice.','No.','Poland. Put','still printing','click','kitchen.','colour yellow','took ownership','Scan it.','whole address','closing every','receipt for a state']:
            if key in clean:cues[key]=t1
        silence({6:1.3,29:.65,45:1.2,60:1.06,68:1.15,83:1,87:.85,96:1.16,108:1.05,124:1.15,130:2.1,137:.9,138:.93,139:1.45}.get(n,.10))
assert len(lines)==139 and all(b-a>.033 for a,b,*_ in captions)
silence(.5)
frames=math.ceil(clock/rate*30);t=frames/30
voice=np.pad(np.concatenate(clips),(0,round(t*rate)-clock))
voice*=.105/max(.001,np.std(voice))
# Compose to the actual dialogue, never import the reference track.
exec(Path('original_music.py').read_text())
def end(n):return lines[n-1][4]
for n in [29,45,68,96,108,130,138]:
    sound(end(n)+.13,87,.19,.14,'bell',-.1)
    if n in (45,68,96,108):sound(end(n)+.25,20,.45,.18,'drum')
for n in [6,29,83,117,133]:
    for j in range(12):sound(end(n)-.33+.044*j,78+j%2,.056,.05,'tick')
for j in range(3):sound(end(130)+.29+j*.55,76-j*3,.37,.13,'bell')
vol=np.sqrt(np.mean(np.pad(voice,(0,(-len(voice))%320)).reshape(-1,320)**2,axis=1))
duck=np.interp(np.arange(len(voice))/320,np.arange(len(vol)),np.clip(np.convolve(vol,np.ones(19)/19,mode='same')*17,0,1)).astype('f')
mix=np.tanh(voice[:,None]+buf[:len(voice)]*(.64-.31*duck[:,None]))
sp.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(rate),'-ac','2','-i','-','-af','loudnorm=I=-16:TP=-1.5:LRA=9','-ar','48000','-c:a','aac','-b:a','192k',out/'dialogue.m4a'],input=mix.astype('<f4').tobytes(),check=True)
volume=np.interp(np.arange(frames)*100/30,np.arange(len(vol)),np.clip(vol*6,0,1))
book=dict(project={'name':'NightDesk'},fps=30,duration=t,frames=frames,chapters=chapters,shots=[dict(start=r[3]) for r in lines],captions=captions,lines=lines,volume=volume.round(3).tolist())
(out/'score.json').write_text(json.dumps(book,ensure_ascii=False))
export_srt(captions,out/'EP01.en.srt')
print(frames,t,len(captions),chapters)
