from pathlib import Path
import math,re,collections,uuid,sys,json
dest=Path('outputs/CM5300/D5/CM5300_F407.kicad_pcb')
src=Path('work/bas5').read_text(encoding='utf8')
exec(open('work/actual.py').read().split('def xy')[0].split('dest=Path')[1].split('def parse')[0] if False else 'def parse'+open('work/actual.py').read().split('def parse')[1].split('def xy')[0])
def xy(s):return tuple(round(float(c)-d,6) for c,d in zip(s.split(),[20,25]))
items=[];pts={};pads=[];names={};vs={};ids={}
def idx(n):return names.setdefault(n,len(names))
def key(n,p):return pts.setdefault((n,p),len(pts))
for line in open('work/pads3',encoding='utf8'):
 r,n,x,y,w,h,t=line.split();x,y,w,h=map(float,(x,y,w,h));n=n.split('/')[-1]
 if r.startswith('U14.'):x+=3;y+=.25
 if r.startswith('R99.'):y-=.375
 if r.startswith('R100.'):y+=.375
 pads.append((r,n,x,y,w,h,int(t)))
for raw,k,e in parse(src):
 n=e['net'][1:-1].split('/')[-1];a=key(n,xy(e['start' if k=='segment' else 'at']))
 if k=='via':vs[a]=n;l=7;b=a;w=.8
 else:b=key(n,xy(e['end']));l={'F.Cu':1,'B.Cu':2,'In2.Cu':4}[e['layer'][1:-1]];w=float(e['width'])
 if l==2 and n=='WEN':w=.25;raw=raw.replace('(width 0.35)','(width 0.25)')
 ids[e['uuid'][1:-1]]=len(items);items.append((n,l,a,b,w,raw))
def run():
 with open('work/g5','w') as f:
  for (n,(x,y)),i in pts.items():
   pin=any(math.hypot(u-x,v-y)<.106 and q==n for r,q,u,v,*_ in pads)
   print('v',x,y,int(pin or n in ('DP_J','DM_J','USB_DP','USB_DM')),int(i in vs),file=f)
  for n,l,a,b,w,s in items:print('e',idx(n),l,a,b,w/2,file=f)
  for r,n,x,y,w,h,t in pads:
   rad=min(w,h)/2 if t and not r.endswith('.1') else 0 if t else min(.25,min(w,h)*.25)
   print('p',idx(n),7 if t else 1,x,y,w/2,h/2,rad,int(r.startswith('U12.')),file=f)
 print(len(items),len(pts))
def save():
 loc=[tuple(map(float,l.split())) for l in open('work/coords5')]
 def fmt(i):return ' '.join(f'{v+d:.6f}' for v,d in zip(loc[i],(20,25)))
 def edit(m):
  n,l,a,b,w,raw=items[ids[re.search(r'\(uuid "(.*?)"',m[0])[1]]]
  if a==b:return re.sub(r'\(at [^)]*\)','(at '+fmt(a)+')',raw)
  if fmt(a)==fmt(b):return ''
  return re.sub(r'\(end [^)]*\)','(end '+fmt(b)+')',re.sub(r'\(start [^)]*\)','(start '+fmt(a)+')',raw))
 dest.write_text(re.sub(r'(?ms)^\t\((segment|via)\n.*?^\t\)\n',edit,src),encoding='utf8')
if __name__=='__main__':save() if len(sys.argv)>1 else run()
