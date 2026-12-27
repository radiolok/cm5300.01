from pathlib import Path
src=Path('work/circuit.py').read_text(encoding='utf8')
parts={}
src=src.replace('name=\'CM5300:\'+kind;',"""parts[ref]=(ref,v,kind,fp,x,y,pins,g,up,dnp,small)
 name='CM5300:'+kind;""")
src=src.replace("outputs/CM5300/KiCad","outputs/CM5300/KiCad").replace(r'(\d+)',r'([0-9SH]+)')
exec(src.split('assert len(bom)')[0])
exec(Path('work/fparts.py').read_text(encoding='utf8'))
import itertools
orig={n:set(p) for n,p in nodes.items()}
refs=set()
def savecsv(n,t):
 with open(D/(n+'.csv'),'w',encoding='utf-8-sig',newline='') as f:csv.writer(f,delimiter=';').writerows(t)
savecsv('Harness',cable);savecsv('BOM',[['Ref','Value','Footprint','Build']]+bom);savecsv('Nets',[['Net','Connections']]+[[n,' '.join(p)] for n,p in sorted(nodes.items())])
lib={};bom=[];sym={};nodes=collections.defaultdict(list)
sec=[('MCU','STM32F407VGT6','U12   /   LQFP100, тактирование и SWD'),('Read','Входы данных и статусов','J1   /   01РВ, девять дорожек и ИСВ'),('Transport','Выбор и допуск движения','J3   /   03РВ, адрес и таймер'),('Logic','Блокировки команд','U4–U6   /   направления и разрешения'),('Drive','Управление приводом','U7   /   выбор, ход, перемотка и чтение'),('Write','Параллельная запись','J2   /   02РВ, буферы и строб'),('Drivers','Ключи записи','Q7–Q18   /   данные и сигналы режима')]
sec.extend([('Supply','USB и питание','USB-B, защита, 3,3 В и VCAP'),('Permit','Условия записи','U10, U11   /   статусы и WRITE ARM')])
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
 note(252,16,'REV C     /     '+f'{i+1:02}    ИЗ    10',1.8)
 rule(15,22,315,22,th=.55)
def finish():
 for r in used:
  assert r not in refs;refs.add(r)
 for key,(x,y,d,n) in here.items():
  if key in manual:continue
  if not n:sch.append(f'(no_connect (at {pt(x,y)}) (uuid {uid()}))')
  else:wire(x,y,x+d*6,y);label(x+d*6,y,n,d)
 title=sec[pg-1][1] if pg else 'Обзор проекта'
 content=f'(kicad_sch (version 20231120) (generator "cm5300") (uuid {uid() if pg else root}) (paper "A3") (title_block (title "CM5300 USB  /  {title}") (rev "C") (comment 1 "Прототип • STM32F407VGT6")) (lib_symbols '+'\n'.join(lib[k] for k in sorted(set(parts2[r] for r in used)))+')\n'+'\n'.join(sch)+('' if pg else '(sheet_instances (path "/" (page "1")))')+')'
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
 note(x+4,y+21,['Данные → ПК  /  команды → привод','01РВ → U1, U2 → GPIOE, A, C','ВБР-0…3  /  PC12 → OK','Ход и запись только при допуске','U7 → Q1…Q5 → 03РВ и 02РВ','GPIOD, PC6 → 02РВ','ШЗ-0…7, ШЗ-К, СТЗ, УСЗ, УРЗ','USB FS → PA11 и PA12','СНЗЗ активно при L • K–M'][j],1.3)

rule(15,198,315,198)
note(15,206,'Чтение и запись штатные. JP6 разомкнут до проверки. Режимы l–n, U–W и K–M. Жгуты см. Harness.csv.',1.45)
finish()
init(1)
head(17,30,'U12   /   3,3 В')
left=rx+['PD'+str(i) for i in range(12)]+['PC'+str(i) for i in range(6,13)]+['PB0','PB1','PB2','PA11','PA12','PA13','PA14','PA2','PA3','PH0','PH1','BOOT0','NRST','VCAP_1','VCAP_2']
assert len(left)==50
order=[next(k for k,v in pinmap.items() if v==nm) for nm in left]
order+=[k for k in range(1,101) if k not in order]
m={p:(-1 if i<50 else 1,(i%50)*3-73) for i,p in enumerate(order)}
custom('U12',65,117,m,21,77)
head(122,32,'HSE   /   8 МГц')
place('Y1',160,55);place('C23',144,74);place('C24',189,74)
head(225,32,'Загрузка и сброс')
for i,r in enumerate(['R44','R96','R97','C22']):place(r,264,44+12*i)
rule(116,93,311,93)
head(121,102,'Отладка SWD');place('J5',143,130)
head(223,102,'UART 3,3 В');place('J6',244,130)
sub(121,160,'PE0…8 — захват слова. PA8 — ИСВ, TIM1_CH1.', 'PD0…8 — данные и контроль. PD9…11 — СТЗ, УСЗ, УРЗ.', 'PC6 — ИСЗ, TIM8_CH1. PC12 — HEART. PB1 — запрос записи.', 'J5.1 — опорное напряжение от платы. Питание по USB.', 'C23, C24 уточнить по ёмкости монтажа и CL кварца.')
sub(16,207,'Питание, развязка и USB — лист 09. BOOT0 = BOOT1 = 0. Программирование через J5.')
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
  note(198,yy,rx[k])
sub(17,158,'С 03РВ, J3','Шесть статусов','см. лист 04.')
sub(17,183,'1 кОм — опция. 4,7 кОм — штатные подтяжки.','Проверить окно данных по ИСВ на U2.')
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
sub(104,150,'JP5 — допуск управления.','JP6 — аппаратный допуск записи.','Без перемычек ALLOW и ARM равны 0.','J3.9 — местное управление, PB0.')
head(211,31,'Контроль активности PC12')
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
sub(221,167,'WEN = RUN и PERMIT и GOF.','STROBE = WEN и WSTB.','Без WEN выходы U8, U9 отключены.')
sub(16,201,'PERMIT формируется на листе 10. Защита рассчитана на режим СНЗЗ (K–M). Проверить кольцо и полярность.')
finish()
init(5)
head(16,32,'U7  /  Аппаратный допуск');head(117,32,'Цепи затворов');head(194,32,'Ключи');head(252,32,'К накопителю')
m={1:(-1,-73),19:(1,-73),10:(-1,78),20:(1,78)}
for i,(l,r) in enumerate(zip([2,4,6,8,11,13,15,17],[18,16,14,12,9,7,5,3])):
 y=[-58,-36,-14,8,30,52,66,73][i];m[l]=(-1,y);m[r]=(1,y)
custom('U7',58,120,m,15,82)
for i,(p,t) in enumerate(zip([18,16,14,12,9,7],['Выбор • JP1…JP4','Вперёд • J3.11','Назад • J3.13','Перемотка • J3.15','Чтение • J2.1','Местное • J3.9'])):
 y=62+22*i;key(i+1 if i!=5 else 19,202,y)
 conn('U7.'+str(p),'R'+str(46+i*2 if i!=5 else 82)+'.1')
 note(252,y-3,t,1.52)
sub(111,192,'При OFF = 1 выходы U7 переходят в высокоимпедансное состояние.', 'Резисторы 10 кОм закрывают ключи. Команды на кабеле активны в L.')
finish()
init(6)
head(16,31,'PD0…11  /  буферы 3,3 В');head(218,31,'02РВ  /  Режим и данные')
header('J2',264,115,list(range(1,30,2)),9)
for i,u in enumerate(['U8','U9']):
 m={}
 for j,p in enumerate([1,2,4,6,8,11,13,15,17,10]):m[p]=(-1,j*8-36,'OE1_N' if not j else 'GND' if j==9 else 'A'+str(j-1))
 for j,p in enumerate([19,18,16,14,12,9,7,5,3,20]):m[p]=(1,j*8-36,'OE2_N' if not j else 'VCC' if j==9 else 'Y'+str(j-1))
 custom(u,57+100*i,83,m,14,39)
key(6,125,155)
sub(16,181,'PD0…7 → U8 → ШЗ-0…7. PD8…11 → U9 → ШЗ-К, СТЗ, УСЗ, УРЗ.', 'ИСЗ через Q6. УРВ через Q5 не зависит от разрешения записи.', 'До WEN выставить PD0…11 в 0. Обновлять слово одной записью BSRR.')
finish()
init(7)
for j in range(3):
 x=16+j*102;head(x,32,['ШЗ-0…3','ШЗ-4…7','Контроль и режим'][j])
 for i in range(4):
  k=4*j+i;y=57+i*39
  key(7+k,x+62,y)
  note(x+3,y-11,['ШЗ-'+str(k) if k<8 else ['ШЗ-К','СТЗ','УСЗ','УРЗ'][k-8]][0]+'    /    J2.'+str(13+2*k if k<8 else [11,9,3,5][k-8]),1.45)
  if i<3:rule(x,y+18,x+92,y+18,th=.16)
sub(16,201,'Штатная запись. Перед включением сверить режим УСЗ / УРЗ с исполнением платы записи и заводскими перемычками.')
finish()
exec(Path('work/extra.py').read_text(encoding='utf8'))
assert refs==set(parts),set(parts)-refs
(D/'CM5300.kicad_sym').write_text('(kicad_symbol_lib (version 20231120) (generator "cm5300")\n'+'\n'.join(v.replace('symbol "CM5300:','symbol "') for v in lib.values())+')',encoding='utf8')
