from a4 import *
import sys
other=Path('work/'+sys.argv[1]+'.kicad_pcb').read_text(encoding='utf8')
def grab(txt):
 for raw,k,e in parse(txt):
  n=e['net'][1:-1].split('/')[-1]
  if n in sys.argv[2:] or n+':'+e.get('layer','').strip('"') in sys.argv[2:]:yield raw
old=set(grab(src))
s=re.sub(r'(?ms)^\t\((segment|via)\n.*?^\t\)\n',lambda m:'' if m[0] in old else m[0],src)
k=s.index('\t(zone\n');dest.write_text(s[:k]+''.join(grab(other))+s[k:],encoding='utf8')
