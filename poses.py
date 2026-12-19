from pathlib import Path
import subprocess
pairs=['DK','XK','PY','UC','PR','XJ','CM','PD','GF']
Path('story.txt').write_text(''.join(f'# Home | Map rehearsal | {pair}\n2 {pair[0]}! pair radar Look\n2 {pair[1]}? pair world What\n' for pair in pairs))
import film as m
from PIL import Image
sheet=Image.new('RGB',(4*320,len(pairs)*180))
for i,pair in enumerate(pairs):
 subprocess.run(['python','atlas.py',str(i)],check=True)
 m.geo_layout.cache_clear();m.load.cache_clear()
 for j,dt in enumerate([1,7,14,23]):
  q=m.scenes[i]['shots'][i%2]
  img=m.render(q['start']+dt,q).makeImageSnapshot()
  sheet.paste(Image.fromarray(img.toarray(colorType=m.s.ColorType.kRGBA_8888_ColorType)).resize((320,180)),(j*320,i*180))
sheet.save('poses.jpg',quality=91)
