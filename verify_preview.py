import json,subprocess as sp
from pathlib import Path
def probe(file,*opts):
    return json.loads(sp.check_output(['ffprobe','-v','error','-of','json',*opts,file]))
out = 'review/North-America-PREVIEW.mp4'
v,a = probe(out,'-show_streams')['streams']
assert v['codec_name']=='h264' and v['nb_frames']=='534' and v['avg_frame_rate']=='30/1'
assert (v['width'],v['height'])==(1280,720)
assert a['codec_name']=='aac' and abs(float(a['duration'])-17.8)<0.04
assert abs(float(a['start_time'])-float(v['start_time']))<.025
def hashes(file):
    return [p['data_hash'] for p in probe(file,'-select_streams','a:0','-show_packets','-show_data_hash','sha256','-show_entries','packet=data_hash')['packets']]
src=hashes('source.m4a')
dst=hashes(out)
start=next(i for i in range(2880,2920) if src[i:i+len(dst)]==dst)
assert abs((start-1)*1024/44100-67.4)<.05
report=dict(studio='3.1.1',frames=v['nb_frames'],video=v['duration'],audio=a['duration'],identical_audio_packets=len(dst),first_packet=start)
print(report)
Path('checks/test.json').write_text(json.dumps(report))
