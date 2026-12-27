from pathlib import Path
s=Path('work/Small.java').read_text().replace('class Small','class Rip')
s=s.replace('static int epoch;',"""static int epoch;
static int[] fixed,holes,hist=new int[N];
static boolean soft;
static List<Integer> path;
static Map<Job,List<Integer>> paths=new LinkedHashMap<>();
static Map<Job,String> lines=new LinkedHashMap<>();
static StringWriter buf;
static boolean conflict(int v,int n){return v!=0&&v!=n;}
static boolean locked(Job j){return j.q==null||j.p.n.matches("USB_.*|D[MP]_J|OSC_.*|VCAP.*");}
static boolean valid(Job j){
 int n=id(j.p.n);for(int a:paths.get(j))if(a<0?conflict(via[~a],n):conflict(tr[a],n))return false;
 return true;}
static void draw(Job j){
 int n=id(j.p.n);for(int a:paths.get(j))if(a<0)paint((~a)%W,(~a)/W,0,0,n,2,2);else paint(a%W,a%S/W,0,0,n,a/S,1);
}
static boolean attempt(Job j,boolean mode){
 soft=mode;buf=new StringWriter();out=new PrintWriter(buf);path=new ArrayList<>();
 if(!route(j))return false;
 paths.put(j,path);lines.put(j,buf.toString());return true;
}
""")
s=s.replace('if(q==null){emit','if(q==null){path.add(~k);emit').replace('int b=par[a];paint','int b=par[a];path.add(a);paint').replace('==S){paint','==S){path.add(~(a%S));paint')
s=s.replace('if(j==8&&via[k]!=0&&via[k]!=n)continue;','if(j==8&&conflict(soft?holes[k]:via[k],n))continue;').replace('tr[b]!=0&&tr[b]!=n','conflict(soft?fixed[b]:tr[b],n)').replace('if(visited[b]==epoch','if(soft)c+=hist[b]+(conflict(tr[b],n)?175:0)+(j==8&&conflict(via[k],n)?1150:0);if(visited[b]==epoch')
s=s.split(' int[] initial=')[0]+"""
 jobs.sort(Comparator.comparingInt(j->j.q==null&&j.p.r.startsWith("U12.")?-110000:j.p.n.matches("USB_.*|D[MP]_J|OSC_.*|VCAP.*")?-100000:j.q==null?-80000:j.len));
 Deque<Job> todo=new ArrayDeque<>();
 for(Job j:jobs)if(locked(j)&&!attempt(j,false))throw new Error(j.toString());
 fixed=tr.clone();holes=via.clone();
 for(Job j:jobs)if(!locked(j)&&!attempt(j,false))todo.add(j);
 int best=999;
 for(int it=0;it<300;it++){
 if(todo.size()<best){
 best=todo.size();System.out.println(it+" left "+best);
 try(PrintWriter f=new PrintWriter("work/routes2")){for(Job j:jobs)if(paths.containsKey(j))f.print(lines.get(j));}
 if(best==0)break;}
 Job j=todo.remove();System.out.println(it+" "+j.p.r+" "+j.q.r);
 if(attempt(j,false))continue;
 if(!attempt(j,true))throw new Error(j.toString());
 System.arraycopy(fixed,0,tr,0,N);System.arraycopy(holes,0,via,0,S);
 draw(j);
 for(Job m:jobs)if(!locked(m)&&m!=j&&paths.containsKey(m)){
 if(valid(m))draw(m);
 else{
 for(int a:paths.remove(m))if(a>=0&&conflict(tr[a],id(m.p.n)))for(int dx=-3;dx<=3;dx++)for(int dy=-3;dy<=3;dy++)hist[a+dx+W*dy]+=55;
 todo.add(m);}
 }
 }
 }
}
"""
Path('work/Rip.java').write_text(s)
