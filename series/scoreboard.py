"""Score the current part from current Kokoro WAVs. No subtitles in the picture pass."""
from story import *
from camera_plan import assign_cue_ids, read_plan
from prop_timing import compile_cue
import numpy as np,soundfile as sf
assert os.environ['RUNNER_ENVIRONMENT']=='github-hosted'
ep,part=sys.argv[1:3];part=int(part)
data=parse(ep+'.txt')
assign_cue_ids(data['rows'])
read_plan(Path('../series') / ep / 'direction.csv', data['rows'])
rate=24000
rows=[];aud=[];pos=0
def silence(d):
    global pos
    n=round(d*rate);aud.append(np.zeros(n,'f'));pos+=n
manifest = json.loads(Path('../kokoro-voices.json').read_text())
voice_rows = [item for item in manifest if item['episode'] == ep]
assert len(voice_rows) == len(data['rows'])
for i in (part*2+1, part*2+2):
    lines = [r for r in data['rows'] if r['chapter'] == i]
    silence(.54)
    for j, row in enumerate(lines):
        voice = voice_rows[row['id'] - 1]
        samples, sr = sf.read(Path('..') / voice['wav'], dtype='float32')
        assert sr == rate and samples.shape == (voice['frames'],)
        samples *= min(2, .107 / max(.004, np.std(samples)))
        start = pos / rate
        aud.append(samples)
        pos += len(samples)
        end = pos / rate
        tokens = voice['text'].split()
        weights = [max(2, len(word)) + (3 if word.endswith((',', '.', '?', '!', '…')) else 0) for word in tokens]
        starts = np.cumsum([0] + weights[:-1]) / sum(weights)
        timed = [[word, start + float(at) * (end - start)] for word, at in zip(tokens, starts)]
        assert row['cue']==voice['cue']
        row.update(text=voice['text'], a=start, b=end, first=j == 0, words=timed)
        compile_cue(ep,row)
        if j+1 < len(lines):
            changed_role = row['cast'][0] != lines[j+1]['cast'][0]
            gap = .22 if changed_role else .13
            if row['text'].endswith(('?', '!', '...', '…')):
                gap += .13
            silence(gap)
    rows.extend(lines)
    silence(.8 if i == 8 else .28)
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
        t=r['prop_timing'][0]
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
        t=r['b'] if fx in ('click','cut') else r.get('impact_at',t+.09)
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
