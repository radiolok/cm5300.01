import pcbnew as p
from pathlib import Path
src=Path('work/j2before.kicad_pcb')
dest=Path('outputs/CM5300/D3/CM5300_F407.kicad_pcb')
b=p.LoadBoard(str(src))
def pad(r,i):return b.FindFootprintByReference(r).FindPadByNumber(str(i))
def xy(a):
 x,y=p.ToMM(a.GetPosition());return round(x-20,6),round(y-25,6)
def pt(x,y):return p.VECTOR2I(round((x+20)*1e6),round((y+25)*1e6))
pins=[(pad('J2',i*2+1),pad('Q'+str(q),3)) for i,q in enumerate([5,17,18,6,16,15,7,8,9,10,11,12,13,14])]
names={a.GetNetname() for a,c in pins}
assert len(names)==14 and all(a.GetNetname()==c.GetNetname() for a,c in pins)
for t in list(b.GetTracks()):
 if t.GetNetname() in names:b.Remove(t)
for i,(a,c) in enumerate(pins):
 x0,y0=xy(a);x=x0+1.27;y=91.25;u,v=xy(c)
 w=[(x0,y0),(x,93.73),(x,y)]
 if i<3 or i>=11:
  lane=[90.35,86.8,86][i] if i<3 else 85.9+i-9
  sign=1 if i>=11 else -1
  w.extend([(x+sign*(y-lane),lane),(u-sign*(lane-v),lane)])
 else:w.append((u,y-abs(u-x)))
 w.append((u,v))
 for j,(start,end) in enumerate(zip(w,w[1:])):
  if pt(*start)==pt(*end):continue
  t=p.PCB_TRACK(b);t.SetLayer(p.F_Cu);t.SetNet(a.GetNet());t.SetWidth(p.FromMM(.25 if j<2 else .35));t.SetStart(pt(*start));t.SetEnd(pt(*end));b.Add(t)
p.SaveBoard(str(dest),b)

