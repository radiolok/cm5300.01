from pathlib import Path
import json
p=Path('outputs/CM5300/D3/CM5300_F407.kicad_pro')
c=json.loads(p.read_text())
n=c['net_settings']
n['classes']=n['classes'][:1]
n['classes'].append(dict(n['classes'][0],name='Power',priority=0,track_width=1.0))
n['netclass_patterns']=[dict(netclass='Power',pattern=f) for f in ['GND','+3V3','VBUS','VDDA','VCAP1','VCAP2']]
b=c['board']['design_settings']
b['track_widths']=[0,.25,.35,.5,.75,1.0]
p.write_text(json.dumps(c,indent=2))

