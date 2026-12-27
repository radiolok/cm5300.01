import pcbnew as p,collections,math
b=p.LoadBoard('outputs/CM5300/D4/CM5300_F407.kicad_pcb')
zs=[(z.GetNetname(),z.GetFilledPolysList(z.GetLayer())) for z in b.Zones()]
results=collections.Counter()
for t in b.GetTracks():
 if isinstance(t,p.PCB_VIA):continue
 n=t.GetNetname().split('/')[-1];l=t.GetLayer()
 if l!=p.B_Cu and n not in ['USB_DP','USB_DM','DP_J','DM_J','OSC_IN','OSC_OUT']:continue
 a=t.GetStart();d=t.GetEnd()-a;L=p.ToMM(t.GetLength());count=math.ceil(L*12)
 for i in range(count):
  pos=p.VECTOR2I(int(a.x+d.x*(i+.5)/count),int(a.y+d.y*(i+.5)/count))
  if not any(poly.Contains(pos) for name,poly in zs if (name=='GND')==(l==p.F_Cu)):results[n]+=L/count
print(results.most_common(10));print({n:results[n] for n in ('USB_DP','USB_DM','DM_J','DP_J','OSC_IN','OSC_OUT','SEL','NW','TX5','TX6')})
