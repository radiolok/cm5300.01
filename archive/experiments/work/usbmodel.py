import FreeCAD as F,Part,re
from pathlib import Path
V=F.Vector
def box(x,y,z,a,b,c):return Part.makeBox(a,b,c,V(x,y,z))
a=box(-1.24,-7.25,0,16.4,12,11)
pts=[V(5,y-1.25,z) for y,z in [(-4.3,1.5),(4.3,1.5),(4.3,7.8),(2.6,9.5),(-2.6,9.5),(-4.3,7.8),(-4.3,1.5)]]
a=a.cut(Part.Face(Part.makePolygon(pts)).extrude(V(11,0,0)))
parts=[a,box(5,-4,4.1,8.7,5.5,2.8)]
for y in [-7.25,4.75]:parts.append(box(4.26,y-.15,-3,1.2,.3,3))
for x in [0,2]:
 for y in [0,-2.5]:parts.append(Part.makeCylinder(.25,3,V(x,y,-3)))
for y in [-2.75,-.25]:
 for z in [3.95,6.9]:parts.append(box(5,y-.35,z,8,.7,.15))
d=Path('outputs/CM5300/F407-RevD')
j=(d/'J4-envelope.step').absolute()
Part.makeCompound(parts).exportStep(str(j))
s=Path('work/show.kicad_pcb').read_text(encoding='utf8')
s=re.sub(r'\(model "[^"]+USB_B_Lumberg[^"]+"','(model "'+j.as_posix()+'"',s)
Path('work/full.kicad_pcb').write_text(s,encoding='utf8')
