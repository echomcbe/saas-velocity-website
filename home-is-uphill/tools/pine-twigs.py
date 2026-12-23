# Pictures of pine sprays for the old pine's needles: each cell is one scanned sapling (Poly Haven "Pine Sapling Small", CC0) seen from the side. Colour + see-through, and which way each needle faces.
import bpy, sys, math, numpy as np
from mathutils import Vector
SRC, OUT = sys.argv[1:3]; CW, CH = 512, 768
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=SRC); S = bpy.context.scene
S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'; S.cycles.samples = 24; S.cycles.use_denoising = False; S.cycles.max_bounces = 0; S.cycles.transparent_max_bounces = 16; S.render.film_transparent = True; S.view_settings.view_transform = 'Raw'; S.render.resolution_x, S.render.resolution_y = CW, CH; S.render.image_settings.file_format = 'OPEN_EXR'; S.render.image_settings.color_mode = 'RGBA'; S.render.threads_mode = 'FIXED'; S.render.threads = 3; S.cycles.pixel_filter_type = 'GAUSSIAN'; S.cycles.filter_width = 1.2
w = bpy.data.worlds.new('w'); S.world = w; O = [o for o in S.objects if o.type == 'MESH']; MATS = {}
for m in bpy.data.materials:
    if not m.use_nodes: continue
    n, l = m.node_tree.nodes, m.node_tree.links; d = next((x for x in n if x.type == 'TEX_IMAGE' and 'diff' in x.image.name), None); b = next(x for x in n if x.type == 'BSDF_PRINCIPLED')
    out = next(x for x in n if x.type == 'OUTPUT_MATERIAL'); e = n.new('ShaderNodeEmission'); l.new(d.outputs['Color'], e.inputs['Color']); l.new(e.outputs[0], out.inputs['Surface']); geo = n.new('ShaderNodeNewGeometry'); tr = n.new('ShaderNodeVectorTransform'); tr.vector_type = 'NORMAL'; tr.convert_from = 'WORLD'; tr.convert_to = 'CAMERA'; l.new(geo.outputs['Normal'], tr.inputs[0]); mu = n.new('ShaderNodeVectorMath'); mu.operation = 'MULTIPLY_ADD'; l.new(tr.outputs[0], mu.inputs[0]); mu.inputs[1].default_value = (.5, .5, -.5); mu.inputs[2].default_value = (.5, .5, .5); MATS[m.name] = (l, d, mu, e)
cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); S.collection.objects.link(cam); S.camera = cam; cam.data.type = 'ORTHO'
def shot(o, a, name):
    for x in O: x.hide_render = x is not o
    v = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); M = np.array(o.matrix_world); v = v @ M[:3, :3].T + M[:3, 3]; c = v.mean(0); r = np.array([math.cos(a), math.sin(a), 0]); f = np.array([-math.sin(a), math.cos(a), 0]); u = v @ r; z0, z1 = v[:, 2].min(), np.quantile(v[:, 2], .9999); u0, u1 = np.quantile(u, [.0005, .9995]); h = max(z1 - z0, (u1 - u0) * CH / CW) * 1.03; mid = r * ((u0 + u1) / 2) + f * float(v @ f @ np.ones(len(v)) / len(v)) + np.array([0, 0, z0 + h / 2 - .004]); p = mid - f * 5; cam.location = p; cam.rotation_euler = (math.pi / 2, 0, a); cam.data.ortho_scale = h; stem = float((v[v[:, 2] < z0 + .06] @ r).mean()); print('CELL', name, round(h, 3), round((stem - (u0 + u1) / 2) / (h * CW / CH) + .5, 3))
    for k in ('c', 'n'):
        for l, d, mu, e in MATS.values(): l.new(d.outputs['Color'] if k == 'c' else mu.outputs[0], e.inputs['Color'])
        S.render.filepath = f'{OUT}/{name}_{k}.exr'; bpy.ops.render.render(write_still=True)
j = 0
for o in sorted(O, key=lambda o: o.name):
    for a in (.3, 1.9): shot(o, a, f't{j}'); j += 1
