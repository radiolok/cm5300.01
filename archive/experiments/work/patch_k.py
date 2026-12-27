from pathlib import Path
p=Path('work/circuit.py')
s=p.read_text(encoding='utf8').replace('X=x+d*5;wire','''if re.fullmatch(r'G[0-9]+',n) or re.fullmatch(r'A[0-9]+',n):
  nodes[n].append(f'{ref}.{p}');return
 X=x+d*5;wire''')
s=s.replace("two('R',42+j*156,y,'33R',rd[k],'A'+str(k))","two('R',87+j*156,y,'33R',rd[k],'A'+str(k))").replace("two('R',87+j*156,y,'1k',rd[k],B,True)","""two('R',42+j*156,y,'1k',B,rd[k],True)
  wire(52+j*156,y,77+j*156,y);wire(92+j*156,y,128+j*156,y)""")
s=s.replace('y=153+i*9','y=156+i*8').replace("chip(r,'SN74LVC244A',x,y,ls,rs)","chip(r,'SN74LVC244A',x,y,ls,rs,15,4 if r=='U7' else 8)")
s=s.replace("two('R',x+21,y+11,'10k','G'+str(i+1),G,dn)","""two('R',x+21,y+11,'10k',G,'G'+str(i+1),dn)
 wire(x+26,y,x+42,y);wire(x+42,y,x+42,y+4);wire(x+42,y+4,x+42,y+11);wire(x+26,y+11,x+42,y+11);wire(x+42,y+4,x+61,y+4)
 sch.append(f'(junction (at {pt(x+42,y+4)}) (diameter 0) (color 0 0 0 0) (uuid {uid()}))')""")
s=s.replace("wire(52+j*156,y,77+j*156,y);","wire(52+j*156,y,77+j*156,y);").replace("two('R',87+j*156,y,'33R'","two('R',87+j*156,y,'33R'")
p.write_text(s,encoding='utf8')
