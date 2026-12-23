# Lights the cave ahead of time: daylight at the two mouths, the shaft over the island, the glow-worms, and how closed-in each spot is.
# python cavelight.py in.npz workdir    (needs simplify.mjs to have written high.bin)
import bpy, sys, numpy as np
from mathutils import Vector
from scipy import ndimage as nd
q = np.load(sys.argv[1]); W = sys.argv[2]; lo, C, D = q['lo'], float(q['C']), np.float32(q['D']); V = np.fromfile(W + '/v.bin', np.float32).reshape(-1, 3); T = np.fromfile(W + '/high.bin', np.uint32).reshape(-1, 3)
use = np.unique(T); re = np.zeros(len(V), np.int64); re[use] = np.arange(len(use)); v = V[use]; t = re[T]; print('light for', len(v), 'points,', len(t), 'faces')
u = ((v - lo) / C).T; g = np.stack([nd.map_coordinates(np.gradient(D, axis=a), u, order=1) for a in range(3)], 1); nrm = -g / (np.linalg.norm(g, axis=1)[:, None] + 1e-9)
P = lambda x, y, z: Vector((x, -z, y)); X = lambda a: np.float32(a[:, [0, 2, 1]] * [1, -1, 1])
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'; S.render.threads_mode = 'FIXED'; S.render.threads = 4; S.cycles.max_bounces = 6; S.cycles.diffuse_bounces = 6; S.cycles.sample_clamp_indirect = 8; w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (0, 0, 0, 1); w.light_settings.distance = 3.2
def mesh(name, v, t):
    m = bpy.data.meshes.new(name); m.vertices.add(len(v)); m.vertices.foreach_set('co', X(v).ravel()); m.loops.add(t.size); m.polygons.add(len(t)); m.loops.foreach_set('vertex_index', np.int32(t).ravel()); m.polygons.foreach_set('loop_start', np.arange(0, t.size, 3, dtype=np.int32)); m.polygons.foreach_set('loop_total', np.full(len(t), 3, np.int32)); m.update(); m.polygons.foreach_set('use_smooth', np.ones(len(t), bool)); o = bpy.data.objects.new(name, m); S.collection.objects.link(o); return o
def mat(name, col, em=0): m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*[col] * 3, 1); b.inputs['Roughness'].default_value = 1; b.inputs['Specular IOR Level'].default_value = 0; b.inputs['Emission Color'].default_value = (1, 1, 1, 1); b.inputs['Emission Strength'].default_value = em; return m
o = mesh('cave', v, t); o.data.materials.append(mat('rock', .45)); a = o.data.color_attributes.new('b', 'FLOAT_COLOR', 'POINT'); o.data.color_attributes.active_color = a; o.select_set(True); bpy.context.view_layer.objects.active = o
bpy.ops.mesh.primitive_plane_add(size=1, location=P(94, -19.4, 30)); wa = bpy.context.object; wa.scale = (74, 50, 1); wm = mat('water', .02); wa.data.materials.append(wm); wa.select_set(False); o.select_set(True); bpy.context.view_layer.objects.active = o
# where the glow-worms live: thick in a band across the roof, like the Milky Way, thin elsewhere
r = np.random.default_rng(3); fv = V[q['T']]; c = fv.mean(1); n = np.cross(fv[:, 1] - fv[:, 0], fv[:, 2] - fv[:, 0]); ar = np.linalg.norm(n, axis=1) / 2; uc = ((c - lo) / C).T; cn = -np.stack([nd.map_coordinates(np.gradient(D, axis=a), uc, order=1) for a in range(3)], 1); cn /= np.linalg.norm(cn, axis=1)[:, None] + 1e-9
band = np.exp(-((c[:, 2] - 28 - 5 * np.sin((c[:, 0] - 60) * .055)) / 6.5) ** 2); lump = .5 + .5 * np.sin(c[:, 0] * .43 + 2 * np.sin(c[:, 2] * .31)) * np.sin(c[:, 2] * .52 + 1.4 * np.sin(c[:, 0] * .27)); fine = .5 + .5 * np.sin(c[:, 0] * 1.7 + 2 * np.sin(c[:, 2] * 1.3)) * np.sin(c[:, 2] * 1.9 + c[:, 1]); hall = (c[:, 0] > 58) & (c[:, 0] < 129) & (c[:, 1] > -13.5) & (c[:, 1] < 6.6) & (cn[:, 1] < -.15) & (c[:, 2] > 5); den = hall * (.045 + band * (.35 + 1.5 * lump ** 2 * fine) + .3 * lump ** 3 * fine) * ar * np.clip(-cn[:, 1] + .2, 0, 1); den[np.hypot(c[:, 0] - 101.7, c[:, 2] - 32) < 3.4] = 0
k = r.choice(len(c), 5200, p=den / den.sum(), replace=False); wp = c[k] + cn[k] * .035; wb = r.lognormal(0, .55, len(k)); wb = np.clip(wb / 3.2, .1, 1); np.savez(W + '/worms.npz', p=np.float32(wp), b=np.float32(wb))
e = np.repeat(wp + cn[k] * .1, 3, 0); a1 = np.cross(cn[k], [.3, .2, .9]); a1 /= np.linalg.norm(a1, axis=1)[:, None]; a2 = np.cross(cn[k], a1); s = .16 * np.sqrt(wb)[:, None]; e[0::3] += a1 * s; e[1::3] += (-a1 * .5 + a2 * .87) * s; e[2::3] += (-a1 * .5 - a2 * .87) * s; go = mesh('worms', np.float32(e), np.arange(len(e)).reshape(-1, 3)); go.data.materials.append(mat('worm', 0, 60)); go.select_set(False)
def area(p, t, size, e, name='A'): l = bpy.data.lights.new(name, 'AREA'); l.shape = 'DISK'; l.size = size; l.energy = e; ob = bpy.data.objects.new(name, l); ob.location = P(*p); ob.rotation_euler = (P(*t) - P(*p)).to_track_quat('-Z', 'Y').to_euler(); S.collection.objects.link(ob); return ob
day = [area((-8.4, 2.6, -1.4), (10, .6, 2), 5, 1500), area((127.4, -3.4, .8), (150, -8, 5), 5, 1500)]
sp = bpy.data.lights.new('sun', 'SPOT'); sp.energy = 90000; sp.spot_size = .19; sp.spot_blend = .35; sp.shadow_soft_size = .25; so = bpy.data.objects.new('sun', sp); so.location = P(102.7, 12.8, 31.8); so.rotation_euler = (P(101.2, -18.3, 32) - so.location).to_track_quat('-Z', 'Y').to_euler(); S.collection.objects.link(so); sky = [so, area((102.3, 12.6, 32), (101.5, 0, 32), 3.2, 1100)]
sets = { 'shaft': (sky, 300), 'worms': ([go], 220), 'day': (day, 220) }; res = {}; every = sky + [go] + day
adj = np.concatenate([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]); cnt = np.bincount(adj.ravel(), minlength=len(v)) + 0.
def even(x): y = np.bincount(adj[:, 0], x[adj[:, 1]], len(v)) + np.bincount(adj[:, 1], x[adj[:, 0]], len(v)); return .4 * x + .6 * y / np.maximum(cnt, 1)
def get(): b = np.empty(len(v) * 4, np.float32); a.data.foreach_get('color', b); return b.reshape(-1, 4)[:, :3].mean(1)
for name, (on, spp) in sets.items():
    for l in every: l.hide_render = l not in on
    S.cycles.samples = spp; bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}, target='VERTEX_COLORS'); x = get(); x = even(even(x)) if name != 'shaft' else even(x); res[name] = x; print(name, 'mean', x.mean(), 'p50', np.median(x), 'p99', np.percentile(x, 99), 'max', x.max(), flush=True)
for l in every: l.hide_render = True
S.cycles.samples = 160; bpy.ops.object.bake(type='AO', target='VERTEX_COLORS'); res['ao'] = even(get()); print('ao', res['ao'].mean())
calc = nd.map_coordinates(np.float32(q['calc']), u, order=1); np.savez(W + '/lit.npz', v=v, t=t, n=np.float32(nrm), use=use, calc=calc, **res)
