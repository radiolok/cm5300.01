from a4 import *
import subprocess,sys
proc=subprocess.Popen(['java','-cp','work','Path4'],text=True,stdin=subprocess.PIPE,stdout=subprocess.PIPE)
layers=['F.Cu','B.Cu','In2.Cu']
pads=[]
for line in open('work/pads3',encoding='utf8'):
 r,n,x,y,w,h,t=line.split();x,y,w,h=float(x)*16,float(y)*16,float(w)*8,float(h)*8
 pads.append((n.split('/')[-1],(3 if int(t) else 0,x-w,y-h,x+w,y+h,0,1)))
tracks=[]
for raw,k,e in parse(src):
 n=e['net'][1:-1].split('/')[-1];sym[n]=e['net']
 if k=='via':
  a=xy(e['at']);tracks.append((n,3,a,a,4,raw))
 else:tracks.append((n,layers.index(e['layer'][1:-1]),xy(e['start']),xy(e['end']),float(e['width'])*8,raw))
def run(n,targets=None):
 global tracks
 adj=collections.defaultdict(list);vias={}
 for t in tracks:
  q,l,a,b,r,s=t
  if n!=q:continue
  if l==3:vias[a]=t
  else:adj[a].append(t);adj[b].append(t)
 ends={a for a in adj if len(adj[a])!=2 or a in smd}
 seen=set()
 for start in sorted(ends):
  for t in adj[start]:
   if t in seen:continue
   chain=[];ps=[start]
   while t not in seen:
    chain.append(t);seen.add(t);a,b=t[2:4];ps.append(b if a==ps[-1] else a)
    if ps[-1] in ends:break
    t=next(i for i in adj[ps[-1]] if i!=t)
   if len(chain)<3 or any(p in vias for p in (start,ps[-1])):continue
   if targets and start not in targets and ps[-1] not in targets:continue
   for rev in range(2):
    if ps[0] in smd and len(chain)>1:
     a,b=ps[:2];w,h=smd[a][2:];dx,dy=b[0]-a[0],b[1]-a[1]
     if w>h and not dx:dx=1 if a[0]==592 else -1;dy=0
     if dx*dy or chain[0][1]!=0:break
     req=round(8*max(w,h))+2
     if max(abs(dx),abs(dy))>=req and b not in vias:chain.pop(0);ps.pop(0)
     else:
      ps[0]=(a[0]+int(math.copysign(req,dx)) if dx else a[0],a[1]+int(math.copysign(req,dy)) if dy else a[1])
    chain.reverse();ps.reverse()
   else:
    if len(chain)<2:continue
    a,b=ps[0],ps[-1];u,v=chain[0][1],chain[-1][1]
    if u or v:continue
    discard=set(chain)|{vias[p] for p in ps[1:-1] if p in vias}
    rest=[t for t in tracks if t not in discard]
    def metrics(ts):
     length=sum(math.dist(t[2],t[3]) for t in ts);holes=sum(t[1]==3 for t in ts);inner=sum(math.dist(t[2],t[3]) for t in ts if t[1]==2)
     return length,holes,inner
    length,holes,inner=metrics(discard)
    if not holes and length<65:continue
    data=['r']
    for q,c in pads:data.append(' '.join(map(str,(*c,int(q==n)))))
    for q,l,c,d,r,s in rest:data.append(' '.join(map(str,(l,*c,*d,r,0,int(q==n)))))
    proc.stdin.write('\n'.join(data)+'\n')
    def key(t):return t[0]+95*t[1]+.28*t[2]+3*len(discard)
    best=key((length,holes,inner));winner=None
    for w in [.35,.25]:
     if w==.25 and winner and metrics(winner)[1]==0:break
     for extra in ([7,1] if inner else [7]):
      print('q',a[0]+1601*a[1],b[0]+1601*b[1],int(best*11+300),2 if w==.35 else 3,extra,file=proc.stdin,flush=True)
      path=[tuple(map(int,x.split(','))) for x in proc.stdout.readline().split()]
      if not path:continue
      ts=[]
      def add(l,c,d):
       if l==3 or c!=d:ts.append((n,l,c,d,4 if l==3 else w*8,''))
      for c,d in zip(path,path[1:]):add(3 if c[2]!=d[2] else c[2],c[:2],d[:2])
      for j in [0,-1]:
       c,d=chain[j][2:4];orig=c if c not in ps[1:-1] else d
       add(0,orig,ps[j])
      L,H,I=metrics(ts)
      if H>holes or L>length+min(55,(holes-H)*55) or I>inner+1 or any(l==3 and c in smd for _,l,c,d,r,s in ts):continue
      score=L+95*H+.28*I+3*len(ts)+(14 if w==.25 and all(t[4]>2 for t in chain) else 0)
      if score<best-1:
       best=score;winner=ts
    if winner:
     print(n,tuple(round(x/16,2) if i!=1 else x for i,x in enumerate(metrics(discard))),'->',tuple(round(x/16,2) if i!=1 else x for i,x in enumerate(metrics(winner))),len(discard),len(winner),flush=True)
     tracks=rest+winner
for n in sys.argv[1:]:run(n)
def fmt(a):return f'{a[0]/16+20:.6f} {a[1]/16+25:.6f}'
out=[]
for n,l,a,b,r,raw in tracks:
 if raw:out.append(raw);continue
 attr=f'(net {sym[n]}) (uuid "{uuid.uuid4()}"))\n'
 out.append(('\t(via (at '+fmt(a)+') (size 0.5) (drill 0.25) (layers "F.Cu" "B.Cu") ' if l==3 else f'\t(segment (start {fmt(a)}) (end {fmt(b)}) (width {r/8}) (layer "{layers[l]}") ')+attr)
s=re.sub(r'(?ms)^\t\((segment|via)\n.*?^\t\)\n','',src)
k=s.index('\t(zone\n');dest.write_text(s[:k]+''.join(out)+s[k:],encoding='utf8')
