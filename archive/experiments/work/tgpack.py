from pathlib import Path
from PIL import Image
import zipfile,shutil
r=Path('outputs/Telegram')
shutil.copy('work/tgprev.png',r/'Preview.png')
(r/'Post.txt').write_text("""Как ИИ разводил плату для советского накопителя на магнитной ленте

Задача — подключить СМ 5300.01 к ПК по USB и получить стриммер с чтением и записью. Со стороны накопителя три шлейфа, со стороны ПК один USB. Между ними STM32F407VGT6, буферы, логика и выходные ключи.

Я задавал ограничения и разбирал с ИИ конкретные участки. Например, как вывести нижний ряд двухрядного разъёма между соседними контактами, без петель и лишних переходов.

Самое интересное началось, когда я попросил увеличить переходные отверстия с 0,50/0,25 до 0,80/0,30 мм. После простой замены KiCad нашёл 499 нарушений зазора и 11 замыканий. Пришлось двигать переходы, менять трассы и восстанавливать связность питания.

Итог D5 — 100 × 100 мм, четыре слоя, 346 переходов и почти четыре метра дорожек. В DRC осталось два предупреждения по шелкографии у USB-разъёма. Электрических ошибок по правилам проекта нет.

Пока это проект в KiCad и 3D-рендеры. Испытания с реальным накопителем ещё впереди.

#KiCad #STM32 #ретрокомпьютеры #ИИ""",encoding='utf8')
for p in r.rglob('*.png'):
 with Image.open(p) as im:im.verify()
for name,base in [('CM5300-Telegram',r),('CM5300-Album',r/'Album')]:
 path=r.parent/(name+'.zip')
 with zipfile.ZipFile(path,'w',8) as z:
  for p in sorted(base.rglob('*')):
   if p.is_file():z.write(p,p.relative_to(base))
 with zipfile.ZipFile(path) as z:print(path,len(z.namelist()),z.testzip(),path.stat().st_size)
print(len((r/'Post.txt').read_text(encoding='utf8')));print([p.name for p in (r/'Album').iterdir()])
