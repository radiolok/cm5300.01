from collections import defaultdict
from math import hypot
import sys
def stats(i):
 a=defaultdict(float);v=defaultdict(int)
 for l in open('work/routes'+i,encoding='utf8'):
  if not l.strip():continue
  n,*q=l.split();n=n.split('/')[-1];x,y,z,X,Y,Z=map(int,q[:6])
  if z==Z:a[n]+=hypot(x-X,y-Y)/8
  else:v[n]+=1
 print(i,round(sum(a.values())),sum(v.values()),'signal',round(sum(d for n,d in a.items() if n not in ['+3V3','VBUS','GND','VDDA'])),sum(d for n,d in v.items() if n not in ['+3V3','VBUS','GND','VDDA']))
 print(sorted(((round(d,1),n,v[n]) for n,d in a.items()),reverse=True)[:10])
 return a,v
if __name__=='__main__':
 for i in sys.argv[1:]:stats(i)

