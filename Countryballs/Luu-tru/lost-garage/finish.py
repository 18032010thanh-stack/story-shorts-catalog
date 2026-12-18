import os
if os.getenv('GITHUB_ACTIONS')!='true' or os.getenv('RUNNER_ENVIRONMENT')!='github-hosted':
 raise SystemExit('GitHub-hosted Actions runner required')
"""Join chapter MP4s without re-encoding. Each Short reuses its exact 40 s soundtrack."""
from timeline import *
import subprocess as sp
def run(*cmd):sp.run(cmd,check=True)
def verify(file,seconds,portrait):
 info=json.loads(sp.check_output(['ffprobe','-v','error','-of','json','-show_streams',file]))
 v,a=info['streams']
 assert v['codec_name']=='h264' and a['codec_name']=='aac'
 assert (v['width'],v['height'])==((1080,1920) if portrait else (1920,1080))
 assert int(v['nb_frames'])==F*seconds and abs(float(a['duration'])-seconds)<.05
 print(file,seconds,v['nb_frames'],flush=True)
def mux(i,tag):
 src=['-i',f'build/{i:02d}v.mp4'] if i>=0 else ['-f','concat','-safe','0','-i','build/join.txt']
 target='../video/'+tag+'.mp4';duration=40 if i>=0 else (40*len(scenes))
 run('ffmpeg','-loglevel','error','-y',*src,'-ss',str(max(0,i)*40),'-i','build/bed.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','224k','-t',str(duration),'-movflags','+faststart',target)
 verify(target,duration,i>=0)
if __name__=='__main__':
 Path('../video').mkdir(exist_ok=True)
 Path('build/join.txt').write_text(''.join(f"file '{j:02d}.mp4'\n" for j in range(len(scenes))))
 for i,tag in [(-1,config['slug'])]+shorts:mux(i,tag)
