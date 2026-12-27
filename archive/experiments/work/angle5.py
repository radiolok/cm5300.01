from pathlib import Path
s=Path('work/Move5.java').read_text().replace('class Move5','class Ang5')
s=s[:s.index(' pts.get(808)')]+'''
 BufferedReader cr=new BufferedReader(new FileReader("work/ok5"));
 for(V v:pts){String[] row=cr.readLine().split(" ");v.x=Double.parseDouble(row[0]);v.y=Double.parseDouble(row[1]);}
 pts.get(1633).m=0;pts.get(808).m=0;
 gen();cs.removeIf(c->{c.r+=.36;double d=c.fix(0);c.r-=.36;return d==0;});
 for(C c:cs)c.r-=.00055;
 HashSet<E> skips=new HashSet<>();
 for(int j=0;j<20;j++){
 for(int i=0;i<260;i++){
 for(E e:es)if(!skips.contains(e))e.angle(1.0);
 for(C c:cs)c.fix(1.05);
 }
 int n=0;double worst=0;
 for(E e:es)if(!skips.contains(e)){
 double d=e.angle(0);worst=max(worst,d);
 if(d>max(.000002,.032*pow(.62,j))){skips.add(e);n++;}
 }
 System.out.println(j+" "+n+" "+skips.size()+" "+worst);
 }
 for(int i=0;i<800;i++)for(C c:cs)c.fix(1);
 '''+s[s.index('PrintWriter w='):]
Path('work/Ang5.java').write_text(s)
