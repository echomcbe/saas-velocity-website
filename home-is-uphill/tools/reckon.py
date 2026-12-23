# Builds Old Reckon, the tall herder from the island's stories: a goat-hair cloak to the ground, a goat's skull, long horns and a cracked bell.
# Run with Blender's Python (numpy, scikit-image): python reckon.py <output folder> [see]
import bpy, sys, os, math, numpy as np
from mathutils import Vector
from skimage.measure import marching_cubes
OUT = sys.argv[1]; SEE = len(sys.argv) > 2; r = np.array; rng = np.random.default_rng(5)
# points are [right, forward, up]; each piece: points, faces, colours, fur length, bone
P = []
def add(p, f, c, l, b): n = len(p); P.append((r(p, float), f, np.tile(r(c, float), (n, 1)) if np.ndim(c) == 1 else r(c), np.full(n, l) if np.ndim(l) == 0 else r(l), b))
def grid(n, k, fn, closed=True):
    p = [fn(i / n, j / k) for j in range(k + 1) for i in range(n if closed else n + 1)]; w = n if closed else n + 1; f = []
    for j in range(k):
        for i in range(n): a = j * w + i; b = j * w + (i + 1) % w; f += [(a, b, a + w), (b, b + w, a + w)]
    return p, f
# the cloak: folds that deepen towards the ground, shoulders, then a hood
prof = [(0, .70), (.12, .64), (.4, .55), (.9, .46), (1.4, .42), (1.75, .43), (1.98, .41), (2.12, .30), (2.24, .235), (2.38, .235), (2.52, .19), (2.60, .08)]
def cloak(u, v):
    z = v * 2.60; i = max(0, min(len(prof) - 2, next((k for k in range(len(prof) - 1) if z <= prof[k + 1][0]), len(prof) - 2))); t = (z - prof[i][0]) / (prof[i + 1][0] - prof[i][0]); t = t * t * (3 - 2 * t) * .5 + t * .5; R = prof[i][1] + (prof[i + 1][1] - prof[i][1]) * t; a = u * 2 * math.pi; low = max(0, 1 - z / 1.9); R *= 1 + low * (.10 * math.sin(a * 9 + z * 1.2) + .05 * math.sin(a * 5 + 1.7)); wide = 1 + .16 * math.exp(-((z - 1.92) / .25) ** 2); back = -.02 - .06 * math.sin(min(1, z / 2.2) * math.pi); face = max(0, math.sin(a)) ** 6 * math.exp(-((z - 2.40) / .16) ** 2) * .16
    return (math.cos(a) * R * wide, math.sin(a) * R * .8 + back + .10 * max(0, (z - 1.7) / .9) ** 1.5 - face, z)
p, f = grid(54, 46, cloak); z = r([q[2] for q in p]); n = rng.normal(0, 1, len(p)); base = r([.17, .16, .15]) * (1 + .09 * n)[:, None]; dirt = np.clip(1 - z / .7, 0, 1)[:, None]; pale = np.clip((z - 1.5) / .8, 0, 1)[:, None]; c = base * (1 - dirt * .6) + r([.10, .10, .10]) * pale; add(p, f, np.clip(c, .01, 1), 2.4 - 1.0 * np.clip((z - 2.05) / .35, 0, 1), 'Spine')
# the skull: a long goat's head of bone with deep eye holes
def cap(X, a, b, ra, rb, sq=1): x = X - r(a, float); x = np.stack([x[..., 0] / sq, x[..., 1], x[..., 2]], -1); d = r(b, float) - r(a, float); h = np.clip((x @ d) / (d @ d), 0, 1); return np.linalg.norm(x - h[..., None] * d, axis=-1) - (ra + (rb - ra) * h)
smin = lambda a, b, k: (lambda h: b + (a - b) * h - k * h * (1 - h))(np.clip(.5 + .5 * (b - a) / k, 0, 1))
v = .009; lo = r([-.17, .02, 2.02]); N = (40, 56, 60); G = np.stack(np.meshgrid(*[lo[i] + np.arange(N[i]) * v for i in range(3)], indexing='ij'), -1)
F = cap(G, (0, .15, 2.43), (0, .22, 2.40), .098, .082, .92); F = smin(F, cap(G, (0, .24, 2.36), (0, .40, 2.16), .062, .036, .85), .05); F = smin(F, cap(G, (0, .20, 2.29), (0, .37, 2.10), .036, .022, .9), .025)
for s in (1, -1):
    F = smin(F, cap(G, (s * .06, .20, 2.44), (s * .075, .26, 2.40), .030, .026), .03); F = np.maximum(F, -(np.linalg.norm(G - r([s * .088, .262, 2.375]), axis=-1) - .037)); F = np.maximum(F, -(cap(G, (s * .016, .425, 2.165), (s * .014, .34, 2.235), .013, .010))); F = np.maximum(F, -(cap(G, (s * .055, .28, 2.25), (s * .05, .36, 2.16), .011, .009)))
F = np.maximum(F, -(np.abs(cap(G, (0, .22, 2.315), (0, .42, 2.115), .001, .001)) - .0035 + 0 * F)) if 0 else F
V, T, _, _ = marching_cubes(F, 0, spacing=(v,) * 3); V = V + lo; T = T if np.einsum('ij,ij->', np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]), V[T].mean(1) - V.mean(0)) > 0 else T[:, ::-1]
bpy.ops.wm.read_factory_settings(use_empty=True); SC = bpy.context.scene; m = bpy.data.meshes.new('s'); m.from_pydata([tuple(q) for q in V], [], T.tolist()); o = bpy.data.objects.new('s', m); SC.collection.objects.link(o); bpy.context.view_layer.objects.active = o; o.select_set(True)
for k, a in (('SMOOTH', {'factor': .5, 'iterations': 2}), ('DECIMATE', {'ratio': min(1, 2600 / len(T))})):
    q = o.modifiers.new('m', k); [setattr(q, x, y) for x, y in a.items()]; bpy.ops.object.modifier_apply(modifier='m')
V = r([tuple(q.co) for q in m.vertices]); T = [tuple(q.vertices) for q in m.polygons]; bpy.data.objects.remove(o); e = np.minimum(np.linalg.norm(V - r([.088, .262, 2.375]), axis=1), np.linalg.norm(V - r([-.088, .262, 2.375]), axis=1)); hole = np.clip(1 - (e - .030) / .016, 0, 1)[:, None]; n = rng.normal(0, 1, len(V)); col = r([.62, .56, .45]) * (1 + .07 * n)[:, None]; stain = np.clip((2.30 - V[:, 2]) / .22, 0, 1)[:, None]; col = col * (1 - .42 * stain * r([.6, .8, 1])) * (1 - hole) + r([.012, .010, .010]) * hole; add(V, T, col, 0, 'Head')
# the horns: ridged, up, back and out
for s in (1, -1):
    def horn(u, t, s=s):
        a = t * 2.1; c = r([s * (.055 + .33 * t + .16 * t * t), .13 - .42 * math.sin(a * .72) * t ** .8, 2.49 + .98 * t - .36 * t ** 2.4]); R = .042 * (1 - t * .9) * (1 + .10 * math.sin(t * 62)); b = u * 2 * math.pi; return tuple(c + R * r([math.cos(b), math.sin(b) * .9, math.sin(b) * .35]))
    p, f = grid(9, 44, horn); t = np.repeat(np.linspace(0, 1, 45), 9)[:, None]; add(p, f if s > 0 else [x[::-1] for x in f], r([.10, .08, .065]) * (1 - t) + r([.24, .20, .16]) * t, 0, 'Head')
# one long sleeve reaching forward, a thin hand and the bell
def sleeve(u, t): a = u * 2 * math.pi; c = r([.34 + .06 * math.sin(t * 2), .02 + .50 * t, 1.93 - .55 * t + .10 * t * t]); R = .125 + .035 * t; return tuple(c + r([math.cos(a) * R, math.sin(a) * R * .55, math.sin(a) * R * .8]))
p, f = grid(18, 14, sleeve); add(p, [x[::-1] for x in f], r([.17, .16, .15]) * (1 + .09 * rng.normal(0, 1, len(p)))[:, None], 1.9, 'Arm')
def tube(a, b, ra, rb, n=7, k=4, bend=(0, 0, 0)):
    a, b = r(a, float), r(b, float); d = (b - a) / np.linalg.norm(b - a); x = np.cross(d, r([0, 0, 1.])); x = x / (np.linalg.norm(x) + 1e-6); y = np.cross(d, x); return grid(n, k, lambda u, t: tuple(a + (b - a) * t + r(bend) * math.sin(t * math.pi) + (ra + (rb - ra) * t) * (math.cos(u * 6.2832) * x + math.sin(u * 6.2832) * y)))
W = r([.40, .56, 1.47]); skin = (.20, .175, .15); p, f = tube(W + r([0, -.12, .07]), W + r([0, .06, -.02]), .030, .034); add(p, f, skin, 0, 'Arm')
for i in range(4): q = W + r([-.032 + i * .021, .05, -.02]); p, f = tube(q, q + r([0, .075, -.115 - .012 * (i in (1, 2))]), .0105, .007, 6, 4, (0, .035, .01)); add(p, f, skin, 0, 'Arm')
q = W + r([-.03, .0, -.03]); p, f = tube(q, q + r([.01, .075, -.09]), .012, .008, 6, 3); add(p, f, skin, 0, 'Arm')
bell = [(0, .012), (.012, .03), (.03, .040), (.09, .050), (.125, .062), (.135, .066), (.128, .058)]; C = W + r([0, .10, -.16])
p, f = grid(16, len(bell) - 1, lambda u, t: (lambda b: (C[0] + math.cos(u * 6.2832) * b[1], C[1] + math.sin(u * 6.2832) * b[1] * .8, C[2] - b[0]))(bell[round(t * (len(bell) - 1))])); add(p, f, (.16, .115, .05), 0, 'Bell')
# ---------- one mesh, four bones
to = lambda q: (q[0], -q[1], q[2]); VV = np.concatenate([x[0] for x in P]); TT = []; o = 0; BB = []
for x in P: TT += [tuple(i + o for i in t) for t in x[1]]; o += len(x[0]); BB += [x[4]] * len(x[0])
C, L = np.concatenate([x[2] for x in P]), np.concatenate([x[3] for x in P]); me = bpy.data.meshes.new('reckon'); me.from_pydata([to(q) for q in VV], [], [t[::-1] for t in TT] if 0 else TT); ob = bpy.data.objects.new('reckon', me); SC.collection.objects.link(ob); [setattr(q, 'use_smooth', True) for q in me.polygons]
ca = me.color_attributes.new('Color', 'FLOAT_COLOR', 'POINT'); ca.data.foreach_set('color', np.concatenate([np.clip(C, .004, 1), np.clip(L / 2.5, 0, 1)[:, None]], 1).astype(np.float32).ravel()); me.color_attributes.active_color = ca
BO = {'Root': (None, (0, 0, 0), (0, 0, .3)), 'Spine': ('Root', (0, 0, .3), (0, 0, 1.9)), 'Head': ('Spine', (0, .08, 2.3), (0, .3, 2.3)), 'Arm': ('Spine', (.33, .0, 1.93), (.40, .56, 1.5)), 'Bell': ('Arm', (.40, .66, 1.33), (.40, .66, 1.15))}
for n in BO:
    g = ob.vertex_groups.new(name=n)
    for i, b in enumerate(BB):
        w = 1. if b == n else 0.
        if b == 'Spine': k = min(1, max(0, (VV[i][2] - .1) / 1.5)); h = min(1, max(0, (VV[i][2] - 2.18) / .16)); w = {'Root': 1 - k, 'Spine': k * (1 - h), 'Head': k * h}.get(n, 0)
        if w > .01: g.add([i], w, 'REPLACE')
mt = bpy.data.materials.new('fur'); mt.use_nodes = True; nt = mt.node_tree; vc = nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name = 'Color'; nt.links.new(vc.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color']); me.materials.append(mt)
ar = bpy.data.armatures.new('rig'); rig = bpy.data.objects.new('rig', ar); SC.collection.objects.link(rig); bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT')
for n, (par, a, b) in BO.items():
    e = ar.edit_bones.new(n); e.head = to(a); e.tail = to(b); e.roll = 0
    if par: e.parent = ar.edit_bones[par]
bpy.ops.object.mode_set(mode='OBJECT'); ob.parent = rig; q = ob.modifiers.new('a', 'ARMATURE'); q.object = rig; print('verts', len(VV), 'tris', len(TT))
if SEE:
    SC.render.engine = 'CYCLES'; SC.cycles.samples = 16; SC.cycles.use_denoising = False; SC.render.resolution_x, SC.render.resolution_y = 420, 700; w = bpy.data.worlds.new('w'); SC.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.5, .56, .66, 1); l = bpy.data.lights.new('s', 'SUN'); l.energy = 3; q = bpy.data.objects.new('s', l); q.rotation_euler = (.8, .3, .6); SC.collection.objects.link(q); c = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', c); SC.collection.objects.link(cam); SC.camera = cam; os.makedirs(OUT + '/see', exist_ok=True)
    for i, (y, d, h, z) in enumerate([(20, 9, 1.7, 1.75), (80, 9, 1.7, 1.75), (25, 2.4, 2.4, 2.4)]):
        a = math.radians(y); t = Vector((0, 0, z)); cam.location = (math.sin(a) * d, -math.cos(a) * d, h); cam.rotation_euler = (cam.location - t).to_track_quat('Z', 'Y').to_euler(); SC.render.filepath = OUT + '/see/reckon%02d.png' % i; bpy.ops.render.render(write_still=True)
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, 'reckon.glb'), export_format='GLB', export_yup=True, export_animations=False, export_morph=False, export_vertex_color='ACTIVE', export_all_vertex_colors=False); print(os.path.getsize(os.path.join(OUT, 'reckon.glb')) // 1024, 'KB')
