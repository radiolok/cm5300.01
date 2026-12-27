boxes={}
for line in open('work/boxes'):
 r,*v=line.split();a,b,c,d=map(float,v)
 for ref,(x,y,u,w) in boxes.items():
  if min(c,u)-max(a,x)>.01 and min(d,w)-max(b,y)>.01:print(r,ref,end='; ')
 boxes[r]=a,b,c,d
print()
