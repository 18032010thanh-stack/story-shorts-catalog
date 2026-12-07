import asyncio,json,subprocess,sys,unicodedata,math
from pathlib import Path
import edge_tts
base=Path(sys.argv[1]); out=base/'public/truthobjects'; out.mkdir(parents=True,exist_ok=True)
target=base/'src/videos/truthobjects'
text=Path(sys.argv[2]).read_text(encoding='utf-8').strip()
def norm(s): return ''.join(c for c in unicodedata.normalize('NFC',s).casefold() if c.isalnum())
def duration(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(p)]))
async def synth(rate):
    words=[]
    with (out/'voice.mp3').open('wb') as f:
        async for c in edge_tts.Communicate(text,'vi-VN-NamMinhNeural',rate=f'{rate:+d}%',boundary='WordBoundary').stream():
            if c['type']=='audio': f.write(c['data'])
            elif c['type']=='WordBoundary': words.append([c['text'],c['offset']/1e7,(c['offset']+c['duration'])/1e7])
    return words
async def main():
    rate=8
    for _ in range(3):
        words=await asyncio.wait_for(synth(rate),180)
        d=duration(out/'voice.mp3')
        if 6.5<=d<=9.2: break
        rate=max(-40,min(65,round((1+rate/100)*d/8.2*100-100)))
    tokens=text.split()
    assert len(tokens)==len(words) and all(norm(t)==norm(w[0]) for t,w in zip(tokens,words)), (tokens,words)
    for t,w in zip(tokens,words): w[0]=t
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',str(out/'voice.mp3'),'-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-ac','1',str(out/'voice.wav')],check=True)
    d=duration(out/'voice.wav'); frames=max(240,math.ceil((d+.5)*30)); assert frames<=300, (frames,d)
    def find(phrase):
        p=[norm(x) for x in phrase.split()]
        return next(i for i in range(len(tokens)-len(p)+1) if [norm(x) for x in tokens[i:i+len(p)]]==p)
    lie=find('Tôi chưa từng nói dối'); D=math.ceil(words[lie+4][2]*30); reaction=min(frames-15,D+24)
    j=lambda x:json.dumps(x,ensure_ascii=False)
    shots={'hook':0,'evidence':max(1,round(words[lie][1]*30)-15),'reaction':reaction}
    assert shots['evidence']<D<reaction
    timeline=f"""export const FPS=30;
export const OLD_TOTAL={frames};
export const WORDS:[string,number,number][]={j(words)};
export const WORDS_REAL=WORDS;
export const CAPS:[number,number][]={j([[i,min(i+2,len(words)-1)] for i in range(0,len(words),3)])};
export const SHOT_START:Record<string,number>={j(shots)};
export const SHOT_REAL:Record<string,number>={j({k:v/30 for k,v in shots.items()})};
export const END_REAL={frames/30};
export const VOICE_END={frames/30};
export const WARP:[number,number][]=[[0,0],[{frames/30},{frames/30}]];
export const warp=(t:number)=>t;
export const EV={j({'lie':lie,'lieEnd':lie+4,'vanish':D})};
"""
    (target/'timeline.ts').write_text(timeline,encoding='utf-8')
    (out/'timing.json').write_text(j({'words':words,'shots':shots,'frames':frames,'vanish':D,'voiceDuration':d,'rate':rate}),encoding='utf-8')
asyncio.run(main())
