import re,json,uuid,csv,collections,shutil
from pathlib import Path
from functools import lru_cache
base=Path('outputs/CM5300/F407')
D=base.parent/'F407-RevD';D.mkdir(exist_ok=True)
L=Path('C:/Program Files/KiCad/10.0/share/kicad/symbols')
def parse(s):
 stack=[[]]
 for v in re.findall(r'"(?:[^"\\]|\\.)*"|[()]|[^"()\s]+',s):
  if v=='(':stack.append([])
  elif v==')':a=stack.pop();stack[-1].append(a)
  else:stack[-1].append(v)
 return stack[0][0]
def fields(a,key):return [e for e in a if type(e)==list and e[0]==key]
def one(a,key):return next(iter(fields(a,key)),[])
def emit(a):return '('+' '.join(map(emit,a))+')' if type(a)==list else a
@lru_cache(None)
def source(l):return (L/(l+'.kicad_sym')).read_text(encoding='utf8')
@lru_cache(None)
def get(id):
 l,n=id.split(':');s=source(l);pos=s.index('\n\t(symbol "'+n+'"')
 sym=parse(s[pos:].split('\n\t)',1)[0]+')')
 if one(sym,'extends'):
  old=one(sym,'extends')[1].strip('"')
  orig=get(l+':'+old)
  newprops={p[1] for p in fields(sym,'property')}
  sym=['symbol',sym[1]]+[i for i in orig[2:] if i[0]!='property' or i[1] not in newprops]+fields(sym,'property')
  sym=parse(emit(sym).replace('(symbol "'+old+'_','(symbol "'+n+'_'))
 sym[1]='"'+id+'"'
 return sym
def units(id):
 a=collections.defaultdict(list)
 for u in fields(get(id),'symbol'):
  k,t=u[1][1:-1].rsplit('_',2)[-2:]
  if t not in ('0','1'):continue
  for pin in fields(u,'pin'):
   x,y,d=one(pin,'at')[1:4]
   a[int(k)].append((one(pin,'number')[1].strip('"'),one(pin,'name')[1].strip('"'),float(x)/1.27,-float(y)/1.27,int(d),pin[1]))
 return a
ics=['','74xx:74HC244','74xx:74HC244','74xx:74HC123','74xx:74HC04','74xx:74LS08','74xx:74LS08','74xx:74HC244','74xx:74HC244','74xx:74HC244','74xx:74HC02','74xx:74LS21','MCU_ST_STM32F4:STM32F407VGTx','Regulator_Linear:AP2112K-3.3','Power_Protection:USBLC6-2SC6']
cons=['','Connector_Generic:Conn_02x10_Odd_Even','Connector_Generic:Conn_02x15_Odd_Even','Connector_Generic:Conn_02x15_Odd_Even','Connector:USB_B','Connector_Generic:Conn_01x05','Connector_Generic:Conn_01x03']
misc={'R':'Device:R','C':'Device:C','Y':'Device:Crystal','Q':'Transistor_FET:AO3400A','JP':'Connector_Generic:Conn_01x02','P':'power:PWR_FLAG'}
if __name__=='__main__':
 for id in dict.fromkeys(ics[1:]+cons[1:]+list(misc.values())):
  a=units(id);print(id,[(k,len(v)) for k,v in a.items()])
  for k,v in a.items():
   if k>1 and len(v)>2:continue
   print(' '.join(f'{p}/{n}:{x:g},{y:g}' for p,n,x,y,d,t in v))
