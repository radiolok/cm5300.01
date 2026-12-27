from pathlib import Path
p=Path('work/layout.py')
s=p.read_text(encoding='utf8')
s=s.replace('def loc(x,y,n):',"""def tap(x,y,n):
 dot(x,y);wire(x,y,x,y-3);label(x,y-3,n)
def loc(x,y,n):""")
s=s.replace("n=[5,7,9,11,13,15,17,19,3,1][k];conn('J1.'+str(n),rr+'.1',None if not j else 79-(k-8)*6)","""n=[5,7,9,11,13,15,17,19,3,1][k]
   a,b=grab('J1.'+str(n));xx=79-(k-8)*6 if j else a
   path((a,b),(xx,b),(xx,yy),(84,yy),grab(rr+'.1'))""").replace('label(84,yy,rd[k])','tap(84,yy,rd[k])')
s=s.replace("conn(r+'.2',rr+'.1');label(138,y,n)","path(grab(r+'.2'),(138,y),grab(rr+'.1'));tap(138,y,n)")
s=s.replace("conn('R35.2','C1.1');label(252,128,'RC')","path(grab('R35.2'),(252,128),grab('C1.1'));tap(252,128,'RC')")
s=s.replace("head(85,30,'Последовательно')","head(85,30,'Вход • 33 Ом')")
p.write_text(s,encoding='utf8')
