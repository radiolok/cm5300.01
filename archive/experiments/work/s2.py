def rect(f):
 a=f.GetBoundingBox(False,False)
 return [p.ToMM(v) for v in [a.GetLeft(),a.GetTop(),a.GetRight(),a.GetBottom()]]
fs=list(B.GetFootprints());boxes=[rect(f) for f in fs]
def fits(a,b,c,d):
 return a>20.5 and b>25.5 and c<119.5 and d<124.5 and all(c<x or a>u or d<y or b>v for x,y,u,v in boxes)
for f in sorted(fs,key=lambda f:f.GetReference()):
 r=f.GetReference();t1=f.Reference()
 if r[0]=='H':t1.SetVisible(False);continue
 a,b,c,d=rect(f);x=(a+c)/2;y=(b+d)/2
 w=.48*len(r)+.24;h=.65
 def options():
  for j in [0,.5,1,1.5,2]:
   for k in [0,-.8,.8,-1.6,1.6]:
    for v in [b-h-j,d+h+j]:yield x+k,v,0
    for u in [c+w+j,a-w-j]:yield u,y+k,0
    for u in [c+h+j,a-h-j]:yield u,y+k,90
 for X,Y,A in options():
  u,v=(h,w) if A else (w,h)
  if fits(X-u,Y-v,X+u,Y+v):
   t1.SetTextAngleDegrees(A);t1.SetPosition(pt(X-20,Y-25));boxes.append((X-u,Y-v,X+u,Y+v));break
 else:t1.SetLayer(p.F_Fab);t1.SetPosition(pt(x-20,y-25));print('Fab',r)
def txt(s,x,y,size):
 t1=p.PCB_TEXT(B);t1.SetText(s);t1.SetTextSize(p.VECTOR2I(M(size),M(size)));t1.SetTextThickness(M(.15*size));t1.SetPosition(pt(x,y));t1.SetLayer(p.F_SilkS);B.Add(t1)
txt('CM 5300.01',25,5,2)
txt('USB TAPE    /    D3',25,8.5,1.05)
line((13,11),(37,11),p.F_SilkS,.2)
txt('01RV',7,8,.95)
txt('03RV',6,42.83,.81)
txt('02RV',92,90,.95)
txt('SWD',60,4,.9)
txt('UART',90,4,.85)
txt('ARM',75.75,49,.9)
txt('RUN',34.7,94,.85)
txt('0',13,99,.82)
txt('1',17.25,99,.82)
txt('2',21.5,99,.82)
txt('3',25.75,99,.82)
txt('ADDR',30.5,98,.85)
txt('U11',50,46.5,.9)


