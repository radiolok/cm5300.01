from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter
from pathlib import Path
import math
root=Path('outputs/Telegram')
A=root/'Album';E=root/'Extra'
bg='#0b1722';fg='#f2f5ef';mint='#bdf561';dim='#a1b5c6';blue='#6bccff';amber='#ffad69';panel='#162a3b'
def txt(x,y,s,size=40,color=fg,font='segoeuib',anchor='lm',maxw=1550):
 while True:
  f=ImageFont.truetype('C:/Windows/Fonts/'+font+'.ttf',size)
  if f.getlength(s)<=maxw:break
  size-=1
 d.text((x,y),s,font=f,fill=color,anchor=anchor)
def init(title,tag,num=None,accent=mint):
 global im,d
 im=Image.new('RGB',(1800,1800),bg);d=ImageDraw.Draw(im)
 d.rectangle((76,62,99,89),fill=accent)
 txt(122,73,'СМ 5300.01    /    USB-АДАПТЕР',35,dim)
 txt(1724,73,('D5     •     '+str(num).zfill(2)+' / 08') if num else 'D5    /    KiCad',34,dim,'consolab','rm')
 txt(72,171,title,79,fg,maxw=1310)
 txt(1724,176,tag,46,accent,'consolab','rm',360)
 d.line((76,1662,1724,1662),fill='#385067',width=2)
def foot(s,t):
 txt(76,1722,s,37,fg,'segoeui',maxw=1190);txt(1724,1722,t,35,dim,'consola','rm',430)
def save(name,folder=A):
 im.save(folder/(name+'.png'))
def render(side):
 init(['ИИ разводит плату','Обратная сторона'][side],['3D  /  TOP','3D  /  BACK'][side],1 if not side else 8)
 layer=Image.open('work/side%d.png'%side).convert('RGBA')
 layer=layer.crop(layer.getbbox());layer.thumbnail((1590,1360),Image.Resampling.LANCZOS)
 x=900-layer.width//2;y=944-layer.height//2
 shadow=Image.new('L',im.size);shadow.paste(layer.getchannel('A'),(x+10,y+30));im.paste('#020910',(0,0,*im.size),shadow.filter(ImageFilter.GaussianBlur(34)))
 im.paste(layer,(x,y),layer)
 foot(['Адаптер для накопителя на магнитной ленте','346 сквозных переходов  •  Ø 0,80 / 0,30 мм'][side],'100 × 100 мм  /  4 слоя')
 save(['01-Cover','08-Back'][side])
 layer.save(E/('Render-'+['Front','Back'][side]+'.png'))
titles=['Верхний слой','Земля','Питание и сигналы','Нижний слой','Шелкография сверху','Шелкография снизу','Окна маски сверху','Окна маски снизу','Паяльная паста сверху','Паяльная паста снизу','Сборка сверху','Сборка снизу','Зоны компонентов сверху','Зоны компонентов снизу','Контур платы']
tags='F.Cu In1.Cu In2.Cu B.Cu F.SilkS B.SilkS F.Mask B.Mask F.Paste B.Paste F.Fab B.Fab F.CrtYd B.CrtYd Edge.Cuts'.split()
for j,(title,tag) in enumerate(zip(titles,tags)):
 col=[amber,'#60d7b6','#f3c469',blue][j] if j<4 else '#e4ecf1'
 init(title,tag,j+3 if j<4 else None,col)
 mask=ImageOps.invert(Image.open('work/tgl-%02d.pgm'%(j+1))).crop((14,14,2016,2016))
 mask=mask.resize((1368,1368),Image.Resampling.LANCZOS)
 im.paste(col,(216,260,1584,1628),mask)
 d.rectangle((216,260,1584,1628),outline=col,width=2)
 for z in range(11):
  y=260+round(136.8*z)
  d.line((175,y,199,y),fill=dim,width=2);d.line((1601,y,1625,y),fill=dim,width=2)
  if z%2==0:txt(150,y,str(z*10),28,dim,'consola','rm')
 foot((['STM32F407VGT6, USB и обвязка','Опорная плоскость GND','Полигоны +3,3 В и VBUS, сигнальные дорожки','Сигналы и перемычки питания'][j] if j<4 else 'Вспомогательный слой KiCad'),'Вид сверху  /  мм')
 save((str(j+3).zfill(2) if j<4 else 'Layer-'+str(j+1).zfill(2))+'-'+tag,A if j<4 else E)
init('Как работает адаптер','USB  ↔  НМЛ',2)
def box(x,y,w,h,t,sub,c):
 d.rounded_rectangle((x,y,x+w,y+h),radius=26,fill=panel,outline=c,width=3)
 txt(x+w/2,y+h/2-32,t,53,c,'segoeuib','mm',w-40)
 txt(x+w/2,y+h/2+40,sub,38,fg,'segoeui','mm',w-36)
def arrow(x,y,X,Y,c,both=False):
 d.line((x,y,X,Y),fill=c,width=7)
 for a,b,u,v in [(X,Y,x,y)]+([(x,y,X,Y)] if both else []):
  q=math.atan2(v-b,u-a);d.polygon([(a,b)]+[(a+34*math.cos(q+e),b+34*math.sin(q+e)) for e in [-.48,.48]],fill=c)
box(85,300,450,190,'Компьютер','USB-хост',fg)
box(790,300,925,190,'STM32F407VGT6','Обработка данных и команд',mint)
arrow(552,406,773,406,mint,True);txt(662,351,'USB FS',36,mint,'consolab','mm')
d.line((1250,490,1250,580,310,580,310,658),fill=dim,width=5)
d.line((1250,580,1490,580,1490,658),fill=dim,width=5);d.line((900,580,900,658),fill=dim,width=5)
for x,t,sub,h,lab,c,mode in [(310,'Чтение','Входные буферы','J1  /  01РВ','8 бит + контроль',blue,-1),(900,'Запись','Логика и ключи','J2  /  02РВ','8 бит + контроль',amber,1),(1490,'Управление','Буферы и ключи','J3  /  03РВ','Команды и статус',mint,0)]:
 box(x-230,658,460,205,t,sub,c)
 txt(x,972,h,44,c,'consolab','mm');txt(x,1045,lab,37,fg,'segoeui','mm')
 if mode<0:arrow(x,1310,x,1110,c)
 else:arrow(x,1110,x,1310,c,mode==0)
d.rounded_rectangle((80,1332,1720,1588),radius=32,fill=panel)
for x in [220,415]:
 d.ellipse((x-77,1380,x+77,1534),outline=fg,width=7)
 d.ellipse((x-21,1436,x+21,1478),outline=mint,width=7)
 for i in range(3):
  a=i*math.tau/3;u=x+46*math.cos(a);v=1457+46*math.sin(a);d.ellipse((u-12,v-12,u+12,v+12),fill=dim)
d.line((220,1532,415,1532),fill=fg,width=6)
txt(568,1416,'Накопитель СМ 5300.01',64);txt(568,1502,'Магнитная лента  •  три шлейфа',43,dim,'segoeui')
foot('Стрелки показывают направление обмена с накопителем','Проект адаптера')
save('02-Architecture')
im.resize((1080,1080),Image.Resampling.LANCZOS).save(root/'Scheme.png')
init('Маркировка и монтаж','F.SilkS',7)
for i,c in [(7,'#406378'),(5,fg)]:
 mask=ImageOps.invert(Image.open(f'work/tgl-{i:02}.pgm')).crop((14,14,2016,2016)).resize((1368,1368),Image.Resampling.LANCZOS)
 im.paste(c,(216,260,1584,1628),mask)
foot('Белый — шелкография, синий — окна маски','Вид сверху')
save('07-Silkscreen')
for i in [0,1]:render(i)
sheet=Image.new('RGB',(1200,600))
for i,p in enumerate(sorted(A.glob('*.png'))):sheet.paste(Image.open(p).resize((300,300)),(300*(i%4),300*(i//4)))
sheet.save('work/tgprev.png')
