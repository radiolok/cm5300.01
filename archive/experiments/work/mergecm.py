from pathlib import Path
import json,zipfile,xml.etree.ElementTree as ET
from pypdf import PdfWriter,PdfReader
a=Path('outputs/CM5300/Adapter');pages=json.loads(Path('work/meta.json').read_text())
h=Path('work/prestruct.html').read_text(encoding='utf8')
menu='<h2 id="structures">Структурные схемы</h2><p>Нажмите на схему, чтобы открыть оригинал SVG. <a href="Structures.pdf">Все схемы в PDF</a> · <a href="Wiring.csv">Распределение GPIO</a> · <a href="BOM.csv">Компоненты</a></p>'
p=PdfWriter()
for i,(n,title,sub,foot) in enumerate(pages):
 src='Structures/'+n+'.svg'
 ET.parse(a/src)
 p.append('work/'+n+'.pdf');p.add_outline_item(title,i)
 menu+=f'<a style="display:block;margin-bottom:24px;border:1px solid #d5e4e6" href="{src}"><img style="display:block" src="{src}" alt="{title}"></a>'
p.write(str(a/'Structures.pdf'))
p=PdfWriter();p.append('work/prestruct.pdf');p.append(str(a/'Structures.pdf'),outline_item='Структурные схемы');p.write(str(a/'Adapter.pdf'))
h=h.replace('<nav>','<nav><a href="#structures">8 структурных схем • SVG</a>').replace('<h2 id="w">',menu+'<h2 id="w">')
(a/'index.html').write_text(h,encoding='utf8')
for dest,srcdir in [(a.parent/'CM5300-Adapter.zip',a),(a.parent/'CM5300-SVG.zip',a/'Structures')]:
 with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
  for f in srcdir.rglob('*'):
   if f.is_file():z.write(f,f.relative_to(srcdir.parent))
 with zipfile.ZipFile(dest) as z:assert z.testzip()==None
print(len(PdfReader(a/'Adapter.pdf').pages),h.count('src="Structures/'))
