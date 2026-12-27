from make5 import *
from PIL import Image,ImageOps,ImageDraw,ImageFilter
from pathlib import Path
src=Path('work/tg5.kicad_pcb').read_text(encoding='utf8')
red,green,black=[ImageOps.invert(Image.open(f'work/ov5-{i}.pgm')).crop((20,20,4020,4020)) for i in range(1,4)]
yellow=Image.new('L',red.size);d=ImageDraw.Draw(yellow)
for _,k,e in parse(src):
 if 'In' not in e.get('layer',''):continue
 a,b=[tuple(round(v*40) for v in xy(e[key])) for key in ['start','end']]
 w=round(float(e['width'])*40);d.line([a,b],fill=255,width=w)
 for x,y in [a,b]:d.ellipse((x-w//2,y-w//2,x+w//2-1,y+w//2-1),fill=255)
im=Image.new('RGB',red.size,'white')
for mask,col in [(green,'#009448'),(yellow,'#ffcb00'),(red,'#e8282b'),(black,'#000000')]:
 im.paste(col,(0,0,4000,4000),mask)
ImageDraw.Draw(im).rectangle((0,0,3999,3999),outline='black',width=6)
out=Image.new('RGB',(4160,4160),'white');out.paste(im,(80,80));out.save('outputs/CM5300-D5-All.png',dpi=(1016,1016))
out.resize((960,960),Image.Resampling.LANCZOS).save('work/show5.png')
