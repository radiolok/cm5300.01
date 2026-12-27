import java.util.*;
import java.io.*;
class Small{
 static int W=801,H=801,S=W*H,N=S*2;
 static int[] tr=new int[N],via=new int[S],g=new int[N],par=new int[N],visited=new int[N],done=new int[N],dirs={1,-1,W,-W,W-1,W+1,-W-1,1-W};
 static int epoch;
 static Map<String,Integer> ids=new LinkedHashMap<>();
 static record Pad(String r,String n,int a,boolean th){}
 static record Job(Pad p,Pad q,int len){}
 static int id(String n){return ids.computeIfAbsent(n,k->ids.size()+1);}
 static void block(int[] a,int i,int n){a[i]=a[i]==0||a[i]==n?n:-1;}
 static void paint(double x,double y,double w,double h,int n,int layer,int type){
 int R=type==0?6:type==1?5:7;
 for(int j=Math.max(0,(int)(y-h)-R);j<=Math.min(H-1,y+h+R);j++)
 for(int i=Math.max(0,(int)(x-w)-R);i<=Math.min(W-1,x+w+R);i++){
 double u=Math.max(0,Math.abs(i-x)-w),v=Math.max(0,Math.abs(j-y)-h),d=u*u+v*v;
 int a=j*W+i;
 double t=type==0?1.91:type==1?2.54:4.12;
 if(d<t*t){if(layer!=1)block(tr,a,n);if(layer!=0)block(tr,a+S,n);}
 double b=type==0?3.5:type==1?4.12:5.7;
 if(d<b*b)block(via,a,type==1?n:-1);
 }}
 static long[] heap=new long[4000000];static int size;
 static void push(int i,int cost){long e=((long)cost<<32)|i;int j=++size;while(j>1&&heap[j/2]>e){heap[j]=heap[j/2];j/=2;}heap[j]=e;}
 static int pop(){int i=(int)heap[1];long e=heap[size--];int j=1;while(j*2<=size){int k=j*2;if(k<size&&heap[k+1]<heap[k])k++;if(heap[k]>=e)break;heap[j]=heap[k];j=k;}heap[j]=e;return i;}
 static int dist(int a,int b){int x=Math.abs(a%W-b%W),y=Math.abs(a%S/W-b%S/W);return 10*Math.max(x,y)+4*Math.min(x,y);}
 static PrintWriter out;
 static void emit(String n,int a,int b){out.println(n+" "+a%W+" "+a%S/W+" "+a/S+" "+b%W+" "+b%S/W+" "+b/S);}
 static boolean route(Job job){
 Pad p=job.p,q=job.q;int n=id(p.n);size=0;epoch++;
 for(int i=p.a;i<N;i+=S){g[i]=0;par[i]=-1;visited[i]=epoch;push(i,0);if(!p.th)break;}
 int count=0;
 while(size>0){
 int a=pop(),k=a%S;
 if(done[a]==epoch)continue;done[a]=epoch;
 if(++count>850000)return false;
 if(q==null?(via[k]==0||via[k]==n):(a==q.a||q.th&&k==q.a)){
 if(q==null){emit(p.n,a,a+S);paint(k%W,k/W,0,0,n,2,2);}
 int end=a,last=0;
 while(a>=0){
 int b=par[a];paint(a%W,a%S/W,0,0,n,a/S,1);
 if(b<0||a!=end&&a-b!=last){
 if(end!=a)emit(p.n,end,a);end=a;
 }
 if(b>=0&&Math.abs(a-b)==S){paint(a%W,a%S/W,0,0,n,2,2);emit(p.n,a,b);end=b;}
 last=a-b;a=b;
 }return true;}
 for(int j=0;j<(q==null?8:9);j++){
 int b=j==8?(a<S?a+S:k):a+dirs[j];
 if(j==8&&via[k]!=0&&via[k]!=n)continue;
 if(done[b]==epoch||tr[b]!=0&&tr[b]!=n)continue;
 int x=b%W,y=b%S/W;if(x<5||x>W-6||y<5||y>H-6)continue;
 int c=g[a]+(j==8?430:(j<4?10:14)+(par[a]>=0&&b-a!=a-par[a]?20:0));
 if(visited[b]==epoch&&g[b]<=c)continue;
 visited[b]=epoch;g[b]=c;par[b]=a;
 push(b,c+(q==null?0:dist(b,q.a)*12/10+(b>=S&&!q.th?230:0)));
 }}
 return false;
 }
 static List<Pad> pads=new ArrayList<>();static List<Job> jobs=new ArrayList<>();
 public static void main(String[] args)throws Exception{
 Scanner sc=new Scanner(new File("work/pads2")).useLocale(Locale.US);
 Map<String,List<Pad>> m=new LinkedHashMap<>();
 while(sc.hasNext()){
 String r=sc.next(),n=sc.next();double x=sc.nextDouble()*8,y=sc.nextDouble()*8,w=sc.nextDouble()*4,h=sc.nextDouble()*4;boolean th=sc.nextInt()==1;
 if(r.equals("U12.0"))continue;
 if(r.startsWith("H"))w=h=25;
 paint(x,y,w,h,id(n),th?2:0,0);
 Pad p=new Pad(r,n,(int)Math.round(x)+W*(int)Math.round(y),th);
 if(r.startsWith("U12.")&&!n.startsWith("unconnected")){
 int d=(w>h?(x<440?-1:1):(y<224?-W:W));
 int dir=n.equals("GND")||n.equals("+3V3")?-d:d;
 for(int u=0;u<=9;u++)paint((p.a+u*dir)%W,(p.a+u*dir)/W,0,0,id(n),0,1);
 }
 if(n.equals("!"))continue;
 if(n.equals("GND")||n.equals("+3V3")){if(!th)jobs.add(new Job(p,null,0));}
 else m.computeIfAbsent(n,v->new ArrayList<>()).add(p);
 }
 for(var l:m.values()){
 var t=new ArrayList<Pad>();t.add(l.remove(0));
 while(!l.isEmpty()){Job best=null;for(Pad a:t)for(Pad b:l){int d=dist(a.a,b.a);if(best==null||d<best.len)best=new Job(a,b,d);}
 jobs.add(best);l.remove(best.q);t.add(best.q);}
 }
 int[] initial=tr.clone(),base=via.clone();
 Map<Job,Integer> prior=new HashMap<>();
 for(int it=0;it<18;it++){
 tr=initial.clone();via=base.clone();
 jobs.sort(Comparator.comparingInt(j->j.q==null&&j.p.r.startsWith("U12.")?-110000:j.p.n.matches("USB_.*|D[MP]_J|OSC_.*|VCAP.*")?-100000:j.q==null?-80000:prior.getOrDefault(j,j.len)));
 out=new PrintWriter("work/routes2");int fails=0;
 for(Job j:jobs)if(!route(j)){System.out.println("fail "+j.p.r+" "+(j.q==null?"plane":j.q.r));prior.put(j,-50000-it*100);fails++;}
 out.close();System.out.println(it+" failed "+fails+"/"+jobs.size());if(fails==0)break;
 }
 }
}


