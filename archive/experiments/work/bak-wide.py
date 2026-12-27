import sys,math,collections
from pathlib import Path
src=Path('work/'+sys.argv[1])
power={'GND','VBUS','+3V3','VCAP1','VCAP2','VDDA'}
pads=[];tracks=[];vias=[];boxes=[];bins=collections.defaultdict(list)
def area(a,b,c,d):
 for i in range(math.floor((min(a,c)-12)/40),math.floor((max(a,c)+12)/40)+1):
  for j in range(math.floor((min(b,d)-12)/40),math.floor((max(b,d)+12)/40)+1):yield i,j
def add(n,x,y,X,Y,z,w,t):
 boxes.append([n,x,y,X,Y,z,w,t])
 for k in area(x,y,X,Y):bins[k].append(len(boxes)-1)
for l in open('work/pads3',encoding='utf8'):
 r,n,x,y,w,h,t=l.split();x,y,w,h=float(x)*8,float(y)*8,float(w)*4,float(h)*4
 add(n,x-w,y-h,x+w,y+h,-1 if t=='1' else 0,0,'m' if r.startswith('U12.') else 'p')
def pt(x,y,a,b,c,d):
 u,v=c-a,d-b
 t=min(1,max(0,((x-a)*u+(y-b)*v)/(u*u+v*v or 1)))
 return math.hypot(x-a-t*u,y-b-t*v)
def dist(x,y,X,Y,a,b,c,d,p):
 if p in ['p','m']:
  return min(pt(a,b,x,y,X,Y),pt(c,d,x,y,X,Y),pt(a,d,x,y,X,Y),pt(c,b,x,y,X,Y),*(math.hypot(max(a-u,0,u-c),max(b-v,0,v-d)) for u,v in [(x,y),(X,Y)]))
 return min(pt(a,b,x,y,X,Y),pt(c,d,x,y,X,Y),pt(x,y,a,b,c,d),pt(X,Y,a,b,c,d))
def cpu(x,y):
 u,v=abs(x-440),abs(y-224)
 return 51<=max(u,v)<=72 and min(u,v)<=55
for l in src.read_text(encoding='utf8').splitlines():
 if not l.strip():continue
 n,*args=l.split();x,y,z,X,Y,Z=map(int,args[:6])
 if z!=Z:
  add(n,x,y,x,y,-1,2,'v');vias.append(l);continue
 if x==X and y==Y:continue
 narrow=z==0 and (cpu(x,y) or cpu(X,Y))
 tracks.append(len(boxes));add(n,x,y,X,Y,z,1 if narrow or n not in power else 2,'t')
def space(i):
 n,x,y,X,Y,z,w,t=boxes[i];limit=20
 for j in set(j for k in area(x,y,X,Y) for j in bins[k]):
  nn,a,b,c,d,zz,r,p=boxes[j]
  if n==nn or zz not in (-1,z) or min(x,X)>max(a,c)+13 or min(y,Y)>max(b,d)+13 or max(x,X)<min(a,c)-13 or max(y,Y)<min(b,d)-13:continue
  limit=min(limit,dist(x,y,X,Y,a,b,c,d,p)-r-2)
 return limit
for i in sorted(tracks,key=lambda i:(boxes[i][0] not in power,-math.dist(boxes[i][1:3],boxes[i][3:5]))):
 n,x,y,X,Y,z,w,t=boxes[i]
 lim=space(i)
 for a in ([4,3,2,1.4] if n in power else [1.4]):
  if a>w and lim>=a-.000001 and min(x,y,X,Y,800-x,800-y,800-X,800-Y)>=4+a:
   boxes[i][6]=a;break
tot=collections.Counter()
with open('work/routes3','w',encoding='utf8') as f:
 for i in tracks:
  n,x,y,X,Y,z,w,t=boxes[i]
  print(n,x,y,z,X,Y,z,w/4,file=f)
  tot[n in power,w/4]+=round(math.hypot(X-x,Y-y)/8,2)
  if w<2 and n in power:print(n,x,y,X,Y,w/4)
 for l in vias:print(l,file=f)
print({str(k):round(v,1) for k,v in tot.items()})
