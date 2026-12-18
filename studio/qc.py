"""Validate the encoded movie without exporting stills."""
import json
import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

video=sys.argv[1]
width=int(sys.argv[2])
doc=json.loads(Path('src/studio/episode.json').read_text())
frames=sum(s['frames'] for s in doc['shots'])
duration=frames/30
def require(ok,reason):
    if not ok:
        raise SystemExit('QC FAILED '+reason)
info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',video]))
v,a=([x for x in info['streams'] if x['codec_type']==kind][0] for kind in ['video','audio'])
require(v['codec_name']=='h264' and a['codec_name']=='aac','codecs')
require((v['width'],v['height'])==(width,width*16//9),'dimensions')
require(Fraction(v['avg_frame_rate'])==30 and int(v['nb_frames'])==frames,'fps or frames')
require(abs(float(v['duration'])-duration)<.01 and abs(float(a['duration'])-duration)<.08,'duration drift')
require(abs(float(v['start_time'])-float(a['start_time']))<.04,'start drift')
result=subprocess.run(['ffmpeg','-hide_banner','-nostats','-xerror','-i',video,
 '-vf','blackdetect=d=0.03:pix_th=0.08,freezedetect=n=-57dB:d=0.9',
 '-af','silencedetect=n=-55dB:d=1,ebur128=peak=true:framelog=verbose',
 '-f','null','-'],capture_output=True,text=True)
log=result.stderr
Path('out/decode.log').write_text(log)
require(result.returncode==0,'decode error')
errors=[s for s in log.splitlines() if re.search('black_start:|freeze_start:|silence_start:',s)]
require(not errors,str(errors[:4]))
lufs=float(re.findall(r'I:\s+(-?[0-9.]+) LUFS',log)[-1])
peak=float(re.findall(r'Peak:\s+(-?[0-9.]+) dBFS',log)[-1])
require(peak<=-0.5 and -33<=lufs<=-10,'audio peak or level')
if Path('../../../voice.wav').exists():
    require(abs(lufs+14)<=1.5,'narrated loudness')
summary={'id':doc['id'],'frames':frames,'duration':duration,'width':width,'height':v['height'],
         'lufs':lufs,'peak':peak,'qc':'PASS'}
Path('out/qc.json').write_text(json.dumps(summary,indent=2))
print(json.dumps(summary))
