import java.util.*;
import java.io.*;
import static java.lang.Math.*;
class Move5{
static class V{
 double x,y,u,v,m;boolean via;
 V(double X,double Y,double M,boolean via){x=u=X;y=v=Y;m=M;this.via=via;}
}
static class E{
 V a,b;int n,l;double r,dx,dy;boolean pad,cpu;
 E(V A,V B,int N,int L,double R,boolean P,boolean C){
 a=A;b=B;n=N;l=L;r=R;pad=P;cpu=C;
 dx=signum(b.u-a.u);dy=signum(b.v-a.v);
 }
 double angle(double k){
 if(a==b||pad||a.m+b.m==0)return 0;
 double x=b.x-a.x,y=b.y-a.y;
 double d=(dy*x-dx*y)/(dx*dx+dy*dy);
 double t=k*d/(a.m+b.m);
 a.x+=a.m*t*dy;b.x-=b.m*t*dy;a.y-=a.m*t*dx;b.y+=b.m*t*dx;
 return abs(d);}
}
static class C{
 V p,a,b;double r;boolean live;
 C(V P,E e,double R){p=P;a=e.a;b=e.b;r=R;}
 double fix(double factor){
 double x=p.x-a.x,y=p.y-a.y,u=b.x-a.x,v=b.y-a.y;
 double t=(a==b||u*u+v*v<1e-14)?0:max(0,min(1,(x*u+y*v)/(u*u+v*v)));
 x-=t*u;y-=t*v;
 double d=x*x+y*y;if(d>=r*r)return 0;
 d=sqrt(d);if(d<1e-9)return 0;
 double h=1-t,w=p.m+a.m*h*h+b.m*t*t;if(w==0)return 0;
 double k=(r-d)*factor/d/max(.3,w);
 x*=k;y*=k;p.x+=x*p.m;p.y+=y*p.m;
 a.x-=x*h*a.m;a.y-=y*h*a.m;b.x-=x*t*b.m;b.y-=y*t*b.m;
 return r-d;}
}
static ArrayList<V> pts=new ArrayList<>();static ArrayList<E> es=new ArrayList<>();static ArrayList<C> cs=new ArrayList<>();
static void add(V p,E e,double r){
 if(p.m+e.a.m+e.b.m==0)return;
 C c=new C(p,e,r+1.25);if(c.fix(0)>0){c.r=r;cs.add(c);}
}
static void gen(){
 cs.clear();
 for(int i=0;i<es.size();i++){
 E a=es.get(i);if(a.pad)break;
 for(int j=i+1;j<es.size();j++){
 E b=es.get(j);if((a.l&b.l)==0)continue;
 boolean same=a.n==b.n;
 if(same&&!(a.a==a.b&&(b.pad||b.a==b.b)))continue;
 double r=a.r+b.r+(same?(b.pad?.055:.11):b.cpu?.201:.251);
 if(min(a.a.x,a.b.x)>max(b.a.x,b.b.x)+r+1.25||min(b.a.x,b.b.x)>max(a.a.x,a.b.x)+r+1.25||min(a.a.y,a.b.y)>max(b.a.y,b.b.y)+r+1.25||min(b.a.y,b.b.y)>max(a.a.y,a.b.y)+r+1.25)continue;
 add(a.a,b,r);if(a.a!=a.b)add(a.b,b,r);
 if(a.a!=a.b){add(b.a,a,r);if(b.a!=b.b)add(b.b,a,r);}
 }}}
 public static void main(String[] args)throws Exception{
 BufferedReader br=new BufferedReader(new FileReader("work/g5"));String s;
 while((s=br.readLine())!=null){
 String[] f=s.split(" ");double[] q=new double[f.length];for(int i=1;i<f.length;i++)q[i]=Double.parseDouble(f[i]);
 if(f[0].equals("v"))pts.add(new V(q[1],q[2],1-q[3],q[4]>0));
 if(f[0].equals("e"))es.add(new E(pts.get((int)q[3]),pts.get((int)q[4]),(int)q[1],(int)q[2],q[5],false,false));
 if(f[0].equals("p")){
 V[] v=new V[4];for(int i=0;i<4;i++)v[i]=new V(q[3]+(i<2?1:-1)*(q[5]-q[7]),q[4]+(i==0||i==3?1:-1)*(q[6]-q[7]),0,false);
 for(int i=0;i<4;i++)es.add(new E(v[i],v[(i+1)%4],(int)q[1],(int)q[2],q[7],true,q[8]>0));
 }}
 pts.get(808).u=pts.get(808).x=86.05;gen();System.out.println(cs.size());
 for(int i=0;i<3500;i++){
 double fade=max(0,1-i/1300.0);
 for(V v:pts){v.x+=(v.u-v.x)*.012*fade;v.y+=(v.v-v.y)*.012*fade;}
 double maxd=0,maxa=0;
 for(E e:es)maxa=max(maxa,e.angle(i<1000?.7:i<1400?.12:i<2200?.01:0));
 for(C c:cs)maxd=max(maxd,c.fix(.78));
 if(i%1500==1499){System.out.println(maxd+" "+maxa);gen();}
 }
 PrintWriter w=new PrintWriter("work/coords5");for(V v:pts)w.println(v.x+" "+v.y);w.close();
 }
}
