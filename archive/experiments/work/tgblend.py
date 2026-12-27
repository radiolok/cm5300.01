exec(open('work/b7.py').read().split("b.ops.mesh.primitive_plane_add")[0].replace("outputs/CM5300/D5","outputs/Telegram").replace('samples=6','samples=10'))
s.render.film_transparent=True
s.render.resolution_x=s.render.resolution_y=1900
s.render.image_settings.color_mode='RGBA'
for i,pos in enumerate([(.13,-.30,.45),(.09,-.22,-.54)]):
 o=s.camera;o.location=c+Vector(pos);aim(o);o.data.ortho_scale=.145
 if i:
  b.ops.object.light_add(type='AREA',location=(.0,-.05,-.2));o=b.context.object;aim(o);o.data.energy=2.2;o.data.size=.25
 s.render.filepath=os.path.abspath('work/side%d.png'%i)
 b.ops.render.render(write_still=True)
