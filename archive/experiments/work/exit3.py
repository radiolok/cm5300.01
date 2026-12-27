exec(open('work/touch.py').read().split("for n in ('DP_J'")[0])
def fix(n,a,i,*ps):
 for path,ss in paths(edges[n,'F.Cu']):
  if path[-1]==a:path.reverse();ss.reverse()
  if len(path)<=i or path[0]!=a:continue
  old.update(s for w,s in ss[:i])
  route(n,ss[-1][0] if False else ss[i-1][0],a,*ps,path[i])
  return
 raise ValueError(n)
fix('SWCLK',(976,326),3,(976,314))
fix('WOFF',(940,966),3)
fix('DR',(374,1138),3,(355,1138),(350,1143))
fix('DR',(334,1190),3,(334,1180),(343,1171))
fix('VDDA',(708,592),3,(723,592),(730,585))
exec('s=re.sub'+open('work/touch.py').read().split('s=re.sub')[1])
