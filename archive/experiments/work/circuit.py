from pathlib import Path
import csv,uuid,collections,json,re,html,zipfile
D=Path('outputs/CM5300/KiCad');P='CM5300_USB';F=Path('C:/Program Files/KiCad/10.0/share/kicad/footprints')
W=list(csv.reader(open(D.parent/'Adapter/Wiring.csv',encoding='utf-8-sig'),delimiter=';'))[1:]
def uid():return str(uuid.uuid4())
root=uid();lib={};sch=[];bom=[];nodes=collections.defaultdict(list);pinxy=set()
def mm(x):return round(x*1.27,4)
def pt(x,y):return f'{mm(x)} {mm(y)}'
def fx(z=1,just='',hide=False):return f'(effects (font (size {mm(z)} {mm(z)})) '+(f'(justify {just})' if just else '')+(' hide' if hide else '')+')'
def prop(k,v,x,y,z=1,hide=False):return f'(property "{k}" "{v}" (at {pt(x,y)} 0) {fx(z,"",hide)})'
def note(x,y,t,z=1.35):
 sch.append(f'(text "{t}" (exclude_from_sim no) (at {pt(x,y)} 0) {fx(z,"left")} (uuid {uid()}))')
def wire(x,y,X,Y):sch.append(f'(wire (pts (xy {pt(x,y)}) (xy {pt(X,Y)})) (stroke (width 0) (type default)) (uuid {uid()}))')
def terminal(x,y,d,n,ref,p):
 assert (x,y) not in pinxy,(ref,p)
 pinxy.add((x,y))
 if not n:
  sch.append(f'(no_connect (at {pt(x,y)}) (uuid {uid()}))');return
 if re.fullmatch(r'G[0-9]+',n) or re.fullmatch(r'A[0-9]+',n):
  nodes[n].append(f'{ref}.{p}');return
 X=x+d*5;wire(x,y,X,y)
 sch.append(f'(label "{n}" (at {pt(X,y)} {0 if d>0 else 180}) {fx(1,"left bottom" if d>0 else "right bottom")} (uuid {uid()}))')
 nodes[n].append(f'{ref}.{p}')
stroke='(stroke (width 0.254) (type default))'
def rec(x,y,X,Y,fill='background'):return f'(rectangle (start {pt(x,y)}) (end {pt(X,Y)}) {stroke} (fill (type {fill})))'
def line(*pts):return '(polyline (pts '+' '.join('(xy '+pt(*p)+')' for p in pts)+') '+stroke+' (fill (type none)))'
def part(ref,v,kind,fp,x,y,pins,g,up,dnp=False,small=False):
 name='CM5300:'+kind;tag=ref[0] if not ref.startswith('JP') else 'JP'
 mod=F/(fp.split(':')[0]+'.pretty')/(fp.split(':')[1]+'.kicad_mod')
 assert mod.exists(),mod
 pads=set(re.findall(r'\(pad "(\d+)"',mod.read_text(encoding='utf8')))
 assert pads==set(str(p[0]) for p in pins),(ref,pads)
 assert len(pins)==len(pads)
 if kind not in lib:
  a=f'(symbol "{name}" (pin_names (offset 0.762) '+('hide' if small else '')+') '+('(pin_numbers hide)' if small else '')+' (in_bom yes) (on_board yes) '+prop('Reference',tag,0,up)+prop('Value',kind,0,-up)+f'(symbol "{kind}_0_1" {g}) (symbol "{kind}_1_1" '
  for p,t,dx,dy,n,typ in pins:
   a+=f'(pin {typ} line (at {pt(dx,-dy)} {0 if dx<0 else 180}) (length {mm(3)}) (name "{t}" {fx(.9)}) (number "{p}" {fx(.85)}))'
  lib[kind]=a+'))'
 ident=uid()
 a=f'(symbol (lib_id "{name}") (at {pt(x,y)} 0) (unit 1) (in_bom yes) (on_board yes) (dnp {"yes" if dnp else "no"}) (uuid {ident}) '
 a+=prop('Reference',ref,x,y-up,1.05)+prop('Value',v,x,y+up,1)+prop('Footprint',fp,x,y,1,True)
 for p,t,dx,dy,n,typ in pins:
  a+=f'(pin "{p}" (uuid {uid()}))'
  terminal(x+dx,y+dy,1 if dx>0 else -1,n,ref,p)
 sch.append(a+f'(instances (project "{P}" (path "/{root}" (reference "{ref}") (unit 1)))))')
 bom.append([ref,v,fp,'DNP' if dnp else 'FIT'])
count=collections.Counter()
def two(k,x,y,v,a,b,dnp=False):
 count[k]+=1;r=k+str(count[k])
 g,fp={'R':(rec(-2,0.8,2,-0.8,'none'),'Resistor_SMD:R_0805_2012Metric'),'C':(line((-2,0),(-.5,0))+line((.5,0),(2,0))+line((-.5,-1.2),(-.5,1.2))+line((.5,-1.2),(.5,1.2)),'Capacitor_SMD:C_0805_2012Metric'),'JP':(line((-2,0),(-1,0),(1,1.4))+line((1,0),(2,0)),'Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical')}[k]
 part(r,v,k,fp,x,y,[(1,'~',-5,0,a,'passive'),(2,'~',5,0,b,'passive')],g,2.4,dnp,True)
def chip(r,v,x,y,ls,rs,w=15,step=4,fp=None,dnp=False):
 l=len(ls);assert len(rs)==l
 if not fp:fp='Package_SO:SOIC-'+{7:'14_3.9x8.7mm',8:'16_3.9x9.9mm',10:'20W_7.5x12.8mm'}[l]+'_P1.27mm'
 pin=[]
 for direction,side in [(-1,ls),(1,rs)]:
  for i,t in enumerate(side):
   p,label,net,*ty=t
   pin.append((p,label,direction*(w+3),step*(i-(l-1)/2),net,ty[0] if ty else 'passive'))
 ht=(l-1)*step/2+3
 part(r,v,v.split(' ')[0]+('_CMD' if r=='U7' else ''),fp,x,y,pin,rec(-w,ht,w,-ht),ht+2,dnp)
G='GND';V='+3V3';B='VBUS'
rd=['RD'+str(i) for i in range(8)]+['RDP','ISV','REMOTE','READY','WP','FAST','BOT','EOT']
gp=['IN'+str(i) for i in range(16)]+['SEL','FWD','REV','REW','READ','SER','CLK','LAT','WSTB','HEART']
ctrl=['ADR0','ADR1','ADR2','ADR3','LOCAL','UDV','UDN','UVS']+rd[10:]
wr=['URV','USZ','URZ','ISZ','STZ','WDP']+['WD'+str(i) for i in range(8)]
tape=ctrl+['ISV','RDP']+rd[:8]+wr
note(18,16,'CM 5300.01    /    USB SCSI TAPE       •       REV A     /     ЛАБОРАТОРНЫЙ ПРОТОТИП',2.45)
note(18,24,'01    Raspberry Pi Pico     /     USB на модуле',1.7)
pins=[1,2,4,5,6,7,9,10,11,12,14,15,16,17,19,20,21,22,24,25,26,27,29,31,32,34]
pic={p:(p,'GP'+str(i if i<23 else i+3),gp[i],'input' if i<16 else 'output') for i,p in enumerate(pins)}
for p,n,val in [(30,'RUN','RESET_N'),(35,'ADC_VREF',None),(36,'3V3_OUT',V),(37,'3V3_EN',None),(39,'VSYS',None),(40,'VBUS',B)]:
 pic[p]=(p,n,val)
def pp(k):return pic.get(k,(k,'GND',G))
chip('A1','Pico RP2040',67,77,[pp(k) for k in range(1,21)],[pp(k) for k in range(40,20,-1)],16,4,'Module:RaspberryPi_Pico_Common_THT')
cable=[['IDC','Pin','Pin GND','Drive','Signal','Return','Name','Net']]
for j,(lo,hi,x,n) in enumerate([(14,24,188,10),(24,38,309,15),(0,14,430,15)],1):
 ls=[];rs=[]
 for i in range(n):
  valid=lo+i<hi;net=tape[lo+i] if valid else None
  ls.append((2*i+1,'SIG'+str(i+1),None if net=='LOCAL' else net));rs.append((2*i+2,'0V' if valid else 'NC',G if valid else None))
  if valid:
   z=W[lo+i];cable.append([f'J{j}',2*i+1,2*i+2,z[0],z[2],z[3],z[1],net if net!='LOCAL' else 'NC - no control'])
 note(x-47,24,['02    01РВ   /   Чтение','03    02РВ   /   Режим и запись','04    03РВ   /   Управление'][j-1],1.7)
 chip('J'+str(j),f'IDC{2*n}_0{j}RV',x,77,ls,rs,13,4,f'Connector_IDC:IDC-Header_2x{n}_P2.54mm_Vertical')
note(493,24,'05    Адрес и аппаратный допуск',1.7)
for i in range(4):two('JP',520,40+11*i,'ADDR'+str(i),'SELECT','ADR'+str(i))
two('JP',594,40,'RUN ENABLE',V,'ALLOW')
two('JP',594,54,'WRITE ARM',V,'ARM',True)
two('R',594,68,'10k','ALLOW',G);two('R',594,80,'10k','ARM',G)
note(490,92,'JP1…JP4 — замкнуть только один. JP5 — допуск хода.')
note(490,100,'JP6 разомкнут. Cнятие JP5 не отменяет цикл перемотки.')
note(490,108,'J2.29/30 и J3.29/30 свободны. LOCAL не управляется.')
note(490,116,'Жгуты по Harness.csv. Питание НМЛ отдельное.')
def buf(r,x,y,inn,out,oe1,oe2):
 ls=[(1,'OE1_N',oe1,'input')]+[(p,'A'+str(i),inn[i],'input') for i,p in enumerate([2,4,6,8,11,13,15,17])]+[(10,'GND',G)]
 rs=[(19,'OE2_N',oe2,'input')]+[(p,'Y'+str(i),out[i],'tri_state') for i,p in enumerate([18,16,14,12,9,7,5,3])]+[(20,'VCC',V)]
 chip(r,'SN74LVC244A',x,y,ls,rs,15,4 if r=='U7' else 8)
note(18,135,'06    Входы 5 В → 3,3 В      /      подтяжки к VBUS по умолчанию не устанавливать',1.7)
for j in range(2):
 for i in range(8):
  k=j*8+i; y=156+i*8
  two('R',87+j*156,y,'33R',rd[k],'A'+str(k))
  two('R',42+j*156,y,'1k',B,rd[k],True)
  wire(52+j*156,y,77+j*156,y);wire(92+j*156,y,128+j*156,y)
 buf('U'+str(j+1),146+j*156,184,['A'+str(k) for k in range(j*8,j*8+8)],gp[j*8:j*8+8],G,G)
note(353,135,'07    Сторожевой таймер и блокировка направлений',1.7)
chip('U3','74HC123',388,176,[(1,'1A',G),(2,'1B','HEART','input'),(3,'1CLR_N','RESET_N'),(14,'1C','CX'),(15,'1RC','RC'),(13,'1Q','OK','output'),(4,'1Q_N',None),(8,'GND',G)],[(9,'2A',G),(10,'2B',G),(11,'2CLR_N',G),(6,'2C',None),(7,'2RC',None),(5,'2Q',None),(12,'2Q_N',None),(16,'VCC',V)])
two('R',374,208,'220k',V,'RC');two('C',425,208,'1u','RC','CX')
two('R',378,218,'47k','HEART',G)
def gates(r,v,x,y,pairs):
 ls=[];rs=[]
 if len(pairs)==4:
  for i,(l,m,q) in enumerate(pairs):
   a,b,c=[(1,2,3),(4,5,6),(9,10,8),(12,13,11)][i]
   target=ls if i<2 else rs
   target.extend([(a,str(i+1)+'A',l,'input'),(b,str(i+1)+'B',m,'input'),(c,str(i+1)+'Y',q,'output')])
 else:
  for i,(l,q) in enumerate(pairs):
   a,b=[(1,2),(3,4),(5,6),(9,8),(11,10),(13,12)][i]
   (ls if i<3 else rs).extend([(a,str(i+1)+'A',l,'input'),(b,str(i+1)+'Y',q,'output')])
 chip(r,v,x,y,ls+[(7,'GND',G)],rs+[(14,'VCC',V)],11)
gates('U4','74HC04',474,176,[('FWD','NF'),('REV','NR'),('REW','NW'),('RUN','OFF'),('WEN','WOFF'),(G,None)])
gates('U5','74HC08',547,176,[('OK','ALLOW','RUN'),('FWD','NR','F0'),('REV','NF','R0'),('F0','NW','GOF')])
gates('U6','74HC08',617,176,[('R0','NW','GOR'),('RUN','ARM','WA'),('WA','GOF','WEN'),('WEN','WSTB','STROBE')])
note(455,210,'GP28 — импульсы 10 мс. Проверить длительность OK.')
note(455,218,'УВС приоритетна. FWD + REV блокируют оба направления.')
note(18,235,'08    Выходы и регистры данных     /     U8, U9 и ключи Q6…Q18 не ставить для чтения',1.7)
buf('U7',60,278,['SEL','GOF','GOR','REW','READ',G,G,G],['DSEL','DF','DR','DW','DREAD',None,None,None],'OFF','OFF')
for i in range(2):
 ls=[(14,'DS',['SER','CHAIN'][i],'input'),(11,'SHCP','CLK','input'),(12,'STCP','LAT','input'),(10,'MR_N',V),(13,'OE_N','WOFF','input'),(9,'Q7S',None if i else 'CHAIN','output'),(8,'GND',G),(16,'VCC',V)]
 rs=[(p,'Q'+str(j),('D'+str(i*8+j)) if i*8+j<12 else None,'tri_state') for j,p in enumerate([15,1,2,3,4,5,6,7])]
 chip('U'+str(8+i),'74HC595',146+86*i,278,ls,rs,dnp=True)
for i,n in enumerate(['SEL','FWD','REV','REW','READ','SER','CLK','LAT','WSTB']):
 two('R',300+(i//5)*50,254+i%5*11,'47k',n,G)
note(397,235,'09    Развязка питания     /     один конденсатор на каждую ИС',1.7)
for i in range(10):two('C',412+i%5*48,254+17*(i//5),'100n' if i<9 else '10u',V,G)
note(392,288,'C2…C10 — у U1…U9 соответственно. C11 — у Pico. Все ИС 3,3 В.')
note(392,296,'В режиме чтения J2 подключить для УРВ. На катушке снять кольцо записи.')
note(392,304,'До установки JP6 обнулить U8 и U9. При ARM = 0 шины записи отпущены.')
note(18,319,'10    Ключи открытого стока     /     1 на затворе → активный L на кабеле     /     JP6 разрешает запись только при ходе вперёд',1.7)
qs=['DSEL','DF','DR','DW','DREAD','STROBE']+['D'+str(i) for i in range(12)]
outs=['SELECT','UDV','UDN','UVS','URV','ISZ']+wr[6:]+['WDP','STZ','USZ','URZ']
for i,(n,o) in enumerate(zip(qs,outs)):
 x=20+(i%6)*105;y=343+(i//6)*38;dn=i>=5
 two('R',x+21,y,'100R',n,'G'+str(i+1),dn)
 two('R',x+21,y+11,'10k',G,'G'+str(i+1),dn)
 wire(x+26,y,x+42,y);wire(x+42,y,x+42,y+4);wire(x+42,y+4,x+42,y+11);wire(x+26,y+11,x+42,y+11);wire(x+42,y+4,x+61,y+4)
 sch.append(f'(junction (at {pt(x+42,y+4)}) (diameter 0) (color 0 0 0 0) (uuid {uid()}))')
 g=line((-3,0),(-1,0))+line((-1,-3),(-1,3))+line((0,-3),(0,3))+line((0,3),(3,3))+line((0,-3),(3,-3))+line((0,0),(2,0),(2,-3))+line((1,.55),(0,0),(1,-.55))
 part('Q'+str(i+1),'AO3400A','NMOS','Package_TO_SOT_SMD:SOT-23',x+67,y+4,[(1,'G',-6,0,'G'+str(i+1),'input'),(2,'S',6,3,G,'passive'),(3,'D',6,-3,o,'passive')],g,6,dn,True)
note(20,442,'ДО ОТЛАДКИ    /    Только пробная лента. Проверить СГТ, СДУ, СЗЗ и режим l-n / U-W. УМУ не используется. Контроль ИСВ на J1.1.',1.4)
assert len(bom)==len(set(r[0] for r in bom))
for n,p in nodes.items():
 if len(p)<2:print('single',n,p)
s=f'(kicad_sch (version 20231120) (generator "cm5300") (uuid {root}) (paper "A1") (title_block (title "CM5300.01 USB Tape Adapter") (rev "A") (comment 1 "Engineering prototype / READ first")) (lib_symbols '+'\n'.join(lib.values())+')\n'+'\n'.join(sch)+f'(sheet_instances (path "/" (page "1"))))'
(D/(P+'.kicad_sch')).write_text(s,encoding='utf8')
(D/(P+'.kicad_pro')).write_text(json.dumps({'meta':{'filename':P+'.kicad_pro','version':1},'schematic':{'legacy_lib_dir':'','legacy_lib_list':[]}},indent=2))
(D/'CM5300.kicad_sym').write_text('(kicad_symbol_lib (version 20231120) (generator "cm5300")\n'+'\n'.join(v.replace('symbol "CM5300:','symbol "') for v in lib.values())+')',encoding='utf8')
(D/'sym-lib-table').write_text('(sym_lib_table (version 7) (lib (name "CM5300")(type "KiCad")(uri "${KIPRJMOD}/CM5300.kicad_sym")(options "")(descr "CM5300 USB")))')
for n,t in [('Harness',cable),('BOM',[['Ref','Value','Footprint','Build']]+bom),('Nets',[['Net','Connections']]+[[n,' '.join(p)] for n,p in sorted(nodes.items())])]:
 with open(D/(n+'.csv'),'w',encoding='utf-8-sig',newline='') as f:csv.writer(f,delimiter=';').writerows(t)
print(len(bom),len(nodes),len(pinxy))



