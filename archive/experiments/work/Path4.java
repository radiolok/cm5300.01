import java.util.*;
import java.io.*;
class Path4{
static int W=1601,S=W*W,N=S*3;
static byte[] room=new byte[N],hole=new byte[S];
static int[] g=new int[N],par=new int[N],dirs={1,-1,W,-W,W-1,W+1,-W-1,1-W};
static long[] heap=new long[3000000];static int size;
static void push(int i,int cost){long e=((long)cost<<32)|i;int j=++size;while(j>1&&heap[j/2]>e){heap[j]=heap[j/2];j/=2;}heap[j]=e;}
static int pop(){int i=(int)heap[1];long e=heap[size--];int j=1;while(j*2<=size){int k=j*2;if(k<size&&heap[k+1]<heap[k])k++;if(heap[k]>=e)break;heap[j]=heap[k];j=k;}heap[j]=e;return i;}
static int dist(int a,int b){int x=Math.abs(a%W-b%W),y=Math.abs(a%S/W-b%S/W);return 10*Math.max(x,y)+4*Math.min(x,y);}
static void paint(int l,double x,double y,double u,double v,double r,boolean rect,boolean pad){
double dx=u-x,dy=v-y,len=dx*dx+dy*dy;
for(int j=Math.max(0,(int)(Math.min(y,v)-r-10));j<=Math.min(W-1,Math.max(y,v)+r+10);j++)
for(int i=Math.max(0,(int)(Math.min(x,u)-r-10));i<=Math.min(W-1,Math.max(x,u)+r+10);i++){
int a=j*W+i;
double t=len==0?0:Math.min(1,Math.max(0,((i-x)*dx+(j-y)*dy)/len));
double p=rect?Math.max(0,Math.max(x-i,i-u)):i-x-t*dx,q=rect?Math.max(0,Math.max(y-j,j-v)):j-y-t*dy;
double d=Math.sqrt(p*p+q*q)-r;
if(d<8.02)hole[a]=1;
byte z=(byte)(d<5.999?3:d<6.799?2:d<8.39?1:0);
if(pad)continue;
for(int k=0;k<3;k++)if(l==k||l==3)room[k*S+a]=(byte)Math.max(room[k*S+a],z);
}}
static String route(int start,int end,int cap,int width,int extra){
Arrays.fill(g,Integer.MAX_VALUE);size=0;g[start]=0;par[start]=-1;push(start,0);
while(size>0){
int a=pop(),k=a%S;if(g[a]<0)continue;
int cost=g[a];g[a]=-1;if(cost+dist(a,end)>cap)break;
if(a==end){StringBuilder s=new StringBuilder();int last=0;
while(a>=0){int b=par[a];if(b<0||a-b!=last)s.append(" "+a%W+","+a%S/W+","+a/S);last=a-b;a=b;}return s.toString();}
for(int j=0;j<11;j++){
int b=j>=8?k+(j-8)*S:a+dirs[j];
if(j>=8&&(hole[k]!=0||k%W%2!=0||k/W%2!=0))continue;
if(b<0||b>=N||g[b]<0||room[b]>=width)continue;
int x=b%W,y=b%S/W;if(x<16||x>1584||y<16||y>1584)continue;
if(b>=2*S&&(x<300||x>1180||y<160||y>1360))continue;
int c=cost+(j>=8?900:(j<4?10:14)+(par[a]>=0&&Math.abs(a-par[a])<S&&b-a!=a-par[a]?45:0)+(b>=2*S?extra:0)+(room[b]>0?1:0));
if(c>=g[b])continue;g[b]=c;par[b]=a;push(b,c+dist(b,end));
}
}return "";}
public static void main(String[] args)throws Exception{
BufferedReader f=new BufferedReader(new InputStreamReader(System.in));String s;
while((s=f.readLine())!=null){
String[] d=s.split(" ");
if(d[0].equals("r")){Arrays.fill(room,(byte)0);Arrays.fill(hole,(byte)0);}
else if(d[0].equals("q"))System.out.println(route(Integer.parseInt(d[1]),Integer.parseInt(d[2]),Integer.parseInt(d[3]),Integer.parseInt(d[4]),Integer.parseInt(d[5])));
else paint(Integer.parseInt(d[0]),Double.parseDouble(d[1]),Double.parseDouble(d[2]),Double.parseDouble(d[3]),Double.parseDouble(d[4]),Double.parseDouble(d[5]),d[6].equals("1"),d[7].equals("1"));
}
}}
