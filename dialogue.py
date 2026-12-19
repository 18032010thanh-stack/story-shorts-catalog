"""Studio 3.2.0 dialogue tools. Draw in screen space on a 1920 x 1080 canvas."""
from bisect import bisect_right
from pathlib import Path
from functools import lru_cache
from math import sin,pi
import json

STYLE = {
 'colors': {'U':'FF5347','C':'FF4D45','M':'40DE91','B':'66DDFE','F':'79D6FF','G':'FFD853',
            'P':'FF5252','R':'B5B4FF','X':'FF8954','J':'FF5149','D':'FFDD26','K':'FFD728',
            'Y':'FFDB67','A':'89E6FF','S':'FF8779','N':'BEB7FF','I':'FFAD48','V':'FFDE57','E':'FFB739','T':'68EC97','H':'FF9151'},
 'fallback':'FFF7CE','baseline':974,'size':74,'accent':82,'edge':13,
 'family':'DejaVu Sans','language':'en'
}

def read(path):
    data=json.loads(Path(path).read_text(encoding='utf-8-sig'))
    last=0
    for a,b,c,words,*more in data['captions']:
        if not (last<=a<b and c and words.strip() and '\n' not in words and len(more)<=1):
            raise ValueError((a,b,c,words))
        last=b
    return data

def shot_at(rows,t):
    # Discontinuous changes are cuts. Each segment may move or change lens.
    idx=bisect_right([row[0][0] for row in rows],t)-1
    if idx<0:raise ValueError(t)
    row=rows[idx]
    a,x,y,z=row[0]
    for b,X,Y,Z in row[1:]:
        if min(z,Z)<=0 or b<=a:raise ValueError("Check lens and time order")
        if t<b:
            u=(t-a)/(b-a)
            u=u*u*(3-2*u)
            return idx,x+(X-x)*u,y+(Y-y)*u,z+(Z-z)*u
        a,x,y=b,X,Y
    return idx,x,y,z

def export_srt(rows,out,offset=0):
    def fmt(t):
        sec,ms=divmod(round((t-offset)*1000),1000)
        return f'{sec//3600:02}:{sec//60%60:02}:{sec%60:02},{ms:03}'
    Path(out).write_text(''.join(f'{i}\n{fmt(a)} --> {fmt(b)}\n{words}\n\n'
        for i,(a,b,c,words,*_) in enumerate(rows,1)),encoding='utf-8')

@lru_cache(32)
def font(family,size):
    import skia as s
    f=s.Typeface.MakeFromName(family,s.FontStyle.Bold())
    if f is None:raise RuntimeError("Install fonts-dejavu-core")
    ft=s.Font(f,float(size))
    ft.setSubpixel(True)
    return ft

class Captions:
    def __init__(self,track,style=None):
        self.rows=track['captions']
        self.starts=[r[0] for r in self.rows]
        self.style={**STYLE,**(style or {}),**track.get('style',{})}
        self.seen=set()

    def draw(self,g,t):
        import skia as s
        i=bisect_right(self.starts,t+1e-8)-1
        if i<0 or t+1e-8>=self.rows[i][1]:return
        a,b,who,words,*opts=self.rows[i]
        accent=bool(opts and opts[0])
        style=self.style
        ft=font(style['family'],style['accent' if accent else 'size'])
        ink=int('ff'+style['colors'].get(who,style['fallback']),16)
        w=ft.measureText(words)
        if w>1560:raise ValueError("Split the caption: "+words)
        # Brief accent on the word itself. Never change camera magnification.
        pop=1+(.055 if accent else .018)*sin(pi*min(1,max(0,(t-a)/.145)))
        g.save()
        jolt=accent and ('!' in words or '?' in words)
        age=t-a
        g.translate(960+(5*sin(65*age)*(1-min(1,age/.22)) if jolt else 0),style['baseline']-8*min(1,age/.09))
        g.scale(1.055*pop,pop*(1+.095*sin(pi*min(1,age/.2)) if jolt else 1))
        for color,stroke,dy in [(0x880b0a18,style['edge']+3,5),
                               (0xff130f18,style['edge'],0),(ink,1.5,0)]:
            paint=s.Paint(AntiAlias=True,Color=color)
            paint.setStrokeJoin(s.Paint.kRound_Join)
            paint.setStyle(s.Paint.kStrokeAndFill_Style)
            paint.setStrokeWidth(stroke)
            g.drawString(words,-w/2,dy,ft,paint)
        g.restore()
        self.seen.add(i)

@lru_cache(1)
def load_track():
    src=Path(__file__).with_name('captions.json')
    if not src.exists():return None
    lib=json.loads(src.with_name('library.json').read_text())
    return Captions(read(src),lib['dialogue'])


