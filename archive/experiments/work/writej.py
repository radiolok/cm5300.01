from pathlib import Path
import uuid,re
pads={r:(n,float(x),float(y)) for r,n,x,y,*_ in (l.split() for l in open('work/pads3',encoding='utf8'))}
src=Path('work/j2before.kicad_pcb').read_text(encoding='utf8')
dest=Path('outputs/CM5300/D3/CM5300_F407.kicad_pcb')
def pt(x,y):return f'{x+20:.6f} {y+25:.6f}'
segs=[];names=set()
for i,q in enumerate([5,17,18,6,16,15,7,8,9,10,11,12,13,14]):
 n,x0,y0=pads[f'J2.{2*i+1}'];nn,u,v=pads[f'Q{q}.3'];assert n==nn;names.add(n)
 x=x0+1.27;y=91.25
 exec(Path('work/j2.py').read_text().split('x=x0+1.27;y=91.25;u,v=xy(c)')[1].split(' for j,')[0].replace('\n ','\n'))
 for j,(start,end) in enumerate(zip(w,w[1:])):
  if pt(*start)==pt(*end):continue
  segs.append(f'\t(segment (start {pt(*start)}) (end {pt(*end)}) (width {.25 if j<2 else .35}) (layer "F.Cu") (net "{n}") (uuid "{uuid.uuid4()}"))')
def drop(m):
 return '' if re.search(r'\(net "([^"]+)"',m[0])[1] in names else m[0]
s=re.sub(r'(?ms)^\t\((?:segment|via)\n.*?^\t\)\n',drop,src)
k=s.index('\t(segment\n')
dest.write_text(s[:k]+'\n'.join(segs)+'\n'+s[k:],encoding='utf8')
