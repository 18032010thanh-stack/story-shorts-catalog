"""Verify and assemble native shots and the existing audio with their existing subtitle clock."""
from fractions import Fraction
import json
from pathlib import Path
import shutil
import subprocess

from export_preview import export_preview, probe

timeline=Path('timeline')
book=json.loads((timeline/'timeline.json').read_text())
segments=[]
for entry in book['parts']:
    path=Path('segments')/(entry['id']+'.mp4')
    (video,)=probe(path)
    assert video['codec_type']=='video'
    assert (video['width'],video['height'])==(960,540)
    assert Fraction(video['avg_frame_rate'])==30
    assert int(video['nb_frames'])==entry['frames']
    segments.append(f"file '{path}'\nduration {entry['frames']/30:.9f}\n")
assert sum(entry['frames'] for entry in book['parts'])==book['frames']
Path('sequence.txt').write_text(''.join(segments))
subprocess.run(['ffmpeg','-y','-v','error','-xerror','-f','concat','-safe','0','-i','sequence.txt',
                '-i','timeline/approved-mix.m4a','-map','0:v:0','-map','1:a:0',
                '-c','copy','joined-picture.mp4'],check=True)
delivery=Path('delivery')
delivery.mkdir()
export_preview(Path('joined-picture.mp4'),delivery/'Map-Panic-Club-EP02-EP04-PREVIEW.mp4',
               960,book['frames'],True,'ass=timeline/dialogue.ass')
for name in ('Map-Panic-Club-EP02-EP04-PREVIEW.en.srt','chapters.txt'):
    shutil.copyfile(timeline/name,delivery/name)
