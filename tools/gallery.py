from pathlib import Path
import sys
from PIL import Image,ImageDraw,ImageFont
skill=Path('.agents/skills/countryballs-shorts').resolve()
sys.path[:0]=[str(skill/'scripts'),str(skill/'assets/studio')]
import film, props, skia
out=Image.new('RGB',(1320,686),'#101d31')
d=ImageDraw.Draw(out)
def font(size):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',size)
d.text((32,20),'COUNTRYBALLS    /    EP01    •    CANADA V4',fill='#c1f4ed',font=font(24))
for i,(key,item) in enumerate(props.CATALOG.items()):
 x=24+i%5*256;y=77+i//5*297
 d.rounded_rectangle((x,y,x+244,y+280),16,fill='#243753')
 surf=skia.Surface(480,396);film.g=surf.getCanvas();film.g.clear(0xff243753);film.g.scale(2,2)
 scale,offset=item['preview']
 props.draw(key,120-(26 if key=='stick' else 0),98+offset,scale)
 pixels=surf.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)
 assert pixels[:,:,0].max()>100,key
 out.paste(Image.fromarray(pixels).convert('RGB').resize((240,198)),(x+2,y+6))
 d.text((x+122,y+221),item['name'],font=font(19),fill='white',anchor='mm')
 d.text((x+122,y+252),key,font=font(16),fill='#88deef',anchor='mm')
out.save(skill/'assets/art/EP01.png')
