from a4 import *
old=set();out=[]
def route(n,l,w,*ps):
 for a,b in zip(ps,ps[1:]):
  def fmt(v):return f'{v[0]/16+20:.6f} {v[1]/16+25:.6f}'
  out.append(f'\t(segment (start {fmt(a)}) (end {fmt(b)}) (width {w}) (layer "{l}.Cu") (net {sym[n]}) (uuid "{uuid.uuid4()}"))')
def drop(n,l,*ps):
 for a,b in zip(ps,ps[1:]):
  old.add(next(s for u,v,w,s in edges[n,l+'.Cu'] if {a,b}=={u,v}))
def via(n,a,b=None):
 raw=next(raw for raw,k,e in parse(src) if k=='via' and e['net']==sym[n] and xy(e['at'])==a)
 old.add(raw)
 if b:out.append(re.sub(r'\(at [^)]*\)',f'(at {20+b[0]/16} {25+b[1]/16})',raw))
drop('NW','F',(592,1000),(592,1004),(606,1004),(616,1014),(616,1068))
drop('NW','B',(616,1068),(616,1148))
via('NW',(616,1068))
route('NW','B',.35,(636,1030),(636,1048),(616,1068),(616,1148))
drop('NW','F',(592,1000),(607,1000),(607,1001),(636,1030))
route('NW','F',.35,(592,1000),(606,1000),(636,1030))
via('IN7',(674,418),(550,418))
drop('IN7','F',(522,418),(544,418),(674,418))
route('IN7','F',.35,(522,418),(550,418))
drop('IN7','B',(674,418),(713,418))
route('IN7','B',.25,(550,418),(713,418))
drop('OSC_IN','F',(692,417),(718,417),(723,422),(723,428),(735,440),(758,440))
route('OSC_IN','F',.25,(692,417),(713,417),(736,440),(758,440))
s=re.sub(r'(?ms)^\t\((segment|via)\n.*?^\t\)\n',lambda m:'' if m[0] in old else m[0],src)
k=s.index('\t(via\n')
dest.write_text(s[:k]+'\n'.join(out)+'\n'+s[k:],encoding='utf8')
