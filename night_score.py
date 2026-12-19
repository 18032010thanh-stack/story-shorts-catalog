"""An original instrumental sketch for the night desk. All synthesis runs on hosted Actions."""
import os,math,json,re,wave,shutil,subprocess
from pathlib import Path
assert os.getenv("RUNNER_ENVIRONMENT")=="github-hosted"
import numpy as np
out=Path("desk");out.mkdir(exist_ok=True)
shutil.copy('EP01.md',out)
rate=32000
def clean(s):return re.sub(r'\[[^]]+\]\s*','',s)
chapters=[];lines=[];cues={};t=0
for row in Path('EP01.md').read_text().splitlines():
    if row.startswith('## '):
        chapters.append([t,row[3:]])
    elif row.startswith('*'):t+=1.08
    elif re.match('^[A-Za-z ]+: ',row):
        speaker,raw=row.split(': ',1)
        words=clean(raw)
        secs=len(words.split())/2.99+.28+(.31 if '[' in raw else 0)
        lines.append(dict(scene=len(chapters),role=speaker,performance=raw,caption=words,start=round(t,3),end=round(t+secs,3)))
        t+=secs+.09
        for key in ['PACIFIC','Hold...','twice.','No.','Poland. Put','still printing','click','kitchen.','colour yellow','took ownership','Scan it.','whole address','closing every','receipt for a state']:
            if key in words:cues[key]=t
assert len(lines)==139 and len(chapters)==11
(out/'lines.json').write_text(json.dumps(dict(model_id='eleven_v4',timing='provisional',lines=lines),ensure_ascii=False,indent=1))
(out/'cues.json').write_text(json.dumps(dict(estimate_seconds=t,chapters=chapters,words=sum(len(l['caption'].split()) for l in lines),markers=cues),indent=1))
# The old track is measured only. No source samples enter the music bus.
data=subprocess.check_output(['ffmpeg','-v','error','-i','source.m4a','-ar','16000','-ac','2','-f','f32le','-'])
ref=np.frombuffer(data,'<f4').reshape(-1,2)
stats=[]
for a,b in [(0,20),(67,85),(160,165),(224,230),(298,310),(380,388),(443,452),(480,495)]:
    x=ref[a*16000:b*16000]
    def db(y):return round(10*math.log10(1e-12+float((y*y).mean())),1)
    stats.append([a,b,db(x.mean(axis=1)),db((x[:,0]-x[:,1])/2)])
Path('reference-levels.json').write_text(json.dumps({'seconds_mid_side_dBFS':stats}))
del data,ref,x
buf=np.zeros((math.ceil(t+2)*rate,2),np.float32);rng=np.random.default_rng(1341)
def sound(start,midi,dur,level,kind,pan=0):
    i=int(start*rate);n=int(rate*dur)
    if i<0 or i+n>len(buf):return
    a=np.arange(n)/rate
    theta=2*np.pi*440*2**((midi-69)/12)*a
    if kind=='pluck':y=(np.sin(theta)+.4*np.sin(theta*2.004)+.21*np.sin(theta*3))*np.exp(-a*9)
    if kind=='bass':y=(np.sin(theta)+.28*np.sin(theta*2))*np.exp(-a*5)
    if kind=='bell':y=(np.sin(theta)+.36*np.sin(theta*3.01)*np.exp(-a*6)+.18*np.sin(theta*4.15))*np.exp(-a*4.5)
    if kind=='reed':y=(np.sin(theta+.16*np.sin(31*a))+.23*np.sin(3*theta)+.09*np.sin(5*theta))*np.exp(-a*2.2)
    if kind=='tick':y=(rng.normal(size=n)*.44+np.sin(theta))*np.exp(-a*46)
    if kind=='brush':y=np.diff(rng.normal(size=n+1))*.28*np.exp(-a*21)
    if kind=='drum':y=np.sin(2*np.pi*(64*a+2.8*(1-np.exp(-a*42))))*np.exp(-a*17)
    y*=np.clip(a/(.029 if kind=='reed' else .004),0,1)*np.clip((dur-a)/.045,0,1)*level
    buf[i:i+n,0]+=y*np.sqrt(1-pan);buf[i:i+n,1]+=y*np.sqrt(1+pan)
def motif(at,count=3):
    for j,p in enumerate((74,81,77)[:count]):sound(at+j*.27,p,.81,.108,'bell',.14*(j-1))
for j,(begin,name) in enumerate(chapters):
    end=chapters[j+1][0] if j+1<len(chapters) else t
    beat=60/[88,104,112,124,132,98,116,128,145,93,106][j]
    if j==0:continue
    banks=[[(50,53,57),(43,50,58),(45,52,61),(50,53,57)],[(53,57,60),(48,52,55),(50,53,57),(46,53,62)],[(50,53,57),(49,52,57),(48,53,57),(47,50,55),(46,50,53),(43,50,58),(45,52,55),(45,52,61)]]
    bank=banks[[0,1,0,2,2,0,0,1,2,0,1][j]]
    for bar,at in enumerate(np.arange(begin+.19,end-1.25,4*beat)):
        root,third,fifth=bank[bar%len(bank)]
        def put(q,p,d,v,k,pan=0):
            when=at+beat*q
            if when+d<end-.16:sound(when,p,d,v,k,pan)
        put(0,root-12,.57,.105,'bass')
        put(2,root-5 if bar%4!=3 else root-12,.47,.081,'bass')
        for b in (1,3):
            put(b,third+12,.32,.044,'pluck',-.37)
            put(b+.02,fifth+12,.32,.038,'pluck',.32)
        if j in [3,4,7,8]:
            for b in (0,2):put(b,0,.22,.06,'drum')
            for b in (.56,1.56,2.56,3.56):put(b,0,.14,.052,'brush',.3)
        if j in (2,6,8,9):
            for b in range(4):put(b,74+5*(b%2),.11,.027,'tick',.3*(-1)**b)
        if bar%4==1:
            for k,p in enumerate([fifth+12,third+12,root+12,third+12]):
                put([0,.65,1.5,2.5][k],p,.44,.041,'reed',-.12)
        if bar%4==3:
            for k,p in enumerate([root+12,third+12,fifth+12]):put(2+k*.5,p,.35,.044,'pluck',.22)
for key in ['PACIFIC','twice.','colour yellow','took ownership','whole address','Poland. Put','Hold...']:
    idx=int((cues[key]-.16)*rate);length=int(rate*(1.24 if key!='Poland. Put' else 9))
    a=np.arange(len(buf[idx:idx+length]))/rate
    buf[idx:idx+length]*=(1-np.clip(np.minimum(a,length/rate-a)/.07,0,1))[:,None]
for i in [2,4,6,8,10]:motif(chapters[i][0]+.2)
motif(cues['Hold...']-.91,2)
motif(cues['still printing']+.02)
for delay,gain in [(.057,.13),(.113,.086),(.206,.065)]:
    lag=int(delay*rate);buf[lag:]+=gain*buf[:-lag,::-1]
def export(name,audio):
    file=name+'.wav'
    with wave.open(file,'wb') as f:
        f.setparams((2,2,rate,0,'NONE','NONE'))
        f.writeframes((np.clip(audio*2.35,-.98,.98)*32767).astype('<i2').tobytes())
    dest=out/(name+'.mp3')
    subprocess.run(['ffmpeg','-v','error','-y','-i',file,'-codec:a','libmp3lame','-b:a','192k',dest],check=True)
    subprocess.run(['ffmpeg','-v','error','-xerror','-i',dest,'-f','null','-'],check=True)
export('Night-Desk-PREVIEW',buf)
samples=[]
for i in [2,4,6,8,10]:
    start=int(chapters[i][0]*rate);chunk=buf[start:start+rate*9].copy()
    chunk[-rate:]*=np.linspace(1,0,rate)[:,None]
    samples.append(chunk)
export('Listen-first-45s',np.concatenate(samples))
