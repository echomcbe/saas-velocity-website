# Makes the two climbers, a man and a woman, with every piece of clothing as its own part. MakeHuman (MPFB) inside Blender's Python.
# python wear.py <output folder> <m|w> [parts to picture, comma separated]
import bpy, sys, os, re, math, numpy as np, addon_utils, bmesh
from mathutils import Vector
OUT, WHO = sys.argv[1], sys.argv[2]; SEE = [s.split(',') for s in sys.argv[3:]]
addon_utils.enable('bl_ext.user_default.mpfb', default_set=True)
from bl_ext.user_default.mpfb.services.humanservice import HumanService as H
from bl_ext.user_default.mpfb.services.locationservice import LocationService
from bl_ext.user_default.mpfb.services.targetservice import TargetService
D = LocationService.get_user_data(); R = dict(asian=.12, caucasian=.88, african=0)
# name: (asset, tint or None to keep its own colours, picture size, most triangles)
MAN = WHO == 'm'
WEAR = {
    'top_gansey': ('toigo_fisherman_sweater', (.8, .8, .8), 1024, 7000), 'top_shirt': ('elvs_male_shirt_untucked_bd1', (.8, .8, .8), 1024, 6000), 'top_coat': ('punkduck_winter_coat', (.8, .8, .8), 1024, 7000), 'top_hood': ('elvs_hooded_sweat_jacket1', (.8, .8, .8), 1024, 7500),
    'leg_wool': ('toigo_wool_pants', (.8, .8, .8), 512, 4200), 'leg_cargo': ('cortu_cargo_pants', (.8, .8, .8), 512, 4600),
    'foot_ankle': ('toigo_ankle_boots_male' if MAN else 'toigo_ankle_boots_female', (.8, .8, .8), 512, 3600), 'foot_winter': ('punkduck_winter_boots', (.8, .8, .8), 512, 3600), 'foot_tall': ('punkduck_medieval_boots', (.8, .8, .8), 512, 3600),
    'hat_beanie': ('elvs_slouchy_beanie1', (.8, .8, .8), 512, 2600), 'hat_knit': ('mindfront_knitted_hat_01', (.8, .8, .8), 512, 2600), 'hat_sherpa': ('mindfront_sherpa_hat', None, 512, 3200), 'hat_fish': ('mindfront_fishing_hat_01', (.8, .8, .8), 512, 2600), 'hat_fedora': ('fedora01', (.8, .8, .8), 512, 2600), 'hat_flat': ('elvs_male_flat_cap1', (.8, .8, .8), 512, 2400),
    'eye_round': ('toigo_round_glasses_leopard', (.2, .12, .06), 256, 1800), 'eye_dark': ('culturalibre_doc_ock_glasses', None, 256, 1800) }
HAIR = [('short02', (.3, .19, .11))] if MAN else [('braid01', (.36, .2, .1))]
if os.environ.get('HAIR'): HAIR = [(os.environ['HAIR'], HAIR[0][1])]
info = TargetService.get_default_macro_info_dict(); info.update(gender=1 if MAN else 0, age=.52 if MAN else .5, muscle=.72 if MAN else .66, weight=.47 if MAN else .46, height=.56 if MAN else .58, cupsize=.42, firmness=.55, race=R)
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
body = H.create_human(mask_helpers=True, detailed_helpers=True, extra_vertex_groups=True, feet_on_ground=True, scale=.1, macro_detail_dict=info)
def find(kind, name, ext): p = os.path.join(D, kind, name); return os.path.join(p, sorted(f for f in os.listdir(p) if f.endswith(ext))[0])
for t, w in (('mouth-angles-up', .45), ('mouth-dimples-in', .2)): TargetService.load_target(body, os.path.join(LocationService.get_mpfb_data('targets'), 'mouth', t + '.target.gz'), weight=w, name=t)
H.set_character_skin(find('skins', 'young_caucasian_male' if MAN else 'toigo_light_skin_female_freckles', '.mhmat'), body, skin_type='GAMEENGINE', material_instances=False); arm = H.add_builtin_rig(body, 'mixamo')
parts = [('body', body, None, 1024, 12000)]
def add(key, kind, name, tint, size, most, typ):
    try: o = H.add_mhclo_asset(find(kind, name, '.mhclo'), body, asset_type=typ, subdiv_levels=0, material_type='GAMEENGINE')
    except Exception as e: print('MISSING', name, repr(e)[:200]); return
    parts.append((key, o, tint, size, most))
add('eyes', 'eyes', 'low-poly', None, 128, 999, 'Eyes'); add('brows', 'eyebrows', 'eyebrow006' if MAN else 'eyebrow008', tuple(.7 * v for v in HAIR[0][1]), 128, 999, 'Eyebrows'); add('lashes', 'eyelashes', 'eyelashes01', (.05, .04, .03), 128, 999, 'Eyelashes') if os.path.isdir(os.path.join(D, 'eyelashes', 'eyelashes01')) else None
for n, t in HAIR: add('hair', 'hair', n, t, 512, 7000, 'Hair')
for k, (n, t, s, m) in WEAR.items(): add(k, 'clothes', n, t, s, m, 'Clothes')
def image(m, name):
    for l in m.node_tree.links:
        if l.to_socket.name == name and l.from_node.type == 'TEX_IMAGE': return l.from_node.image
        if l.to_socket.name == name and l.from_node.type in ('NORMAL_MAP', 'MIX_RGB', 'MIX'):
            for k in m.node_tree.links:
                if k.to_node == l.from_node and k.from_node.type == 'TEX_IMAGE': return k.from_node.image
def pixels(img, n): c = img.copy(); c.scale(n, n); p = np.empty(n * n * 4, np.float32); c.pixels.foreach_get(p); bpy.data.images.remove(c); return p.reshape(n, n, 4)
def dye(p, tint, hairy, size): # keep the light and dark of the cloth, change the colour
    lum = p[..., :3] @ np.array([.3, .59, .11], np.float32); w = p[..., 3] > .3
    if hairy and w.any():
        k = max(3, size // 80); W1, L1 = w.astype(np.float32), lum * w
        for ax in (0, 1):
            for _ in range(2): W1, L1 = (sum(np.roll(q, d, ax) for d in range(-k, k + 1)) / (2 * k + 1) for q in (W1, L1))
        lum = np.where(w, lum / np.maximum(L1 / np.maximum(W1, 1e-3), .02), 1)
    g = lum / max(.02, float(np.median(lum[w])) if w.any() else .5); p[..., :3] = np.clip(np.array(tint, np.float32) * (np.clip(g, 0, 2.6) ** (.6 if hairy else .85))[..., None], 0, 1); return p
def mats(o): return [m for m in o.data.materials if m]
def pics(o, tint, size, hairy=False):
    ms = mats(o); img = next((image(m, 'Base Color') for m in ms if m.use_nodes and image(m, 'Base Color')), None); nm = next((image(m, 'Normal') for m in ms if m.use_nodes and image(m, 'Normal')), None)
    if img: p = pixels(img, size)
    else: p = np.ones((size, size, 4), np.float32); p[..., :3] = ms[0].diffuse_color[:3] if ms else .5
    if tint: p = dye(p, tint, hairy, size)
    if nm: nm.colorspace_settings.name = 'Non-Color'
    return p, pixels(nm, size) if nm else None
def save(px, name, data): h, w = px.shape[:2]; i = bpy.data.images.new(name, w, h, alpha=True); i.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; i.pixels.foreach_set(np.ascontiguousarray(px, np.float32).ravel()); i.pack(); return i
def material(name, c, n):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; b = next(q for q in t.nodes if q.type == 'BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value = .85; a = t.nodes.new('ShaderNodeTexImage'); a.image = save(c, name + '-col', False); t.links.new(a.outputs[0], b.inputs['Base Color']); t.links.new(a.outputs[1], b.inputs['Alpha'])
    if n is not None: e = t.nodes.new('ShaderNodeTexImage'); e.image = save(n, name + '-nor', True); f = t.nodes.new('ShaderNodeNormalMap'); t.links.new(e.outputs[0], f.inputs[1]); t.links.new(f.outputs[0], b.inputs['Normal'])
    return m
def uvs(o, f): uv = o.data.uv_layers.active.data; q = np.empty(len(uv) * 2, np.float32); uv.foreach_get('uv', q); q = q.reshape(-1, 2); q = q - np.floor(q) if q.min() < -.01 or q.max() > 1.01 else q; uv.foreach_set('uv', np.float32(f(np.clip(q, .002, .998))).ravel())
# the person: skin, eyes, brows and hair share one picture, 1536 x 1024
col = np.zeros((1024, 1536, 4), np.float32); at = {'body': (0, 0, 1024), 'hair': (1024, 0, 512), 'eyes': (1024, 512, 128), 'brows': (1152, 512, 128), 'lashes': (1280, 512, 128)}
mt = {}
for k, o, tint, size, _ in parts:
    if k in at:
        x, y, s = at[k]; p, _ = pics(o, tint, s, k in ('hair', 'brows'))
        if k == 'body': p[..., 3] = 1; p[..., :3] *= np.array((1, .955, .9) if MAN else (1, .94, .88), np.float32)
        col[y:y + s, x:x + s] = p; uvs(o, lambda q: (q * s + (x, y)) / (1536, 1024))
    else: p, n = pics(o, tint, size); uvs(o, lambda q: q); mt[k] = material(k, p, n)
person = material('person', col, None)
MAP = {'Hips': 'Hips', 'Spine': 'Spine02', 'Spine1': 'Spine01', 'Spine2': 'Spine', 'Neck': 'neck', 'Head': 'Head'}
for s in ('Left', 'Right'):
    for b in ('Shoulder', 'Arm', 'ForeArm', 'Hand', 'UpLeg', 'Leg', 'Foot'): MAP[s + b] = s + b
def goal(n):
    n = n.replace('mixamorig:', '')
    for s in ('Left', 'Right'):
        if n.startswith(s + 'Hand'): return s + 'Hand'
        if n.startswith(s + 'Toe'): return s + 'Foot'
    return MAP.get(n)
J = {b.name.replace('mixamorig:', ''): arm.matrix_world @ b.head_local for b in arm.data.bones}; outs = {}; base = []
# hands at rest: fingers a little curled and closer together, the way they hang
from mathutils import Matrix
def ease_hands():
    bones = {b.name.replace('mixamorig:', ''): b for b in arm.pose.bones}; W = arm.matrix_world; at3 = lambda n: W @ bones[n].head
    def turn(n, ax, a): b = bones[n]; h = at3(n); M = Matrix.Translation(h) @ Matrix.Rotation(a, 4, ax) @ Matrix.Translation(-h); b.matrix = W.inverted() @ M @ W @ b.matrix; bpy.context.view_layer.update()
    for s, k in (('Left', 1), ('Right', -1)):
        H1 = s + 'Hand'; d = (at3(H1 + 'Middle3') - at3(H1 + 'Middle1')).normalized(); a = at3(H1 + 'Pinky1') - at3(H1 + 'Index1'); palm = (-k * d.cross(a)).normalized(); ax = d.cross(palm).normalized()
        for f, c in (('Index', (12, 20, 14)), ('Middle', (17, 26, 17)), ('Ring', (22, 29, 18)), ('Pinky', (26, 30, 20))):
            e = at3(H1 + f + '3') - at3(H1 + f + '1'); e = (e - palm * e.dot(palm)).normalized(); turn(H1 + f + '1', palm, .72 * math.atan2(e.cross(d).dot(palm), e.dot(d)))
            for i, g in enumerate(c): turn(H1 + f + str(i + 1), ax, math.radians(g))
        t = (at3(H1 + 'Thumb3') - at3(H1 + 'Thumb1')).normalized(); q = t.cross((d + palm * .5).normalized())
        if q.length > 1e-3: q.normalize(); turn(H1 + 'Thumb1', q, math.radians(17)); turn(H1 + 'Thumb2', q, math.radians(9)); turn(H1 + 'Thumb3', q, math.radians(12))
ease_hands()
for key, o, _, _, most in parts:
    for m in o.modifiers: m.show_viewport = m.type != 'ARMATURE' or key == 'body'
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); W = {}
    for v in me.vertices:
        for gr in v.groups:
            t = goal(o.vertex_groups[gr.group].name) if gr.group < len(o.vertex_groups) else None
            if t and gr.weight > .001: W.setdefault(t, {}).setdefault(v.index, 0); W[t][v.index] += gr.weight
    mw = o.matrix_world.copy(); n = bpy.data.objects.new(key, me); bpy.context.scene.collection.objects.link(n); n.matrix_world = mw; me.materials.clear(); me.materials.append(person if key in at else mt[key])
    for p in me.polygons: p.material_index = 0; p.use_smooth = True
    n.vertex_groups.clear(); zs = [v.co.z for v in me.vertices]; top, low = max(zs), min(zs)
    if key.startswith('hat_') or key.startswith('eye_'): W = {'Head': {v.index: 1 for v in me.vertices}}
    if key.startswith('leg_'):
        for v in me.vertices: v.co -= v.normal * (.02 * max(0, 1 - (top - v.co.z) / .16))
    if key.startswith('top_'): # a looser fit away from the hem, so trousers never poke through
        for v in me.vertices:
            f = max(0, 1 - (v.co.z - low) / .34); v.co += v.normal * (.012 * f)
    if key.startswith('foot_') :
        for v in me.vertices: v.co += v.normal * .003
    if key == 'body':
        keep = set()
        for v in me.vertices:
            q = mw @ v.co; k = max(W, key=lambda t: W[t].get(v.index, 0)); side = 'Left' if k.startswith('Left') else 'Right'
            if k in ('Head', 'neck') or k.endswith('Hand') or (k.endswith('ForeArm') and (q - J[side + 'Hand']).length < .1) or (k in ('Spine', 'LeftShoulder', 'RightShoulder') and (q - J['Neck']).length < .125): keep.add(v.index)
        bm = bmesh.new(); bm.from_mesh(me); lay = bm.verts.layers.int.new('old'); bm.verts.ensure_lookup_table()
        for v in bm.verts: v[lay] = v.index
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.index not in keep], context='VERTS'); bm.verts.ensure_lookup_table(); bm.verts.index_update(); new = {v[lay]: v.index for v in bm.verts}; bm.to_mesh(me); bm.free(); W = {t: {new[i]: w for i, w in vs.items() if i in new} for t, vs in W.items()}
    for t, vs in W.items():
        vg = n.vertex_groups.new(name=t)
        for i, w in vs.items(): vg.add([i], min(1, w), 'REPLACE')
    if key[:4] in ('top_', 'leg_'): # sew the panels together, or thinning the mesh pulls them apart
        bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.0016); bm.to_mesh(me); bm.free()
    k = sum(len(p.vertices) - 2 for p in me.polygons)
    if k > most: d = n.modifiers.new('d', 'DECIMATE'); d.ratio = most / k; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); m2 = bpy.data.meshes.new_from_object(n.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); n.modifiers.clear(); n.data = m2
    print('  ', key, o.name, 'tris', k, '->', sum(len(p.vertices) - 2 for p in n.data.polygons), 'z %.2f..%.2f' % (low, top)); outs[key] = n; base += [n] if key in at else []
# which hair each hat hides: from the middle of the head, is there hat behind it? One bit a hat. Bit 6: hair that goes inside a hood.
from mathutils.bvhtree import BVHTree
HATS = ['hat_beanie', 'hat_knit', 'hat_sherpa', 'hat_fish', 'hat_fedora', 'hat_flat']; mid = J['Head'] + Vector((0, -.005, .1)); trees = []
for k in HATS: n = outs[k]; trees.append(BVHTree.FromPolygons([n.matrix_world @ v.co for v in n.data.vertices], [list(p.vertices) for p in n.data.polygons]))
for n in base:
    a = n.data.attributes.new('_HID', 'FLOAT', 'POINT'); hairy = n.name.startswith('hair')
    for v in n.data.vertices:
        q = n.matrix_world @ v.co; f = 0
        if hairy:
            for i, t in enumerate(trees):
                d = (q - mid).normalized(); up = d.angle(Vector((0, 0, 1)))
                if t.ray_cast(mid, d, 1)[0] is not None and up < 2.1 or t.find_nearest(q, .012)[0] is not None and q.z > J['Head'].z + .06: f |= 1 << i
            if q.z < J['Neck'].z + .06: f |= 64
        a.data[v.index].value = f
# the pack: canvas sack, flap, pockets, a bedroll on top, a coil of rope on the side, and straps that lie on whatever he wears
def pack():
    bm = bmesh.new(); parts2 = []; pal = {'canvas': 0, 'flap': 1, 'leather': 2, 'roll': 3, 'rope': 4, 'brass': 5}; uvl = bm.loops.layers.uv.new('u'); rnd = np.random.default_rng(4)
    tops = [BVHTree.FromPolygons([outs[k].matrix_world @ v.co for v in outs[k].data.vertices], [list(p.vertices) for p in outs[k].data.polygons]) for k in ('top_gansey', 'top_shirt', 'top_coat', 'top_hood')]; S = J['Spine2']; N = J['Neck']; back = max((t.ray_cast(Vector((0, .6, S.z + .02)), Vector((0, -1, 0)))[0] or Vector((0, .1, 0))).y for t in tops) + .006
    def grab(m, faces0): # colour the new faces
        for f in list(bm.faces)[faces0:]:
            for l in f.loops: l[uvl].uv = ((m + .5) / 8, .5)
            f.smooth = True
    def soft(c, size, m, puff=.03, cuts=5, sag=0):
        k = len(bm.faces); v0 = len(bm.verts); g = bmesh.ops.create_cube(bm, size=1); es = list({e for v in g['verts'] for e in v.link_edges}); bmesh.ops.subdivide_edges(bm, edges=es, cuts=cuts, use_grid_fill=True); bm.verts.ensure_lookup_table()
        for v in list(bm.verts)[v0:]:
            q = v.co * 2; e = Vector([q[i] * (1 - .5 * max(0, abs(q[(i + 1) % 3]) - .55) ** 2 - .5 * max(0, abs(q[(i + 2) % 3]) - .55) ** 2) for i in range(3)]); b = [1 - e[i] ** 2 for i in range(3)]; w = Vector([e[i] * size[i] / 2 + math.copysign(puff * b[(i + 1) % 3] * b[(i + 2) % 3], e[i]) * (abs(e[i]) > .7) for i in range(3)]); w += Vector([math.sin(w.z * 41 + w.x * 23 + c[0] * 9) * .0028, math.sin(w.x * 37 + w.z * 29) * .0032, math.sin(w.x * 21 + w.y * 33) * .002]); w.z -= sag * (1 - e.z) * .5 * (1 - e.x ** 2) * .4; v.co = w + Vector(c)
        grab(pal[m], k)
    def tube(P, r, m, n=8, flat=None, closed=False):
        k = len(bm.faces); rings = []; L = len(P)
        for i, p in enumerate(P):
            a = P[(i - 1) % L if closed else max(0, i - 1)]; b = P[(i + 1) % L if closed else min(L - 1, i + 1)]; d = (b - a).normalized(); u = (flat[i] if flat else Vector((0, 0, 1)) if abs(d.z) < .9 else Vector((1, 0, 0))); x = d.cross(u).normalized(); y = x.cross(d).normalized(); rx, ry = r if isinstance(r, tuple) else (r, r); rings.append([bm.verts.new(p + x * math.cos(t) * rx + y * math.sin(t) * ry) for t in [j / n * 6.2832 for j in range(n)]])
        for i in range(L if closed else L - 1):
            for j in range(n): bm.faces.new((rings[i][j], rings[i][(j + 1) % n], rings[(i + 1) % L][(j + 1) % n], rings[(i + 1) % L][j]))
        if not closed:
            bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
        grab(pal[m], k)
    y = back + .085; z = S.z - .035; soft((0, y, z), (.29, .15, .40), 'canvas', .022, 7, .02); soft((0, y + .012, z + .165), (.305, .185, .115), 'flap', .016, 5); soft((0, y + .095, z - .075), (.2, .06, .19), 'canvas', .014, 5); soft((0, y + .104, z + .005), (.21, .062, .06), 'flap', .008, 4)
    for sx in (-1, 1): soft((sx * .163, y + .005, z - .09), (.055, .1, .19), 'canvas', .01, 4)
    for sx in (-.075, .075): tube([Vector((sx, y + .1 + .02 * math.sin(t * 3.1), z + .19 - t * .24)) for t in np.linspace(0, 1, 9)], (.012, .0035), 'leather', 6, [Vector((0, 1, 0))] * 9); soft((sx, y + .121, z - .0), (.028, .008, .034), 'brass', .001, 2)
    for i, ry in enumerate((.052,)):
        rz = z + .275; k = len(bm.faces); tube([Vector((x, y - .005, rz)) for x in np.linspace(-.2, .2, 11)], (.056, .056), 'roll', 18)
        for ex in (-.2, .2): tube([Vector((ex, y - .005 + math.cos(t * 2) * .05 * (1 - t / 15), rz + math.sin(t * 2) * .05 * (1 - t / 15))) for t in np.linspace(0, 12, 60)], .0045, 'roll', 5)
    for sx in (-.1, .1): tube([Vector((sx, y - .005 + math.cos(t) * .06, z + .275 + math.sin(t) * .06)) for t in np.linspace(0, 6.2832, 22)[:-1]], (.011, .003), 'leather', 6, [Vector((0, math.cos(t), math.sin(t))) for t in np.linspace(0, 6.2832, 22)[:-1]], True)
    for i in range(7): c = Vector((.2 + .014 * math.sin(i * 2.2), y + .0 + (i - 3) * .011, z + .02 + .008 * math.cos(i * 1.7))); tube([c + Vector((.012 * math.sin(t * 2 + i), math.sin(t) * .055, math.cos(t) * .115)) for t in np.linspace(0, 6.2832, 26)[:-1]], .0062, 'rope', 6, None, True)
    tube([Vector((.2 + math.cos(t) * .03, y - .0 + math.sin(t) * .052, z + .055 + .0016 * t)) for t in np.linspace(0, 25, 90)], .0062, 'rope', 6)
    sack = len(bm.verts)
    for sx in (-1, 1): # over the shoulder and back under the arm
        P, U = [], []
        for t in np.linspace(0, 1, 22):
            a = -1.0 + t * 3.75; x = sx * (.085 + .035 * math.sin(t * 3.1) + .04 * max(0, t - .7) / .3); c = Vector((x, .012, S.z + .06)); d = Vector((sx * .12 * t, math.cos(a + 1.45) * (1 if t < .5 else 1), math.sin(a + 1.45))).normalized(); h = [q[0] for q in (tr.ray_cast(c + d * .7, -d, .7) for tr in tops) if q[0] is not None]
            if not h: continue
            m = max(h, key=lambda p: (p - c).length); P.append(m + d * .006); U.append(d)
        if len(P) > 6:
            for _ in range(2): P = [P[0]] + [(P[i - 1] + P[i] * 2 + P[i + 1]) / 4 for i in range(1, len(P) - 1)] + [P[-1]]
            tube(P, (.021, .005), 'leather', 8, U)
    me = bpy.data.meshes.new('pack'); bm.normal_update(); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); n = bpy.data.objects.new('pack', me); bpy.context.scene.collection.objects.link(n); px = np.zeros((8, 64, 4), np.float32); px[..., 3] = 1
    for m, c in {'canvas': (.36, .33, .22), 'flap': (.30, .27, .17), 'leather': (.27, .15, .08), 'roll': (.42, .16, .12), 'rope': (.74, .6, .38), 'brass': (.6, .45, .2)}.items(): px[:, pal[m] * 8:pal[m] * 8 + 8, :3] = c
    me.materials.append(material('pack', px, None)); gs = outs['top_gansey']; near = BVHTree.FromPolygons([gs.matrix_world @ v.co for v in gs.data.vertices], [list(p.vertices) for p in gs.data.polygons]); names = [g.name for g in gs.vertex_groups]; got = {}
    for v in me.vertices:
        if v.index < sack: got.setdefault('Spine', {})[v.index] = 1; continue
        f = near.find_nearest(v.co)[2]; w = {}
        for vi in gs.data.polygons[f].vertices:
            for g in gs.data.vertices[vi].groups: w[names[g.group]] = w.get(names[g.group], 0) + g.weight
        t = sum(w.values()) or 1
        for g, q in w.items(): got.setdefault(g if 'Arm' not in g else g.replace('ForeArm', 'Shoulder').replace('Arm', 'Shoulder'), {}).setdefault(v.index, 0); got[g if 'Arm' not in g else g.replace('ForeArm', 'Shoulder').replace('Arm', 'Shoulder')][v.index] += q / t
    for g, vs in got.items():
        vg = n.vertex_groups.new(name=g)
        for i, q in vs.items(): vg.add([i], min(1, q), 'REPLACE')
    print('   pack tris', sum(len(p.vertices) - 2 for p in me.polygons)); return n
import math
outs['pack'] = pack()
with bpy.context.temp_override(active_object=base[0], object=base[0], selected_objects=base, selected_editable_objects=base): bpy.ops.object.join()
for _, o, *_ in parts: bpy.data.objects.remove(o, do_unlink=True)
bpy.context.view_layer.objects.active = arm; arm.select_set(True); bpy.ops.object.mode_set(mode='EDIT')
for b in list(arm.data.edit_bones):
    k = b.name.replace('mixamorig:', '')
    if k in MAP: b.name = 'keep_' + MAP[k]
for b in list(arm.data.edit_bones):
    if not b.name.startswith('keep_'): arm.data.edit_bones.remove(b)
for b in arm.data.edit_bones: b.name = b.name[5:]
bpy.ops.object.mode_set(mode='OBJECT'); arm.name = 'Rig'; live = {k: n for k, n in outs.items() if k == 'body' or k not in at}
for n in live.values(): mm = n.matrix_world.copy(); n.parent = arm; n.matrix_world = mm; md = n.modifiers.new('a', 'ARMATURE'); md.object = arm
print('head bone', tuple(round(v, 3) for v in arm.data.bones['Head'].head_local), 'feet', min((live['foot_ankle'].matrix_world @ v.co).z for v in live['foot_ankle'].data.vertices))
if not SEE: bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, WHO + '.glb'), export_format='GLB', export_yup=True, export_animations=False, export_image_format='WEBP', export_image_quality=82, export_morph=False, export_attributes=True); print(WHO, 'KB', os.path.getsize(os.path.join(OUT, WHO + '.glb')) // 1024)
for i, names in enumerate(SEE):
    for k, n in live.items(): n.hide_render = k != 'body' and k not in names
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = 12; s.cycles.use_denoising = False; s.render.threads_mode = 'FIXED'; s.render.threads = 2; s.render.resolution_x, s.render.resolution_y = 380, 760
    if not i: w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.5, .56, .65, 1); L = bpy.data.objects.new('l', bpy.data.lights.new('l', 'SUN')); L.data.energy = 3.5; L.rotation_euler = (.9, .2, .5); s.collection.objects.link(L); C = bpy.data.objects.new('c', bpy.data.cameras.new('c')); s.collection.objects.link(C); s.camera = C; C.data.lens = 88
    back = i % 2; C.location = ((1.5, -4.6, 1.3) if not back else (-1.4, 4.6, 1.5)); C.rotation_euler = (Vector((0, 0, .92)) - C.location).to_track_quat('-Z', 'Y').to_euler(); s.render.filepath = os.path.join(OUT, f'{WHO}{i}.png'); bpy.ops.render.render(write_still=True)
