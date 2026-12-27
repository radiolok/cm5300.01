import glob,subprocess,sys
from PIL import Image,ImageDraw
fs=sorted(glob.glob('work/cm/*/*'))
def draw(j,p,w):
 import io
 return Image.open(io.BytesIO(subprocess.check_output(['pdftoppm','-singlefile','-f',str(p),'-scale-to',str(w),'-jpeg',fs[j]])))
if __name__=='__main__':
 for arg in sys.argv[1:]:
  j,p,w=map(int,arg.split(','))
  if p<0:
   b=Image.new('RGB',(1100,150*((-p+9)//10)),'white')
   for k in range(-p):
    t=draw(j,k+1,133);t.thumbnail((108,132));x=k%10*110;y=k//10*150;b.paste(t,(x,y));ImageDraw.Draw(b).text((x,y+132),str(k+1),0)
  else:b=draw(j,p,w)
  b.save('work/'+arg+'.jpg',quality=94)
