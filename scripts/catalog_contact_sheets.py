from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageFont
import sys, math
source=Path(sys.argv[1])
dest=Path(sys.argv[2])
count,cols,page_size,width=map(int,sys.argv[3:7])
files=sorted(source.glob("*.png"))
if len(files)!=count:
    raise SystemExit(f"Expected {count} images, got {len(files)}")
dest.mkdir(parents=True, exist_ok=True)
pad=24
head=64
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",28)
for page_no, start in enumerate(range(0,count,page_size),1):
    page=files[start:start+page_size]
    with Image.open(page[0]) as im:
        height=round(width*im.height/im.width)
    rows=math.ceil(len(page)/cols)
    sheet=Image.new("RGB",(cols*width+(cols+1)*pad,head+rows*height+(rows+1)*pad),"#e9e3d7")
    draw=ImageDraw.Draw(sheet)
    draw.text((pad,16),f"{source.name.upper()} | {start+1}-{start+len(page)} / {count}",font=font,fill="#18212c")
    for i,path in enumerate(page):
        with Image.open(path) as im:
            tile=ImageOps.contain(im.convert("RGB"),(width,height))
            sheet.paste(tile,(pad+(i%cols)*(width+pad),head+pad+(i//cols)*(height+pad)))
    sheet.save(dest/f"{source.name}-{page_no:02}.jpg",quality=95,subsampling=0)
