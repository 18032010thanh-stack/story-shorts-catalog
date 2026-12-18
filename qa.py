import film as m
from PIL import Image
import subprocess,sys
grid=Image.new('RGB',(4*352,6*198))
for row,i in enumerate([0,1,2,5,9,11]):
 subprocess.run([sys.executable,'atlas.py',str(i)],check=True)
 m.geo_layout.cache_clear();m.load.cache_clear()
 samples=[[(0,.51),(2,.45),(6,.6),(8,.45)],[(0,.04),(0,.1),(0,.22),(0,.45)],[(0,.5),(5,.62),(6,.6),(10,.62)],[(0,.3),(1,.5),(6,.5),(13,.52)],[(5,.05),(5,.24),(5,.61),(5,.89)],[(9,.6),(10,.52),(11,.45),(-1,.43)]][row]
 for j,(k,phase) in enumerate(samples):
  q=m.scenes[i]['shots'][k]
  im=m.render(round(q['start']+(q['stop']-q['start'])*phase),q).makeImageSnapshot().toarray(colorType=m.s.ColorType.kRGBA_8888_ColorType)
  grid.paste(Image.fromarray(im).resize((352,198)),(j*352,row*198))
grid.save('test.jpg',quality=92)
