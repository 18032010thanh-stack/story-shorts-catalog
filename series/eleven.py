"""Public Actions only. No voice cache, retries or fallback model."""
import os, sys, json, urllib.request, urllib.error, base64
from pathlib import Path
from story import parse,CAST
MODEL='eleven_v4'
PARTS=('EP02','EP03','EP04')
roles=dict(U='Roger',C='Will',M='Callum',B='George',G='Daniel',P='Liam',F='Lily',J='Laura')
def api(path,payload=None):
    assert os.getenv('RUNNER_ENVIRONMENT')=='github-hosted'
    key=os.environ['ELEVENLABS_API_KEY'].strip()
    if not key:raise SystemExit('MISSING_SECRET: ELEVENLABS_API_KEY')
    req=urllib.request.Request('https://api.elevenlabs.io/v1/'+path,headers={'xi-api-key':key,'Content-Type':'application/json'},data=json.dumps(payload).encode() if payload else None)
    try:
        with urllib.request.urlopen(req,timeout=180) as reply:return json.load(reply)
    except urllib.error.HTTPError as ex:
        raise SystemExit(f'ElevenLabs {path} HTTP {ex.code}') from None
def script(ep):
    return parse(Path(__file__).with_name(ep+'.txt'))
def check():
    need=sum(len(r['raw']) for ep in PARTS for r in script(ep)['rows'])
    assert need==13517,'Recheck budget after script edit'
    x=api('user/subscription')
    model=next((m for m in api('models') if m['model_id']==MODEL),None)
    if not model or model['model_rates']['character_cost_multiplier']!=1:raise SystemExit('v4 unavailable or pricing changed')
    names={v['name'].split()[0]:v['voice_id'] for v in api('voices')['voices'] if v['category']=='premade'}
    if not set(roles.values())<=set(names):raise SystemExit('Approved cast unavailable')
    if x['character_limit']-x['character_count']<need:raise SystemExit('INSUFFICIENT_CREDIT: no audio requested')
    print('Approved v4 cast and capacity confirmed')
    return {k:names[v] for k,v in roles.items()}
if __name__=='__main__':
    check()
