import pcbnew as p,csv,collections
from pathlib import Path
D=Path('outputs/CM5300/D3')
power={'GND','VBUS','+3V3','VDDA','VCAP1','VCAP2'}
def data(d):
 b=p.LoadBoard(str(d/'CM5300_F407.kicad_pcb'))
 a=collections.defaultdict(float);v=collections.Counter();width=collections.Counter();layers=collections.Counter()
 for t in b.GetTracks():
  n=t.GetNetname().split('/')[-1]
  if isinstance(t,p.PCB_VIA):v[n]+=1;continue
  l=p.ToMM(t.GetLength());a[n]+=l;width[n in power,p.ToMM(t.GetWidth())]+=l;layers[n in power,t.GetLayerName()]+=l
 print(d,len(a),sum(a.values()),sum(v.values()),'signal',sum(a[n] for n in a if n not in power),sum(v[n] for n in a if n not in power))
 print(width,layers)
 return a,v,{f.GetReference():(p.ToMM(f.GetPosition()),f.GetOrientationDegrees()) for f in b.GetFootprints()}
a,v,x=data(D.parent/'D2');b,w,y=data(D)
print('moved',len([i for i in x if x[i]!=y[i]]))
assert set(a)==set(b) and all(x[i]==y[i] for i in x if i[0] in 'JH' and not i.startswith('JP'))
print('shorter eq longer',*(sum(1 for n in b if n not in power and op(round(b[n]-a[n],2))) for op in [lambda x:x<0,lambda x:x==0,lambda x:x>0]))
with open(D/'D2-D3.csv','w',encoding='utf-8-sig',newline='') as f:
 c=csv.writer(f,delimiter=';');c.writerow(['Сеть','Тип','D2 мм','D3 мм','Δ мм','D2 переходы','D3 переходы','Δ переходов'])
 for n in sorted(a,key=lambda n:b[n]-a[n]):c.writerow([n,'Питание' if n in power else 'Сигнал',*[('%.2f'%z).replace('.',',') for z in (a[n],b[n],b[n]-a[n])],v[n],w[n],w[n]-v[n]])
print([(n,round(a[n],1),round(b[n],1),v[n],w[n]) for n in ['TX2','TX4','REW','OK','RESET_N','D0','IN0']])

