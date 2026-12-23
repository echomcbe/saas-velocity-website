"""Daylight studio for people, same light as the creature stage. studio.py in.glb outdir size samples "views" [pose.json text] [backdrop]
views: name=az,elev,what with what = full | bust | face | a bone name:radius ; ready-made: hero face front prof side back quarter hand."""
import sys, os, json, math, bpy
import numpy as np
from mathutils import Vector, Matrix
src, out, size, spp, views = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5].split(); pose = json.loads(sys.argv[6]) if len(sys.argv) > 6 and sys.argv[6] else {}; arena = sys.argv[7] if len(sys.argv) > 7 else 'sky'
READY = dict(hero=(28, 4, 'full'), face=(24, 3, 'face'), front=(0, 2, 'face'), prof=(90, 2, 'face'), side=(90, 4, 'full'), back=(200, 8, 'full'), quarter=(-32, 4, 'full'), bust=(24, 4, 'bust'), nape=(205, 10, 'face'), hand=(60, 5, 'fcR:.17'), handb=(-20, 5, 'fcR:.17'), full=(0, 3, 'full'), arm=(50, 10, 'fbR:.26'), low=(24, -10, 'face'), top=(30, 38, 'face'), behind=(180, 12, 'full'))
STUDIO = dict(fire='#a98f86 #2f262c', water='#5aa0b4 #0d2238', ice='#93b4cc #263a5c', earth='#b98d5e #38241f', magic='#8562ab #1b1036', sky='#93b9e0 #274579', fairy='#dba6c0 #553462', poison='#86a35f #1f172d', electric='#7780c0 #14153a', light='#dcbd8c #554050', leaf='#93b27d #1b382e', dark='#736fb2 #13132c')[arena]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src); sc = bpy.context.scene; arm = next(o for o in sc.objects if o.type == 'ARMATURE')
for m_ in {q for o in sc.objects if o.type == 'MESH' and o.data.color_attributes for q in o.data.materials}:  # shade painted on the points (hair)
    nt = m_.node_tree; bs = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); ln = bs.inputs['Base Color'].links; at = nt.nodes.new('ShaderNodeVertexColor')
    if ln: mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1; src_ = ln[0].from_socket; nt.links.new(src_, mx.inputs[6]); nt.links.new(at.outputs[0], mx.inputs[7]); nt.links.new(mx.outputs[2], bs.inputs['Base Color'])

for o in list(sc.objects):
    if o.type == 'MESH' and o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
for n, (x, y, z) in pose.items():
    b = arm.pose.bones.get(n)
    if b: p = b.head.copy(); R = Matrix.Rotation(z, 4, Vector((0, -1, 0))) @ Matrix.Rotation(y, 4, Vector((0, 0, 1))) @ Matrix.Rotation(x, 4, Vector((1, 0, 0))); b.matrix = Matrix.Translation(p) @ R @ Matrix.Translation(-p) @ b.matrix; bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get(); P = []
for o in sc.objects:
    if o.type == 'MESH': e = o.evaluated_get(dg); m = e.to_mesh(); a = np.empty(len(m.vertices) * 3); m.vertices.foreach_get('co', a); P.append((np.c_[a.reshape(-1, 3), np.ones(len(m.vertices))] @ np.array(e.matrix_world).T)[:, :3])
P = np.vstack(P); DZ = float(P[:, 2].min()) if not os.environ.get('LIFT') else float(P[:, 2].min()) - float(os.environ['LIFT']); P[:, 2] -= DZ; arm.location.z -= DZ; bpy.context.view_layer.update(); lo, hi = P.min(0), P.max(0); c = (lo + hi) / 2; h = hi[2]
J = json.load(open(src + '.json')); bonew = lambda n, o=None: np.array((lambda b: b.matrix @ (b.bone.matrix_local.inverted() @ Vector((o[0], -o[2], o[1])) if o is not None else Vector((0, 0, 0))))(arm.pose.bones[n])) - np.array([0, 0, DZ])
hc = bonew('head', J['hc'])
sc.render.threads_mode = 'FIXED'; sc.render.threads = 2; sc.render.engine = 'CYCLES'; sc.cycles.samples = spp; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4; sc.render.resolution_x = sc.render.resolution_y = size; sc.view_settings.view_transform = 'Khronos PBR Neutral'; sc.render.film_transparent = True; sc.render.image_settings.color_mode = 'RGBA'; sc.render.use_persistent_data = True
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.70, .80, .95, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .50
for m_ in bpy.data.materials:
    if m_.use_nodes and not m_.name.startswith(('eye', 'ring', 'metal')):
        for q_ in m_.node_tree.nodes:
            if q_.type == 'BSDF_PRINCIPLED': q_.inputs['Specular IOR Level'].default_value = .26
            if q_.type == 'BSDF_PRINCIPLED' and m_.name.startswith('skin'): q_.inputs['Subsurface Weight'].default_value = 0. if os.environ.get('NOSSS') else .0
bpy.ops.mesh.primitive_plane_add(size=80); fl = bpy.context.object; fm = bpy.data.materials.new('g'); fm.use_nodes = True; fm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.18, .18, .2, 1); fm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .9; fl.data.materials.append(fm); fl.is_shadow_catcher = True
L_ = []
def area(loc, tgt, e, s, k): l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.size = s; l.color = k; o = bpy.data.objects.new('a', l); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o); L_.append(o)
cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam
from PIL import Image, ImageFilter
def shot(name, az, el, what):
    while L_: bpy.data.objects.remove(L_.pop())
    A, E = math.radians(az), math.radians(el); f = np.array([math.sin(A), -math.cos(A), 0.]); sd = np.array([math.cos(A), math.sin(A), 0.]); r = .62; base = np.array([c[0], c[1], 0.]); hd = np.array([hc[0], hc[1], 0.])
    if what == 'full': F, tgt, lens = P, c.copy(), 60
    elif what == 'bust': F, tgt, lens = P[P[:, 2] > hc[2] - .52], hc - np.array([0, 0, .15]), 80
    elif what == 'face': F, tgt, lens = P[np.linalg.norm(P - hc, axis=1) < J['H'] * .80], hc.copy(), 85
    else: n, q = what.split(':'); b = bonew(n) + (np.array([0, 0, -.07]) if n.startswith('fc') else 0); F, tgt, lens = b + np.array([[i, j, k] for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]) * float(q) * .62, b, 85
    ro = base if what == 'full' else hd; P_ = lambda x, y, z: tuple(ro + sd * x * r + f * y * r + np.array([0, 0, z * r + (0 if what == 'full' else hc[2] * .55)])); T = tuple(tgt); area(P_(2.4, 4.2, 5.0), T, 400 * r * r, 1.7 * r, (1, .95, .86)); area(P_(-4.6, 2.2, 2.4), T, 105 * r * r, 5 * r, (.76, .87, 1)); area(P_(-2.4, -3.8, 4.4), T, 300 * r * r, 3.0 * r, (1, .97, .92))
    cam.data.lens = lens; dr = f * math.cos(E) + np.array([0, 0, math.sin(E)]); D = 3.
    for _ in range(12):
        cam.location = Vector(tgt + dr * D); cam.rotation_euler = Vector(-dr).to_track_quat('-Z', 'Y').to_euler(); bpy.context.view_layer.update(); M = np.array(cam.matrix_world.inverted()); q = np.c_[F, np.ones(len(F))] @ M.T; X, Y = q[:, 0] / -q[:, 2], q[:, 1] / -q[:, 2]; mx, my = (X.max() + X.min()) / 2, (Y.max() + Y.min()) / 2; U = np.array(cam.matrix_world)[:3, 1]; tgt = tgt + (sd * mx + U * my) * D * .8; D *= max(X.max() - X.min(), Y.max() - Y.min()) / (36 / lens * .90) * .6 + .4
    p = f'{out}/{name}.png'; sc.render.filepath = p; bpy.ops.render.render(write_still=True); k_ = np.asarray(Image.open(p).convert('RGBA'), float) / 255; e_, u_ = [np.array([int(q[i:i + 2], 16) / 255 for i in (1, 3, 5)]) for q in STUDIO.split()]; yy, xx = np.mgrid[0:size, 0:size] / size; q_ = np.clip(np.hypot((xx - .5) * 1.05, (yy - .46)) / .74, 0, 1); q_ = q_ * q_ * (3 - 2 * q_)
    u_ = u_ + (e_ - u_) * .38; e_ = e_ + (1 - e_) * .10; e_ = e_ + (e_.mean() - e_) * .22; u_ = u_ + (u_.mean() - u_) * .22; bg = e_ + (u_ - e_) * q_[..., None]; bg = bg + np.random.default_rng(1).uniform(-.004, .004, (size, size, 1)); al = k_[..., 3:]; a = np.clip(k_[..., :3] * al + bg * (1 - al), 0, 1)
    m = np.clip((a.max(2) - .74) / .26, 0, 1) * np.clip((a.max(2) - a.min(2) - .25) * 1.6, 0, 1); gl = Image.fromarray((a * m[..., None] * 255).astype(np.uint8)); o = a
    for r_, k in ((size / 200, .3), (size / 60, .25), (size / 20, .2)): o = 1 - (1 - o) * (1 - np.asarray(gl.filter(ImageFilter.GaussianBlur(r_)), float) / 255 * k)
    Image.fromarray((o * 255).astype(np.uint8)).save(p); print('shot', p, flush=True)
names = []
for v in views:
    n, _, q = v.partition('='); t = q.split(',') if q else None; names.append(n); shot(n, *(READY[n] if not t else (float(t[0]), float(t[1]), t[2])))
s = Image.new('RGB', (size * len(names), size)); [s.paste(Image.open(f'{out}/{n}.png').convert('RGB'), (i * size, 0)) for i, n in enumerate(names)]; s.save(f'{out}/now.png')
