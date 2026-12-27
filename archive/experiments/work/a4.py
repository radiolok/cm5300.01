from pathlib import Path
import math,re,collections,uuid
src=Path('outputs/CM5300/D4/CM5300_F407.kicad_pcb').read_text(encoding='utf8')
dest=Path('outputs/CM5300/D4/CM5300_F407.kicad_pcb')
def parse(s):
 return [(m[0],m[1],dict(re.findall(r'\((\w+) ([^)\n]+)\)',m[0]))) for m in re.finditer(r'(?ms)^\t\((segment|via)\n.*?^\t\)\n',s)]
def xy(a):
 x,y=map(float,a.split());return round((x-20)*16),round((y-25)*16)
power={'GND','VBUS','+3V3','VDDA','VCAP1','VCAP2'}
P=[];edges=collections.defaultdict(list);nodes=set();sym={}
for l in open('work/pads3',encoding='utf8'):
 r,n,x,y,w,h,t=l.split()
 if t=='1':
  P.append((n,float(x)*16,float(y)*16,float(w)*8,float(h)*8,int(r.endswith('.1'))))
  nodes.add((round(float(x)*16),round(float(y)*16)))
for raw,k,e in parse(src):
 n=e['net'][1:-1].split('/')[-1];sym[n]=e['net']
 if k=='via':
  a=xy(e['at']);nodes.add(a);P.append((n,*a,4,4,0));continue
 a,b=xy(e['start']),xy(e['end'])
 edges[(n,e['layer'].strip('"'))].append((a,b,float(e['width']),raw))
def paths(es):
 g=collections.defaultdict(list)
 for i,(a,b,w,s) in enumerate(es):g[a].append(i);g[b].append(i)
 ends=set(v for v in g if len(g[v])!=2 or v in nodes)
 seen=set()
 for v in sorted(ends):
  for i in g[v]:
   if i in seen:continue
   path=[v];ss=[]
   while i not in seen:
    seen.add(i);a,b,w,s=es[i];ss.append((w,s));path.append(b if a==path[-1] else a)
    if path[-1] in ends:break
    i=next(j for j in g[path[-1]] if j!=i)
   yield path,ss
 assert len(seen)==len(es)
B=[];fixed=[]
for (n,l),es in edges.items():
 if l!='B.Cu':continue
 if n in power:
  fixed.extend((n,*a,*b,w) for a,b,w,_ in es);continue
 for path,ss in paths(es):
  B.append((n,path,ss))
if __name__=='__main__':
 with open('work/bottom','w') as f:
  for a in P:print('p',*a,file=f)
  for a in fixed:print('f',*a,file=f)
  for n,path,ss in B:print('c',n,min(w for w,_ in ss),*(c for pt in path for c in pt),file=f)
 print(len(B),sum(len(set(w for w,_ in ss))>1 for n,path,ss in B))
 for layer in ['F.Cu','In2.Cu']:
  print(layer,[(n,len(ss)) for (n,l),es in edges.items() if l==layer and n not in power for path,ss in paths(es) if len(set(w for w,_ in ss))>1])
smd={}
for l in open('work/pads3',encoding='utf8'):
 r,n,x,y,w,h,t=l.split()
 if t=='0':smd[round(float(x)*8)*2,round(float(y)*8)*2]=(r,n.split('/')[-1],float(w),float(h))
nodes.update(smd)
def check(path):
 a,b=path[:2]
 if a not in smd:return 0
 r,n,w,h=smd[a];dx=abs(a[0]-b[0]);dy=abs(a[1]-b[1])
 return 1 if dx*dy else 2 if max(dx,dy)<(w if dx else h)*8+.5 else 0
if __name__=='__main__':
 for test in (1,2):
  print(test,[smd[x[0]][0] for (n,l),es in edges.items() if l=='F.Cu' for path,ss in paths(es) for x in (path,path[::-1]) if check(x)==test])

