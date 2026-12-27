from stock import *
P='CM5300_F407'
def uid():return str(uuid.uuid4())
root=uid()
src=Path('work/circuit.py').read_text(encoding='utf8')
exec(src[src.index('def mm('):src.index('def terminal(')].replace("' hide'","' (hide yes)'"))
rev=Path('work/revc.py').read_text(encoding='utf8').replace('REV C','REV D')
exec(rev[rev.index('sec=['):rev.index('def finish(')].replace('fx(1.13','fx(.76'))
exec(rev[rev.index('def grab('):rev.index('def place(')])
def rows(f):return list(csv.reader(open(base/(f+'.csv'),encoding='utf-8-sig'),delimiter=';'))[1:]
bom={r:(v,f,d) for r,v,f,d in rows('BOM')}
net={p:n for n,ps in rows('Nets') for p in ps.split()}
ics[7]='74xx:74LS244_Split'
manual=set();seen={}
for f in list(base.glob('*.csv'))+[base/(P+'.kicad_pro')]:shutil.copy(f,D)
def add(r,x,y,u=1,a=0):
 flag=r.startswith('#')
 if flag:v,f,d='PWR_FLAG','','FIT';id=misc['P']
 else:
  v,f,d=bom[r];k,i=re.fullmatch(r'([A-Z]+)(\d+)',r).groups()
  id=ics[int(i)] if k=='U' else cons[int(i)] if k=='J' else misc[k]
  seen[r]=id
 used.add(id)
 pins=units(id);ps=pins[u]+pins[0]
 s=f'(symbol (lib_id "{id}") (at {pt(x,y)} {a})(unit {u})(in_bom yes)(on_board yes)(dnp {"yes" if d=="DNP" else "no"})(uuid {uid()})'
 X=x;Y=y-min(0,0)-max(-p[3] for p in ps)-6;j=''
 if r[0] in 'RC' and not a or r.startswith('Q'):X=x+5;Y=y-1.4;j='left'
 elif r.startswith('U') and any(p[4]==270 for p in ps):X=x+4;Y=y+min(p[3] for p in ps)+1;j='left'
 if r=='U12':X=x+22
 if id==ics[1]:Y=y-18
 if r=='U14':Y=y-8
 if r=='U13':Y=y-10
 if r[0]=='R' and a:Y=y-2.6
 for h,(k,t) in enumerate([('Reference',r),('Value',v)]):
  yy=Y+h*(5.2 if a else 2.8)
  s+=f'(property "{k}" "{t}" (at {pt(X,yy)} {a}) {fx(1.13 if not h else 1,j,flag and not h)})'
 s+=prop('Footprint',f,x,y,1,True)+prop('Datasheet','',x,y,1,True)
 for p,_,dx,dy,b,t in ps:
  if a:dx,dy=dy,-dx;b=(b+a)%360
  key=r+'.'+p;here[key]=(x+round(dx),y+round(dy),b,net.get(key))
  s+=f'(pin "{p}" (uuid {uid()}))'
 sch.append(s+f'(instances (project "{P}" (path "{sp}" (reference "{r}")(unit {u})))))')
def finish():
 for key,(x,y,b,n) in here.items():
  if key in manual:continue
  if not n:sch.append(f'(no_connect (at {pt(x,y)}) (uuid {uid()}))');continue
  dx,dy={0:(-6,0),180:(6,0),90:(0,5),270:(0,-5)}[b]
  wire(x,y,x+dx,y+dy);label(x+dx,y+dy,n,-1 if dx<0 else 1)
 title=sec[pg-1][1] if pg else 'Обзор проекта'
 content=f'(kicad_sch (version 20250610) (generator "cm5300") (uuid {uid() if pg else root}) (paper "A3") (title_block (title "CM5300 USB  /  {title}") (rev "D") (comment 1 "Прототип • STM32F407VGT6")) (lib_symbols '+'\n'.join(emit(get(k)) for k in sorted(used))+')\n'+'\n'.join(sch)+('' if pg else '(sheet_instances (path "/" (page "1")))')+')'
 (D/((sec[pg-1][0] if pg else P)+'.kicad_sch')).write_text(content,encoding='utf8')
def rail(keys,dx,dy,side=-1):
 pts=sorted(set(grab(k) for k in keys))
 prev=None
 for i,(x,y) in enumerate(pts):
  end=x+dx,y+dy;path((x,y),end)
  if prev:path(prev,end)
  if 0<i<len(pts)-1:dot(*end)
  if i==0:label(*end,net[keys[0]],side)
  prev=end
def header(i,x,y):
 r=f'J{i}';add(r,x,y);rail([f'{r}.{p}' for p in range(2,21 if i==1 else 29,2)],6,0,1)
def res(i,x,y):add(f'R{i}',x,y,a=90)
exec(rev[rev.index('init(0)'):rev.index('init(1)')])
init(1)
head(16,33,'Порты и питание  /  развязка на листе 09')
add('U12',67,116)
rail(['U12.'+str(i) for i in [6,11,19,28,50,75,100]],0,-6)
rail(['U12.'+str(i) for i in [10,20,27,74,99]],0,6)
head(138,33,'HSE  /  8 МГц')
add('Y1',174,58)
for i,x in enumerate([150,198]):
 add('C'+str(23+i),x,72);path(grab(f'Y1.{i+1}'),(x,58),grab(f'C{23+i}.1'));label(x,58,['OSC_IN','OSC_OUT'][i],2*i-1)
head(245,33,'Отладка и UART')
add('J5',275,59);add('J6',275,88)
rule(130,105,308,105);head(138,115,'Загрузка и сброс')
for i,r in enumerate(['R44','R96','R97','C22']):add(r,150+i*41,146)
sub(138,175,'BOOT0 и BOOT1 притянуты к земле. RESET_N также сбрасывает U3A.','J5 — SWD, J6 — USART2 с логическими уровнями 3,3 В.')
finish()
init(2)
header(1,40,67)
head(16,31,'01РВ  /  чтение');head(80,31,'Подтяжки и последовательные резисторы');head(177,31,'Буферы 3,3 В')
for j in range(2):
 r=f'U{j+1}';y=77+j*82;add(r,184,y)
 for i,p in enumerate([2,4,6,8,17,15,13,11]):
  k=3+2*(8*j+[0,1,2,3,7,6,5,4][i]);yy=y-38+10*i
  res(k+1,93,yy);res(k,135,yy)
  path(grab(f'R{k+1}.2'),(108,yy),grab(f'R{k}.1'));tap(108,yy,net[f'R{k}.1'])
  conn(f'R{k}.2',f'{r}.{p}',150+abs(2*i-7)*2);loc(140,yy,net[f'R{k}.2'])
head(236,53,'U1  /  IN0…IN7')
sub(236,63,'Дорожки 0…7 → PE0…PE7.','Крест на резисторе означает DNP.')
head(236,131,'U2  /  IN8…IN15')
sub(236,141,'Контрольная дорожка и ИСВ,','затем статусы с J3 (лист 04).','Устанавливать SN74LVC244A.')
finish()
init(3)
head(16,32,'03РВ  /  управление и статусы');header(3,43,76)
head(91,32,'Выбор адреса')
for i in range(4):add('JP'+str(i+1),116,52+19*i)
head(165,32,'Контроль HEART')
add('U3',221,72);add('U3',282,72,2);add('U3',282,143,3)
for i,r in enumerate(['R35','C1','R36']):add(r,164+33*i,115)
head(16,140,'Допуск движения и записи')
for i in range(2):
 add('JP'+str(i+5),42+i*66,166);add('R'+str(i+1),65+i*66,166)
sub(161,162,'JP1…JP4 — установить одну перемычку адреса.','JP5 разрешает движение при исправном HEART.','JP6 оставить разомкнутой до проверки защиты записи.')
finish()
init(4)
head(16,31,'Контроль движения');head(233,31,'Питание логики')
for r,u,x,y in [(5,1,55,50),(4,4,125,50),(4,2,55,76),(5,2,110,74),(5,4,171,76),(4,1,55,104),(5,3,110,102),(6,1,171,104),(4,3,55,128),(4,6,171,128),(6,2,55,163),(6,3,110,165),(4,5,171,165),(6,4,171,190),(4,7,251,62),(5,5,285,62),(6,5,251,115)]:add('U'+str(r),x,y,u)
for a,b in [('4.4','5.5'),('5.6','5.12'),('4.2','5.10'),('5.8','6.1'),('6.6','6.9')]:conn('U'+a,'U'+b);loc(here['U'+a][0]+5,here['U'+a][1],net['U'+a])
for a,b in [('5.3','4.9'),('6.8','4.11')]:
 p,q=grab('U'+a),grab('U'+b);x=p[0]+22;path(p,(x,p[1]),q);tap(x,p[1],net['U'+a])
rule(15,139,220,139);head(16,146,'Цепь разрешения записи')
sub(230,155,'PERMIT формируется на листе 10.','GOF дополнительно требует ход вперёд.','WOFF блокирует U8 и U9.','STROBE поступает на ключ Q6.')
finish()
def key(i,x,y):
 q='Q'+str(i);k=44+2*i
 add(q,x,y);res(k,x-34,y);res(k+1,x-34,y+9)
 path(grab(f'R{k}.2'),(x-17,y),grab(q+'.1'));dot(x-17,y);loc(x-15,y,f'G{i}')
 path(grab(f'R{k+1}.2'),(x-17,y+9),(x-17,y))
init(5)
head(16,31,'U7  /  разрешение OFF');head(100,31,'Открытые стоки');head(213,31,'Питание и резерв')
for i,p in enumerate([18,16,14,12,9,7]):
 y=46+i*27;add('U7',52,y,i+1);k=[1,2,3,4,5,19][i];key(k,146,y);conn(f'U7.{p}',f'R{44+2*k}.1');loc(67,y,net[f'U7.{p}'])
for u,x,y in [(7,237,59),(8,237,88),(9,286,73)]:add('U7',x,y,u)
sub(212,126,'Q1 → JP1…JP4, выбор накопителя.','Q2, Q3 → ход вперёд и назад.','Q4 → перемотка.','Q5 → чтение через J2.','Q19 → местное управление.','Входы G и E разрешения общие по группам.'.replace('Входы G и E','Входы OE'))
finish()
init(6)
for i,t in enumerate(['U8  /  данные','U9  /  контроль и режим','02РВ  /  обмен с НМЛ']):head(22+103*i,34,t)
add('U8',59,81);add('U9',162,81);header(2,262,81)
rule(16,119,312,119);head(21,131,'Строб записи  /  ИСЗ')
key(6,103,158)
sub(153,144,'D0…D11 идут к ключам Q7…Q18 на листе 08.','WOFF управляет обеими группами каждого буфера.','Строб формируется отдельно на листе 05.','Устанавливать SN74LVC244A.')
finish()
init(7)
for i in range(3):
 head(16+102*i,33,['Данные 0…3','Данные 4…7','Контроль и режим'][i])
 for j in range(4):key(7+4*i+j,72+102*i,53+j*40)
finish()
init(8)
head(16,31,'USB Full Speed');head(208,31,'Питание от VBUS')
add('J4',35,56);rail(['J4.4','J4.SH'],0,5)
add('U14',97,56);res(99,154,50);res(100,154,64)
for pin,i,xx in [(6,99,114),(4,100,122)]:
 a,b=grab(f'U14.{pin}'),grab(f'R{i}.1');path(a,(xx,a[1]),(xx,b[1]),b);label(xx,b[1],net[f'R{i}.1'],-1)
add('U13',254,56);add('C25',218,75);add('C26',289,75)
for i,n in enumerate(['VDDA']):
 r='#FLG0'+str(i+1);net[r+'.1']=n;add(r,40+43*i,86)
rule(15,97,315,97);head(16,105,'STM32  /  VDD и VBAT');head(198,105,'VCAP и VDDA')
def bank(x,y,num):
 for i,c in enumerate(num):add(f'C{c}',x+19*i,y)
 for p,dy in [(1,-5),(2,5)]:rail([f'C{c}.{p}' for c in num],0,dy)
bank(30,126,[12,13,14,15,16,17,27,11])
for i,r in enumerate(['C18','C19','R98','C20','C21']):add(r,201+24*i,126)
head(16,150,'Развязка U1…U11 и резерв')
bank(30,171,[2,3,4,5,6,7]);bank(179,171,[8,9,10,28,29,30])
sub(16,195,'C12…17 — по одному у VDD. C27 — VBAT. VCAP1 и VCAP2 не объединять.','C2…10 — U1…9, C28 и C29 — U10 и U11. C30 у резерва питания.')
finish()
init(9)
head(16,31,'Формирование PERMIT  /  активный уровень разрешения на 03РВ/C4 — низкий')
for u,x,y in [(1,41,50),(2,41,84),(3,231,51),(4,231,82),(5,269,68)]:add('U10',x,y,u)
add('U11',101,66);add('U11',163,69,2);add('U11',298,68,3)
conn('U10.1','U11.1',69);conn('U10.4','U11.2',63);conn('U11.6','U11.9')
loc(49,50,'ONLINE');loc(49,84,'MEDIA_OK');loc(113,66,'STATE_OK')
extra=Path('work/extra.py').read_text(encoding='utf8')
exec(extra[extra.index('rule(15,102'):extra.index("savecsv('GPIO")].replace("place('R'+","res("))
assert set(seen)==set(bom),set(bom)-set(seen)
with open(D/'Symbols.csv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f,delimiter=';').writerows([['Ref','Value','KiCad Lib ID']]+[[r,bom[r][0],id] for r,id in seen.items()])

