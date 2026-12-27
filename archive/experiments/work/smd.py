from width import *
import sys
groups=[]; out=[];old=set()
jp=['URV','USZ','URZ','ISZ','STZ','WDP']+['WD'+str(i) for i in range(8)]
def put(n,l,w,a,b):
 if a==b:return
 def fmt(v):return f'{v[0]/16+20:.6f} {v[1]/16+25:.6f}'
 out.append(f'\t(segment (start {fmt(a)}) (end {fmt(b)}) (width {w}) (layer "{l}") (net {sym[n]}) (uuid "{uuid.uuid4()}"))')
def ispin(a,n):
 return a in smd and smd[a][1]==n
def padsize(a,n,l):
 if l!='F.Cu' or not ispin(a,n):return (0,0)
 r,_,w,h=smd[a]
 return (math.ceil(w*8+2),math.ceil(h*8+2))
with open('work/wi','w') as f:
 for a in P:print('p',*a,0,0,file=f)
 for line in open('work/pads3',encoding='utf8'):
  r,n,x,y,w,h,t=line.split()
  if t=='0':print('p',n.split('/')[-1],float(x)*16,float(y)*16,float(w)*8,float(h)*8,1,1,int(r.startswith('U12.')),file=f)
 for (n,l),es in edges.items():
  if l not in ('F.Cu','B.Cu'):continue
  if n in jp:
   if l=='F.Cu':
    for _,_,_,s in es:old.add(s)
   continue
  for path,ss in paths(es):
   idx=len(groups);groups.append((n,l,path,ss))
   print('t',idx,n,int(l=='F.Cu'),*padsize(path[0],n,l),*padsize(path[-1],n,l),len(ss),*path[0],*(v for a,(w,s) in zip(path[1:],ss) for v in [*a,w]),file=f)
if len(sys.argv)<2:quit()
for ln in open('work/wo'):
 idx,w,*vals=ln.split();n,l,path,ss=groups[int(idx)];w=float(w)
 if w==0:continue
 if w<0:
  for a,b,(ww,s) in zip(path,path[1:],ss):
   old.add(s);put(n,l,-w,a,b)
 else:
  old.update(s for _,s in ss)
  pts=list(zip(*[iter(map(int,vals))]*2))
  assert pts[0]==path[0] and pts[-1]==path[-1]
  for a,b in zip(pts,pts[1:]):put(n,l,w,a,b)
for i,n in enumerate(jp):
 x0=48+2.54*i;x=x0+1.27;y=91.25
 u,v=next((float(q[2]),float(q[3])) for q in (l.split() for l in open('work/pads3',encoding='utf8')) if q[0].startswith('Q') and q[1]==n)
 ps=[(x0,95),(x,93.73),(x,y)]
 if i in (0,1,2,3,10,11,12,13):
  lane={0:90.35,1:87.45,2:86.63,3:85.81,10:86.4,11:87.45,12:88.55,13:89.65}[i]
  sign=1 if i>=10 else -1
  ps.extend([(x+sign*(y-lane),lane),(u-sign*(lane-v-1.25),lane),(u,v+1.25)])
 else:ps.append((u,y-abs(u-x)))
 ps.append((u,v))
 for j,(a,b) in enumerate(zip(ps,ps[1:])):put(n,'F.Cu',.25 if j<2 else .35,[c*16 for c in a],[c*16 for c in b])
s=re.sub(r'(?ms)^\t\(segment\n.*?^\t\)\n',lambda m:'' if m[0] in old else m[0],src)
k=s.index('\t(via\n')
s=s[:k]+'\n'.join(out)+'\n'+s[k:]
dest.write_text(s.replace('(connect_pads yes','(connect_pads').replace('(thermal_gap 0.5)','(thermal_gap 0.3)'),encoding='utf8')
