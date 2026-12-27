from pathlib import Path
import json,csv,zipfile,xml.etree.ElementTree as ET,re
d=Path('outputs/CM5300/F407')
def rows(name):return list(csv.reader(open(d/(name+'.csv'),encoding='utf-8-sig'),delimiter=';'))[1:]
F=Path('C:/Program Files/KiCad/10.0/share/kicad/footprints')
eds=ET.parse('work/net.xml')
for r,v,fp,state in rows('BOM'):
 lib,n=fp.split(':');p=F/(lib+'.pretty')/(n+'.kicad_mod')
 assert p.is_file(),fp
 pads=set(re.findall(r'\(pad "([^"]+)"',p.read_text(encoding='utf8')))
 actual={el.get('pin') for el in eds.findall('.//node') if el.get('ref')==r}
 assert actual==pads,(r,actual^pads)
print(len(rows('BOM')),'checked')
fn={v:(k,n) for k,n,v in rows('GPIO') if v!='NC'}
lines=['IN9','IN8']+[f'IN{i}' for i in range(8)]+['READ','TX10','TX11','WSTB','TX9','TX8']+[f'TX{i}' for i in range(8)]+['SEL']*4+['LOC_REQ','FWD','REV','REW']+[f'IN{i}' for i in range(10,16)]
with open(d/'Mapping.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['НМЛ','Пин','0В','Сигнал','IDC','Пин','0В','Сеть IDC','MCU','GPIO','LQFP100'])
 for (j,p,g,drive,c,z,n,net),signal in zip(rows('Harness'),lines,strict=True):
  no,pin=fn[signal];w.writerow([drive,c,z,n,j,p,g,net,signal,pin,no])
titles=json.loads(Path('work/fmeta.json').read_text())
h="""<!doctype html><meta charset="utf-8"><title>СМ 5300.01 • STM32F407VGT6</title>
<style>body{margin:auto;max-width:980px;padding:4%;font:17px/1.53 Segoe UI,sans-serif;color:#16344c}h2,a,b{color:#006c64}a{margin-right:12px}aside{background:#fff0dd;padding:18px}img{width:100%;border:1px solid #c8dce2;margin:14px 0}article{break-inside:avoid}</style>
<b>СМ 5300.01　 /　 REV C　 /　 KiCad 10</b>
<h1>Чтение и запись на STM32F407VGT6</h1>
<a href="CM5300_F407.pdf">Схема • 10 листов</a><a href="Mapping.csv">НМЛ → МК</a><a href="GPIO.csv">LQFP100</a><a href="BOM.csv">Спецификация</a><a href="ERC.txt">ERC</a>
<p>Открыть CM5300_F407.kicad_pro. С первого листа перейти в нужный узел двойным щелчком. На J1, J2 и J3 стоят разъёмы адаптера IDC, переходные кабели описаны в Harness.csv. Комплект Rev C заменяет прежнюю распиновку и команды Pico.</p>
<aside>JP6 ставить только после проверки режима K–M на плате 02. На C4 разъёма 03РВ должен быть H без кольца разрешения записи и L с кольцом. При противоположной полярности запись запрещена до согласования схемы. Сначала использовать расходную катушку. Проверить реальные уровни и отсутствие ложной записи при старте и сбросе.</aside>
<h2>Настройка аппаратуры</h2>
<p>Один адрес JP1…JP4. JP5 разрешает команды. Перемычки l–n и U–W для раздельных направлений. Данные и статусы с разъёмов активны в L. На управляющих выходах МК единица открывает ключ и формирует L. Номиналы подтяжек к VBUS проверить измерениями. 1 кОм DNP не устанавливать до проверки.</p>
<p>J4 USB-B питает адаптер. Механика питается отдельно. J5 — SWD с VTref, J6 — USART2. HSE 8 МГц, пример PLL M=8, N=336, P=2, Q=7 для 168 МГц SYSCLK и 48 МГц USB. Проверить потребление до конфигурации USB и при полной нагрузке, нагрев U13 и параметры кварца. USB FS в режиме Device без аппаратного VBUS sensing. Для ПК планируется USB MSC BOT, SCSI Sequential Access, PDT 01h.</p>
<h2>Сигналы и алгоритм</h2>
<p><b>Движение.</b> PC7 выбор, PC8 вперёд, PC9 назад, PC10 перемотка, PC11 УРВ, PC12 импульсы HEART с периодом 10 мс. PB0 перевод в местный режим. PC0…5 принимают СДУ, СГТ, СНЗЗ, СВС, СНЛ, СКЛ. Перед сменой направления дождаться остановки. УВС запускает автономный цикл.</p>
<p><b>Чтение.</b> PA8 / TIM1_CH1 — спад ИСВ. Выборка (~GPIOE_IDR) &amp; 0x1FF. PE8 — нечётность. Настроить задержку выборки и DMA2 по измерениям. Проверить запас на импульсе 0,5 мкс при работе USB. Если окно стробированных данных слишком узкое, проверить нестробированный режим платы чтения. Буферы DMA хранить в SRAM1/2, вне CCM.</p>
<p><b>Запись.</b> Перед включением выхода PB1 = 0, PD0…11 = 0, PC6 = 0. PD0…7 — ШЗ-0…7, PD8 — ШЗ-К, PD9 — СТЗ, PD10 — УСЗ, PD11 — УРЗ. Учитывать исполнение платы записи и заводские перемычки. Выставлять слово через GPIOD_BSRR. PC6 / TIM8_CH1 выдаёт положительный импульс для отрицательного ИСЗ. Заводской тестовый режим 2 мкс через 100 мкс. Подтвердить задержки на J2. Прежде чем разрешать запись, подготовить весь блок с нечётностью, CRC и LRC.</p>
<p><b>Условия допуска.</b> JP6, PB1, выбор устройства, дистанционный режим, готовность, разрешение кольцом, отсутствие УМУ, быстрого хода и СКЛ, исправный HEART, JP5 и команда вперёд. Реальная скорость не измеряется этой логикой. Установившийся ход проверяет прошивка. При отказе снять PB1, остановить строб и движение. Запись включена в базовый состав, DNP отмечены только дополнительные подтяжки.</p>
<p>Код контроллера и печатная плата не входят в проект схемы. Электрическая проверка KiCad не подтверждает работу с механикой, чтение ленты, USB или запись. Для испытания нужны контрольная запись, проверка меток и чтение записанного блока после перемотки.</p>
<h2>Структурные схемы</h2>"""
for n,t,*_ in titles:
 p='Structures/'+n+'.svg';ET.parse(d/p);h+=f'<article><a href="{p}"><img src="{p}" alt="{t}"></a></article>'
h+='<h2>Документы</h2>В23.060.012 ТО и Э3, В23.089.033 ТО, В23.089.036 ТО, В23.089.037 Э3, ГОСТ 25764-83. <a href="https://www.st.com/resource/en/datasheet/stm32f407vg.pdf">STM32F407</a><a href="https://www.st.com/resource/en/application_note/an4488-getting-started-with-stm32f4xxxx-mcu-hardware-development-stmicroelectronics.pdf">AN4488</a><a href="https://www.st.com/resource/en/datasheet/usblc6-2.pdf">USBLC6-2</a>'
(d/'index.html').write_text(h,encoding='utf8')
with zipfile.ZipFile(d.parent/'CM5300-F407-RevC.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in d.rglob('*'):
  if p.is_file() and p.suffix not in ['.kicad_prl','.lck'] and not p.name.startswith('~'):z.write(p,'CM5300_F407/'+p.relative_to(d).as_posix())
with zipfile.ZipFile(d.parent/'CM5300-F407-RevC.zip') as z:print(z.testzip(),len(z.namelist()))
