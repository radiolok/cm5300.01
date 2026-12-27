from pindb import pinmap
old=D;D=D.parent/'F407';P='CM5300_F407'
(D/'sym-lib-table').write_bytes((old/'sym-lib-table').read_bytes())
(D/(P+'.kicad_pro')).write_text(json.dumps({'meta':{'filename':P+'.kicad_pro','version':1},'schematic':{'legacy_lib_dir':'','legacy_lib_list':[]}},indent=2))
for r in ['A1','U8','U9']:del parts[r]
def modify(r,changes={},v=None,dn=None):
 a=list(parts[r]);a[6]=[(p,t,x,y,changes.get(p,n),ty) for p,t,x,y,n,ty in a[6]]
 if v:a[1]=v
 if dn!=None:a[9]=dn
 parts[r]=tuple(a)
for r in parts:
 if r[0]=='Q' or r.startswith('JP') or (r[0]=='R' and int(r[1:])>=46):modify(r,dn=False)
for r in ['R24','R26','R28','R30','R34']:modify(r,v='4k7',dn=False)
modify('U6',{5:'PERMIT'})
modify('U7',{13:'LOC_REQ',7:'DLOC'})
modify('J3',{9:'LOCAL'})
modify('R42',{1:'LOC_REQ'});modify('R43',{1:'WRITE_REQ'});modify('R44',{1:'BOOT0'},'10k')
cable[1+10+14+4][-1]='LOCAL'
for r in cable:
 if r[0]=='J3' and r[1]==9:r[-1]='LOCAL'
def add(r,v,fp,rows,w=12,step=6):
 ps=[]
 for i,side in enumerate(rows):
  for j,(p,n,t) in enumerate(side):
   ps.append((p,n,(1 if i else -1)*(w+3),(j-(len(side)-1)/2)*step,t,'passive'))
 ht=(max(map(len,rows))-1)*step/2+3
 parts[r]=(r,v,v,fp,0,0,ps,rec(-w,ht,w,-ht),ht+3,False,False)
def rc(r,v,a,b):
 t=list(parts['R3' if r[0]=='R' else 'C2']);t[0]=r;parts[r]=tuple(t);modify(r,{1:a,2:b},v)
def logic(r,val,l,rr):
 add(r,val,'Package_SO:SOIC-14_3.9x8.7mm_P1.27mm',[l,rr],11,6)
logic('U10','74HC02',[(2,'1A','IN10'),(3,'1B','IN11'),(5,'2A','IN12'),(6,'2B','LOC_REQ'),(8,'3A',G),(9,'3B',G),(7,'GND',G)],[(1,'1Y','ONLINE'),(4,'2Y','MEDIA_OK'),(10,'3Y',None),(11,'4A',G),(12,'4B',G),(13,'4Y',None),(14,'VCC',V)])
logic('U11','74HC21',[(1,'1A','ONLINE'),(2,'1B','MEDIA_OK'),(4,'1C','IN13'),(5,'1D','IN15'),(6,'1Y','STATE_OK'),(3,'NC',None),(7,'GND',G)],[(9,'2A','STATE_OK'),(10,'2B','SEL'),(12,'2C','ARM'),(13,'2D','WRITE_REQ'),(8,'2Y','PERMIT'),(11,'NC',None),(14,'VCC',V)])
for i in range(2):
 r='U'+str(8+i);t=list(parts['U1']);t[0]=r;parts[r]=tuple(t)
 ns={1:'WOFF',19:'WOFF'}
 for j,(p,q) in enumerate(zip([2,4,6,8,11,13,15,17],[18,16,14,12,9,7,5,3])):
  a=i*8+j;ns[p]=f'TX{a}' if a<12 else G;ns[q]=f'D{a}' if a<12 else None
 modify(r,ns)
t=list(parts['Q1']);t[0]='Q19';parts['Q19']=tuple(t);modify('Q19',{1:'G19',3:'LOCAL'})
rc('R82','100R','DLOC','G19');rc('R83','10k',G,'G19')
for i in range(12):rc('R'+str(84+i),'47k',f'TX{i}',G)
rx=['PE'+str(i) for i in range(9)]+['PA8']+['PC'+str(i) for i in range(6)]
io=dict(zip(rx,gp[:16]))
io.update({'PD'+str(i):f'TX{i}' for i in range(12)})
io.update(dict(zip(['PC6','PC7','PC8','PC9','PC10','PC11','PC12','PB0','PB1'],['WSTB','SEL','FWD','REV','REW','READ','HEART','LOC_REQ','WRITE_REQ'])))
io.update({'PA11':'USB_DM','PA12':'USB_DP','PA13':'SWDIO','PA14':'SWCLK','PH0':'OSC_IN','PH1':'OSC_OUT','NRST':'RESET_N','BOOT0':'BOOT0','PB2':'BOOT1','VDD':V,'VSS':G,'VSSA':G,'VREF+':'VDDA','VDDA':'VDDA','VBAT':V,'VCAP_1':'VCAP1','VCAP_2':'VCAP2','PA2':'UART_TX','PA3':'UART_RX'})
add('U12','STM32F407VGT6','Package_QFP:LQFP-100_14x14mm_P0.5mm',[[ (k,pinmap[k],io.get(pinmap[k])) for k in range(i,i+50)] for i in [1,51]],22,4)
add('U13','AP2112K-3.3','Package_TO_SOT_SMD:SOT-23-5',[[(1,'VIN',B),(3,'EN',B),(2,'GND',G)],[(5,'OUT',V),(4,'NC',None)]])
add('U14','USBLC6-2SC6','Package_TO_SOT_SMD:SOT-23-6',[[(1,'IO1','DM_J'),(2,'GND',G),(3,'IO2','DP_J')],[(6,'IO1','DM_J'),(5,'VBUS',B),(4,'IO2','DP_J')]])
add('J4','USB_B','Connector_USB:USB_B_Lumberg_2411_02_Horizontal',[[('SH','SHIELD',G)],[(1,'VBUS',B),(2,'D-','DM_J'),(4,'GND',G),(3,'D+','DP_J')]],10,6)
for i,nets in enumerate([[V,'SWDIO',G,'SWCLK','RESET_N'],[G,'UART_TX','UART_RX']]):
 add('J'+str(i+5),['SWD','USART2'][i],f'Connector_PinHeader_2.54mm:PinHeader_1x0{len(nets)}_P2.54mm_Vertical',[[],[(j+1,'VTREF' if n==V else n,n) for j,n in enumerate(nets)]])
rc('R96','10k','BOOT1',G);rc('R97','10k',V,'RESET_N');rc('R98','0R',V,'VDDA')
rc('R99','0R','DM_J','USB_DM');rc('R100','0R','DP_J','USB_DP')
for i in range(6):rc('C'+str(12+i),'100n',V,G)
for i,(v,n) in enumerate([('2u2','VCAP1'),('2u2','VCAP2'),('100n','VDDA'),('1u','VDDA'),('100n','RESET_N'),('18p','OSC_IN'),('18p','OSC_OUT'),('1u',B),('1u',V),('100n',V),('100n',V),('100n',V),('100n',V)],18):rc('C'+str(i),v,n,G)
modify('C11',v='4u7')

parts['Y1']=('Y1','8MHz CL12p','XTAL','Crystal:Crystal_HC49-U_Vertical',0,0,[(1,'~',-5,0,'OSC_IN','passive'),(2,'~',5,0,'OSC_OUT','passive')],rec(-1,1.8,1,-1.8,'none')+line((-2,-2),(-2,2))+line((2,-2),(2,2)),3.3,False,True)
nodes=collections.defaultdict(list);bom=[]
for r,(_,v,_,fp,_,_,ps,_,_,dn,_) in parts.items():
 bom.append([r,v,fp,'DNP' if dn else 'FIT'])
 for p,t,x,y,n,ty in ps:
  if n:nodes[n].append(f'{r}.{p}')

