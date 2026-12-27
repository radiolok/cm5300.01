import java.util.*;
import java.io.*;
class Smooth {
 static int W=1601,S=W*W;static int[] dirs={1,-1,W,-W,W-1,W+1,-W-1,1-W},cost=new int[S],prev=new int[S],closed=new int[S],seen=new int[S],block=new int[S];
 static int ep;
 record Pad(String n,double x,double y,double w,double h,int rect,int layer,int m){}
 static class Tr{
 String n;int id,z,ax,ay,bx,by;int[] p;double[] widths;double result;
 Tr(Scanner sc){
 id=sc.nextInt();n=sc.next();z=sc.nextInt();ax=sc.nextInt();ay=sc.nextInt();bx=sc.nextInt();by=sc.nextInt();
 int k=sc.nextInt();p=new int[k+1];widths=new double[k];
 p[0]=sc.nextInt()+W*sc.nextInt();for(int i=1;i<=k;i++){p[i]=sc.nextInt()+W*sc.nextInt();widths[i-1]=sc.nextDouble();}
 }
 boolean power(){return n.matches("GND|VBUS|VDDA|VCAP1|VCAP2|[+]3V3");}
 boolean bad(int a,int b,int x,int y){return x>0&&(a%W==b%W?Math.abs(a/W-b/W)<y:a/W!=b/W||Math.abs(a%W-b%W)<x);}
 boolean bad(){return bad(p[0],p[1],ax,ay)||bad(p[p.length-1],p[p.length-2],bx,by);}
 double len(){double l=0;for(int i=1;i<p.length;i++)l+=Math.hypot(p[i]%W-p[i-1]%W,p[i]/W-p[i-1]/W);return l;}
 void apply(int[] pts,double w){p=pts;result=w;widths=new double[p.length-1];Arrays.fill(widths,w);}
 }
 static List<Pad>pads=new ArrayList<>();static List<Tr>ts=new ArrayList<>();
 static long[] heap=new long[5000000];static int size;
 static void push(int i,int cost){long e=((long)cost<<32)|i;int j=++size;while(j>1&&heap[j/2]>e){heap[j]=heap[j/2];j/=2;}heap[j]=e;}
 static int pop(){int i=(int)heap[1];long e=heap[size--];int j=1;while(j*2<=size){int k=j*2;if(k<size&&heap[k+1]<heap[k])k++;if(heap[k]>=e)break;heap[j]=heap[k];j=k;}heap[j]=e;return i;}
 static int dist(int a,int b){int x=Math.abs(a%W-b%W),y=Math.abs(a/W-b/W);return 10*Math.max(x,y)+4*Math.min(x,y);}
 static int L,R,T,B;
 static void paint(Tr t,double w){
 ep++;
 L=R=t.p[0]%W;T=B=t.p[0]/W;
 for(int a:t.p){L=Math.min(L,a%W);R=Math.max(R,a%W);T=Math.min(T,a/W);B=Math.max(B,a/W);}
 L=Math.max(16,L-45);T=Math.max(16,T-45);R=Math.min(W-17,R+45);B=Math.min(W-17,B+45);
 for(Pad p:pads){
 if(t.n.equals(p.n)||p.layer>t.z||p.x+p.w<L-15||p.x-p.w>R+15||p.y+p.h<T-15||p.y-p.h>B+15)continue;
 double x=p.x,y=p.y,hw=p.rect==1?p.w:0,hh=p.rect==1?p.h:0,b=(p.m==1?3.2:4)+8*w+(p.rect==1?0:p.w);
 for(int j=Math.max(T,(int)(y-hh-b));j<=Math.min(B,y+hh+b);j++)
 for(int i=Math.max(L,(int)(x-hw-b));i<=Math.min(R,x+hw+b);i++){
 double u=Math.max(0,Math.abs(i-x)-hw),v=Math.max(0,Math.abs(j-y)-hh);
 if(u*u+v*v<b*b+.12)block[i+j*W]=ep;}}
 for(Tr r:ts)if(t.z==r.z&&!r.n.equals(t.n))for(int k=1;k<r.p.length;k++){
 int x=r.p[k-1]%W,y=r.p[k-1]/W,X=r.p[k]%W,Y=r.p[k]/W;
 if(Math.max(x,X)<L-16||Math.min(x,X)>R+16||Math.max(y,Y)<T-16||Math.min(y,Y)>B+16)continue;
 double b=4+8*(w+r.widths[k-1]);int dx=X-x,dy=Y-y;
 int lo=Math.max(L,(int)(Math.min(x,X)-b)),hi=Math.min(R,(int)(Math.max(x,X)+b));
 for(int j=Math.max(T,(int)(Math.min(y,Y)-b));j<=Math.min(B,Math.max(y,Y)+b);j++){
 int cx=dy==0?0:x+dx*(j-y)/dy;
 for(int i=dy==0?lo:Math.max(lo,cx-24);i<=(dy==0?hi:Math.min(hi,cx+24));i++){
 double f=Math.min(1,Math.max(0,((i-x)*dx+(j-y)*dy)/(double)(dx*dx+dy*dy)));
 double u=i-x-f*dx,v=j-y-f*dy;if(u*u+v*v<b*b-1e-6)block[i+j*W]=ep;}}
 }}
 static boolean free(int a,int d,int n){for(int i=0;i<=n;i++)if(block[a+i*d]==ep)return false;return true;}
 static int[] solve(Tr t,double w,int cut){
 paint(t,w);size=0;int a=t.p[0],b=t.p[t.p.length-1];if(block[a]==ep||block[b]==ep)return null;
 Map<Integer,Integer> ends=new HashMap<>();
 for(int j=0;j<4;j++){
 int d=dirs[j],l=t.ax==0?0:Math.max(1,(j<2?t.ax:t.ay)-cut),r=t.bx==0?0:Math.max(1,(j<2?t.bx:t.by)-cut);
 if(free(b,d,r))ends.put(b+d*r,r);
 if(free(a,d,l)){int u=a+d*l;seen[u]=ep;cost[u]=l*10;prev[u]=a;push(u,cost[u]+dist(u,b));}
 }
 if(ends.isEmpty()||size==0)return null;
 int max=(int)(t.len()*11+170);
 while(size>0){
 int u=pop();if(closed[u]==ep)continue;closed[u]=ep;
 if(ends.containsKey(u)){
 int e=ends.get(u);if(e>0&&prev[u]!=u&&dot(u-prev[u],(b-u)/e)<0)continue;
 List<Integer> pts=new ArrayList<>();pts.add(b);
 int last=e>0?(b-u)/e:0;
 while(u!=a){int v=prev[u],d=(u-v)/Math.max(1,Math.max(Math.abs(u%W-v%W),Math.abs(u/W-v/W)));
 if(last!=d&&last!=0)pts.add(u);last=d;u=v;}
 pts.add(a);Collections.reverse(pts);return pts.stream().mapToInt(i->i).toArray();}
 int dir=u-prev[u];if(Math.abs(dir)>=W)dir=dir/Math.max(1,Math.abs(u/W-prev[u]/W));else dir=Integer.signum(dir)*Math.min(1,Math.abs(dir));
 if(Math.abs(u/W-prev[u]/W)==1)dir=u-prev[u];
 for(int j=0;j<8;j++){
 int d=dirs[j],v=u+d;if(block[v]==ep||closed[v]==ep||v%W<L||v%W>R||v/W<T||v/W>B)continue;
 if(dir!=0&&dot(dir,d)<0)continue;
 int g=cost[u]+(j<4?10:14)+(dir!=0&&d!=dir?42:0);
 if(g+dist(v,b)>max||seen[v]==ep&&cost[v]<=g)continue;
 seen[v]=ep;prev[v]=u;cost[v]=g;push(v,g+dist(v,b));}
 }
 return null;
 }
 static int dot(int a,int b){int x=(int)Math.round(a/(double)W),y=(int)Math.round(b/(double)W);return x*y+(a-x*W)*(b-y*W);}
 public static void main(String[] args)throws Exception{
 Scanner sc=new Scanner(new File("work/wi")).useLocale(Locale.US);
 while(sc.hasNext()){if(sc.next().equals("p"))pads.add(new Pad(sc.next(),sc.nextDouble(),sc.nextDouble(),sc.nextDouble(),sc.nextDouble(),sc.nextInt(),sc.nextInt(),sc.nextInt()));else ts.add(new Tr(sc));}
 for(int z=0;z<2;z++)for(int pass=0;pass<2;pass++)for(Tr t:ts){
 if(t.z!=z||t.power()||t.n.matches("USB_.*|D[MP]_J"))continue;
 boolean mixed=Arrays.stream(t.widths).distinct().count()>1;
 if(!mixed&&!t.bad()&&(pass==0||t.widths[0]>.3))continue;
 outer:for(int cut:new int[]{0,3,7}){
 for(double w:new double[]{.35,.25}){
 if(pass==1&&w<.3&&!t.bad())continue;
 int[] r=solve(t,w,cut);if(r==null)continue;
 double l=t.len();int[] old=t.p;t.p=r;double nl=t.len();t.p=old;
 if(nl>l+Math.min(12,l*.15+3)||r.length>old.length+3)continue;
 t.apply(r,w);break outer;}}
 if(mixed&&t.result==0){t.result=-.25;Arrays.fill(t.widths,.25);}
 }
 try(PrintWriter f=new PrintWriter("work/wo")){for(Tr t:ts){f.print(t.id+" "+t.result);for(int a:t.p)f.print(" "+a%W+" "+a/W);f.println();}}
 }
}
