from pathlib import Path
s=Path('work/Rip.java').read_text().replace('class Rip','class E').replace('pads2','pads3').replace('routes2','routes3')
s=s.replace('static int epoch;',"""static int epoch,stage;static boolean wide;
static int[] wt=new int[N],wv=new int[S];
static boolean power(String n){return n.equals("GND")||n.equals("+3V3")||n.equals("VBUS");}
static boolean cpu(int a){int x=Math.abs(a%W-440),y=Math.abs(a%S/W-224);return Math.max(x,y)<=72&&Math.max(x,y)>=51&&Math.min(x,y)<=49&&a<S;}
static int order(Job j){String n=j.p.n.split("/")[j.p.n.split("/").length-1];
if(n.matches("RD.*|A[0-9]+|ISV|READY|REMOTE|WP|FAST|BOT|EOT"))return 1;
if(n.matches("G[0-9]+|D[0-9]+|WD.*|USZ|STZ|ISZ|URZ|URV"))return 2;
if(n.matches("DSEL|DF|DR|DW|DREAD|DLOC|ADR.*|SELECT|LOCAL|UDV|UDN|UVS"))return 3;
return 4;}
""")
s=s.replace('soft=mode;', 'wide=j.q==null;soft=mode;')
s=s.replace('type==0?6:type==1?5:7','8').replace('double t=type==0?1.91:type==1?2.54:4.12;',"""double extra=type==1&&wide&&!cpu((int)y*W+(int)x)?1:0;
 double t=type==0?(mcu?2.76:3.05):type==1?4+extra:5.23;
 if(d<(t+1)*(t+1)&&type!=2||type==2&&d<39){if(layer!=1)block(wt,a,n);if(layer!=0)block(wt,a+S,n);}""")
s=s.replace('static void paint','static boolean mcu;static void paint').replace('type==0?3.5:type==1?4.12:5.7','type==0?4.25:type==1?5.23+extra:6.42')
s=s.replace('if(q==null?(via[k]==0||via[k]==n)', 'if(q==null?(!conflict(via[k],n)&&!cpu(k))')
s=s.replace('if(done[b]==epoch||','if(wide&&!cpu(b)&&conflict(wt[b],n))continue;if(done[b]==epoch||').replace('x<5||x>W-6||y<5||y>H-6','x<7||x>W-8||y<7||y>H-8')
s=s.replace('if(r.startsWith("H"))','mcu=r.startsWith("U12.");if(r.startsWith("H"))').replace('Pad p=new Pad','mcu=false;Pad p=new Pad')
s=s.replace('if(n.equals("GND")||n.equals("+3V3"))','if(power(n))')
s=s.replace('static void emit(String n,int a,int b){','static void emit(String n,int a,int b){')
s=s.replace('int n=id(j.p.n);for(int a:paths.get(j))if(a<0)paint','wide=j.q==null;int n=id(j.p.n);for(int a:paths.get(j))if(a<0)paint')
s=s.replace('Scanner sc=', 'stage=Integer.parseInt(args[0]);Scanner sc=')
s=s.replace('String r=sc.next(),n=sc.next();','String r=sc.next(),n=sc.next();')
s=s.replace('if(r.equals("U12.0"))continue;',"""String rr=r.split("[.]")[0];int num=Integer.parseInt(rr.replaceAll("[^0-9]",""));
 if(stage<4&&!(rr.startsWith("H")||rr.matches("J[1-6]")||rr.matches("U1|U2|C2|C3")||rr.startsWith("R")&&num>=3&&num<=34||stage>=2&&(rr.matches("U8|U9|C9|C10")||rr.startsWith("Q")&&num>=5&&num<=18||rr.startsWith("R")&&num>=54&&num<=81)||stage>=3&&(rr.matches("U7|C8|JP[1-4]")||rr.startsWith("Q")||rr.startsWith("R")&&num>=46&&num<=83)))continue;""")
s=s.replace(':-80000', ':-80000').replace('?-80000:j.len','?-80000:order(j)*20000+j.len')
s=s.replace('throw new Error(j.toString());','throw new Error(j.toString());')
s=s.replace('it<300','it<480').replace('j==8?430','j==8?620').replace('>850000','>1200000')
s=s.replace('if(best==0)break;', 'if(best==0)break;')
Path('work/E.java').write_text(s)

