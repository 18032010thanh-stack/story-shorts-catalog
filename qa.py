import film as m
from PIL import Image
import subprocess,sys
grid=Image.new('RGB',(4*352,len(m.scenes)*198))
for i,sc in enumerate(m.scenes):
 subprocess.run([sys.executable,'atlas.py',str(i)],check=True)
 m.geo_layout.cache_clear();m.load.cache_clear()
 for j,f in enumerate([1,7,14,23]):
  q=sc['shots'][int(j==3)]
  im=m.render(q['start']+f,q).makeImageSnapshot().toarray(colorType=m.s.ColorType.kRGBA_8888_ColorType)
  grid.paste(Image.fromarray(im).resize((352,198)),(j*352,i*198))
grid.save('test.jpg',quality=92)
