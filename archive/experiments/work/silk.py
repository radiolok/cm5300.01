def rect(f):
 a=f.GetBoundingBox(False,False)
 return [p.ToMM(v) for v in [a.GetLeft(),a.GetTop(),a.GetRight(),a.GetBottom()]]
fs=list(B.GetFootprints());boxes=[rect(f) for f in fs]
def fits(a,b,c,d):
 return a>20.5 and b>25.5 and c<179.5 and d<152.5 and all(c<x or a>u or d<y or b>v for x,y,u,v in boxes)
for f in sorted(fs,key=lambda f:f.GetReference()):
 r=f.GetReference();t1=f.Reference()
 if r[0]=='H':t1.SetVisible(False);continue
 a,b,c,d=rect(f);x=(a+c)/2;y=(b+d)/2
 w=.48*len(r)+.24;h=.65
 def options():
  for j in [0,.5,1,1.5,2,2.5,3,4,5]:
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
txt('CM 5300.01',86,14,2.6)
txt('USB  /  TAPE     REV D1',86,19,1.2)
line((70,23),(102,23),p.F_SilkS,.24)
txt('01RV   READ',18,47,1) if False else None
txt('03RV',9,98,1.1)
txt('02RV   WRITE',84,121,1.1)
txt('SWD',119,6,1)
txt('UART',119,14,1)
txt('RUN',47,17,1)
txt('ARM',54,17,1)
