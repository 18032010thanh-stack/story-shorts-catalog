"""Temporary readings, cue clock, score and effects for editorial review only."""
from story import *
import numpy as np, soundfile as sf
import subprocess as sp
assert os.getenv('RUNNER_ENVIRONMENT')=='github-hosted'
ep,part=sys.argv[1:3];part=int(part)
data=parse(ep+'.txt')
rows=[r for r in data['rows'] if (r['chapter']-1)//2==part]
rate=24000
from kokoro_onnx import Kokoro
synth=Kokoro('../kokoro-v1.0.int8.onnx','../voices-v1.0.bin')
def read(r):
    who=r['cast'][0];speaker=VOICES[who]
    speed=.94 if who in 'GBC' else 1
    if r['fx']=='fast':speed=1.29
    if 'whisper' in r['raw']:speed=.88
    x,sr=synth.create(r['text'],voice=speaker,speed=speed,lang='en-gb' if speaker[0]=='b' else 'en-us')
    assert sr==rate and np.isfinite(x).all() and np.max(np.abs(x))>.01
    idx=np.where(abs(x)>.012)[0]
    x=x[max(0,idx[0]-1200):idx[-1]+2800].astype('f')
    n=min(180,len(x)//3)
    x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
    gain=.072 if 'whisper' in r['raw'] else .126 if 'shout' in r['raw'] else .10
    return x*min(3,gain/max(.004,np.std(x)))
def groups(r):
    # Keep short questions together and delay the London reveal until its word.
    directed={'What does it look like?':['What does it look like?'],
              'Done. Hey, why did it suggest London?':['Done. Hey,','why did it suggest','London?']}
    if r['text'] in directed:
        chunks=directed[r['text']]
        assert ' '.join(chunks)==r['text']
        return chunks
    words=r['text'].split();out=[]
    for w in words:
        if not out or len(out[-1].split())>=4 or len(out[-1]+' '+w)>21 or out[-1][-1] in '?!.,':out.append(w)
        else:out[-1]+=' '+w
    if len(out)>1 and len(out[-1])<=4 and len(out[-2]+' '+out[-1])<=23:
        out[-2:]=[' '.join(out[-2:])]
    return out
caps=[];aud=[];pos=0
def pause(d):
    global pos
    aud.append(np.zeros(round(rate*d),'f'));pos+=len(aud[-1])
for r in rows:
    first=r==rows[0] or rows[rows.index(r)-1]['chapter']!=r['chapter']
    r['first']=first
    pause(.55 if first else .16)
    x=read(r);r['a']=a=pos/rate;aud.append(x);pos+=len(x);r['b']=b=pos/rate
    phrases=groups(r)
    weights=np.array([max(6,len(g)**.82)+2*g.count(',') for g in phrases])
    edges=a+np.cumsum([0,*weights])/sum(weights)*(b-a+.085)
    for j,g in enumerate(phrases):caps.append([float(edges[j]),float(edges[j+1]),r['cast'][0],g,int('!' in g or g.isupper())])
    pause(.44 if r['fx'] or r['text'].endswith(('?','!','...')) else .21)
pause(1.2 if part==3 else .33)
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
book=dict(fps=30,project={'name':ep},shots=[dict(start=r['a']) for r in rows],duration=frames/30,volume=vol.round(3).tolist(),frames=frames,chapters=data['chapters'],rows=rows,captions=caps)
Path('score.json').write_text(json.dumps(book))
Path('../checks/score%d.json'%part).write_text(json.dumps({k:x for k,x in book.items() if k not in ('volume','shots')}))
print(ep,part,frames,len(rows),len(caps))
