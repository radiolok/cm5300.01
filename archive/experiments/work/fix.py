from actual import *
exec(open('work/touch.py').read().split("for n in ('DP_J'")[0])
for n in ['DM_J','VCAP1']:
 old.update(s for _,_,_,s in edges[n,'F.Cu'])
route('DM_J',.35,(1118,416),(1150,416),(1198,464),(1282,464),(1290,472),(1376,472))
route('VCAP1',.5,(944,624),(944,611),(963,592))
route('VCAP1',.25,(963,592),(968,587),(968,570))
for a,b,w,s in edges['FWD','F.Cu']:
 if (702,988) in [a,b] or (707,1006) in [a,b]:old.add(s)
route('FWD',.25,(702,962),(702,988),(714,1000),(714,1006),(720,1006))
exec('s=re.sub'+open('work/touch.py').read().split('s=re.sub')[1])

