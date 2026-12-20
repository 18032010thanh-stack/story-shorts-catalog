"""Assemble one complete picture and mix, then apply the dialogue track."""
import os,sys,subprocess as sp,json,wave,math,re
from pathlib import Path
from dialogue import STYLE,export_srt
PARTS = ('EP02', 'EP03', 'EP04')
assert os.environ['RUNNER_ENVIRONMENT']=='github-hosted'
out=Path('delivery');out.mkdir(exist_ok=True)
videos=[];lines=[];total=0;chapters=[]
with wave.open('mix.wav','wb') as mix:
    mix.setparams((2,2,24000,0,'NONE','not compressed'))
    for ep in PARTS:
        for i in range(4):
            root=Path('sequences')/ep
            book=json.loads((root/f'score{i}.json').read_text())
            frames=book['frames']
            assert book['project']['name']==ep and not book['captions']
            for row in book['rows']:
                if row['first']:chapters.append([total/30+row['a']-.54,book['chapters'][row['chapter']-1]])
                lines.append((total/30,row))
            with wave.open(str(root/f'part{i}.wav'),'rb') as seg:
                assert seg.getparams()[:4]==(2,2,24000,frames*800)
                mix.writeframes(seg.readframes(seg.getnframes()))
            videos.append(f"file '{root}/part{i}.mp4'\nduration {frames/30:.9f}\n")
            total+=frames
assert len(chapters) == 24 and len(lines) == 291
voice_rows = json.loads(Path('kokoro-voices.json').read_text())
assert [(r['cue'], r['text']) for _, r in lines] == [(v['cue'], v['text']) for v in voice_rows]
assert all(abs((r['b'] - r['a']) * 24000 - v['frames']) < .1 for (_, r), v in zip(lines, voice_rows))
if total<480*30:raise ValueError('Film shorter than eight minutes')
Path('playlist.txt').write_text(''.join(videos))
def ff(*args):
    sp.run(['ffmpeg','-y','-v','error','-xerror',*args],check=True)
ff('-f','concat','-safe','0','-i','playlist.txt','-i','mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af',
   f'apad=pad_dur=0.5,loudnorm=I=-16:TP=-1.6:LRA=9,aresample=48000,atrim=end_sample={total*1600},asetpts=N/SR/TB',
   '-ar','48000','-c:a','aac','-b:a','192k','clean.mp4')
# The picture is locked. Build both caption formats from the same v4 timestamps.
caps=[]
for i,(offset,r) in enumerate(lines):
    stop=offset+r['b']
    if i+1<len(lines):stop=min(stop,lines[i+1][0]+lines[i+1][1]['a'])
    groups=[]
    for w,t in r['words']:
        if not groups or len(groups[-1][1]+' '+w)>21 or len(groups[-1][1].split())>=4 or groups[-1][1][-1] in '.?!':
            groups.append([offset+t,w])
        else:groups[-1][1]+=' '+w
    for j in range(len(groups)-1,0,-1):
        end=groups[j+1][0] if j+1<len(groups) else stop
        if end-groups[j][0]<.23 or groups[j][0]-groups[j-1][0]<.2:
            groups[j-1][1]+=' '+groups.pop(j)[1]
    for j,(at,words) in enumerate(groups):
        end=groups[j+1][0] if j+1<len(groups) else stop
        assert 0<=at<end<=total/30 and '[' not in words and ']' not in words
        caps.append([at,end,r['cast'][0],words])
assert all(a[1]<=b[0]+.001 for a,b in zip(caps,caps[1:]))
assert ' '.join(c[3] for c in caps)==' '.join(' '.join(r['text'].split()) for _,r in lines)
export_srt(caps,out/'EP02.en.srt')
ass=['[Script Info]','ScriptType: v4.00+','PlayResX: 1920','PlayResY: 1080','ScaledBorderAndShadow: yes',
     '[V4+ Styles]','Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
     'Style: Talk,DejaVu Sans,82,&H00FFFFFF,&H00FFFFFF,&H00180F13,&H66000000,-1,0,0,0,104,100,0,0,1,6,4,2,80,80,85,1',
     '[Events]','Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
def stamp(t):
    cs=round(t*100)
    return f'{cs//360000}:{cs//6000%60:02}:{cs//100%60:02}.{cs%100:02}'
for a,b,c,words in caps:
    color=STYLE['colors'][c];bgr=color[4:]+color[2:4]+color[:2]
    effect=r'{\1c&H'+bgr+r'&\fscx110\fscy106\t(0,125,\fscx104\fscy100)}'
    ass.append(f'Dialogue: 0,{stamp(a)},{stamp(b)},Talk,,0,0,0,,{effect}{words}')
Path('dialogue.ass').write_text('\n'.join(ass)+'\n')
dest=out/'Map-Panic-Club-Kokoro-PREVIEW.mp4'
ff('-i','clean.mp4','-vf','ass=dialogue.ass','-c:v','libx264','-preset','veryfast','-crf','17','-c:a','copy','-movflags','+faststart',dest)
v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',dest]))['streams']
assert int(v['nb_frames'])==total and abs(float(a['duration'])-total/30)<.04 and abs(float(v['duration'])-total/30)<.04
ff('-i',dest,'-f','null','-')
print('OK',total,'frames',len(lines),'cues',len(caps),'captions',round(total/30,2),'seconds')
(out/'chapters.txt').write_text('\n'.join(f'{int(max(0,t))//60:02}:{int(max(0,t))%60:02} {title}' for t,title in chapters)+'\n')
