"""Public Actions only. No voice cache, retries or fallback model."""
import os, sys, json, urllib.request, urllib.error, base64
from pathlib import Path
from story import parse,VOICES as roles
import hashlib
MODEL='eleven_v4'
PARTS=('EP02','EP03','EP04')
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
def check(ep=None, *, batch=None):
    root=Path(__file__).parent
    digest=hashlib.sha256(b''.join((root/(code+'.txt')).read_bytes() for code in PARTS)).hexdigest()
    assert digest=='bd9f2dbea160a732aadaf027a7c16af49c131e5405435533c6ce07670bd13405'

    need=sum(len(r['raw']) for ep in PARTS for r in script(ep)['rows'])
    assert need==13517,'Recheck budget after script edit'
    if ep:need=sum(len(r['raw']) for part in PARTS[PARTS.index(ep):] for r in script(part)['rows'])
    if batch is not None:
        assert batch in (3201,641) and ep=="EP02"
        need=batch
    x=api('user/subscription')
    model=next((m for m in api('models') if m['model_id']==MODEL),None)
    if not model or model['model_rates']['character_cost_multiplier']!=1:raise SystemExit('v4 unavailable or pricing changed')
    names={v['name'].split()[0]:v['voice_id'] for v in api('voices')['voices'] if v['category']=='premade'}
    if not set(roles.values())<=set(names):raise SystemExit('Approved cast unavailable')
    if x['character_limit']-x['character_count']<need:raise SystemExit('INSUFFICIENT_CREDIT: no audio requested')
    print('Approved v4 cast and capacity confirmed')
    return {k:names[v] for k,v in roles.items()}
def record(ep):
    assert ep in PARTS and os.getenv('GITHUB_RUN_ATTEMPT')=='1' and os.getenv('MODE')=='preview'
    voices=check(ep)
    folder=Path('session')/ep
    folder.mkdir(parents=True,exist_ok=False)
    lines=script(ep)['rows']
    for i in range(1,9):
        rows=[r for r in lines if r['chapter']==i]
        inputs=[dict(text=r['raw'],voice_id=voices[r['cast'][0]]) for r in rows]
        doc=api('text-to-dialogue/with-timestamps',dict(inputs=inputs,model_id=MODEL,language_code='en'))
        data=base64.b64decode(doc.pop('audio_base64'),validate=True)
        assert data and len(doc['voice_segments'])==len(inputs)
        for j,(item,seg) in enumerate(zip(inputs,doc['voice_segments'])):
            assert seg['voice_id']==item['voice_id'] and seg['dialogue_input_index']==j
            spoken=''.join(doc['alignment']['characters'][seg['character_start_index']:seg['character_end_index']])
            assert item['text']==spoken.strip()
        (folder/f'{i}.mp3').write_bytes(data)
        (folder/f'{i}.json').write_text(json.dumps(doc))
        print(ep,i,'v4 OK',flush=True)
if __name__=='__main__':
    if len(sys.argv)==1:check()
    else:record(sys.argv[1])
