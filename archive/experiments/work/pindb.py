from pathlib import Path
import re
L=Path('C:/Program Files/KiCad/10.0/share/kicad')
s=(L/'symbols/MCU_ST_STM32F4.kicad_sym').read_text(encoding='utf8').split('(symbol "STM32F407V_E-G_Tx_1_1"')[1].split('\n\t)')[0]
pinmap={int(n):t for t,n in re.findall(r'\(name "([^"]+)"[^"]*?\(number "(\d+)"',s)}
if __name__=='__main__':print(pinmap)
