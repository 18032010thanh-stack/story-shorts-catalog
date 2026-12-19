"""GitHub-hosted source pass. No video publishing or editing."""
import subprocess as sp,os,json,hashlib,re
from pathlib import Path
assert os.getenv("RUNNER_ENVIRONMENT")=="github-hosted"
a=Path("source.m4a")
assert hashlib.sha256(a.read_bytes()).hexdigest()=='e29d257bcb7dbad24573424198ca7719294be318cdd62e19404f3fa48d2d0f2b'
out=Path("analysis")
out.mkdir(exist_ok=True)
data=json.loads(sp.check_output("ffprobe -v error -of json -show_streams source.m4a".split()))['streams'][0]
(out/'clock.json').write_text(json.dumps({k:data[k] for k in ['duration','sample_rate','nb_frames','codec_name']}))
from faster_whisper import WhisperModel
model=WhisperModel("base.en",device="cpu",compute_type="int8",cpu_threads=3)
import numpy as np
samples=np.frombuffer(sp.check_output("ffmpeg -v error -i source.m4a -ar 16000 -ac 1 -f f32le -".split()),dtype="<f4")
result=[]
for s in model.transcribe(samples,beam_size=3,word_timestamps=True,condition_on_previous_text=False,initial_prompt="USA, Poland, Canada, Mexico, Germany, France, Texas, Alaska, Russia, North Korea, South Korea.")[0]:
    print(round(s.start,2),s.text,flush=True)
    for w in s.words:result.append([w.start,w.end,w.word.strip(),round(w.probability,3)])
(out/'words.json').write_text(json.dumps(result,ensure_ascii=False))
print(len(result))
