from a4 import *
import numpy as np,cv2,sys
x,y,W,H,z=map(int,sys.argv[1:6])
im=np.full((H*z,W*z,3),(37,26,19),np.uint8)
def pt(t):return round((t[0]/16-x)*z),round((t[1]/16-y)*z)
def col(n,c):return (0,230,255) if n in sys.argv[7:] else c
for l,c in [('In2.Cu',(75,99,66)),('B.Cu',(190,96,55)),('F.Cu',(65,72,194))]:
 if l[0] not in sys.argv[6]:continue
 for (n,L),es in edges.items():
  if L!=l:continue
  for a,b,w,_ in es:cv2.line(im,pt(a),pt(b),col(n,c),round(w*z),cv2.LINE_AA)
for a,(r,n,w,h) in smd.items():
 if 'F' not in sys.argv[6]:continue
 u,v=pt(a);i,j=round(w*z/2),round(h*z/2)
 cv2.rectangle(im,(u-i,v-j),(u+i,v+j),col(n,(89,98,220)),-1)
 if z>25:cv2.putText(im,n[:6],(u-i,v+4),0,.32,(10,10,10),1,cv2.LINE_AA)
for n,u,v,r,h,_ in P:
 cv2.circle(im,pt((u,v)),round(z*r/16),col(n,(165,178,180)),-1,cv2.LINE_AA)
 cv2.circle(im,pt((u,v)),round(z*r/32),(32,30,22),-1)
cv2.imwrite('work/plt4.png',im)
