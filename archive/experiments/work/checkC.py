import xml.etree.ElementTree as ET,csv
from pathlib import Path
d=Path('outputs/CM5300/F407')
a={frozenset(r[1].split()):r[0] for r in list(csv.reader(open(d/'Nets.csv',encoding='utf-8-sig'),delimiter=';'))[1:]}
b={frozenset(n.get('ref')+'.'+n.get('pin') for n in r):r.get('name') for r in ET.parse('work/net.xml').findall('.//net') if len(r)>1}
print(len(a),len(b))
for k in a.keys()-b.keys():print(a[k],k)
assert a.keys()==b.keys()

