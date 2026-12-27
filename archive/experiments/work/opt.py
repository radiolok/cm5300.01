from pathlib import Path
s=Path('work/Tri.java').read_text()
s=s.replace('class Tri','class Opt').replace('static int epoch,stage;',"""static boolean opt;
static int price(List<Integer> ps){
 int c=0,prev=-1,dir=0;
 for(int a:ps){
 if(a<0){c+=880;prev=-1;dir=0;continue;}
 if(prev>=0){int d=a-prev;c+=(Math.abs(d)==1||Math.abs(d)==W?10:14)+(dir!=0&&dir!=d?37:0)+(a>=2*S?16:0);dir=d;}
 prev=a;
 }
 return c;}
static void restore(Job except){
 System.arraycopy(fixed,0,tr,0,N);System.arraycopy(holes,0,via,0,S);
 for(Job m:jobs)if(!locked(m)&&m!=except&&paths.containsKey(m))draw(m);
}
static void save(int i)throws Exception{
 try(PrintWriter f=new PrintWriter("work/op"+i)){for(Job j:jobs)f.print(lines.get(j));}
}
static int epoch,stage;""")
s=s.replace('int c=g[a]+(j>=8?', 'int c=g[a]+(opt?(j>=8?880:(j<4?10:14)+(par[a]>=0&&b-a!=a-par[a]?37:0)+(b>=2*S?16:0)):j>=8?')
s=s.replace('dist(b,q.a)*11/10','dist(b,q.a)*(opt?10:11)/10')
s=s.replace('if(best==0)break;', 'if(best==0)break;')
s=s[:s.rindex(' }\n}')]+"""
 if(best!=0)return;
 opt=true;
 for(int round=1;round<=3;round++){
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
"""
Path('work/Opt.java').write_text(s)
