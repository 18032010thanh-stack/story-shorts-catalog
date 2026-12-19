"""Join previews with unmodified source AAC. Decode, count and match payloads on Actions."""
import os,sys,json,subprocess as sp,hashlib,zipfile
from pathlib import Path
from dialogue import export_srt
assert os.getenv('RUNNER_ENVIRONMENT')=='github-hosted'
p=Path('review');p.mkdir(exist_ok=True)
assert hashlib.sha256(Path('source.m4a').read_bytes()).hexdigest()=='e29d257bcb7dbad24573424198ca7719294be318cdd62e19404f3fa48d2d0f2b'
book=json.loads(Path('build/score.json').read_text())
direction=json.loads(Path('direction.json').read_text())
fps=book['fps']
def packets(f):
    s=sp.check_output(['ffprobe','-v','error','-select_streams','a:0','-show_packets','-show_data_hash','sha256','-show_entries','packet=data_hash','-of','csv=p=0',str(f)]).decode()
    import re
    return re.findall('SHA256:[a-fA-F0-9]{64}',s)
audio=packets('source.m4a')
reports={}
def finish(name,source,lo=0,hi=None):
    target=p/(name+'-PREVIEW.mp4')
    args=[] if hi is None else ['-ss',str(lo),'-t',str(round(hi-lo,4))]
    sp.run(['ffmpeg','-v','error','-y',*source,*args,'-i','source.m4a','-map','0:v:0','-map','1:a:0','-c','copy','-map_metadata','-1','-movflags','+faststart',target],check=True)
    sp.run(['ffmpeg','-v','error','-xerror','-i',target,'-f','null','-'],check=True)
    v,a=json.loads(sp.check_output(['ffprobe','-v','error','-of','json','-show_streams',target]))['streams']
    dst=packets(target);assert dst
    offset=next(i for i in range(len(audio)) if audio[i]==dst[0] and audio[i:i+len(dst)]==dst)
    if hi is None:
        assert audio==dst and int(v['nb_frames'])==book['frames']
        hi=book['duration']
    assert abs(offset*1024/44100-lo)<.08
    assert v['width']*9==v['height']*16 and v['avg_frame_rate']==str(fps)+'/1'
    assert int(v['nb_frames'])==round(hi*fps)-round(lo*fps)
    assert abs(float(v['duration'])-float(a['duration']))<.055
    captions=[[max(lo,b),min(hi,e),c,g] for b,e,c,g,*_ in book['captions'] if b<hi and e>lo]
    export_srt(captions,p/(name+'.en.srt'),lo)
    reports[name]=dict(video=v['duration'],audio=a['duration'],frames=v['nb_frames'],captions=len(captions),aacPackets=len(dst),firstPacket=offset,sha256=hashlib.file_digest(target.open('rb'),'sha256').hexdigest())
    print(name,reports[name],flush=True)
if sys.argv[1]=='tests':
    for key,(lo,hi) in direction['clips'].items():
        for v in ([1,2,3] if key=='North' else [3]):
            name=key+str(v)
            finish(name,['-i','build/'+name+'.mp4'],lo,hi)
else:
    parts=['part%d'%i for i in range(6)]
    Path('build/join.txt').write_text(''.join("file '"+n+".mp4'\n" for n in parts))
    seen=set()
    for name in parts:seen.update(json.loads(Path('checks/'+name+'.json').read_text())['captions'])
    assert seen==set(range(len(book['captions'])))
    finish('USA-Day-Off',['-f','concat','-safe','0','-i','build/join.txt'])
Path('checks/'+sys.argv[1]+'-report.json').write_text(json.dumps(reports,indent=2))

