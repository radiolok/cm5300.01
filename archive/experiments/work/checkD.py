import xml.etree.ElementTree as ET,csv
from pathlib import Path
d=Path('outputs/CM5300/F407')
a={frozenset(r[1].split()):r[0] for r in list(csv.reader(open(d/'Nets.csv',encoding='utf-8-sig'),delimiter=';'))[1:]}
b={frozenset(n.get('ref')+'.'+n.get('pin') for n in r if not n.get("ref").startswith("#")):r.get('name') for r in ET.parse('work/netD.xml').findall('.//net') if len(r)>1}
print(len(a),len(b))
for k in a.keys()-b.keys():print(a[k],k)
assert a.keys()==b.keys()


c={e.get('ref'):(e.findtext('value'),e.findtext('footprint'),'DNP' if e.find("property[@name='dnp']") is not None else 'FIT') for e in ET.parse('work/netD.xml').findall('.//comp')}
q={r[0]:tuple(r[1:]) for r in list(csv.reader(open(d/'BOM.csv',encoding='utf-8-sig'),delimiter=';'))[1:]}
assert c==q, set(c.items())^set(q.items())
print(len(c),sum(v[-1]=='DNP' for v in c.values()))
