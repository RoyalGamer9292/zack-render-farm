import bpy, math
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.use_denoising=True
sc.render.resolution_x=540; sc.render.resolution_y=960; sc.render.fps=30
sc.frame_start=1; sc.frame_end=60
w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True
w.node_tree.nodes['Background'].inputs[0].default_value=(0.3,0.6,0.95,1)
bpy.ops.mesh.primitive_cube_add(location=(0,0,1)); cube=bpy.context.object
m=bpy.data.materials.new('red'); m.use_nodes=True
m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.8,0.1,0.05,1)
cube.data.materials.append(m)
cube.keyframe_insert('location',frame=1); cube.location.z=2.2; cube.rotation_euler.z=1.2
cube.keyframe_insert('location',frame=60); cube.keyframe_insert('rotation_euler',frame=60)
bpy.ops.object.camera_add(location=(0,-6,1.6),rotation=(math.radians(90),0,0)); sc.camera=bpy.context.object
bpy.ops.object.light_add(type='SUN',location=(-3,-4,6))
bpy.ops.wm.save_as_mainfile(filepath='scene.blend')
print('saved')
