from pathlib import Path
from collections import defaultdict,Counter
from math import hypot
L=Path('work/clean').read_text(encoding='utf8').splitlines()
res=[];adj=defaultdict(dict);anchors=set()
def save(n,a,b,w):
 if a!=b:res.append(' '.join(map(str,(n,*a,*b,w))).strip())
def route(n,w,*ps):
 for a,b in zip(ps,ps[1:]):save(n,(*a,0),(*b,0),w)
route('DM_J',.35,(559,208),(575,208),(599,232),(633,232),(637,236),(688,236))
route('DP_J',.35,(559,184),(577,202),(578,202),(592,216),(649,216),(659,226),(694,226),(704,236))
for l in open('work/pads3',encoding='utf8'):
 r,n,x,y,_,_,th=l.split()
 for z in range(2 if th=='1' else 1):anchors.add((n,int(float(x)*8+.5),int(float(y)*8+.5),z))
for l in L:
 n,*q=l.split();x,y,z,X,Y,Z=map(int,q[:6])
 if z!=Z:
  res.append(l)
  for layer in (z,Z):anchors.add((n,x,y,layer))
  continue
 if n in ('DP_J','DM_J'):continue
 w=float(q[6])
 if n in ('GND','+3V3','VBUS','VDDA','VCAP1','VCAP2'):
  if n=='VCAP1' and w==.25:
   route(n,.5,(484,300),(484,296));route(n,.25,(484,296),(484,285));continue
  if n=='VCAP2' and x==520 and y==173:
   route(n,.5,(520,173),(514,179));route(n,.25,(514,179),(509,184));continue
  if n=='VDDA' and x==364 and y==267:
   route(n,.5,(364,267),(368,263));route(n,.25,(368,263),(371,260));continue
  res.append(l);continue
 d=max(abs(x-X),abs(y-Y))
 a=(n,x,y,z)
 for k in range(1,d+1):
  b=(n,x+(X-x)*k//d,y+(Y-y)*k//d,z)
  adj[a][b]=adj[b][a]=max(adj[a].get(b,0),w);a=b
# remove loops within one net, accounting for via connectivity
parent={}
def root(a):
 if a not in parent:parent[a]=a
 while parent[a]!=a:
  parent[a]=parent[parent[a]];a=parent[a]
 return a
for a in anchors:
 for z in (0,1,2):
  b=(*a[:3],z)
  if b in anchors:parent[root(a)]=root(b)
for a in list(adj):
 for b in list(adj[a]):
  if a>=b:continue
  if root(a)==root(b):del adj[a][b],adj[b][a]
  else:parent[root(a)]=root(b)
todo=list(adj)
while todo:
 a=todo.pop()
 if a not in anchors and len(adj[a])==1:
  b=next(iter(adj[a]));del adj[a][b],adj[b][a];todo.append(b)
def direct(a,b):return b[1]-a[1],b[2]-a[2]
def stop(a):
 if len(adj[a])!=2 or a in anchors:return True
 b,c=adj[a];return direct(b,a)!=direct(a,c) or adj[a][b]!=adj[a][c]
ends=set(a for a in adj if stop(a))
for a in adj:
 if a not in ends:continue
 while adj[a]:
  b,w=adj[a].popitem();del adj[b][a]
  while b not in ends:
   c=next(iter(adj[b]));del adj[b][c],adj[c][b];b=c
  save(a[0],a[1:],b[1:],w)
Path('work/routes3').write_text('\n'.join(res)+'\n',encoding='utf8')

