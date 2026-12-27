from pathlib import Path
exec(open('work/foot.py').read().split('for c in')[0])
import json,sys,os
D='outputs/CM5300/D3/CM5300_F407'
B=p.BOARD();B.SetCopperLayerCount(4)
M=p.FromMM
def pt(x,y):return p.VECTOR2I(M(x+20),M(y+25))
pos={}
def put(r,*a):pos[r]=a
def row(k,i,x,y,a=0):put(k+str(i),x,y,a)
for i,x,y in [(1,9,38),(2,123,118),(3,9,91)]:row('J',i,x,y,90 if i==2 else 180)
put('J2',105,120,90)
put('J4',146,55);put('J5',128,6,90);put('J6',128,14,90)
for i,(x,y) in enumerate([(39,24),(39,50),(42,80),(63,79),(79,79),(94,79),(41,105),(110,87),(138,87),(66,105),(82,105),(111,56),(143,35),(140,56)],1):
 row('U',i,x,y)
 if i<=11:row('C',i+1 if i<=9 else i+18,x+3,y-(9 if i in (1,2,7,8,9) else 7))
for i in range(16):
 y=9+3.35*i;row('R',3+2*i,26,y);row('R',4+2*i,18,y)
for i in range(6):row('JP',i+1,19+7*i,65 if i<4 else 6)
for i in range(1,20):
 if i<=5 or i==19:
  j=i-1 if i<6 else 5;x=20;y=78+8*j
  row('Q',i,x,y,180);xx=x+6;ang=180
 else:
  j=i-6;x=94+j*4.85;y=108
  row('Q',i,x,y,-90);xx=x;y=101;ang=-90
 for h in range(2):row('R',44+2*i+h,xx if ang==180 else xx-1.2+2.4*h,y-1.6+h*3.2 if ang==180 else y,ang)
for i in range(12):row('R',84+i,103+i*4.25,71,90)
for i,k in enumerate([37,38,39,40,41,42,43,45]):row('R',k,64+i*4,63,90)
for r,x,y,a in [('R1',47,12,0),('R2',54,12,0),('R35',34,76,0),('R36',34,85,0),('C1',34,80,0),('Y1',95.75,52,-90),('R44',105,43,0),('R96',117,43,0),('R97',92,45,0),('R98',97,64,0),('R99',125,54,0),('R100',125,50,0),('C22',96,45,0),('C23',91,52,0),('C24',91,57,0),('C25',138,35,90),('C26',148,35,90),('C30',151,27,0)]:put(r,x,y,a)
for i,(x,y,a) in enumerate([(111,39,0),(101,54,90),(101,59,90),(117,66,0),(121,51,90),(114,46,0),(108,46,0),(113,66,0),(121,61,90),(101,64,90),(97,68,0)],11):row('C',i,x,y,a)
put('U14',140,56,180);put('C27',101,49,90)
put('R99',125,54,180);put('R100',125,51,180)
put('C19',123,48);put('C15',119,45);put('C18',114,67,180);put('C14',118,67)
put('C12',100,54,90);put('C13',100,59,90);put('C27',100,49,90)
put('C20',101,65,90);put('C21',97,69);put('R98',96,64)
for r,(x,y,*a) in list(pos.items()):
 if x>=90:put(r,x-56,y-28,*a)
put('J1',9,38,180);put('J3',9,88,180);put('J2',48,95,90)
put('J4',86,27);put('U14',78,28,180);put('J5',65,4,90);put('J6',82,4,90)
put('U13',84,13);put('C25',79,13,90);put('C26',89,13,90);put('C30',95,13,90)
for i,(x,y) in enumerate([(29,14),(29,34),(29,58),(40,55),(40,69),(40,85),(29,81),(77,55),(92,55),(52,55),(64,55)],1):
 row('U',i,x,y);row('C',i+1 if i<=9 else i+18,x+2,y-(8.5 if i in (1,2,7,8,9) else 7))
for i in range(16):
 y=3+2.6*i;row('R',3+2*i,20,y);row('R',4+2*i,15,y)
for i in range(4):row('JP',i+1,15+5*i,46)
for i in range(2):row('JP',i+5,41+6*i,3);row('R',1+i,41+6*i,9)
for i in range(1,20):
 if i<=5 or i==19:
  j=i-1 if i<6 else 5;y=55+7*j
  row('Q',i,15,y,180)
  for h in range(2):row('R',44+2*i+h,20,y-1.5+h*3,180)
 else:
  j=i-6;x=38+j*4.86
  row('Q',i,x if i!=6 else 48,79 if i!=6 else 86,-90)
  for h in range(2):row('R',44+2*i+h,(x if i!=6 else 48)-1.2+2.4*h,74 if i!=6 else 82,-90)
for i in range(12):row('R',84+i,56+i*3.65,66,90)
for i,k in enumerate([37,38,39,40,41,42,43,45]):row('R',k,51+i*3.3,4 if i<4 else 10,90)
put('R35',26,66);put('R36',31,66);put('C1',26,69)
put('C23',34,24);put('C24',34,29)
put('C22',40,15);put('R97',35,15)
put('C11',55,12);put('C21',40,42)
put('R58',46,74,-90);put('R59',48.4,74,-90)

put('J3',9,85,180);put('C23',36,22,90);put('C24',36,30,90);put('C3',26,25);put('R97',37.5,12)
put('C4',26,50);put('U6',50,68);put('C7',48,61.5)
put('Q6',35,90,-90);put('R56',33.8,95,90);put('R57',36.2,95,90)
for i in range(7,19):
 x=43+(i-7)*4.86;row('Q',i,x,79,-90)
 for h in range(2):row('R',44+2*i+h,x-1.2+2.4*h,74,-90)
put('C4',26,51.25);put('U1',28.5,14);put('U2',28.5,34)
put('Y1',40,24,-90);put('C23',35.8,22,90);put('C24',35.8,30,90)
for i in range(7,19):
 x=43+(i-7)*4.86;row('Q',i,x,81.5,-90)
 for h in range(2):row('R',44+2*i+h,x-1.2+2.4*h,76.4,-90)
put('R30',15.7,36.8)
for i in range(4):row('JP',i+1,15+5*i,45)

exec(open('work/blocks.py').read())
nets={};nodes={}
for n in t.findall('.//net'):
 name=n.get('name');o=p.NETINFO_ITEM(B,name);B.Add(o);nets[name]=o
 for e in n:nodes[e.get('ref'),e.get('pin')]=name
def line(a,b,layer=p.Edge_Cuts,w=.05):
 l=p.PCB_SHAPE(B);l.SetShape(p.SHAPE_T_SEGMENT);l.SetStart(pt(*a));l.SetEnd(pt(*b));l.SetLayer(layer);l.SetWidth(M(w));B.Add(l)
corn=[(0,0),(100,0),(100,100),(0,100),(0,0)]
for a,b in zip(corn,corn[1:]):line(a,b)
out=open('work/pads3','w')
for c in list(t.findall('.//comp'))+[None]*4:
 if c is not None:
  r=c.get('ref');x,y,*ang=pos[r];f=fp(c);f.SetValue(c.findtext('value'));f.SetPath(p.KIID_PATH(c.find('sheetpath').get('tstamps')+c.findtext('tstamps').split()[0]));f.SetDNP(c.find("property[@name='dnp']")!=None)
 else:
  i=len([r for r in pos if r.startswith('H')]);r='H'+str(i+1);x,y=[(5,5),(95,5),(5,95),(95,95)][i];pos[r]=(x,y);ang=[];f=p.FootprintLoad('C:/Program Files/KiCad/10.0/share/kicad/footprints/MountingHole.pretty','MountingHole_3.2mm_M3');f.SetExcludedFromBOM(True)
 f.SetFPID(p.LIB_ID(*(c.findtext('footprint') if c is not None else 'MountingHole:MountingHole_3.2mm_M3').split(':')))
 if c is None:f.SetBoardOnly(True)
 B.Add(f);f.SetReference(r);f.SetPosition(pt(x,y));f.SetOrientationDegrees(ang[0] if ang else 0);f.Value().SetVisible(False)
 ref=f.Reference();ref.SetTextSize(p.VECTOR2I(M(.85),M(.85)));ref.SetTextThickness(M(.12))
 for pad in f.Pads():
  num=pad.GetNumber();n=nodes.get((r,num))
  if n:pad.SetNet(nets[n])
  X,Y=p.ToMM(pad.GetPosition());w,h=p.ToMM(pad.GetSize())
  if round(pad.GetOrientationDegrees())%180:w,h=h,w
  print(r+'.'+num,(n or '!').replace(' ','@'),round(X-20,5),round(Y-25,5),w,h,int(pad.GetDrillSize().x>0),file=out)
out.close()
if 'pads' in sys.argv:
 for f in B.GetFootprints():
  a=f.GetBoundingBox(False,False)
  print(f.GetReference(),*[round(p.ToMM(v),3) for v in (a.GetLeft(),a.GetTop(),a.GetRight(),a.GetBottom())])
 sys.exit()
def cpu(x,y):
 return 51<=max(abs(x-440),abs(y-224))<=72 and min(abs(x-440),abs(y-224))<=55
if 'route' in sys.argv:
 for l in open('work/routes3',encoding='utf8'):
  if not l.strip():continue
  n,x,y,z,X,Y,Z,*width=l.split();x,y,z,X,Y,Z=map(int,(x,y,z,X,Y,Z))
  if z!=Z:
   tr=p.PCB_VIA(B);tr.SetPosition(pt(x/8,y/8));tr.SetWidth(M(.5));tr.SetDrill(M(.25));tr.SetLayerPair(p.F_Cu,p.B_Cu)
  else:
   tr=p.PCB_TRACK(B);tr.SetStart(pt(x/8,y/8));tr.SetEnd(pt(X/8,Y/8));tr.SetLayer([p.F_Cu,p.B_Cu,p.In2_Cu][z]);tr.SetWidth(M(float(width[0]) if width else .5 if n in ['GND','+3V3','VBUS','VDDA','VCAP1','VCAP2'] and not (z==0 and (cpu(x,y) or cpu(X,Y))) else .25))
  tr.SetNet(nets[n.replace('@',' ')]);B.Add(tr)
for n,ly in [('GND',p.In1_Cu),('+3V3',p.In2_Cu),('VBUS',p.In2_Cu)]:
 z=p.ZONE(B);z.SetLayer(ly);z.SetNet(nets[n]);z.SetLocalClearance(M(.25));z.SetMinThickness(M(.5));z.SetPadConnection(p.ZONE_CONNECTION_FULL);z.Outline().NewOutline()
 outline=corn[:-1]
 if n=='VBUS':
  z.SetAssignedPriority(2)
  outline=[(11.5,5.75),(30,5.75),(33,3),(46,3),(49,5.75),(84,6),(84,20),(90,20),(90,31),(74,31),(74,9),(46,9),(44,6.3),(34,6.3),(32,8.5),(16,8.5),(16,66.5),(11.5,66.5)]
 for x,y in outline:z.Outline().Append(pt(x,y))
 B.Add(z)
exec(open('work/s2.py').read())
cfg=json.load(open('work/basepro'))
cfg['board']['design_settings']['rules'].update({'min_clearance':0.20,'min_track_width':0.25,'min_via_diameter':0.50,'min_through_hole_diameter':0.25,'min_via_annular_width':0.12,'min_hole_clearance':0.2,'min_hole_to_hole':0.25})
cfg['net_settings']['classes'][0].update({'name':'Default','clearance':0.25,'track_width':0.35,'via_diameter':0.5,'via_drill':0.25})

p.SaveBoard(D+'.kicad_pcb',B)
pcb=Path(D+'.kicad_pcb')
pcb.write_text(pcb.read_text(encoding="utf8").replace("${KICAD10_3DMODEL_DIR}/Connector_USB.3dshapes/USB_B_Lumberg_2411_02_Horizontal.step","${KIPRJMOD}/J4-envelope.step"),encoding="utf8")
json.dump(cfg,open(D+'.kicad_pro','w'),indent=2)








