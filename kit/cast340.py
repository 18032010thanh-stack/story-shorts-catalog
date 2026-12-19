"""Role, resting expression, lead accent, listener gesture, listener delay in seconds."""
CAST={
 'U':('USA','smile','power','recoil',.39),
 'C':('Canada','innocent','bounce','nod',.56),
 'M':('Mexico','knowing','hop','lean',.35),
 'B':('UK','dry','nod','lean',.68),
 'F':('France','smile','snap','reply',.45),
 'G':('Germany','dry','reply','nod',.49),
 'P':('Poland','knowing','hop','snap',.32),
 'R':('Russia','stern','lean','nod',.71),
 'Y':('Belarus','nervous','reply','recoil',.52),
 'X':('China','dry','snap','lean',.59),
 'K':('North Korea','stern','slam','recoil',.31),
 'D':('South Korea','nervous','bounce','reply',.41),
 'J':('Japan','smile','reply','hop',.38)}
ROLES={v[0]:k for k,v in CAST.items()}
def performance(role,lead,face,line,start,stop,sign):
    _,_,accent,reply,lag=CAST[role]
    length=stop-start
    if not lead:
        return [(start+min(lag,length*.72),'recoil' if face=='panic' else reply,sign)]
    action=('whisper' if 'whisper' in line.lower() else 'power' if '!' in line
            else 'hop' if '?' in line else accent)
    keys=[(start+min(.27,length*.45),action,sign)]
    if length>1.6:keys.append((start+1.23,'lean' if action=='whisper' else 'reply',-sign))
    if length>2.74:keys.append((stop-.43,'nod' if action=='whisper' else 'bounce',sign))
    return keys
