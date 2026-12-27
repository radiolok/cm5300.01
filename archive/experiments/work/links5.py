from make5 import *
loc=[tuple(map(float,l.split())) for l in open('work/coords5')]
s=dest.read_text(encoding='utf8')
s=s.replace('(at 108 91.9)','(at 108 91.8)').replace('(at 108 94.5)','(at 108 94.62)')
def fmt(a):return f'{a[0]+20:.6f} {a[1]+25:.6f}'
def pt(i):return loc[items[i][2]]
def add(l,*ps):
 global s
 for a,b in zip(ps,ps[1:]):
  k=s.index('\t(via\n')
  s=s[:k]+f'\t(segment (start {fmt(a)}) (end {fmt(b)}) (width 0.5) (layer "{l}.Cu") (net "+3V3") (uuid "{uuid.uuid4()}"))\n'+s[k:]
add('B',pt(331),(44.55114594,22.49395406),pt(340))
dest.write_text(s,encoding='utf8')
