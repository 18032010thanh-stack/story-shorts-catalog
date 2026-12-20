"""Editorial suggestions only. Do not apply edits automatically."""
from cast340 import CAST
from director340 import coalesce

def suggestions(shots,notes,fps=30):
    index={s['line']:s for s in coalesce(shots)}
    result=[]
    for note in notes:
        if note['rule'] not in ('static_pose','missing_reaction'):continue
        cue=note['line'];role=note['subject'];row=index[cue]
        lead=role==row['lead']
        name,_,accent,reply,lag=CAST[role]
        choices=['reply','lean'] if lead else ['nod','lean']
        if role in 'MKP' and lead:choices=['snap','hop']
        if not lead and reply=='nod':choices=['lean','reply']
        at=row['at'];duration=row['frames']/fps
        peak=at+min(duration*.72,max(.24,duration*.57 if lead else lag))
        result.append(dict(cue=cue,role=name,reason=note['rule'],absolute_peak=round(peak,3),
            primary=choices[0],alternative=choices[1],direction='toward listener or prop' if lead else 'toward speaker',
            check='Check visibility and comic pause before applying'))
    return result
