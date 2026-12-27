from pathlib import Path
import shutil
D=Path('outputs/CM5300/D3');D.mkdir(exist_ok=True)
for f in (D.parent/'D2').iterdir():
 if f.suffix in ('.csv','.kicad_sch') or f.name in ['ERC.txt','CM5300_F407.pdf','J4-envelope.step']:shutil.copyfile(f,D/f.name)
s=Path('work/d2.py').read_text()
s=s.replace('D2/','D3/').replace('pads2','pads3').replace('routes2','routes3').replace('nets={};nodes={}',"exec(open('work/blocks.py').read())\nnets={};nodes={}")
s=s.replace("if 'pads' in sys.argv:sys.exit()",'''if 'pads' in sys.argv:
 for f in B.GetFootprints():
  a=f.GetBoundingBox(False,False)
  print(f.GetReference(),*[round(p.ToMM(v),3) for v in (a.GetLeft(),a.GetTop(),a.GetRight(),a.GetBottom())])
 sys.exit()''')
Path('work/e.py').write_text(s)
