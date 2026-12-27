from r import *
for p in [25,26,27]:
 t=draw(7,p,2350);t.crop((760,390,1270,2010 if p<27 else 850)).save('work/p%d.jpg'%p)
t=draw(11,1,4000).rotate(90,expand=True);t.crop((630,0,3900,600)).resize((1635,300)).save('work/top.jpg')
