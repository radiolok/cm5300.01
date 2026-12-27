from pathlib import Path
s=Path('work/e.py').read_text()
s=s.replace("if 'route' in sys.argv:","""def cpu(x,y):
 return 51<=max(abs(x-440),abs(y-224))<=72 and min(abs(x-440),abs(y-224))<=55
if 'route' in sys.argv:""").replace('x,y,z,X,Y,Z=l.split()','x,y,z,X,Y,Z,*width=l.split()')
s=s.replace('M(.55)','M(.5)').replace('M(.30)','M(.25)').replace('[p.F_Cu,p.B_Cu]','[p.F_Cu,p.B_Cu,p.In2_Cu]').replace('tr.SetWidth(M(.16))',"""tr.SetWidth(M(float(width[0]) if width else .5 if n in ['GND','+3V3','VBUS','VDDA','VCAP1','VCAP2'] and not (z==0 and (cpu(x,y) or cpu(X,Y))) else .25))""")
s=s.replace("('+3V3',p.In2_Cu)","('+3V3',p.In2_Cu),('VBUS',p.In2_Cu)").replace('z.SetLocalClearance(M(.2));z.SetMinThickness(M(.16))','z.SetLocalClearance(M(.25));z.SetMinThickness(M(.5))')
s=s.replace(' for x,y in corn[:-1]:z.',""" outline=corn[:-1]
 if n=='VBUS':
  z.SetAssignedPriority(2)
  outline=[(11.5,5.75),(30,5.75),(33,3),(46,3),(49,5.75),(84,6),(84,20),(90,20),(90,31),(74,31),(74,9),(46,9),(44,6.3),(34,6.3),(32,8.5),(16,8.5),(16,66.5),(11.5,66.5)]
 for x,y in outline:z.""")
s=s.replace("'min_clearance':0.15,'min_track_width':0.15,'min_via_diameter':0.55,'min_through_hole_diameter':0.3","'min_clearance':0.20,'min_track_width':0.25,'min_via_diameter':0.50,'min_through_hole_diameter':0.25").replace("'clearance':0.15,'track_width':0.16,'via_diameter':0.55,'via_drill':0.3","'clearance':0.25,'track_width':0.35,'via_diameter':0.5,'via_drill':0.25")
s=s.replace("p.SaveBoard(D+'.kicad_pcb',B)",'''p.SaveBoard(D+'.kicad_pcb',B)
pcb=Path(D+'.kicad_pcb')
pcb.write_text(pcb.read_text(encoding="utf8").replace("${KICAD10_3DMODEL_DIR}/Connector_USB.3dshapes/USB_B_Lumberg_2411_02_Horizontal.step","${KIPRJMOD}/J4-envelope.step"),encoding="utf8")''')
s='from pathlib import Path\n'+s
Path('work/build.py').write_text(s)
Path('outputs/CM5300/D3/CM5300_F407.kicad_dru').write_text('''(version 1)
(rule "STM32 pads, 0.5 mm pitch"
 (condition "A.Type == 'Pad' && A.Reference == 'U12'")
 (constraint clearance (min 0.2mm)))
''')

