from make5 import *
d=json.load(open('work/dd5.json',encoding='utf8'))
for z in d['violations']+d['unconnected_items']:
 if z['type']=='silk_edge_clearance':continue
 print(z['description'][-13:],*(str(ids.get(i['uuid'],'-'))+':'+i['description'].split(' на ')[0]+' '+str(tuple(round(v,2) for v in i['pos'].values())) for i in z['items']))
loc=[tuple(map(float,l.split())) for l in open('work/coords5')]
print('off angle',collections.Counter(round(min(abs(x),abs(y),abs(abs(x)-abs(y))),2) for n,l,a,b,w,s in items if a!=b for x,y in [(loc[b][0]-loc[a][0],loc[b][1]-loc[a][1])]))
