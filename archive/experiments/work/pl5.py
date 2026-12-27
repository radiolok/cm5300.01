import pcbnew as p,sys,collections
b=p.LoadBoard('outputs/CM5300/D5/CM5300_F407.kicad_pcb')
z=next(i for i in b.Zones() if i.GetNetname()=='+3V3')
o=z.GetFilledPolysList(p.In2_Cu)
vs=collections.defaultdict(list)
for i in list(b.GetTracks())+[v for f in b.GetFootprints() for v in f.Pads() if v.GetDrillSize().x]:
 if i.GetNetname()!='+3V3' or not i.IsOnLayer(p.In2_Cu):continue
 q=i.GetPosition();x,y=p.ToMM(q)
 ix=next((k for k in range(o.OutlineCount()) if o.Contains(q,k,10000)),-1)
 vs[ix].append((round((x-20)*8),round((y-25)*8)))
print([(j,v) for j,v in vs.items() if len(v)<30]);open('work/gps5','w').write(repr([v for v in vs.values() if len(v)<15]))
k=max(vs,key=lambda k:len(vs[k]))
with open('work/zone','w') as f:
 for j in vs:
  for a in vs[j]:print(j==k,*a,file=f)
 c=o.COutline(k)
 print(c.PointCount())
 with open('work/poly','w') as t:
  for v in range(c.PointCount()):
   x,y=p.ToMM(c.CPoint(v));print((x-20)*8,(y-25)*8,file=t)


