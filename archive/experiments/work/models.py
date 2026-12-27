from pathlib import Path
import re,shutil
s=Path('work/show.kicad_pcb').read_text(encoding='utf8')
for i,name in enumerate(set(re.findall(r'\(model "([^"]+)"',s))):
 if not Path(name).exists():continue
 d=Path('work/m'+str(i)+'.step').absolute()
 shutil.copy(name,d);s=s.replace(name,d.as_posix())
Path('work/real.kicad_pcb').write_text(s,encoding='utf8')
