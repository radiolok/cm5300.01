import json,re,csv,struct
d='outputs/CM5300/D5/'
s=open(d+'CM5300-D5.step').read()
r=set(re.findall(r"NEXT_ASSEMBLY_USAGE_OCCURRENCE\('[0-9]+','([A-Z]+[0-9]+)'",s))
b={i['Ref'] for i in csv.DictReader(open(d+'BOM.csv',encoding='utf-8-sig'),delimiter=';') if i['Build']=='FIT'}
print(len(r),len(b),b-r,r-b)
g=open(d+'CM5300-D5.glb','rb').read()
f=json.loads(g[20:20+struct.unpack('<I',g[12:16])[0]])
print(str(f['nodes'][:4])[:550],f['nodes'][-1])
print([a.get('name') for a in f['materials']][:12])


