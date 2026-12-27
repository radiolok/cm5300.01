import bpy as b, os
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
d=os.path.abspath('outputs/CM5300/D5')+'/'
b.ops.import_scene.gltf(filepath=d+'CM5300-D5.glb')
s=b.context.scene
s.render.engine='CYCLES';s.cycles.samples=3;s.cycles.use_denoising=False
s.render.resolution_x=1500;s.render.resolution_y=1340;s.render.resolution_percentage=100
s.world=b.data.worlds.new('Studio');s.world.color=(.42,.46,.51)
c=Vector((.05,-.05,.003))
def aim(o):o.rotation_euler=(c-o.location).to_track_quat('-Z','Y').to_euler()
b.ops.object.camera_add(location=c+Vector((.105,-.30,.42)));o=b.context.object;aim(o);s.camera=o;o.data.type='ORTHO';o.data.ortho_scale=.165;o.data.clip_start=.001
for pos,w,size in [((-.1,-.16,.27),2.3,.24),((.23,.12,.17),1.6,.18)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;aim(o);o.data.energy=w;o.data.shape='DISK';o.data.size=size
b.ops.mesh.primitive_plane_add(size=3,location=(0,0,-.005))
m=b.data.materials.new('Graphite');m.diffuse_color=(.038,.052,.075,1);b.context.object.data.materials.append(m)
s.render.filepath=d+'Assembly.png'
b.ops.render.render(write_still=True)



