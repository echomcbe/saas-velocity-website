# Makes the people you meet on the trail with MakeHuman (MPFB) inside Blender's Python. Bodies, skins and most clothes are CC0; the CC BY pieces are credited in the game.
# python folk.py <output folder> <name> [preview]
import bpy, sys, os, numpy as np, addon_utils
from mathutils import Vector
OUT, WHO = sys.argv[1], sys.argv[2]; SEE = len(sys.argv) > 3
addon_utils.enable('bl_ext.user_default.mpfb', default_set=True)
from bl_ext.user_default.mpfb.services.humanservice import HumanService as H
from bl_ext.user_default.mpfb.services.locationservice import LocationService
from bl_ext.user_default.mpfb.services.targetservice import TargetService
D = LocationService.get_user_data(); R = lambda a, c, b: {'asian': a, 'caucasian': c, 'african': b}
# sex (1 = male), age (.19 = ten years, .5 = 25, 1 = 90), muscle, weight, height; skin; hair; clothes with a tint each
FOLK = {
    'marta': dict(m=(0, .8, .72, .66, .5), race=R(0, 1, 0), skin='old_caucasian_female', warm=(1, .9, .8), hair=('elvs_braid_bun', (.72, .7, .68)), wear=[('toigo_fisherman_sweater', (.2, .33, .47)), ('toigo_wool_pants', (.36, .3, .25)), ('toigo_ankle_boots_female', (.24, .16, .11))], brow='eyebrow010', neck=.1),
    'pip': dict(hem=.03, m=(.6, .2, .5, .5, .5), race=R(.2, .4, .4), skin='young_african_male', hair=(os.environ.get('PIPH', 'short04'), (.13, .09, .07)), wear=[('toigo_fisherman_sweater', (.84, .58, .16)), ('cortu_cargo_pants', (.3, .36, .44)), ('toigo_ankle_boots_male', (.36, .22, .14)), ('elvs_male_flat_cap1', (.42, .26, .18))], brow='eyebrow006', neck=.1),
    'ona': dict(m=(0, .94, .4, .62, .4), race=R(1, 0, 0), skin='old_asian_female', warm=(1, .9, .8), hair=('elvs_50s_updo', (.86, .85, .84)), wear=[('mindfront_knitted_sweater_02', (.6, .17, .15)), ('toigo_wool_pants', (.26, .27, .33)), ('toigo_ankle_boots_female', (.28, .18, .13)), ('spamrakuen_tbm_glasses_frames_01', None)], brow='eyebrow001', neck=.1),
    'ilse': dict(hem=.02, m=(0, .58, .5, .45, .5), race=R(0, 1, 0), skin='toigo_light_skin_female_freckles', warm=(1, .93, .87), hair=('braid01', (.6, .32, .15)), wear=[('mindfront_lusekofta', None), ('cortu_cargo_pants', (.34, .33, .26)), ('toigo_ankle_boots_female', (.4, .25, .15))], brow='eyebrow008', neck=.12),
    'bram': dict(m=(1, .7, .66, .7, .47), race=R(0, 0, 1), skin='middleage_african_male', hair=None, wear=[('toigo_fisherman_sweater', (.2, .33, .2)), ('toigo_wool_pants', (.38, .32, .26)), ('toigo_ankle_boots_male', (.26, .18, .13)), ('rehmanpolanski_beard_viking', (.17, .155, .15)), ('elvs_slouchy_beanie1', (.72, .36, .12))], brow='eyebrow011', neck=.24),
    'dad': dict(m=(1, .84, .62, .6, .52), race=R(0, 1, 0), skin='middleage_caucasian_male', warm=(1, .93, .85), hair=None, wear=[('toigo_fisherman_sweater', (.72, .66, .54)), ('toigo_wool_pants', (.26, .24, .22)), ('toigo_ankle_boots_male', (.24, .17, .12)), ('rehmanpolanski_beard_viking', (.42, .33, .25)), ('elvs_slouchy_beanie1', (.78, .1, .07))], brow='eyebrow011', neck=.24),
    'eskil': dict(hem=.05, m=(1, .8, .45, .62, .5), race=R(0, 1, 0), skin='old_caucasian_male', warm=(1, .88, .78), hair=('short01', (.62, .6, .57)), wear=[('toigo_fisherman_sweater', (.47, .46, .43)), ('cortu_cargo_pants', (.17, .24, .32)), ('toigo_ankle_boots_male', (.2, .15, .12)), ('rehmanpolanski_moustache_viking', (.66, .64, .6))], brow='eyebrow012', neck=.1),
    'runa': dict(hem=.02, m=(0, .56, .62, .42, .56), race=R(0, .15, .85), skin='young_african_female', hair=('elvs_braid_bun', (.1, .075, .06)), wear=[('elvs_hooded_sweat_jacket1', (.62, .13, .08)), ('cortu_cargo_pants', (.3, .29, .25)), ('toigo_ankle_boots_female', (.3, .18, .1))], brow='eyebrow008', neck=.12),
    'tobba': dict(hem=.02, m=(0, .74, .66, .82, .46), race=R(0, 1, 0), skin='middleage_caucasian_female', warm=(1, .86, .77), hair=('ponytail01', (.5, .46, .42)), wear=[('toigo_fisherman_sweater', (.66, .59, .47)), ('toigo_wool_pants', (.3, .24, .19)), ('toigo_ankle_boots_female', (.2, .15, .12)), ('mindfront_sherpa_hat', (.7, .62, .5))], brow='eyebrow010', neck=.1),
    'signe': dict(hem=.03, m=(0, .92, .42, .4, .42), race=R(.1, .1, .8), skin='old_african_female', warm=(.74, .84, .88), hair=('afro01', (.34, .33, .32)), wear=[('mindfront_knitted_sweater_02', (.5, .3, .48)), ('toigo_wool_pants', (.23, .27, .2)), ('toigo_ankle_boots_female', (.34, .22, .14))], brow='eyebrow001', neck=.1),
    'halvard': dict(hem=.02, m=(1, .76, .55, .56, .5), race=R(1, 0, 0), skin='old_asian_male', warm=(.98, .86, .75), hair=None, wear=[('mindfront_knitted_sweater_01', (.2, .3, .46)), ('toigo_wool_pants', (.24, .24, .26)), ('toigo_ankle_boots_male', (.3, .22, .16)), ('mindfront_knitted_hat_01', (.8, .56, .16))], brow='eyebrow011', neck=.1),
    'lin': dict(hem=.02, m=(0, .5, .74, .38, .5), race=R(1, 0, 0), skin='young_asian_female', warm=(.96, .83, .72), hair=('ponytail01', (.075, .06, .055)), wear=[('elvs_hooded_sweat_jacket1', (.09, .42, .44)), ('cortu_cargo_pants', (.2, .2, .22)), ('toigo_ankle_boots_female', (.42, .24, .12))], brow='eyebrow006', neck=.12),
    # the ones who walk along the trail
    'odd': dict(hem=.02, m=(1, .84, .5, .44, .66), race=R(0, 1, 0), skin='old_caucasian_male', warm=(1, .9, .8), hair=('short02', (.62, .5, .38)), wear=[('punkduck_winter_coat', (.33, .125, .115)), ('toigo_wool_pants', (.42, .33, .16)), ('toigo_ankle_boots_male', (.24, .16, .11)), ('rehmanpolanski_moustache_viking', (.66, .54, .42)), ('fedora01', (.24, .30, .20))], brow='eyebrow012', neck=.1),
    'ivar': dict(hem=.02, m=(1, .9, .42, .44, .5), race=R(0, 0, 1), skin='old_african_male', hair=('short01', (.62, .61, .6)), wear=[('mindfront_knitted_sweater_01', (.44, .16, .12)), ('toigo_wool_pants', (.22, .24, .28)), ('toigo_ankle_boots_male', (.28, .18, .12)), ('elvs_male_flat_cap1', (.24, .26, .24))], brow='eyebrow012', neck=.1),
    'frida': dict(hem=.03, m=(.25, .2, .5, .5, .5), race=R(0, 1, 0), skin='toigo_light_skin_female_freckles', warm=(1, .93, .87), hair=('braid01', (.80, .60, .34)), wear=[('mindfront_knitted_sweater_02', (.15, .36, .40)), ('toigo_wool_pants', (.40, .20, .16)), ('toigo_ankle_boots_female', (.32, .2, .13))], brow='eyebrow008', neck=.12),
    'gro': dict(hem=.02, m=(0, .8, .82, .5, .66), race=R(0, 1, 0), skin='old_caucasian_female', warm=(1, .88, .78), hair=('ponytail01', (.56, .53, .49)), wear=[('toigo_fisherman_sweater', (.24, .27, .15)), ('cortu_cargo_pants', (.23, .19, .13)), ('toigo_ankle_boots_female', (.2, .14, .1)), ('mindfront_fishing_hat_01', (.21, .17, .11))], brow='eyebrow010', neck=.1),
    'kaja': dict(smile=.95, hem=.02, m=(0, .5, .72, .4, .54), race=R(0, 1, 0), skin='toigo_light_skin_female_ginger', warm=(1, .93, .87), hair=('ponytail01', (.40, .15, .07)), wear=[('mindfront_lusekofta', (.62, .10, .07)), ('cortu_cargo_pants', (.13, .17, .26)), ('toigo_ankle_boots_female', (.2, .16, .14)), ('mindfront_knitted_hat_01', (.16, .32, .46))], brow='eyebrow006', neck=.12),
    # the one with the scarf
    'tam': dict(smile=.35, hem=.02, m=(1, .33, .38, .2, .58), race=R(.2, .6, .2), skin='toigo_light_skin_male_freckles', warm=(1, .9, .82), hair=('cortu_short_messy_hair', (.36, .19, .09)), wear=[('elvs_hooded_sweat_jacket1', (.20, .21, .15)), ('cortu_cargo_pants', (.24, .19, .14)), ('toigo_ankle_boots_male', (.27, .19, .13))], brow='eyebrow006', neck=.12),
    'jonas': dict(smile=.5, m=(1, .97, .4, .46, .5), race=R(0, 1, 0), skin='old_caucasian_male', warm=(1, .93, .85), hair=('short02', (.86, .85, .83)), wear=[('mindfront_knitted_sweater_01', (.68, .62, .5)), ('toigo_wool_pants', (.24, .28, .34)), ('toigo_ankle_boots_male', (.24, .17, .12)), ('rehmanpolanski_beard_viking', (.88, .87, .85)), ('elvs_male_flat_cap1', (.35, .33, .3))], brow='eyebrow012', neck=.1),
}
P = FOLK[WHO]; info = TargetService.get_default_macro_info_dict(); g, a, mu, we, he = P['m']; info.update(gender=g, age=a, muscle=mu, weight=we, height=he, cupsize=.4, firmness=.4, race=P['race'])
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
body = H.create_human(mask_helpers=True, detailed_helpers=True, extra_vertex_groups=True, feet_on_ground=True, scale=.1, macro_detail_dict=info)
def find(kind, name, ext):
    p = os.path.join(D, kind, name); return os.path.join(p, sorted(f for f in os.listdir(p) if f.endswith(ext))[0])
for t, w in (('mouth-angles-up', P.get('smile', .75)), ('mouth-laugh-lines-out', .35), ('mouth-dimples-in', .3)):
    f = os.path.join(LocationService.get_mpfb_data('targets'), 'mouth', t + '.target.gz')
    TargetService.load_target(body, f, weight=w, name=t)
H.set_character_skin(find('skins', P['skin'], '.mhmat'), body, skin_type='GAMEENGINE', material_instances=False); arm = H.add_builtin_rig(body, 'mixamo')
parts = [(body, (1, 1, 1), 1024)]
def add(kind, name, tint, size, typ):
    try: o = H.add_mhclo_asset(find(kind, name, '.mhclo'), body, asset_type=typ, subdiv_levels=0, material_type='GAMEENGINE')
    except Exception as e: print('MISSING', name, repr(e)[:200]); return
    parts.append((o, tint, size))
add('eyes', 'low-poly', (1, 1, 1), 128, 'Eyes'); add('eyebrows', P['brow'], tuple(.8 * v for v in P['hair'][1]) if P['hair'] else (.25, .24, .23), 128, 'Eyebrows')
if P['hair']: add('hair', P['hair'][0], P['hair'][1], 512, 'Hair')
for n, t in P['wear']: add('clothes', n, t, 1024 if any(k in n for k in ('sweat', 'lusek')) else 512, 'Clothes')
def image(m, name): # the picture feeding one input of the material
    for l in m.node_tree.links:
        if l.to_socket.name == name and l.from_node.type == 'TEX_IMAGE': return l.from_node.image
        if l.to_socket.name == name and l.from_node.type in ('NORMAL_MAP', 'MIX_RGB', 'MIX'):
            for k in m.node_tree.links:
                if k.to_node == l.from_node and k.from_node.type == 'TEX_IMAGE': return k.from_node.image
def pixels(img, n):
    c = img.copy(); c.scale(n, n); p = np.empty(n * n * 4, np.float32); c.pixels.foreach_get(p); bpy.data.images.remove(c); return p.reshape(n, n, 4)
N = 2048; col = np.zeros((N, N, 4), np.float32); nor = np.zeros((N, N, 4), np.float32); nor[...] = (.5, .5, 1, 1); used = np.zeros((16, 16), bool)
def room(s):
    k = s // 128
    for y in range(0, 17 - k, k):
        for x in range(0, 17 - k, k):
            if not used[y:y + k, x:x + k].any(): used[y:y + k, x:x + k] = True; return x * 128, y * 128
    raise RuntimeError('atlas is full')
dg = None
for o, tint, size in sorted(parts, key=lambda q: -q[2]):
    ms = [m for m in o.data.materials if m]; img = next((image(m, 'Base Color') for m in ms if m.use_nodes and image(m, 'Base Color')), None); nm = next((image(m, 'Normal') for m in ms if m.use_nodes and image(m, 'Normal')), None); x, y = room(size); print(' ', o.name, 'verts', len(o.data.vertices), 'picture', img and tuple(img.size), 'normal', bool(nm), 'at', x, y)
    if img: p = pixels(img, size)
    else: p = np.ones((size, size, 4), np.float32); p[..., :3] = ms[0].diffuse_color[:3] if ms else .5
    if tint and tint != (1, 1, 1): # dye it: keep the light and dark of the cloth, change the colour
        lum = p[..., :3] @ np.array([.3, .59, .11], np.float32); w = p[..., 3] > .3; hairy = any(k in o.name.lower() for k in ('hair', 'braid', 'short0', 'beard'))
        if hairy and w.any(): # even out dark roots and patches, keep the strands
            k = max(3, size // 80); W1, L1 = w.astype(np.float32), lum * w
            for ax in (0, 1):
                for _ in range(2): W1, L1 = (sum(np.roll(q, d, ax) for d in range(-k, k + 1)) / (2 * k + 1) for q in (W1, L1))
            lum = np.where(w, lum / np.maximum(L1 / np.maximum(W1, 1e-3), .02), 1)
        g = lum / max(.02, float(np.median(lum[w])) if w.any() else .5); p[..., :3] = np.clip(np.array(tint, np.float32) * (np.clip(g, 0, 2.6) ** (.6 if hairy else .85))[..., None], 0, 1)
    if o is body: p[..., 3] = 1; p[..., :3] *= np.array(P.get('warm', (1, 1, 1)), np.float32)
    col[y:y + size, x:x + size] = p
    if nm: nm.colorspace_settings.name = 'Non-Color'; nor[y:y + size, x:x + size] = pixels(nm, size)
    uv = o.data.uv_layers.active.data; q = np.empty(len(uv) * 2, np.float32); uv.foreach_get('uv', q); q = q.reshape(-1, 2)
    if q.min() < -.01 or q.max() > 1.01: print('   uv outside', q.min(), q.max()); q = q - np.floor(q)
    q = (np.clip(q, .002, .998) * size + (x, y)) / N; uv.foreach_set('uv', q.ravel().astype(np.float32))
# Bake the shape and the hidden skin, keep only the bones the game knows
MAP = {'Hips': 'Hips', 'Spine': 'Spine02', 'Spine1': 'Spine01', 'Spine2': 'Spine', 'Neck': 'neck', 'Head': 'Head'}
for s in ('Left', 'Right'):
    for b in ('Shoulder', 'Arm', 'ForeArm', 'Hand', 'UpLeg', 'Leg', 'Foot'): MAP[s + b] = s + b
def goal(n):
    n = n.replace('mixamorig:', '')
    for s in ('Left', 'Right'):
        if n.startswith(s + 'Hand'): return s + 'Hand'
        if n.startswith(s + 'Toe'): return s + 'Foot'
    return MAP.get(n)
mat = bpy.data.materials.new('person'); mat.use_nodes = True; outs = []; tris = 0
# Hair under a hat is pulled in, so that none of it comes through the crown.
from mathutils.bvhtree import BVHTree
def crown():
    hats = [o for o, *_ in parts if any(k in o.name.lower() for k in ('cap', 'hat', 'beanie', 'fedora')) and 'hair' not in o.name.lower()]
    if not hats: return None
    vs, fs = [], []; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
    for h in hats:
        for m in h.modifiers: m.show_viewport = m.type != 'ARMATURE'
        bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); q = h.evaluated_get(dg).to_mesh(); k = len(vs); vs += [h.matrix_world @ v.co for v in q.vertices]; fs += [[i + k for i in p.vertices] for p in q.polygons]
    return BVHTree.FromPolygons(vs, fs), Vector((sum(v.x for v in vs) / len(vs), sum(v.y for v in vs) / len(vs), min(v.z for v in vs) + .015))
CROWN = crown() if P['hair'] else None
for o, *_ in parts:
    for m in o.modifiers: m.show_viewport = m.type != 'ARMATURE'
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); W = {}
    for v in me.vertices:
        for gr in v.groups:
            t = goal(o.vertex_groups[gr.group].name) if gr.group < len(o.vertex_groups) else None
            if t and gr.weight > .001: W.setdefault(t, {}).setdefault(v.index, 0); W[t][v.index] += gr.weight
    mw = o.matrix_world.copy(); n = bpy.data.objects.new(WHO, me); bpy.context.scene.collection.objects.link(n); n.matrix_world = mw; me.materials.clear(); me.materials.append(mat)
    for p in me.polygons: p.material_index = 0; p.use_smooth = True
    if CROWN and any(k in o.name.lower() for k in ('hair', 'braid', 'short0', 'ponytail', 'afro', 'updo')):
        tree, mid = CROWN; inv = mw.inverted(); cut = 0
        for v in me.vertices:
            p = mw @ v.co; d = p - mid; l = d.length
            if l < 1e-4: continue
            hit = tree.ray_cast(mid, d / l); 
            if hit[0] is not None and l > hit[3] - .007 and l < hit[3] + .05: v.co = inv @ (mid + d / l * max(.02, hit[3] - .009)); cut += 1
        print('   tucked', cut, 'of', len(me.vertices))
    n.vertex_groups.clear()
    if any(k in o.name for k in ('pants', 'sweat', 'lusek', 'cardigan', 'coat')): # tuck the trousers under the jumper
        zs = [v.co.z for v in me.vertices]; top, low = max(zs), min(zs)
        if 'pants' not in o.name: # a shorter jumper does not fall between the knees when they sit
            up = P.get('hem', .07); body0 = {i for t in ('Hips', 'Spine02', 'Spine01', 'LeftUpLeg', 'RightUpLeg') for i in W.get(t, {})}
            for v in me.vertices:
                if v.index in body0 and v.co.z < low + .24: v.co.z = low + up + (v.co.z - low) * (.24 - up) / .24
        for v in me.vertices:
            f = max(0, 1 - (top - v.co.z) / .16) if 'pants' in o.name else max(0, 1 - (v.co.z - low) / .3)
            v.co -= v.normal * (.022 * f) if 'pants' in o.name else v.normal * (-.016 * f)
    if o is body: # skin that is under clothes is never seen, so leave it out and it cannot poke through
        J = {b.name.replace('mixamorig:', ''): arm.matrix_world @ b.head_local for b in arm.data.bones}; keep = set()
        for v in me.vertices:
            q = mw @ v.co; k = max(W, key=lambda t: W[t].get(v.index, 0)); side = 'Left' if k.startswith('Left') else 'Right'
            if k in ('Head', 'neck') or k.endswith('Hand') or (k.endswith('ForeArm') and (q - J[side + 'Hand']).length < .11) or (k in ('Spine', 'LeftShoulder', 'RightShoulder') and (q - J['Neck']).length < P['neck']): keep.add(v.index)
        import bmesh; bm = bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); lay = bm.verts.layers.int.new('old'); 
        for v in bm.verts: v[lay] = v.index
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.index not in keep], context='VERTS'); bm.verts.ensure_lookup_table(); bm.verts.index_update(); new = {v[lay]: v.index for v in bm.verts}; bm.to_mesh(me); bm.free(); W = {t: {new[i]: w for i, w in vs.items() if i in new} for t, vs in W.items()}
    for t, vs in W.items():
        vg = n.vertex_groups.new(name=t)
        for i, w in vs.items(): vg.add([i], min(1, w), 'REPLACE')
    miss = len(me.vertices) - len(set(i for vs in W.values() for i in vs)); k = len(me.polygons) * 2; print('  ', o.name, 'faces', len(me.polygons), 'without bones', miss)
    if k > 5200 and o is not body or k > 9000: d = n.modifiers.new('d', 'DECIMATE'); d.ratio = 9000 / k if o is body else max(.16, 5200 / k); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); m2 = bpy.data.meshes.new_from_object(n.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); n.modifiers.clear(); n.data = m2
    tris += sum(len(p.vertices) - 2 for p in n.data.polygons); outs.append(n)
with bpy.context.temp_override(active_object=outs[0], object=outs[0], selected_objects=outs, selected_editable_objects=outs): bpy.ops.object.join()
one = outs[0]
for o, *_ in parts: bpy.data.objects.remove(o, do_unlink=True)
bpy.context.view_layer.objects.active = arm; arm.select_set(True); bpy.ops.object.mode_set(mode='EDIT')
for b in list(arm.data.edit_bones):
    k = b.name.replace('mixamorig:', '')
    if k in MAP: b.name = 'keep_' + MAP[k]
for b in list(arm.data.edit_bones):
    if not b.name.startswith('keep_'): arm.data.edit_bones.remove(b)
for b in arm.data.edit_bones: b.name = b.name[5:]
bpy.ops.object.mode_set(mode='OBJECT'); arm.name = 'Rig'; mm = one.matrix_world.copy(); one.parent = arm; one.matrix_world = mm; md = one.modifiers.new('a', 'ARMATURE'); md.object = arm
def save(px, name, data):
    i = bpy.data.images.new(name, N, N, alpha=True); i.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; i.pixels.foreach_set(px.ravel()); i.pack(); return i
t = mat.node_tree; b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value = .85; ci = save(col, WHO + '-col', False); ni = save(nor, WHO + '-nor', True); ni.scale(1024, 1024); HAS = bool((np.abs(nor[..., :3] - np.array([.5, .5, 1], np.float32)) > .02).any())
c = t.nodes.new('ShaderNodeTexImage'); c.image = ci; t.links.new(c.outputs[0], b.inputs['Base Color']); t.links.new(c.outputs[1], b.inputs['Alpha']); e = t.nodes.new('ShaderNodeTexImage'); e.image = ni; f = t.nodes.new('ShaderNodeNormalMap'); t.links.new(e.outputs[0], f.inputs[1])
if HAS: t.links.new(f.outputs[0], b.inputs['Normal'])
hi = max((one.matrix_world @ v.co).z for v in one.data.vertices); lo = min((one.matrix_world @ v.co).z for v in one.data.vertices)
if not SEE or SEE:
    bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, WHO + '.glb'), export_format='GLB', export_yup=True, export_animations=False, export_image_format='WEBP', export_image_quality=78, export_morph=False)
    print(WHO, 'tris', tris, 'tall %.2f' % (hi - lo), 'KB', os.path.getsize(os.path.join(OUT, WHO + '.glb')) // 1024, 'bones', [b.name for b in arm.data.bones])
if SEE:
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = 10; s.cycles.use_denoising = False; s.render.resolution_x, s.render.resolution_y = 420, 760; w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.5, .56, .65, 1)
    L = bpy.data.objects.new('l', bpy.data.lights.new('l', 'SUN')); L.data.energy = 3.5; L.rotation_euler = (.9, .2, .5); s.collection.objects.link(L); C = bpy.data.objects.new('c', bpy.data.cameras.new('c')); s.collection.objects.link(C); s.camera = C; C.data.lens = 88; C.location = (1.5, -4.6, hi * .7); C.rotation_euler = (Vector((0, 0, hi * .53)) - C.location).to_track_quat('-Z', 'Y').to_euler(); s.render.filepath = os.path.join(OUT, WHO + '.png'); bpy.ops.render.render(write_still=True); s.render.resolution_y = 420; C.location = (.35, -1.6, hi - .1); C.rotation_euler = (Vector((0, 0, hi - .16)) - C.location).to_track_quat('-Z', 'Y').to_euler(); s.cycles.samples = 24; s.render.filepath = os.path.join(OUT, WHO + '-face.png'); bpy.ops.render.render(write_still=True)
