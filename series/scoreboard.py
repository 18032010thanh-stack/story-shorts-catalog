"""Score the current part from fresh v4 takes. No subtitles in the picture pass."""
from story import *
import numpy as np,soundfile as sf,subprocess as sp
assert os.environ['RUNNER_ENVIRONMENT']=='github-hosted'
ep,part=sys.argv[1:3];part=int(part)
test=os.environ.get('MODE')=='test'
data=parse(ep+'.txt')
rate=24000
rows=[];aud=[];pos=0
def silence(d):
    global pos
    n=round(d*rate);aud.append(np.zeros(n,'f'));pos+=n
for i in (part*2+1,part*2+2):
    lines=[r for r in data['rows'] if r['chapter']==i]
    folder=Path('../session')/ep
    silence(.54)
    if test:
        lines=lines[:1]
        x=np.zeros(rate,'f')
        r=lines[0]
        r.update(a=pos/rate,b=pos/rate+1,first=True,words=[[w,round(pos/rate+k/len(r['text'].split()),4)] for k,w in enumerate(r['text'].split())])
    else:
        doc=json.loads((folder/f'{i}.json').read_text())
        align=doc['alignment']
        x=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(folder/f'{i}.mp3'),'-ar','24000','-ac','1','-f','f32le','-']),dtype='<f4')
        assert np.isfinite(x).all() and np.std(x)>.0001 and len(doc['voice_segments'])==len(lines)
        x=x*min(2,.107/np.std(x))
        for j,(r,seg) in enumerate(zip(lines,doc['voice_segments'])):
            lo,hi=seg['character_start_index'],seg['character_end_index']
            raw=''.join(align['characters'][lo:hi])
            start=pos/rate+seg['start_time_seconds']
            stop=pos/rate+seg['end_time_seconds']
            assert start<stop<=pos/rate+len(x)/rate+.12 and raw.strip()==r['raw']
            clean=re.sub(r'\[[^\]]*\]',lambda m:' '*len(m[0]),raw)
            words=[[m[0],pos/rate+align['character_start_times_seconds'][lo+m.start()]] for m in re.finditer(r'\S+',clean)]
            assert ' '.join(w for w,t in words)==' '.join(r['text'].split())
            r.update(a=start,b=stop,first=j==0,words=words)
    rows.extend(lines)
    aud.append(x);pos+=len(x)
    silence(.8 if i==8 else .28)
frames=math.ceil(pos/800);v=np.pad(np.concatenate(aud),(0,frames*800-pos))
vol=np.clip(np.sqrt((v.reshape(-1,800)**2).mean(1))*6.5,0,1)
bg=np.zeros(len(v),'f');effects=np.zeros_like(bg)
def tone(buf,t,f,d,am,kind=0):
    i=max(0,round(rate*t));n=min(len(buf)-i,round(d*rate))
    if n<=0:return
    u=np.arange(n)/rate
    wave=np.sin(2*np.pi*f*u*(1+kind*u))+.27*np.sin(4*np.pi*f*u)
    buf[i:i+n]+=am*wave*np.exp(-4*u/d)*np.minimum(1,u*220)*np.minimum(1,(d-u)*120)
step={'EP02':.31,'EP03':.36,'EP04':.275}[ep]
notes={'EP02':[50,57,60,64,53,60,65,69],'EP03':[55,59,62,66,52,59,62,67],'EP04':[48,55,60,63,53,56,60,65]}[ep]
for bar,t in enumerate(np.arange(.56,len(v)/rate,step*8)):
    offset=4*(bar%2)
    if bar%6!=5:
        for beat,idx in [(0,0),(2,2),(3,1),(5,3),(6.5,2)]:
            tone(bg,t+step*beat,440*2**((notes[offset+idx]+(12 if bar%3==2 else 0)-69)/12),step*1.65,.049)
        tone(bg,t,440*2**((notes[offset]-81)/12),step*3,.063)
for r in rows:
    t=r['a'];fx=r['fx']
    if r['first']:
        for j in range(3):tone(effects,t-.42+.11*j,330*1.26**j,.22,.059)
    if fx=='zip':
        for j in range(28):tone(effects,t+j*.038,180+j*22,.045,.115)
    elif fx=='swish':
        u=np.arange(int(.48*rate))/rate
        i0=int(t*rate)
        air=np.random.default_rng(r['id']).normal(size=len(u))
        effects[i0:i0+len(u)]+=.086*np.sin(u*6.5)*np.convolve(air,np.ones(13)/13,'same')
    elif fx=='whistle':
        for offset in (0,.18):tone(effects,r['b']+.04+offset,1850,.22,.058,.06)
    elif fx=='gust':
        u=np.arange(int(.61*rate))/rate
        a0=max(0,int((t-.16)*rate))
        air=np.random.default_rng(r['id']).normal(size=len(u))
        effects[a0:a0+len(u)]+=.18*np.sin(u*5)*np.convolve(air,np.ones(31)/31,'same')
    elif fx:
        hz={'click':990,'cut':690,'gasp':220,'slam':92,'snap':1450,'rewind':1100,'splash':310,'fast':720}.get(fx,470)
        t=r['b'] if fx in ('click','cut') else t+.09
        for j in range(4 if fx in ('rewind','splash','fast') else 2):
            tone(effects,t+j*.073,hz*(1+.18*j),.32 if fx in ('gasp','slam') else .12,.119,-1.4)
fade=np.minimum(1,np.arange(len(bg))[::-1]/(rate*.4))
bg*=fade*np.repeat(1-.66*np.convolve(vol,np.ones(11)/11,'same'),800)
mix=np.tanh(np.column_stack([v+effects+bg,v+effects+np.roll(bg,260)]))
sf.write('../build/part%d.wav'%part,mix,rate,subtype='PCM_16')
book=dict(fps=30,project={'name':ep},shots=[dict(start=r['a']) for r in rows],duration=frames/30,volume=vol.round(3).tolist(),frames=frames,chapters=data['chapters'],rows=rows,captions=[])
Path('score.json').write_text(json.dumps(book))
Path('../checks/score%d.json'%part).write_text(json.dumps({k:x for k,x in book.items() if k not in ('volume','shots')}))
print(ep,part,frames,len(rows))
