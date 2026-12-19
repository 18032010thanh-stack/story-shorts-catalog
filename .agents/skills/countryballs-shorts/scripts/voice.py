"""Generate absent takes only. Keep the API key and output outside Git."""
import argparse,base64,hashlib,json,os,re,urllib.request
from pathlib import Path
VOICES={'N':'FGY2WhTYpPnrIDTdsKH5','C':'CwhRBWXzGAHq8TQ4Fs17','U':'TX3LPaxmHKxFdv7VOQHJ','B':'JBFqnCBsd6RMkjVDRZzb'}
def take(slug):
 if not re.fullmatch('[a-z][a-z0-9_-]{0,55}',slug):raise ValueError(slug)
 return slug
def request(url,payload):
 key=os.environ['ELEVENLABS_API_KEY'].strip()
 req=urllib.request.Request('https://api.elevenlabs.io/v1/'+url,data=json.dumps(payload).encode(),headers={'Content-Type':'application/json','xi-api-key':key})
 with urllib.request.urlopen(req,timeout=100) as r:return r.read()
def generate(config,folder):
 folder.mkdir(parents=True,exist_ok=True)
 voices=VOICES|config.get('voices',{})
 for item in config['lines']+config.get('sounds',[]):
  name=take(item['id']);p=folder/(name+'.mp3');q=folder/(name+'.json')
  speech='speaker' in item
  if speech:
   url='text-to-speech/'+voices[item['speaker']]+'/with-timestamps'
   payload=dict(text=item['text'],model_id='eleven_v3',voice_settings={'stability':item.get('stability',.5)})
  else:
   url='sound-generation';payload=dict(text=item['prompt'],duration_seconds=item['duration'],model_id='eleven_text_to_sound_v2')
  fingerprint=hashlib.sha256(json.dumps([url,payload],sort_keys=True).encode()).hexdigest()
  if p.exists() or q.exists():
   if not p.exists() or not q.exists() or json.loads(q.read_text())['fingerprint']!=fingerprint:
    raise ValueError('Changed or incomplete take. Use a new ID: '+name)
   continue
  body=request(url,payload);meta={'fingerprint':fingerprint}
  if speech:
   result=json.loads(body);body=base64.b64decode(result['audio_base64'])
   meta['alignment']=result.get('alignment') or result['normalized_alignment']
  if len(body)<500:raise ValueError(name)
  p.write_bytes(body);q.write_text(json.dumps(meta),encoding='utf8')
  print('Saved',name)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('project',type=Path);a.add_argument('private',type=Path);args=a.parse_args()
 if any((p/'.git').exists() for p in (args.private.resolve(),*args.private.resolve().parents)):raise SystemExit('Use a directory outside Git')
 generate(json.loads(args.project.read_text(encoding='utf8')),args.private)
