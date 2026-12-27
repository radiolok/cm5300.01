from diags import *
from PIL import Image
b=Image.new('RGB',(1260,1000),'white')
for j,f in enumerate(sorted(w.glob('*.png'))):
 i=Image.open(f).convert('RGBA');i.thumbnail((620,196));b.paste(i,(630*(j%2),200*(j//2)),i)
b.save('work/mw.jpg',quality=93)
