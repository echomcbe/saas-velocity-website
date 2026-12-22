"""Studio renders of a .glb with Cycles, to judge a creature honestly before it goes in the game."""
import sys, math, bpy
from mathutils import Vector
src, out, views, size, spp = sys.argv[1], sys.argv[2], sys.argv[3].split(','), int(sys.argv[4]), int(sys.argv[5])
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src); sc = bpy.context.scene
for o in list(sc.objects):
    if o.type == 'MESH' and o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
sc.render.engine = 'CYCLES'; sc.cycles.samples = spp; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4; sc.render.resolution_x, sc.render.resolution_y = size, int(size * .75); sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (.30, .36, .42, 1); bg.inputs[1].default_value = .9
def area(loc, tgt, e, s, c): l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.size = s; l.color = c; o = bpy.data.objects.new('a', l); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o)
area((4, -5, 5), (0, 0, 1), 620, 3.2, (1, .93, .84)); area((-5, -1, 3), (0, 0, 1), 260, 4, (.7, .84, 1)); area((-1, 5, 4), (0, 0, 1.2), 520, 2.6, (1, .84, .70))
bpy.ops.mesh.primitive_plane_add(size=60); g = bpy.context.object; mt = bpy.data.materials.new('g'); mt.use_nodes = True; mt.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.16, .17, .17, 1); mt.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .8; g.data.materials.append(mt)
cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam
V = {'hero': ((4.6, -5.4, 1.9), (.0, .45, 1.05), 38), 'face': ((1.15, -2.75, 2.05), (.02, -1.36, 1.86), 62), 'side': ((8.2, .7, 1.5), (0, .7, 1.05), 45), 'back': ((-4.8, 5.6, 3.2), (0, .5, 1.0), 38), 'body': ((2.6, -1.7, 1.7), (.1, -.2, 1.1), 50)}
for n in views: l, t, f = V[n]; cam.location = l; cam.data.lens = f; cam.rotation_euler = (Vector(t) - Vector(l)).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = f'{out}_{n}.png'; bpy.ops.render.render(write_still=True)
