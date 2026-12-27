from make5 import *
loc=[tuple(round(float(v),6) for v in l.split()) for l in open('work/coords5')]
orig=list(pts)
def fmt(a):return f'{a[0]+20:.6f} {a[1]+25:.6f}'
attempt=json.loads(Path('work/try5').read_text()) if Path('work/try5').exists() else {}
if len(sys.argv)>1:
 d=json.load(open('work/dd5.json',encoding='utf8'));mapping=json.loads(Path('work/map5').read_text());bad=set()
 for z in d['violations']:
  for j in z['items']:
   if j['uuid'] in mapping:bad.add(mapping[j['uuid']])
 print('retry',bad)
 for i in bad:attempt[i]=attempt.get(i,0)+1
 Path('work/try5').write_text(json.dumps(attempt))
mapping={}
def edit(m):
 raw=m[0];uid=re.search(r'\(uuid "(.*?)"',raw)[1]
 if uid not in ids or items[ids[uid]][1]==7:return raw
 i=ids[uid];n,l,a,b,w,_=items[i];A,B=loc[a],loc[b];x,y=A;u,v=B;dx=u-x;dy=v-y
 dd=min(abs(dx),abs(dy));dif=abs(abs(dx)-abs(dy))
 if min(dd,dif)<.00001:return raw
 rx=math.copysign(dd,dx);ry=math.copysign(dd,dy)
 opts=[(u-rx,v-ry),(x+rx,y+ry)]
 if (orig[a][1][0]!=orig[b][1][0] and orig[a][1][1]!=orig[b][1][1]) ^ (b in vs):opts.reverse()
 k=attempt.get(str(i),0)
 if k>=2:
  if k>=5 or min(dd,dif)<.02:return raw
  t=[.5,.25,.75][k-2];R=opts[0];X=x+(R[0]-x)*t;Y=y+(R[1]-y)*t
  path=[A,(X,Y),(X+opts[1][0]-x,Y+opts[1][1]-y),B]
 else:path=[A,opts[k],B]
 out=''
 for j,(c,d) in enumerate(zip(path,path[1:])):
  nu=uid if j==0 else str(uuid.uuid4());mapping[nu]=str(i)
  out+=re.sub(r'\(end [^)]*\)','(end '+fmt(d)+')',re.sub(r'\(start [^)]*\)','(start '+fmt(c)+')',raw)).replace(uid,nu)
 return out
s=re.sub(r'(?ms)^\t\(segment\n.*?^\t\)\n',edit,dest.read_text(encoding='utf8'))
Path('work/map5').write_text(json.dumps(mapping))
dest.write_text(s,encoding='utf8')
