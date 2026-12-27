from pathlib import Path
p=Path('work/layout.py');s=p.read_text(encoding='utf8')
s=s.replace('72+k*2','79-(k-8)*6').replace('label(82,yy,rd[k])','label(84,yy,rd[k])')
s=s.replace("for i in range(10):\n place('C'","for i in range(10):\n place('C'")
s=s.replace("sub(137,175,", """for side,xx,net in [(1,251,V),(2,290,G)]:
 for i in range(10):
  a,b=grab(f'C{i+2}.{side}');wire(xx,b,a,b)
  if i:wire(xx,b-12,xx,b)
  if i<9:dot(xx,b)
 wire(xx,40,xx,46);label(xx,40,net)
for i in range(9):
 a,b=grab('R'+str(37+i)+'.2');wire(a,b,196,b)
 if i:wire(196,b-12,196,b)
 if i<8:dot(196,b)
wire(196,40,196,46);label(196,40,G)
sub(137,175,""")
s=s.replace("r='JP'+str(i+1);y=47+i*9;place(r,123,y)", """r='JP'+str(i+1);y=47+i*9
 ps=[(p,t,-x,dy,n,ty) for p,t,x,dy,n,ty in parts[r][6]]
 place(r,123,y,ps,kind='JP_ADDR')
 conn('J3.'+str(i*2+1),r+'.2')
 loc(83,y,'ADR'+str(i))
 grab(r+'.1');wire(128,y,145,y)
 if i:wire(145,y-9,145,y)
 if i in (1,2):dot(145,y)
 if i==3:wire(145,y,155,y);label(155,y,'SELECT')""")
s=s.replace("note(x-1,99+(j*14-43 if not i else j*21-39),'1' if not i else '&',1.8)","note(x-3,99+(j*14-43 if not i else j*21-39),'NOT' if not i else 'AND',1.55)")
s=s.replace("rule(15,22,315,22,th=.55)","rule(15,22,315,22,th=.55)")
s=s.replace("sub(16,208,'Сначала проверить амплитуду и длительность ИСВ на входе U2. Резисторы 1 кОм монтировать только по результатам измерений.')","sub(17,183,'Подтяжки 1 кОм — только по результатам измерений.','Проверить окно данных по ИСВ на U2.')")
s=s.replace("label(84,yy,rd[k])","label(84,yy,rd[k])")
s=s.replace("name='CM5300:'","name='CM5300:'")
p.write_text(s,encoding='utf8')
