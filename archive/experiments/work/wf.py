from a4 import *
import sys
for (n,l),es in edges.items():
 if n in sys.argv[1:] and l=='F.Cu':
  for a,b,w,s in es:src=src.replace(s,s.replace('(width 0.25)','(width 0.35)'))
for p,ss in paths(edges['+3V3','B.Cu']):
 if str(p[0][0]) in sys.argv[1:]:
  for a,b,w,s in es:src=src.replace(s,'')
dest.write_text(src,encoding='utf8')
