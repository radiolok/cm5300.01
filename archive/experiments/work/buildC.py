from pathlib import Path
s=Path('work/layout.py').read_text(encoding='utf8')
s=s.replace("exec(src.split('assert len(bom)')[0])","""src=src.replace("outputs/CM5300/KiCad","outputs/CM5300/KiCad").replace(r'(\\d+)',r'([0-9SH]+)')
exec(src.split('assert len(bom)')[0])
exec(Path('work/fparts.py').read_text(encoding='utf8'))""")
s=s.replace("old=D;", "old=D;")
s=s.replace("('Pico','Контроллер и питание','A1   /   USB, GPIO, развязка питания')","('MCU','STM32F407VGT6','U12   /   LQFP100, тактирование и SWD')").replace('Расширение записи','Параллельная запись').replace('регистры и строб','буферы и строб').replace('GP28','PC12').replace('GP0…15','GPIOE, A, C').replace('GP21, 22, 26, 27','GPIOD, PC6').replace('RP2040','STM32F407VGT6').replace('REV B','REV C').replace('(rev "B")','(rev "C")').replace('ИЗ    08','ИЗ    10')
s=s.replace('ids=[uid()',"""sec.extend([('Supply','USB и питание','USB-B, защита, 3,3 В и VCAP'),('Permit','Условия записи','U10, U11   /   статусы и WRITE ARM')])
ids=[uid()""")
s=s.replace("'ШЗ-0…7, ШЗ-К, СТЗ, УСЗ, УРЗ'][j]","'ШЗ-0…7, ШЗ-К, СТЗ, УСЗ, УРЗ','USB FS → PA11 и PA12','СНЗЗ активно при L • K–M'][j]")
def change(a,b,v):
 global s
 i=s.index(a);s=s[:i]+v+'\n'+s[s.index(b,i):]
change('head(121,155','rule(15,198','')
s=s.replace('Сигналы на разъёмах активны низким уровнем. Метки в рамке соединяют листы. Питание НМЛ отдельное.','Чтение и запись штатные. JP6 разомкнут до проверки. Режимы l–n, U–W и K–M. Жгуты см. Harness.csv.')
change('init(1)','init(2)',"""init(1)
head(17,30,'U12   /   3,3 В')
left=rx+['PD'+str(i) for i in range(12)]+['PC'+str(i) for i in range(6,13)]+['PB0','PB1','PB2','PA11','PA12','PA13','PA14','PA2','PA3','PH0','PH1','BOOT0','NRST','VCAP_1','VCAP_2']
assert len(left)==50
order=[next(k for k,v in pinmap.items() if v==nm) for nm in left]
order+=[k for k in range(1,101) if k not in order]
m={p:(-1 if i<50 else 1,(i%50)*3-73) for i,p in enumerate(order)}
custom('U12',65,117,m,21,77)
head(122,32,'HSE   /   8 МГц')
place('Y1',160,55);place('C23',144,74);place('C24',189,74)
head(225,32,'Загрузка и сброс')
for i,r in enumerate(['R44','R96','R97','C22']):place(r,264,44+12*i)
rule(116,93,311,93)
head(121,102,'Отладка SWD');place('J5',143,130)
head(223,102,'UART 3,3 В');place('J6',244,130)
sub(121,160,'PE0…8 — захват слова. PA8 — ИСВ, TIM1_CH1.', 'PD0…8 — данные и контроль. PD9…11 — СТЗ, УСЗ, УРЗ.', 'PC6 — ИСЗ, TIM8_CH1. PC12 — HEART. PB1 — запрос записи.', 'J5.1 — опорное напряжение от платы. Питание по USB.', 'C23, C24 уточнить по ёмкости монтажа и CL кварца.')
sub(16,207,'Питание, развязка и USB — лист 09. BOOT0 = BOOT1 = 0. Программирование через J5.')
finish()""")
s=s.replace("note(198,yy,'GP'+str(k))","note(198,yy,rx[k])").replace('входе U2.','входе U2.').replace('Подтяжки 1 кОм — только по результатам измерений.','1 кОм — опция. 4,7 кОм — штатные подтяжки.')
s=s.replace("sub(104,150,'JP5 — допуск управления.','JP6 — только для пробной записи.','Без перемычек ALLOW и ARM равны 0.','J3.9 (УМУ) не подключён.')","sub(104,150,'JP5 — допуск управления.','JP6 — аппаратный допуск записи.','Без перемычек ALLOW и ARM равны 0.','J3.9 — местное управление, PB0.')")
s=s.replace('WEN = RUN и ARM и GOF.','WEN = RUN и PERMIT и GOF.').replace('Перед установкой JP6 сбросить регистры данных. Защиту носителя проверять отдельно по СЗЗ и кольцу катушки.','PERMIT формируется на листе 10. Защита рассчитана на режим СНЗЗ (K–M). Проверить кольцо и полярность.')
s=s.replace('[-56,-31,-6,19,44,58,64,70]','[-58,-36,-14,8,30,52,66,73]').replace('18,16,14,12,9],','18,16,14,12,9,7],').replace("'Чтение • J2.1']","'Чтение • J2.1','Местное • J3.9']").replace("y=64+25*i;key(i+1,202,y)","y=62+22*i;key(i+1 if i!=5 else 19,202,y)").replace("str(46+i*2)+'.1'","str(46+i*2 if i!=5 else 82)+'.1'").replace("sub(111,189,","sub(111,192,")
change("head(16,31,'Регистры","init(7)", """head(16,31,'PD0…11  /  буферы 3,3 В');head(218,31,'02РВ  /  Режим и данные')
header('J2',264,115,list(range(1,30,2)),9)
for i,u in enumerate(['U8','U9']):
 m={}
 for j,p in enumerate([1,2,4,6,8,11,13,15,17,10]):m[p]=(-1,j*8-36,'OE1_N' if not j else 'GND' if j==9 else 'A'+str(j-1))
 for j,p in enumerate([19,18,16,14,12,9,7,5,3,20]):m[p]=(1,j*8-36,'OE2_N' if not j else 'VCC' if j==9 else 'Y'+str(j-1))
 custom(u,57+100*i,83,m,14,39)
key(6,125,155)
sub(16,181,'PD0…7 → U8 → ШЗ-0…7. PD8…11 → U9 → ШЗ-К, СТЗ, УСЗ, УРЗ.', 'ИСЗ через Q6. УРВ через Q5 не зависит от разрешения записи.', 'До WEN выставить PD0…11 в 0. Обновлять слово одной записью BSRR.')
finish()""")
s=s.replace('Расширение DNP. Перед монтажом сверить','Штатная запись. Перед включением сверить')
s=s.replace('assert refs==set(parts)',"""exec(Path('work/extra.py').read_text(encoding='utf8'))
assert refs==set(parts),set(parts)-refs""")
Path('work/revc.py').write_text(s,encoding='utf8')

