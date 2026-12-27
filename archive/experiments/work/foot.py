import pcbnew as p,xml.etree.ElementTree as ET
t=ET.parse('work/netD.xml')
def fp(c):
 a,b=c.findtext('footprint').split(':');return p.FootprintLoad('C:/Program Files/KiCad/10.0/share/kicad/footprints/'+a+'.pretty',b)
for c in t.findall('.//comp'):
 if c.get('ref') in 'J4 J1 U12 U14 U13 Y1 R1 U1 Q1'.split():
  f=fp(c);print(c.get('ref'),p.ToMM(f.GetBoundingBox(False,False).GetSize()),[(i.GetNumber(),p.ToMM(i.GetPosition()),p.ToMM(i.GetSize())) for i in list(f.Pads())[:6]],c.find('sheetpath').attrib,c.findtext('tstamps'))
print([i for i in dir(p.FOOTPRINT) if 'Path' in i or 'DNP' in i]);print(p.In1_Cu,p.In2_Cu,p.B_Cu)
