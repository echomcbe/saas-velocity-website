"""Turn a detailed generated model into a game-ready, rigged creature.

    python rig_creature.py in.glb out.glb joints.json [--tris 40000] [--tex 2048] [--yaw 0]

Runs with Blender as a Python module (pip install bpy). joints.json holds joint positions in the
normalised space this script creates: feet on the ground at y=0, facing +Z, body length 1 unit.
Pass --measure to skip rigging and only write the normalised model plus preview renders.
"""
import argparse, json, math, sys
import bpy
from mathutils import Matrix, Vector

ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('dst'); ap.add_argument('joints', nargs='?')
ap.add_argument('--tris', type=int, default=40000); ap.add_argument('--tex', type=int, default=2048)
ap.add_argument('--yaw', type=float, default=0); ap.add_argument('--measure', action='store_true'); ap.add_argument('--previews')
a = ap.parse_args()

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=a.src)
meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
for o in bpy.context.scene.objects: o.select_set(o in meshes)
bpy.context.view_layer.objects.active = meshes[0]
if len(meshes) > 1: bpy.ops.object.join()
ob = bpy.context.view_layer.objects.active
ob.parent = None
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

# Blender is Z-up: game (x, y, z) = blender (x, z, -y)
ob.data.transform(Matrix.Rotation(math.radians(a.yaw), 4, 'Z'))
lo = Vector([min(v.co[i] for v in ob.data.vertices) for i in range(3)])
hi = Vector([max(v.co[i] for v in ob.data.vertices) for i in range(3)])
s = 1.0 / max(hi.y - lo.y, 1e-6)
ob.data.transform(Matrix.Scale(s, 4) @ Matrix.Translation((-(lo.x + hi.x) / 2, -(lo.y + hi.y) / 2, -lo.z)))

n = sum(len(p.vertices) - 2 for p in ob.data.polygons)
if n > a.tris:
    m = ob.modifiers.new('dec', 'DECIMATE'); m.ratio = a.tris / n
    bpy.ops.object.modifier_apply(modifier='dec')
bpy.ops.object.shade_smooth()
for img in bpy.data.images:
    if img.size[0] > a.tex: img.scale(a.tex, a.tex)

if a.previews:
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = 24; sc.cycles.use_denoising = False
    sc.render.resolution_x = sc.render.resolution_y = 512
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.75, .8, .85, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .7
    li = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); li.data.energy = 3; li.rotation_euler = (math.radians(50), 0, math.radians(35)); sc.collection.objects.link(li)
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'
    d = ob.dimensions; cam.data.ortho_scale = max(d) * 1.08; c = Vector((0, 0, d.z / 2))
    for name, v in dict(front=(0, -1, 0), side=(1, 0, 0), top=(0, -.001, 1), hero=(.8, -1, .35)).items():
        cam.location = c + Vector(v).normalized() * 6; cam.rotation_euler = (c - cam.location).to_track_quat('-Z', 'Y').to_euler()
        sc.render.filepath = f'{a.previews}_{name}.png'; bpy.ops.render.render(write_still=True)

if not a.measure:
    J = json.load(open(a.joints)); g2b = lambda p: Vector((p[0], -p[2], p[1]))
    arm = bpy.data.objects.new('rig', bpy.data.armatures.new('rig')); bpy.context.scene.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT'); eb = arm.data.edit_bones
    for b in J['bones']:
        e = eb.new(b['n']); e.head = g2b(b['at']); e.tail = g2b(b['to']); e.use_deform = b.get('deform', True)
        if b.get('parent'): e.parent = eb[b['parent']]
    bpy.ops.object.mode_set(mode='OBJECT'); ob.select_set(True); arm.select_set(True); bpy.context.view_layer.objects.active = arm
    bpy.ops.object.parent_set(type='ARMATURE_AUTO')
    empty = sum(1 for v in ob.data.vertices if not v.groups); print('vertices without weights:', empty, 'of', len(ob.data.vertices))
    bpy.context.view_layer.objects.active = ob; bpy.ops.object.vertex_group_limit_total(limit=4); bpy.ops.object.vertex_group_normalize_all()

bpy.ops.export_scene.gltf(filepath=a.dst, export_format='GLB', export_image_format='WEBP', export_image_quality=88, export_yup=True)
print('dims', [round(x, 3) for x in ob.dimensions], 'tris', sum(len(p.vertices) - 2 for p in ob.data.polygons))
