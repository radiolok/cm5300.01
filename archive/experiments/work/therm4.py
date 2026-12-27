import pcbnew as p,math,collections
b=p.LoadBoard('outputs/CM5300/D4/CM5300_F407.kicad_pcb')
tot=collections.Counter()
for z in b.Zones():
 n=z.GetNetname();poly=z.GetFilledPolysList(z.GetLayer())
 for f in b.GetFootprints():
  for a in f.Pads():
   if a.GetNetname()!=n or not a.GetDrillSize().x:continue
   x,y=p.ToMM(a.GetPosition());r=p.ToMM(a.GetSize().x)/2
   samples=[]
   for i in range(360):
    h=i*math.pi/180;u,v=math.cos(h),math.sin(h)
    radius=r+.15 if a.GetShape()==p.PAD_SHAPE_CIRCLE else (r+.15)/max(abs(u),abs(v))
    samples.append(poly.Contains(p.VECTOR2I(p.FromMM(x+u*radius),p.FromMM(y+v*radius))))
   count=sum(v and not samples[i-1] for i,v in enumerate(samples))
   tot[n,count]+=1
   if count!=4:print(n,f.GetReference(),a.GetNumber(),count,sum(samples),a.GetShape())
print(tot)
