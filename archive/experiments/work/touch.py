from actual import *
old=set();out=[]
def route(n,w,*ps):
 for a,b in zip(ps,ps[1:]):
  def fmt(v):return f'{v[0]/16+20:.6f} {v[1]/16+25:.6f}'
  out.append(f'\t(segment (start {fmt(a)}) (end {fmt(b)}) (width {w}) (layer "F.Cu") (net {sym[n]}) (uuid "{uuid.uuid4()}"))')
def drop(n,a,b):
 for u,v,w,s in edges[n,'F.Cu']:
  if {u,v}=={a,b}:old.add(s);return
 raise ValueError((n,a,b))
for n in ('DP_J','DM_J','USB_DM','USB_DP','VCAP1'):
 old.update(s for _,_,_,s in edges[n,'F.Cu'])
route('USB_DP',.25,(1002,384),(1054,384),(1070,368),(1090,368))
route('USB_DM',.25,(1002,392),(1046,392),(1070,416),(1090,416))
route('DP_J',.35,(1118,368),(1134,368),(1198,432),(1298,432),(1318,452),(1388,452),(1408,472))
route('DM_J',.35,(1118,416),(1166,416),(1214,464),(1282,464),(1290,472),(1376,472))
drop('GND',(334,1070),(350,1054))
route('GND',.5,(334,1070),(346,1070),(350,1066),(350,1054))
drop('VDDA',(624,620),(654,590));drop('VDDA',(654,590),(654,570))
route('VDDA',.5,(624,620),(624,605),(638,591),(654,591),(654,570))
drop('VDDA',(654,570),(676,592));drop('VDDA',(676,592),(708,592))
route('VDDA',.5,(654,591),(655,592),(708,592))
route('VCAP1',.5,(944,624),(957,624),(968,613),(968,592))
route('VCAP1',.25,(968,592),(968,570))
drop('FWD',(702,988),(720,1006))
route('FWD',.25,(702,988),(702,1001),(707,1006),(720,1006))
route('TX9',.35,(885,940),(885,925))
s=re.sub(r'(?ms)^\t\(segment\n.*?^\t\)\n',lambda m:'' if m[0] in old else m[0],src)
k=s.index('\t(via\n')
dest.write_text(s[:k]+'\n'.join(out)+'\n'+s[k:],encoding='utf8')
