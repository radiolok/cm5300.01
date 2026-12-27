from PIL import Image,ImageOps
import numpy as np
from pathlib import Path
p=Path('outputs/CM5300/D5')
ims=[np.array(Image.open(f'work/cu5-{i}.png').convert('RGB')).astype(int) for i in range(1,5)]
for i,j,f in [(0,1,'Front-GND'),(3,2,'Back-Power')]:
 a,b=ims[i],ims[j];im=np.full_like(a,[16,28,40])
 im[b[:,:,1]<215]=[39,82,82]
 im[a[:,:,1]<190]=[255,190,83] if i==0 else [109,193,252]
 im[(a[:,:,1]<190)&(b[:,:,1]>230)]=[255,94,93]
 I=Image.fromarray(im.astype('uint8'));I.save(p/(f+'.png'))
 if i==0:
  for name,box in [('USB',(720,242,1130,411)),('Crystal',(397,252,649,454)),('MCU',(403,216,835,517)),('J2-overlay',(612,951,1210,1212))]:
   I.crop(box).resize(((box[2]-box[0])*2,(box[3]-box[1])*2)).save(p/(name+'.png'))
I.resize((490,490)).save('work/back5.png')
Image.open(p/'USB.png').save('work/usb5.png')
