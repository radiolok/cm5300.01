from pathlib import Path
src=Path('work/circuit.py').read_text(encoding='utf8')
parts={}
src=src.replace('name=\'CM5300:\'+kind;',"""parts[ref]=(ref,v,kind,fp,x,y,pins,g,up,dnp,small)
 name='CM5300:'+kind;""")
exec(src.split('assert len(bom)')[0])
import itertools
orig={n:set(p) for n,p in nodes.items()}
refs=set()
def savecsv(n,t):
 with open(D/(n+'.csv'),'w',encoding='utf-8-sig',newline='') as f:csv.writer(f,delimiter=';').writerows(t)
savecsv('Harness',cable);savecsv('BOM',[['Ref','Value','Footprint','Build']]+bom);savecsv('Nets',[['Net','Connections']]+[[n,' '.join(p)] for n,p in sorted(nodes.items())])
lib={};bom=[];sym={};nodes=collections.defaultdict(list)
sec=[('Pico','Контроллер и питание','A1   /   USB, GPIO, развязка питания'),('Read','Входы данных и статусов','J1   /   01РВ, девять дорожек и ИСВ'),('Transport','Выбор и допуск движения','J3   /   03РВ, адрес и таймер'),('Logic','Блокировки команд','U4–U6   /   направления и разрешения'),('Drive','Управление приводом','U7   /   выбор, ход, перемотка и чтение'),('Write','Расширение записи','J2   /   02РВ, регистры и строб'),('Drivers','Ключи записи','Q7–Q18   /   данные и сигналы режима')]
ids=[uid() for _ in sec]
def path(*ps):
 for p,q in zip(ps,ps[1:]):
  if p!=q:wire(*p,*q)
def dot(x,y):sch.append(f'(junction (at {pt(x,y)}) (diameter 0) (color 0 0 0 0) (uuid {uid()}))')
def rule(x,y,u,v,col='46 110 126',th=.25):
 sch.append(f'(polyline (pts (xy {pt(x,y)}) (xy {pt(u,v)})) (stroke (width {th}) (type solid) (color {col} 1)) (fill (type none)) (uuid {uid()}))')
def label(x,y,n,d=1):
 sch.append(f'(global_label "{n}" (shape passive) (at {pt(x,y)} {0 if d>0 else 180}) {fx(1.13,"left" if d>0 else "right")} (uuid {uid()}))')
def tap(x,y,n):
 dot(x,y);wire(x,y,x,y-3);label(x,y-3,n)
def loc(x,y,n):
 sch.append(f'(label "{n}" (at {pt(x,y)} 0) {fx(1.1,"left bottom")} (uuid {uid()}))')
def head(x,y,t):note(x,y,t,1.8)
def sub(x,y,*lines):
 for j,l in enumerate(lines):note(x,y+j*4.4,l,1.35)
def init(i):
 global sch,pinxy,pg,here,used,sid,sp
 sch=[];pinxy=set();pg=i;here={};used=set()
 sid=root if not i else ids[i-1];sp='/'+root+('/'+sid if i else '')
 note(15,16,'СМ 5300.01     /     '+(sec[i-1][1] if i else 'Адаптер USB для магнитной ленты'),2.9)
 note(252,16,'REV B     /     '+f'{i+1:02}    ИЗ    08',1.8)
 rule(15,22,315,22,th=.55)
def finish():
 for r in used:
  assert r not in refs;refs.add(r)
 for key,(x,y,d,n) in here.items():
  if key in manual:continue
  if not n:sch.append(f'(no_connect (at {pt(x,y)}) (uuid {uid()}))')
  else:wire(x,y,x+d*6,y);label(x+d*6,y,n,d)
 title=sec[pg-1][1] if pg else 'Обзор проекта'
 content=f'(kicad_sch (version 20231120) (generator "cm5300") (uuid {uid() if pg else root}) (paper "A3") (title_block (title "CM5300 USB  /  {title}") (rev "B") (comment 1 "Прототип • RP2040")) (lib_symbols '+'\n'.join(lib[k] for k in sorted(set(parts2[r] for r in used)))+')\n'+'\n'.join(sch)+('' if pg else '(sheet_instances (path "/" (page "1")))')+')'
 (D/((sec[pg-1][0] if pg else P)+'.kicad_sch')).write_text(content,encoding='utf8')
manual=set();parts2={}
def terminal(x,y,d,n,ref,p):
 assert (x,y) not in pinxy,(ref,p)
 pinxy.add((x,y));here[ref+'.'+str(p)]=(x,y,d,n)
def grab(k):
 manual.add(k);return here[k][:2]
def conn(k,m,via=None,n=None):
 a,b=grab(k),grab(m)
 if via is None:assert a[1]==b[1] or a[0]==b[0],(a,b,k,m);path(a,b)
 else:path(a,(via,a[1]),(via,b[1]),b)
 if n:loc(min(a[0],b[0])+2,a[1],n)
def place(r,x,y,pins=None,body=None,up=None,kind=None):
 _,v,k,fp,_,_,ps,g,u,dn,small=parts[r]
 used.add(r);parts2[r]=kind or k
 part(r,v,kind or k,fp,x,y,pins or ps,body or g,up or u,dn,small)
 sch[-1]=sch[-1].replace('path "/'+root+'"','path "'+sp+'"').replace('(size 1.3335 1.3335)','(size 1.651 1.651)').replace('(size 1.27 1.27)','(size 1.46 1.46)')
def custom(r,x,y,layout,w,h,body='',kind=None):
 ps=[]
 for p,t,_,__,n,typ in parts[r][6]:
  d,dy,*labels=layout[p];ps.append((p,labels[0] if labels else t,d*(w+3),dy,n,typ))
 place(r,x,y,ps,rec(-w,h,w,-h)+body,h+3,kind)
def header(j,x,y,order,dist=8):
 l=len(order);m={}
 for i,p in enumerate(order):
  off=(i-(l-1)/2)*dist
  n=parts[j][6][p-1][4] or 'NC'
  m[p]=(1,off,n);m[p+1]=(-1,off,'0V' if n!='NC' or (j=='J3' and p==9) else 'NC')
 custom(j,x,y,m,12,(l-1)*dist/2+4)
 X=x-22
 for p in order:
  if not here[j+'.'+str(p+1)][3]:continue
  a,b=grab(j+'.'+str(p+1));wire(X,b,a,b)
 end=[here[j+'.'+str(p+1)][1] for p in order if here[j+'.'+str(p+1)][3]]
 for b in end[1:]:dot(X,b)
 for b,c in zip(end,end[1:]):wire(X,b,X,c)
 wire(X,end[-1],X,end[-1]+6);label(X,end[-1]+6,G)
def key(i,x,y,inp=None,out=None):
 q='Q'+str(i);r='R'+str(44+2*i);rp='R'+str(45+2*i)
 place(q,x,y);place(r,x-34,y);place(rp,x-34,y+10)
 conn(r+'.2',q+'.1');a,b=grab(rp+'.2');path((a,b),(x-18,b),(x-18,y));dot(x-18,y)
 if inp:conn(inp,r+'.1')
 if out:conn(q+'.3',out)
def block(x,y,t):head(x,y,t);rule(x,y+4,x+83,y+4)
init(0)
note(15,31,'Двойной щелчок по листу открывает узел. Направление передачи указано относительно адаптера.',1.55)
for j,(f,t,descr) in enumerate(sec):
 x=17+(j%3)*103;y=49+(j//3)*54
 sch.append(f'(sheet (at {pt(x,y)}) (size {pt(89,31)}) (stroke (width 0.4) (type solid) (color 20 100 113 1)) (fill (color 237 247 249 1)) (uuid {ids[j]}) (property "Sheetname" "{j+2:02}  {t}" (at {pt(x,y-2)} 0) {fx(1.65,"left bottom")}) (property "Sheetfile" "{f}.kicad_sch" (at {pt(x,y+33)} 0) {fx(1.1,"left top")}) (instances (project "{P}" (path "/{root}" (page "{j+2}")))))')
 note(x+4,y+10,descr,1.42)
 note(x+4,y+21,['Данные → ПК  /  команды → привод','01РВ → U1, U2 → GP0…15','ВБР-0…3  /  GP28 → OK','Ход и запись только при допуске','U7 → Q1…Q5 → 03РВ и 02РВ','GP21, 22, 26, 27 → 02РВ','ШЗ-0…7, ШЗ-К, СТЗ, УСЗ, УРЗ'][j],1.3)
head(121,155,'Сборка для чтения')
sub(121,164,'Перечёркнутые детали DNP не устанавливать. JP6 разомкнут.','J1 — 01РВ, J2 — 02РВ, J3 — 03РВ. Контакты кабелей в Harness.csv.','Для чтения требуется J2.1 / УРВ. Установить ровно одну JP1…JP4.','Проверить перемычки l–n и U–W. Перед тестом снять кольцо записи.')
rule(15,198,315,198)
note(15,206,'Сигналы на разъёмах активны низким уровнем. Метки в рамке соединяют листы. Питание НМЛ отдельное.',1.45)
finish()
init(1)
block(16,31,'Модуль Pico • USB FS')
custom('A1',69,114,{p:(-1 if p<=20 else 1, (p-1 if p<=20 else 40-p)*7-66) for p in range(1,41)},18,70)
block(135,31,'Исходные состояния GPIO')
for i in range(9):place('R'+str(37+i),172,46+i*12)
block(224,31,'Развязка 3,3 В')
for i in range(10):
 place('C'+str(2+i),270,46+i*12);note(226,46+i*12,'U'+str(i+1) if i<9 else 'A1')
for side,xx,net in [(1,251,V),(2,290,G)]:
 for i in range(10):
  a,b=grab(f'C{i+2}.{side}');wire(xx,b,a,b)
  if i:wire(xx,b-12,xx,b)
  if i<9:dot(xx,b)
 wire(xx,40,xx,46);label(xx,40,net)
for i in range(9):
 a,b=grab('R'+str(37+i)+'.2');wire(a,b,196,b)
 if i:wire(196,b-12,196,b)
 if i<8:dot(196,b)
wire(196,40,196,46);label(196,40,G)
sub(137,175,'GP0…8 — данные и контроль. GP9 — строб ИСВ. GP10…15 — статусы.', 'GP16…20 — команды. GP21, GP22, GP26 — регистры записи.', 'GP27 — ИСЗ. GP28 — импульсы HEART с периодом 10 мс.', 'VBUS выведен только на опциональные подтяжки приёмников.')
sub(16,205,'На каждом корпусе 100 нФ рядом с выводами питания. Все логические ИС работают от 3,3 В.')
finish()
init(2)
head(16,30,'01РВ  /  J1');head(85,30,'Вход • 33 Ом');head(142,30,'Приёмники 3,3 В');head(224,30,'Опция • подтяжки к VBUS')
header('J1',46,84,[5,7,9,11,13,15,17,19,3,1],8)
for j in range(2):
 u='U'+str(j+1);y=48+88*j
 m={1:(-1,-36),19:(1,-36),10:(-1,36),20:(1,36)}
 for i,(l,r) in enumerate(zip([2,4,6,8,11,13,15,17],[18,16,14,12,9,7,5,3])):
  m[l]=(-1,-28+i*8);m[r]=(1,-28+i*8)
 custom(u,161,y+28,m,14,39)
 for i,p in enumerate([2,4,6,8,11,13,15,17]):
  k=j*8+i;rr='R'+str(3+k*2);yy=y+8*i
  place(rr,102,yy);place('R'+str(4+k*2),265,yy)
  conn(rr+'.2',u+'.'+str(p))
  if k<10:
   n=[5,7,9,11,13,15,17,19,3,1][k]
   a,b=grab('J1.'+str(n));xx=79-(k-8)*6 if j else a
   path((a,b),(xx,b),(xx,yy),(84,yy),grab(rr+'.1'))
   tap(84,yy,rd[k])
  note(198,yy,'GP'+str(k))
sub(17,158,'С 03РВ, J3','Шесть статусов','см. лист 04.')
sub(17,183,'Подтяжки 1 кОм — только по результатам измерений.','Проверить окно данных по ИСВ на U2.')
finish()
init(3)
head(16,31,'03РВ  /  Команды и статусы')
header('J3',49,110,list(range(1,30,2)),9)
head(102,31,'Адрес • один из четырёх')
for i in range(4):
 r='JP'+str(i+1);y=47+i*9
 ps=[(p,t,-x,dy,n,ty) for p,t,x,dy,n,ty in parts[r][6]]
 place(r,123,y,ps,kind='JP_ADDR')
 conn('J3.'+str(i*2+1),r+'.2')
 loc(83,y,'ADR'+str(i))
 grab(r+'.1');wire(128,y,145,y)
 if i:wire(145,y-9,145,y)
 if i in (1,2):dot(145,y)
 if i==3:wire(145,y,155,y);label(155,y,'SELECT')
 # JP pin 1 common, pin 2 address
head(103,91,'Ручные разрешения')
for j,(n,y) in enumerate([('ALLOW',107),('ARM',132)]):
 r='JP'+str(5+j);rr='R'+str(j+1);place(r,120,y);place(rr,161,y)
 path(grab(r+'.2'),(138,y),grab(rr+'.1'));tap(138,y,n)
sub(104,150,'JP5 — допуск управления.','JP6 — только для пробной записи.','Без перемычек ALLOW и ARM равны 0.','J3.9 (УМУ) не подключён.')
head(211,31,'Контроль активности GP28')
place('U3',257,75)
place('R36',245,109);place('R35',234,128);place('C1',277,128)
path(grab('R35.2'),(252,128),grab('C1.1'));tap(252,128,'RC')
sub(211,145,'U3A перезапускается фронтом HEART.','R35 и C1 задают интервал удержания OK.','Уточнить время на реальном экземпляре.','U3B удерживается в сбросе.')
sub(17,203,'Высокоскоростная перемотка автономна. Запрет новых команд не гарантирует остановку уже запущенного цикла.')
finish()
init(4)
for x,t in [(16,'Инверсия входов'),(119,'Взаимная блокировка'),(221,'Допуск записи')]:block(x,32,t)
for i,u in enumerate(['U4','U5','U6']):
 x=57+103*i
 ps=parts[u][6]
 m={};decor=''
 if i==0:
  for j,(aa,bb) in enumerate([(1,2),(3,4),(5,6),(9,8),(11,10),(13,12)]):
   yy=j*14-43;m[aa]=(-1,yy);m[bb]=(1,yy)
   if j<5:decor+=line((-16,-yy-7),(16,-yy-7))
 else:
  for j,(aa,bb,cc) in enumerate([(1,2,3),(4,5,6),(9,10,8),(12,13,11)]):
   yy=j*21-39;m[aa]=(-1,yy-4);m[bb]=(-1,yy+4);m[cc]=(1,yy)
   if j<3:decor+=line((-16,-yy-10),(16,-yy-10))
 m[7]=(-1,44);m[14]=(1,44)
 custom(u,x,99,m,16,50,decor)
 for j in range(6 if not i else 4):note(x-3,99+(j*14-43 if not i else j*21-39),'NOT' if not i else 'AND',1.55)
sub(16,167,'FWD и REV — запросы движения.','REW блокирует оба направления.','OFF и WOFF активны при запрете.')
sub(119,167,'RUN = OK и ALLOW.','GOF = FWD и не REV и не REW.','GOR = REV и не FWD и не REW.')
sub(221,167,'WEN = RUN и ARM и GOF.','STROBE = WEN и WSTB.','Без WEN выходы U8, U9 отключены.')
sub(16,201,'Перед установкой JP6 сбросить регистры данных. Защиту носителя проверять отдельно по СЗЗ и кольцу катушки.')
finish()
init(5)
head(16,32,'U7  /  Аппаратный допуск');head(117,32,'Цепи затворов');head(194,32,'Ключи');head(252,32,'К накопителю')
m={1:(-1,-73),19:(1,-73),10:(-1,78),20:(1,78)}
for i,(l,r) in enumerate(zip([2,4,6,8,11,13,15,17],[18,16,14,12,9,7,5,3])):
 y=[-56,-31,-6,19,44,58,64,70][i];m[l]=(-1,y);m[r]=(1,y)
custom('U7',58,120,m,15,82)
for i,(p,t) in enumerate(zip([18,16,14,12,9],['Выбор • JP1…JP4','Вперёд • J3.11','Назад • J3.13','Перемотка • J3.15','Чтение • J2.1'])):
 y=64+25*i;key(i+1,202,y)
 conn('U7.'+str(p),'R'+str(46+i*2)+'.1')
 note(252,y-3,t,1.52)
sub(111,189,'При OFF = 1 выходы U7 переходят в высокоимпедансное состояние.', 'Резисторы 10 кОм закрывают ключи. Команды на кабеле активны в L.')
finish()
init(6)
head(16,31,'Регистры  /  передать старший байт первым');head(218,31,'02РВ  /  Режим и данные')
header('J2',264,115,list(range(1,30,2)),9)
for i,u in enumerate(['U8','U9']):
 m={}
 for j,p in enumerate([14,11,12,10,13,9,8,16]):m[p]=(-1 if p!=9 else 1,j*8-28)
 for j,p in enumerate([15,1,2,3,4,5,6,7]):m[p]=(1,j*8-28 if j<5 else j*8-20)
 custom(u,57+100*i,83,m,14,40)
conn('U8.9','U9.14',108)
key(6,125,158)
sub(16,184,'U8 → ШЗ-0…7. U9 → ШЗ-К, СТЗ, УСЗ и УРЗ. Выходы на листе 08.','Сигнал ИСЗ проходит через Q6. УРВ с Q5 подключён независимо от записи.', 'Для чтения не монтировать U8, U9, Q6 и остальные перечёркнутые цепи.')
finish()
init(7)
for j in range(3):
 x=16+j*102;head(x,32,['ШЗ-0…3','ШЗ-4…7','Контроль и режим'][j])
 for i in range(4):
  k=4*j+i;y=57+i*39
  key(7+k,x+62,y)
  note(x+3,y-11,['ШЗ-'+str(k) if k<8 else ['ШЗ-К','СТЗ','УСЗ','УРЗ'][k-8]][0]+'    /    J2.'+str(13+2*k if k<8 else [11,9,3,5][k-8]),1.45)
  if i<3:rule(x,y+18,x+92,y+18,th=.16)
sub(16,201,'Расширение DNP. Перед монтажом сверить режим УСЗ / УРЗ с исполнением платы записи и заводскими перемычками.')
finish()
assert refs==set(parts)
(D/'CM5300.kicad_sym').write_text('(kicad_symbol_lib (version 20231120) (generator "cm5300")\n'+'\n'.join(v.replace('symbol "CM5300:','symbol "') for v in lib.values())+')',encoding='utf8')
