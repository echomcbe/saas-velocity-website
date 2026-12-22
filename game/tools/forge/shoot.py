"""Studio renders of a .glb with Cycles, to judge a creature honestly before it goes in the game."""
import sys, math, bpy
from mathutils import Vector
src, out, views, size, spp = sys.argv[1], sys.argv[2], sys.argv[3].split(','), int(sys.argv[4]), int(sys.argv[5])
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src); sc = bpy.context.scene
for o in list(sc.objects):
    if o.type == 'MESH' and o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
sc.render.engine = 'CYCLES'; sc.cycles.samples = spp; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4; sc.render.resolution_x, sc.render.resolution_y = size, int(size * .75); sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (.30, .37, .48, 1); bg.inputs[1].default_value = .85
def area(loc, tgt, e, s, c): l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.size = s; l.color = c; o = bpy.data.objects.new('a', l); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o)
area((4, -5, 5), (0, 0, 1), 560, 3., (1, .94, .86)); area((-5, -1, 3), (0, 0, 1), 240, 3, (.55, .75, 1)); area((-2.5, 4, 5), (0, 0, 1.2), 700, 2.4, (.75, .85, 1))
bpy.ops.mesh.primitive_plane_add(size=60); g = bpy.context.object; mt = bpy.data.materials.new('g'); mt.use_nodes = True; mt.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.13, .15, .16, 1); mt.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .8; g.data.materials.append(mt)
cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam
S_ = float(sys.argv[6]) if len(sys.argv) > 6 else 1.
V = {'hf': ((1.15, -3.0, 1.95), (.0, -.92, 1.80), 62), 'hh': ((.0, -3.6, 1.75), (.0, -.8, 1.78), 66), 'mq': ((3.0, -4.6, 1.35), (.04, .02, 1.02), 44), 'mf': ((1.0, -3.3, 1.75), (.0, -.75, 1.52), 58), 'ml': ((6.2, .1, 1.25), (0, .16, 1.02), 40), 'mb': ((-3.5, 4.4, 2.3), (0, .15, .98), 40), 'bq': ((2.5, -5.2, 1.5), (.0, .12, 1.16), 46), 'bf': ((.75, -3.5, 1.75), (.0, -.2, 1.62), 62), 'bb': ((-3.4, 4.4, 2.2), (0, .3, 1.08), 42), 'bl': ((6.0, .1, 1.3), (0, .3, 1.1), 44), 'f': ((1.5, -3.6, 1.75), (.0, -.75, 1.42), 60), 'l': ((5.6, .15, 1.35), (0, .15, .98), 40), 'b': ((-3.4, 3.9, 2.4), (0, .2, .9), 42), 'q': ((3.1, -4.3, 1.75), (.05, -.05, .98), 46), 'hero': ((4.6, -5.4, 1.9), (.0, .45, 1.05), 38), 'face': ((1.15, -2.75, 2.05), (.02, -1.36, 1.86), 62), 'side': ((8.2, .7, 1.5), (0, .7, 1.05), 45), 'back': ((-4.8, 5.6, 3.2), (0, .5, 1.0), 38), 'body': ((2.6, -1.7, 1.7), (.1, -.2, 1.1), 50)}
for n in views: l, t, f = V[n]; l, t = [c * S_ for c in l], [c * S_ for c in t]; cam.location = l; cam.data.lens = f; cam.rotation_euler = (Vector(t) - Vector(l)).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = f'{out}_{n}.png'; bpy.ops.render.render(write_still=True)

from PIL import Image, ImageFilter, ImageChops
import numpy as np
for n in views:  # the game has bloom, so the preview does too
    p = f'{out}_{n}.png'; im = Image.open(p).convert('RGB'); a = np.asarray(im, float) / 255; m = np.clip((a.max(2) - .72) / .28, 0, 1) * np.clip((a.max(2) - a.min(2)) * 1.6, 0, 1); g = Image.fromarray((a * m[..., None] * 255).astype(np.uint8)); w = im.size[0]; o = a.copy()
    for r, k in ((w / 220, .35), (w / 70, .32), (w / 24, .26)): o = 1 - (1 - o) * (1 - np.asarray(g.filter(ImageFilter.GaussianBlur(r)), float) / 255 * k)
    Image.fromarray((o * 255).astype(np.uint8)).save(p)
