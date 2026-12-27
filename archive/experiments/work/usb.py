from pathlib import Path
p=Path('work/routes')
s=p.read_text(encoding='utf8')
for n,old,xy in [('DM_J',1031,[(1007,432),(1040,432),(1048,440),(1080,440),(1096,456),(1111,456)]),('DP_J',1079,[(1007,408),(1027,428),(1042,428),(1050,436),(1106,436),(1110,440),(1111,440)])]:
 s=''.join(l for l in s.splitlines(True) if not(l.startswith(n+' ') and str(old) in l))
 for (a,b),(c,d) in zip(xy,xy[1:]):s+=f'{n} {a} {b} 0 {c} {d} 0\n'
p.write_text(s,encoding='utf8')
