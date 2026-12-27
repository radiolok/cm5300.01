from pathlib import Path
import shutil
base=Path('outputs/CM5300/F407-RevD');D2=base.parent/'D2';D2.mkdir(exist_ok=True)
for f in base.iterdir():
 if f.suffix in ['.kicad_sch','.csv','.kicad_pro'] or f.name in ['ERC.txt','CM5300_F407.pdf','J4-envelope.step']:shutil.copy(f,D2)
s=Path('work/board.py').read_text()
s=s.replace('F407-RevD','D2').replace('(160,0),(160,128),(0,128)','(100,0),(100,100),(0,100)').replace('(155,5),(5,123),(155,123)','(95,5),(5,95),(95,95)').replace('work/silk.py','work/s2.py').replace('work/pads','work/pads2').replace('work/routes','work/routes2')
s=s.replace('nets={};nodes={}',open('work/layout').read()+'\nnets={};nodes={}')
s=s.replace('for l in open(\'work/routes2\'):',"for l in open('work/routes2',encoding='utf8'):\n  if not l.strip():continue")
Path('work/d2.py').write_text(s)
q=Path('work/silk.py').read_text().split("txt('CM")[0].replace('179.5','119.5').replace('152.5','124.5').replace('1.5,2,2.5,3,4,5','1.5,2')
Path('work/s2.py').write_text(q)
q=Path('work/Route.java').read_text().replace('class Route','class Small').replace('1281,H=1025','801,H=801').replace('x<888','x<440').replace('y<448','y<224').replace('work/pads','work/pads2').replace('work/routes','work/routes2').replace('it<14','it<18')
Path('work/Small.java').write_text(q)
