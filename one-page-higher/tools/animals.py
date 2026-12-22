# Turns the public-domain (CC0) animals by Cestmir Dammer, kelgar.org, from opengameart.org into small GLB files.
# Run with Blender's Python: python animals.py <folder with the .blend files> <output folder>
import bpy, sys, os
SRC, OUT = sys.argv[-2:]
WANT = {
    'stag': ('deer/deer1.blend', 2.05, {'Eat.001': 'eat', 'Idle.000': 'idle', 'LookAround.000': 'look', 'Run': 'run', 'Die.000': 'fall'}, {'Body': ('body', 'deer-body-normal.png'), 'Head': ('head', 'deer-head-normal.png'), 'Antlers': ('deer-antlers.png', 'deer-antlers-normal.png'), 'Eye': (None, None)}),
    'doe': ('doe/doe.blend', 1.5, {'Eat.001': 'eat', 'Idle.000': 'idle', 'LookAround.000': 'look', 'Run': 'run', 'Die.000': 'fall'}, {'body': ('doe-body', None), 'head': ('doe-head', None), 'Eye': (None, None)}),
    'hare': ('rabbit/rabbit.blend', .5, {'Guarding': 'idle', 'Sitting.000': 'eat', 'Running': 'run', 'Jump': 'hop', 'Dying.000': 'fall'}, {'Fur.001': ('rabbot-skinn', 'rabbit-NORM'), 'Fur': ('Fur-skin', None)}),
    'fish': ('fish/scardinius.blend', .1, {'swim': 'run'}, {'Fish': ('Fish', None), 'Fish-PL': ('Fish', None), 'Eyes.001': (None, None)}),
}
for name, (f, tall, acts, mats) in WANT.items():
    bpy.ops.wm.open_mainfile(filepath=os.path.join(SRC, f), use_scripts=False)
    for o in list(bpy.data.objects):
        if o.type in ('CAMERA', 'LIGHT') or o.name.startswith('Plane') or (name == 'hare' and o.name == 'Fur'): bpy.data.objects.remove(o, do_unlink=True)
    arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); meshes = [o for o in bpy.data.objects if o.type == 'MESH']
    for m in bpy.data.materials:
        if m.name not in mats: continue
        col, nor = mats[m.name]; m.use_nodes = True; t = m.node_tree; seen = [n.image.name for n in t.nodes if n.type == 'TEX_IMAGE' and n.image]; print(name, m.name, 'had', seen); t.nodes.clear()
        out = t.nodes.new('ShaderNodeOutputMaterial'); b = t.nodes.new('ShaderNodeBsdfPrincipled'); t.links.new(b.outputs[0], out.inputs[0]); b.inputs['Roughness'].default_value = .85 if col else .15
        if name == 'fish': b.inputs['Roughness'].default_value = .35
        if col:
            i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images[col]; i.image.scale(512, 512); t.links.new(i.outputs[0], b.inputs['Base Color'])
            if m.name in ('Fish-PL', 'Fur') : t.links.new(i.outputs[1], b.inputs['Alpha']); m.blend_method = 'CLIP'
        else: b.inputs['Base Color'].default_value = (.02, .012, .008, 1)
        if nor:
            i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images[nor]; i.image.scale(512, 512); i.image.colorspace_settings.name = 'Non-Color'; n = t.nodes.new('ShaderNodeNormalMap'); t.links.new(i.outputs[0], n.inputs[1]); t.links.new(n.outputs[0], b.inputs['Normal'])
    for a in list(bpy.data.actions):
        if a.name in acts: a.name = acts[a.name]
        else: bpy.data.actions.remove(a)
    for a in bpy.data.actions: # keep the long sitting loops short
        a.use_frame_range = True; r = a.frame_range; a.frame_start, a.frame_end = r[0], min(r[1], r[0] + 200)
    bpy.context.view_layer.update(); lo = min((o.matrix_world @ v.co).z for o in meshes for v in o.data.vertices); hi = max((o.matrix_world @ v.co).z for o in meshes for v in o.data.vertices); print(name, 'height', hi - lo, 'actions', [a.name for a in bpy.data.actions], 'bones', len(arm.data.bones))
    bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, name + '.glb'), export_format='GLB', export_animation_mode='ACTIONS', export_yup=True, export_force_sampling=True, export_frame_step=2, export_optimize_animation_size=True, export_image_format='WEBP', export_image_quality=80, export_def_bones=False, export_morph=False)
    print(name, os.path.getsize(os.path.join(OUT, name + '.glb')) // 1024, 'KB')
