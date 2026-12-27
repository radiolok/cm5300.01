exec(open('work/wide.py').read().split('for i in sorted')[0].replace('w=','w=').replace("1 if narrow or n not in power else 2","float(args[6])*4"))
import heapq,functools
poly=[tuple(map(float,l.split())) for l in open('work/poly')]
@functools.lru_cache(None)
def crossings(y):
 return sorted(a+(c-a)*(y-b)/(d-b) for (a,b),(c,d) in zip(poly,poly[1:]+poly[:1]) if min(b,d)<=y<max(b,d))
def inside(x,y):
 return sum(i<x for i in crossings(y))%2
@functools.lru_cache(None)
def legal(x,y,z):
 for j in bins[x//40,y//40]:
  n,a,b,c,d,zz,r,t=boxes[j]
  if z!=-1 and zz not in (-1,z) or n=='+3V3' and (z!=-1 or t=='t'):continue
  if t in ['m','p']:dd=math.hypot(max(a-x,0,x-c),max(b-y,0,y-d))
  else:dd=pt(x,y,a,b,c,d)
  if dd<4.06+r:return False
 return True
def route(group):
 q=[];best={}
 for a,b in group:
  for z in [0,1]:heapq.heappush(q,(0,a,b,z,0,0,[(a,b)]))
 while q:
  cost,x,y,z,u,v,points=heapq.heappop(q)
  if (x,y,z) in best:continue
  best[x,y,z]=cost
  if (x,y) in connected or inside(x,y) and legal(x,y,-1):
   if (x,y) not in connected:print('+3V3',x,y,0,x,y,1)
   for (a,b),(c,d) in zip(points,points[1:]):print('+3V3',a,b,z,c,d,z,0.5)
   return
  for i in range(-1,2):
   for j in range(-1,2):
    a=x+i;b=y+j
    if (a,b,z) in best or not legal(a,b,z):continue
    heapq.heappush(q,(cost+(14 if i*j else 10)+(0 if (i,j)==(u,v) else 17),a,b,z,i,j,(points[:-1] if (i,j)==(u,v) else points)+[(a,b)]))
 print('blocked',group,file=sys.stderr)
connected={(int(x),int(y)) for k,x,y in (l.split() for l in open('work/zone')) if k=='True'}
for group in __import__('ast').literal_eval(open('work/groups').read()):route(group)

