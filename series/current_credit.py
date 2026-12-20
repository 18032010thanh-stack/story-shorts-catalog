"""One authorized recording batch. Never retry a paid request."""
from eleven import api,check,script,MODEL,Path,os,json,base64
def balance():
    d=api('user/subscription')
    return d['character_limit']-d['character_count']
def plan():
    rows=script('EP02')['rows']
    groups=[[r for r in rows[:64] if r['chapter']==i] for i in range(1,7)]+[[rows[98]]]
    assert [r['id'] for g in groups for r in g]==[*range(1,65),99]
    assert sum(len(r['raw']) for g in groups for r in g)==3201
    return groups
def run():
    assert os.environ['GITHUB_RUN_ATTEMPT']=='1' and os.environ['RUNNER_ENVIRONMENT']=='github-hosted'
    groups=plan()
    voices=check('EP02',batch=3201)
    initial=balance()
    assert initial==3201,'Quota changed, review before charging'
    root=Path('takes/EP02')
    root.mkdir(parents=True,exist_ok=False)
    manifest=[]
    for group in groups:
        start=group[0]['id'];end=group[-1]['id']
        prefix=root/f'L{start:03}-L{end:03}'
        inputs=[dict(text=r['raw'],voice_id=voices[r['cast'][0]]) for r in group]
        cost=sum(len(i['text']) for i in inputs)
        if balance()<cost:break
        doc=api('text-to-dialogue/with-timestamps',dict(inputs=inputs,model_id=MODEL,language_code='en'))
        data=base64.b64decode(doc.pop('audio_base64'),validate=True)
        prefix.with_suffix('.mp3').write_bytes(data)
        prefix.with_suffix('.json').write_text(json.dumps({k:doc[k] for k in ('alignment','normalized_alignment','voice_segments') if k in doc}))
        assert data and len(doc['voice_segments'])==len(group)
        for j,(seg,r) in enumerate(zip(doc['voice_segments'],group)):
            spoken=''.join(doc['alignment']['characters'][seg['character_start_index']:seg['character_end_index']])
            assert spoken.strip()==r['raw'] and seg['voice_id']==inputs[j]['voice_id'] and seg['dialogue_input_index']==j
            assert seg['end_time_seconds']>seg['start_time_seconds']>=0
            manifest.append(dict(line=r['id'],chapter=r['chapter'],role=r['cast'][0],file=prefix.name+'.mp3',index=j,model=MODEL))
        (root/'lines.json').write_text(json.dumps(manifest,indent=2))
        print('Recorded',start,end,flush=True)
    left=balance()
    print('Charged',initial-left,'remaining',left,'lines',len(manifest))
    assert len(manifest)==65
if __name__=='__main__':run()
