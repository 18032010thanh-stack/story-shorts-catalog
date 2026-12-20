"""Source validation and reusable dry voice clips. No TTS or network access."""
from pathlib import Path
import hashlib,json,subprocess,re,math

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def identity(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True).encode()).hexdigest()

def inputs():
    files=[Path(x) for x in ('EP01.md','desk_audio.py','original_music.py','dialogue.py','audio350.py')]
    files+=sorted(p for p in Path('voice').rglob('*') if p.suffix in ('.mp3','.json'))
    return identity({str(f):digest(f) for f in files})

def stamp(folder):
    return dict(key=inputs(),files={name:digest(folder/name) for name in ('dialogue.m4a','score.json','EP01.en.srt')})

def verify(folder):
    lock=json.loads((folder/'lock.json').read_text())
    if lock!=stamp(folder):raise ValueError('Mix or voice sources changed. Rebuild mix before preview.')
    return lock

class Bank:
    def __init__(self,base=Path('voice'),cache=Path('dry350'),rate=32000):
        self.base,self.cache,self.rate=base,cache,rate
        cache.mkdir(exist_ok=True)
        self.sources={};self.decoded={};self.ids={};self.used=[];self.hits=[]
    def source(self,p):
        if p not in self.sources:
            self.sources[p]=(json.loads(p.with_suffix('.json').read_text()),digest(p.with_suffix('.mp3')))
        return self.sources[p]
    def lookup(self,scene,index,line,role,raw):
        path=self.base/f'{scene:02}'
        j,audio=self.source(path)
        seg=j['voice_segments'][index]
        voice=seg['voice_id']
        if self.ids.setdefault(role,voice)!=voice:raise ValueError(f'Role changed on {line}')
        retake=self.base/'retakes'/f'{line:03}'
        if any(retake.with_suffix(x).exists() for x in ('.mp3','.json')):
            path=retake
            j,audio=self.source(path)
            if len(j['voice_segments'])!=1:raise ValueError('One line per retake')
            index=0
            seg=j['voice_segments'][0]
        a=j['alignment'];ci=seg['character_start_index'];ce=seg['character_end_index']
        say=''.join(a['characters'][ci:ce])
        if say.strip()!=raw.strip() or seg['dialogue_input_index']!=index or voice!=seg['voice_id']:
            raise ValueError(f'Script or voice mismatch at {line}')
        start,end=seg['start_time_seconds'],seg['end_time_seconds']
        stop=j['voice_segments'][-1]['end_time_seconds']
        if not (0<=start<end<=stop and math.isfinite(stop)):raise ValueError(line)
        key=identity(['dry350',self.rate,role,voice,raw,audio,start,end,stop])
        self.used.append(key)
        return path,seg,a,say,stop,key
    def get(self,scene,index,line,role,raw):
        import numpy as np
        path,seg,a,say,stop,key=self.lookup(scene,index,line,role,raw)
        file=self.cache/(key+'.npz')
        if file.exists():
            with np.load(file,allow_pickle=False) as saved:
                scale=float(saved['scale']);x=saved['x']
                if identity([key,scale,hashlib.sha256(x.tobytes()).hexdigest()])!=str(saved['check']):
                    raise ValueError('Bad clip checksum')
            self.hits.append(line)
        else:
            if path not in self.decoded:
                data=subprocess.check_output(['ffmpeg','-v','error','-i',str(path.with_suffix('.mp3')),
                    '-ac','1','-ar',str(self.rate),'-f','f32le','-'])
                self.decoded[path]=np.frombuffer(data,'<f4')
            v=self.decoded[path];scale=len(v)/stop
            if not abs(scale/self.rate-1)<.06 or np.std(v)<.0005:raise ValueError(path)
            lo=round(seg['start_time_seconds']*scale)
            hi=round(seg['end_time_seconds']*scale)
            x=v[lo:hi].copy()
            if len(x)<300 or not np.isfinite(x).all():raise ValueError(line)
            fade=min(len(x)//3,100)
            x[:fade]*=np.linspace(0,1,fade);x[-fade:]*=np.linspace(1,0,fade)
            check=identity([key,scale,hashlib.sha256(x.tobytes()).hexdigest()])
            np.savez(file,x=x,scale=scale,check=check)
        return x,scale,seg,a,say

def validate(root):
    bank=Bank(root/'voice')
    scene=0;line=0;index=0
    for row in (root/'EP01.md').read_text().splitlines():
        if row.startswith('## '):
            scene+=1;index=0;last=0
            expected=len(bank.source(root/'voice'/f'{scene:02}')[0]['voice_segments'])
        if re.match('^[A-Za-z ]+: ',row):
            role,raw=row.split(': ',1)
            line+=1
            original=bank.source(root/'voice'/f'{scene:02}')[0]['voice_segments'][index]
            if original['start_time_seconds']<last-.001:raise ValueError(line)
            last=original['end_time_seconds']
            _,seg,a,_,_,_=bank.lookup(scene,index,line,role,raw)
            if len(a['characters'])!=len(a['character_start_times_seconds']):raise ValueError(line)
            index+=1
            if index>expected:raise ValueError(scene)
    if (scene,line,len(bank.ids))!=(11,139,13) or sum(len(bank.source(root/'voice'/f'{i:02}')[0]['voice_segments']) for i in range(1,12))!=line:
        raise ValueError('Remap EP01 before changing its structure')
    return bank
