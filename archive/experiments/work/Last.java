import java.util.*;
import java.io.*;
class Last{
 static int W=801,H=801,S=W*H,N=S*3;
 static int[] tr=new int[N],via=new int[S],g=new int[N],par=new int[N],visited=new int[N],done=new int[N],dirs={1,-1,W,-W,W-1,W+1,-W-1,1-W};
 static boolean opt;
static int price(List<Integer> ps){
 int c=0,prev=-1,dir=0;
 for(int a:ps){
 if(a<0){c+=480;prev=-1;dir=0;continue;}
 if(prev>=0){int d=a-prev;c+=(Math.abs(d)==1||Math.abs(d)==W?10:14)+(dir!=0&&dir!=d?26:0)+(a>=2*S?2:0);dir=d;}
 prev=a;
 }
 return c;}
static void restore(Job except){
 System.arraycopy(fixed,0,tr,0,N);System.arraycopy(holes,0,via,0,S);
 for(Job m:jobs)if(!locked(m)&&m!=except&&paths.containsKey(m))draw(m);
}
static void save(int i)throws Exception{
 try(PrintWriter f=new PrintWriter("work/u"+i)){for(Job j:jobs)f.print(lines.get(j));}
}
static int epoch,stage;static boolean wide;
static int[] wt=new int[N],wv=new int[S];
static boolean power(String n){return n.equals("GND")||n.equals("+3V3")||n.equals("VBUS");}
static boolean cpu(int a){int x=Math.abs(a%W-440),y=Math.abs(a%S/W-224);return Math.max(x,y)<=72&&Math.max(x,y)>=51&&Math.min(x,y)<=55&&a<S;}
static int order(Job j){String n=j.p.n.split("/")[j.p.n.split("/").length-1];
if(n.matches("RD.*|A[0-9]+|ISV|READY|REMOTE|WP|FAST|BOT|EOT"))return 1;
if(n.matches("G[0-9]+|D[0-9]+|WD.*|USZ|STZ|ISZ|URZ|URV"))return 2;
if(n.matches("DSEL|DF|DR|DW|DREAD|DLOC|ADR.*|SELECT|LOCAL|UDV|UDN|UVS"))return 3;
return 4;}

static int[] fixed,holes,hist=new int[N];
static boolean soft;
static List<Integer> path;
static Map<Job,List<Integer>> paths=new LinkedHashMap<>();
static Map<Job,String> lines=new LinkedHashMap<>();
static StringWriter buf;
static boolean conflict(int v,int n){return v!=0&&v!=n;}
static boolean locked(Job j){return j.q==null||j.len<450&&j.p.n.matches("TX[0-7]")||j.p.n.matches("USB_.*|D[MP]_J|OSC_.*|VCAP.*|VDDA");}
static boolean valid(Job j){
 int n=id(j.p.n);for(int a:paths.get(j))if(a<0?conflict(via[~a],n):conflict(tr[a],n))return false;
 return true;}
static void draw(Job j){
 wide=j.q==null||j.p.n.matches("VCAP.*|VDDA");int n=id(j.p.n);for(int a:paths.get(j))if(a<0)paint((~a)%W,(~a)/W,0,0,n,2,2);else paint(a%W,a%S/W,0,0,n,a/S==2?3:a/S,1);
}
static boolean attempt(Job j,boolean mode){
 wide=j.q==null||j.p.n.matches("VCAP.*|VDDA");soft=mode;buf=new StringWriter();out=new PrintWriter(buf);path=new ArrayList<>();
 if(!route(j))return false;
 paths.put(j,path);lines.put(j,buf.toString());return true;
}

 static Map<String,Integer> ids=new LinkedHashMap<>();
 static record Pad(String r,String n,int a,boolean th){}
 static record Job(Pad p,Pad q,int len){}
 static int id(String n){return ids.computeIfAbsent(n,k->ids.size()+1);}
 static void block(int[] a,int i,int n){a[i]=a[i]==0||a[i]==n?n:-1;}
 static boolean mcu;static void paint(double x,double y,double w,double h,int n,int layer,int type){
 int R=8;
 for(int j=Math.max(0,(int)(y-h)-R);j<=Math.min(H-1,y+h+R);j++)
 for(int i=Math.max(0,(int)(x-w)-R);i<=Math.min(W-1,x+w+R);i++){
 double u=Math.max(0,Math.abs(i-x)-w),v=Math.max(0,Math.abs(j-y)-h),d=u*u+v*v;
 int a=j*W+i;
 double extra=type==1&&wide&&!cpu((int)y*W+(int)x)?1:0;
 double t=type==0?(mcu?2.76:3.05):type==1?4+extra*1.04:5.04;
 if(d<(t+1.01)*(t+1.01)&&type!=2||type==2&&d<36.01){if(layer!=1)block(wt,a,n);if(layer!=0)block(wt,a+S,n);}
 if(d<t*t){if(layer==0||layer==2)block(tr,a,n);if(layer==1||layer==2)block(tr,a+S,n);if(layer>=2)block(tr,a+2*S,n);}
 double b=type==0?4.1:type==1?5.04+extra:6;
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
 for(int i=p.a;i<2*S;i+=S){g[i]=0;par[i]=-1;visited[i]=epoch;push(i,0);if(!p.th)break;}
 boolean limited=locked(job);int count=0;
 while(size>0){
 int a=pop(),k=a%S;
 if(done[a]==epoch)continue;done[a]=epoch;
 if(++count>1750000)return false;
 if(q==null?(!conflict(via[k],n)&&!cpu(k)):(a==q.a||q.th&&k==q.a&&a<2*S)){
 if(q==null){path.add(~k);emit(p.n,a,a+S);paint(k%W,k/W,0,0,n,2,2);}
 int end=a,last=0;
 while(a>=0){
 int b=par[a];path.add(a);paint(a%W,a%S/W,0,0,n,a/S==2?3:a/S,1);
 if(b<0||a!=end&&a-b!=last){
 if(end!=a)emit(p.n,end,a);end=a;
 }
 if(b>=0&&Math.abs(a-b)>=S){path.add(~(a%S));paint(a%W,a%S/W,0,0,n,2,2);emit(p.n,a,b);end=b;}
 last=a-b;a=b;
 }return true;}
 for(int j=0;j<(q==null?8:11);j++){
 int b=j>=8?k+(j-8)*S:a+dirs[j];
 if(j>=8&&conflict(soft?holes[k]:via[k],n))continue;
 if(b>=2*S&&(limited||b%W<146||b%W>587||k/W<74||k/W>680))continue;
 if(wide&&!cpu(b)&&conflict(wt[b],n))continue;if(done[b]==epoch||conflict(soft?fixed[b]:tr[b],n))continue;
 int x=b%W,y=b%S/W;if(x<7||x>W-8||y<7||y>H-8)continue;
 int c=g[a]+(opt?(j>=8?480:(j<4?10:14)+(par[a]>=0&&b-a!=a-par[a]?26:0)+(b>=2*S?2:0)):j>=8?(b>=2*S?790:485):(b>=2*S?5:0)+(j<4?10:14)+(par[a]>=0&&b-a!=a-par[a]?20:0));
 if(soft)c+=hist[b]+(conflict(tr[b],n)?95:0)+(j>=8&&conflict(via[k],n)?710:0);if(visited[b]==epoch&&g[b]<=c)continue;
 visited[b]=epoch;g[b]=c;par[b]=a;
 push(b,c+(q==null?0:dist(b,q.a)*(opt?10:11)/10+(b>=S&&!q.th?230:0)));
 }}
 return false;
 }
 static List<Pad> pads=new ArrayList<>();static List<Job> jobs=new ArrayList<>();
 public static void main(String[] args)throws Exception{
 stage=Integer.parseInt(args[0]);Scanner sc=new Scanner(new File("work/pads3")).useLocale(Locale.US);
 Map<String,List<Pad>> groups=new LinkedHashMap<>();
 while(sc.hasNext()){
 String r=sc.next(),n=sc.next();double x=sc.nextDouble()*8,y=sc.nextDouble()*8,w=sc.nextDouble()*4,h=sc.nextDouble()*4;boolean th=sc.nextInt()==1;
 String rr=r.split("[.]")[0];int num=Integer.parseInt(rr.replaceAll("[^0-9]",""));
 if(stage<4&&!(rr.startsWith("H")||rr.matches("J[1-6]")||rr.matches("U1|U2|C2|C3")||rr.startsWith("R")&&num>=3&&num<=34||stage>=2&&(rr.matches("U8|U9|C9|C10")||rr.startsWith("Q")&&num>=5&&num<=18||rr.startsWith("R")&&num>=54&&num<=81)||stage>=3&&(rr.matches("U7|C8|JP[1-4]")||rr.startsWith("Q")||rr.startsWith("R")&&num>=46&&num<=83)))continue;
 mcu=r.startsWith("U12.");if(r.startsWith("H"))w=h=25;
 paint(x,y,w,h,id(n),th?2:0,0);
 mcu=false;Pad p=new Pad(r,n,(int)Math.round(x)+W*(int)Math.round(y),th);
 if(r.startsWith("U12.")&&!n.startsWith("unconnected")){
 int d=(w>h?(x<440?-1:1):(y<224?-W:W));
 int dir=n.equals("GND")||n.equals("+3V3")?-d:d;
 for(int u=0;u<=9;u++)paint((p.a+u*dir)%W,(p.a+u*dir)/W,0,0,id(n),0,1);
 }
 if(n.equals("!"))continue;
 if(power(n)){if(!th)jobs.add(new Job(p,null,0));}
 else groups.computeIfAbsent(n,v->new ArrayList<>()).add(p);
 }
 for(var l:groups.values()){
 var t=new ArrayList<Pad>();t.add(l.remove(0));
 while(!l.isEmpty()){Job best=null;for(Pad a:t)for(Pad b:l){int d=dist(a.a,b.a);if(best==null||d<best.len)best=new Job(a,b,d);}
 jobs.add(best);l.remove(best.q);t.add(best.q);}
 }

 jobs.sort(Comparator.comparingInt(j->j.q==null&&(j.p.r.startsWith("U12.")||j.p.r.startsWith("U14."))?-110000:j.p.n.matches("USB_.*|D[MP]_J|OSC_.*|VCAP.*|VDDA")?-100000:j.q==null?-80000:order(j)*20000+(j.len>1750&&j.p.n.startsWith("TX")?-2500:0)+j.len));
 Deque<Job> todo=new ArrayDeque<>();
 for(Job j:jobs)if(locked(j)&&!attempt(j,false))throw new Error(j.toString());
 fixed=tr.clone();holes=via.clone();
 for(Job j:jobs)if(!locked(j)&&!attempt(j,false))todo.add(j);
 int best=999;
 for(int it=0;it<110;it++){
 if(it%10==0)System.out.flush();if(todo.size()<best){
 best=todo.size();System.out.println(it+" left "+best);
 try(PrintWriter f=new PrintWriter("work/u0")){for(Job j:jobs)if(paths.containsKey(j))f.print(lines.get(j));}
 if(best==0)break;}
 Job j=todo.remove();System.out.println(it+" "+j.p.r+" "+j.q.r);
 if(attempt(j,false))continue;
 if(!attempt(j,true))throw new Error(j.toString());
 System.arraycopy(fixed,0,tr,0,N);System.arraycopy(holes,0,via,0,S);
 draw(j);
 for(Job m:jobs)if(!locked(m)&&m!=j&&paths.containsKey(m)){
 if(valid(m))draw(m);
 else{
 for(int aa:paths.remove(m))for(int a:new int[]{aa>=0?aa:~aa,aa>=0?aa:(~aa)+S,aa>=0?aa:(~aa)+2*S})if(aa<0?conflict(via[~aa],id(m.p.n)):conflict(tr[a],id(m.p.n)))for(int dx=-3;dx<=3;dx++)for(int dy=-3;dy<=3;dy++)hist[a+dx+W*dy]+=75;
 todo.add(m);}
 }
 }

 if(best!=0)return;
 opt=true;
 for(int round=1;round<=2;round++){
 int changes=0;
 var lst=new ArrayList<>(jobs);lst.removeIf(m->locked(m)||price(paths.get(m))<m.len+130);
 lst.sort(Comparator.comparingInt(m->m.len-price(paths.get(m))));
 for(Job m:lst){
 var old=paths.get(m);var l=lines.get(m);
 restore(m);
 if(attempt(m,false)&&price(paths.get(m))<price(old)){changes++;}
 else {paths.put(m,old);lines.put(m,l);}
 }
 save(round);System.out.println("opt "+round+" "+changes);if(changes<1)break;
 }
 }
}




