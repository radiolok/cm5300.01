from diags import *
import csv,zipfile,xml.etree.ElementTree as ET
def read(n):
 with open(base/n,encoding='utf-8-sig') as f:return list(csv.reader(f,delimiter=';'))
def write(n,r):
 with open(base/n,'w',encoding='utf-8-sig',newline='') as f:csv.writer(f,delimiter=';').writerows(r)
r=read('CM5300.csv')
print([x[1] for x in r[1:]])
links=['GP16 / JP0','GP16 / JP1','GP16 / JP2','GP16 / JP3','SR2.Q4','GP17','GP18','GP19']+['GP'+str(i) for i in range(10,16)]+['GP9','GP8']+['GP'+str(i) for i in range(8)]+['GP20','SR2.Q2','SR2.Q3','GP27','SR2.Q1','SR2.Q0']+['SR1.Q'+str(i) for i in range(8)]
assert len(links)==len(r)-1==38
out=[r[0]+['Контроллер','Реализация']]
for i,(line,pin) in enumerate(zip(r[1:],links)):
 how='Один общий ключ. Выбрать ровно одну перемычку' if i<4 else 'Буфер LVC244A → МК' if line[4]=='Из НМЛ' else 'Ключ местного режима (опция)' if i==4 else 'Ключ под WRITE ARM' if i>=25 else 'Ключ с разрешением RUN'
 out.append(line+[pin,how])
write('Wiring.csv',out)
write('BOM.csv',[x.split('|') for x in '''Этап|Позиция|Количество|Назначение
Чтение|Raspberry Pi Pico RP2040|1|USB Device, PIO и DMA
Чтение|SN74LVC244A|2|16 каналов с входами 5 В при VCC 3,3 В
Чтение|SN74LVC244A|1|Буфер команд с общим отключением через /OE, входы неиспользуемых каналов на GND
Чтение|AO3400A|5|ВБР, УДВ, УДН, УВС, УРВ
Чтение|33 Ом|16|Последовательно на входах, проверить фронты
Чтение|1 кОм|до 16|Опция для открытых коллекторов, не устанавливать до измерений
Чтение|100 Ом + 10 кОм + 47 кОм|5 комплектов|Затвор, стоковый ключ, вход буфера по схеме в PDF
Чтение|100 нФ|по одному на ИС|Развязка
Чтение|10 мкФ|1|Шина 3,3 В
Чтение|Перемычка выбора|1 из 4|Выбор адреса на отключённом оборудовании
Чтение|Ответные разъёмы 01РВ, 02РВ, 03РВ|по одному|Сверить механику и маркировку на экземпляре
Чтение|Логика блокировки и сторожевой таймер|1 узел|Уточнить по схеме сброса. Запрет одновременных направлений и отключение при отказе
Запись|74HC595 при 3,3 В|2|Общий такт, защёлка, /OE по разрешению. Q7S первого на DS второго
Запись|Выходные ключи с обвязкой|13|9 ШЗ, ИСЗ, СТЗ, УРЗ, УСЗ. Проверить скорость ИСЗ
Запись|Аппаратный WRITE ARM и вентиль ИСЗ|1 узел|Запрещать запись независимо от программы. УМУ вывести через отдельный канал при необходимости
Опция|Ключ УМУ с обвязкой|1|Отдельное разрешение от RUN, учитывать общий /OE регистров'''.splitlines()])
for p in w.glob('*.json'):
 assert json.loads(p.read_text(encoding='utf8'))['signal']
 tree=ET.parse(p.with_suffix('.svg'))
 assert tree.getroot().tag.endswith('svg')
with zipfile.ZipFile(base.parent/'CM5300-Adapter.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in base.rglob('*'):
  if p.is_file():z.write(p,p.relative_to(base.parent))
with zipfile.ZipFile(base.parent/'CM5300-Adapter.zip') as z:print(z.testzip(),len(z.namelist()))
