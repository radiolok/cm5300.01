exec(open('work/combi5.py',encoding='utf8').read().split('im=Image.new')[0])
from PIL import ImageChops
tg=open('work/tg.py',encoding='utf8').read()
exec(tg.split('for j,(title')[0])
for j in range(4):
 c=['#ff7167','#72c7f5','#ffdc36','#52e899'][j]
 init(titles[j],tags[j],j+3,c)
 mask=ImageOps.invert(Image.open('work/tgl-%02d.pgm'%(j+1))).crop((15,15,2015,2015)).resize((1368,1368),Image.Resampling.LANCZOS)
 col=c if j!=2 else '#637c93'
 im.paste(col,(216,260,1584,1628),mask)
 if j==2:
  Y=ImageChops.multiply(mask,yellow.resize(mask.size,Image.Resampling.LANCZOS))
  im.paste(c,(216,260,1584,1628),Y)
 d.rectangle((216,260,1584,1628),outline=col,width=2)
 for z in range(11):
  y=260+round(136.8*z)
  d.line((175,y,199,y),fill=dim,width=2);d.line((1601,y,1625,y),fill=dim,width=2)
  if z%2==0:txt(150,y,str(z*10),28,dim,'consola','rm')
 if j==2:
  for x,t,k in [(76,'Питание +3,3 В и VBUS',col),(685,'Сигналы',c)]:
   d.rectangle((x,1706,x+32,1738),fill=k);txt(x+55,1722,t,39,fg,'segoeui')
  txt(1724,1722,'Вид сверху  /  мм',35,dim,'consola','rm')
 else:foot(['Компоненты и сигнальные дорожки','Опорная плоскость GND','','Сигналы и перемычки питания'][j],'Вид сверху  /  мм')
 save('0'+str(j+3)+'-'+tags[j])
exec('sheet='+tg.split('sheet=')[1])
exec(open('work/tgpack.py',encoding='utf8').read())
