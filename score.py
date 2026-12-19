"""Build camera, casting, caption, pose and continuity sheets on the source clock."""
import json,re,subprocess as sp,os,sys
from bisect import bisect_right
from difflib import SequenceMatcher
from pathlib import Path
from dialogue import export_srt,read
import numpy as np
from stage import D,S,state
from scipy.signal import find_peaks
def normal(token):
    return re.sub('[^a-z0-9]','',token.lower())
def compile_score(folder,audio,fps=30):
    assert os.getenv('RUNNER_ENVIRONMENT')=='github-hosted'
    folder=Path(folder)
    load=lambda key:json.loads((folder/(key+'.json')).read_text())
    times,lines=map(load,['times','lines'])
    project=load('project') if (folder/'project.json').exists() else {'name':'Custom'}
    usa=project['name']=='USA-Day-Off'
    north=load('north') if usa else {'captions':[]}
    manual=project.get('manualDialogue') if usa else None
    fps=int(os.getenv('CB_FPS',project.get('fps',fps)))
    assert 10<=fps<=60
    words=load('words') if (folder/'words.json').exists() else []
    stream=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-select_streams','a:0','-of','json',audio]))['streams'][0]
    duration=float(stream['duration'])
    frames=round(duration*fps)
    raw=sp.check_output(['ffmpeg','-v','error','-i',audio,'-vn','-ac','1','-ar',str(fps*800),'-f','f32le','-'])
    samples=np.frombuffer(raw,dtype='<f4')
    track=np.pad(samples,(0,max(0,frames*800-len(samples))))[:frames*800].reshape(frames,800)
    spec=abs(np.fft.rfft(track*np.hanning(800),axis=1))
    energy=np.sqrt(np.sum(spec[:,6:94]**2,axis=1))
    lo,hi=np.percentile(energy,[15,96])
    level=np.convolve(np.clip((energy-lo)/max(.01,hi-lo),0,1)**.7,[.15,.7,.15],mode='same')
    chapters=[];shots=[];cast=json.loads(Path('library.json').read_text())['characters']
    for line in (folder/'shots.txt').read_text().splitlines():
        if line.startswith('#'):
            chapters.append(line[2:]);continue
        if not line.strip():continue
        mark,pair,who,v,obj=line.split()
        a,off=re.fullmatch(r'(\d+)([+\-][\d.]+)?',mark).groups()
        start=times[int(a)-1]*.001+float(off or 0)
        assert who[0] in pair and set(pair)<=cast.keys() and len(pair)==2
        shots.append(dict(id=len(shots)+1,chapter=len(chapters),start=round(start,4),speaker=who[0],mood=who[1],pair=pair,view=v,prop=obj))
    assert len(lines)==len(shots) and shots[0]['start']==0
    tokens=[normal(w) for row in lines for w in row.replace('|',' ').split()]
    alignment={}
    for a,b,n in SequenceMatcher(None,tokens,[normal(w[2]) for w in words],autojunk=False).get_matching_blocks():
        for j in range(n):alignment[a+j]=words[b+j][0]
    cursor=0
    captions=[];review=[]
    for i,(row,line) in enumerate(zip(shots,lines)):
        t=row['start'];end=shots[i+1]['start'] if i+1<len(shots) else duration
        assert t<end<=duration
        row['stop']=end
        row['state']=state(t) if usa else []
        groups=line.split('|')
        weights=np.array([sum(2+len(w)**.65 for w in g.split()) for g in groups])
        locks=project.get('phraseStarts',{}).get(str(i+1))
        fixed=manual and manual[0]<=t<manual[1]
        if locks is not None:
            assert len(locks)==len(groups)-1 and all(t<v<end for v in locks)
        edges=[t]
        for j,g in enumerate(groups):
            if j:
                nominal=t+(end-t)*sum(weights[:j])/sum(weights)
                aligned=alignment.get(cursor,-10)
                if locks is not None:
                    aligned=locks[j-1]
                elif abs(aligned-nominal)>.43:
                    aligned=nominal
                    if not fixed:review.append([i+1,g,round(nominal,3)])
                edges.append(round(max(edges[-1]+.22,min(end-.22*(len(groups)-j),aligned)),3))
            cursor+=len(g.split())
        edges.append(end)
        if not fixed:
            for a,b,g in zip(edges,edges[1:],groups):
                if manual and a<manual[0]:b=min(b,manual[0])
                if a>=b:continue
                captions.append([a,b,row['speaker'],g,int(g.isupper() or '!' in g or g in ('protection,','Texas','a vacation.'))])
        section=level[round(t*fps):round(end*fps)]
        peaks=find_peaks(section,distance=round(.64*fps),prominence=.29)[0]
        beats=[];sign=1 if row['pair'][0]==row['speaker'] else -1
        for j in peaks:
            at=round(t+j/fps,3)
            if at<t+.13 or at>end-.12:continue
            word={'!':'power','?':'hop','-':'reply','+':'bounce'}[row['mood']]
            if beats:word='nod' if len(beats)%2 else 'bounce'
            beats.append([at,word,sign]);sign*=-1
        if not beats:beats=[[round(t+min(.34,(end-t)*.47),3),'reply' if row['mood']!='!' else 'snap',sign]]
        row['motion']=beats
        name={'!':'impact','?':'push','-':'hold','+':'drift'}[row['mood']]
        if row['view']=='solo':name='track'
        if row['prop'] in ['missing','empire','planet','takeover','hour24']:name='reveal'
        if row['prop'] in ['wipe','attack','danger','siren@rifle']:name='dutch'
        row['lens']=name
        row['reaction']=row['pair'].replace(row['speaker'],'')
    captions+=north['captions']
    captions.sort()
    score=dict(project=project,fps=fps,frames=frames,duration=duration,chapters=chapters,shots=shots,captions=captions,volume=level.round(3).tolist())
    Path('score.json').write_text(json.dumps(score,ensure_ascii=False))
    read('score.json')
    export_srt(captions,'English.srt')
    Path('timing-review.json').write_text(json.dumps(dict(fallback=review,matched_tokens=len(alignment),tokens=len(tokens)),ensure_ascii=False,indent=1))
    print(len(captions),'captions',len(shots),'shots',len(alignment),'aligned tokens',len(review),'interpolations')
    return score
if __name__=='__main__':
    compile_score(sys.argv[1],sys.argv[2],int(os.getenv('CB_FPS','30')))
