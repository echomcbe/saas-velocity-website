# Makes the people you meet on the trail with MakeHuman (MPFB) inside Blender's Python. Bodies, skins and most clothes are CC0; the CC BY pieces are credited in the game.
# python folk.py <output folder> <name> [preview]
import bpy, sys, os, numpy as np, addon_utils
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import garb; from garb import places, fbm; from costume import WEAR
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
    'tam': dict(smile=.35, hem=.02, m=(1, .33, .38, .2, .58), race=R(.2, .6, .2), skin='toigo_light_skin_male_freckles', warm=(.72, .58, .49), hair=('cortu_short_messy_hair', (.36, .19, .09)), wear=[('elvs_hooded_sweat_jacket1', (.20, .21, .15)), ('cortu_cargo_pants', (.24, .19, .14)), ('toigo_ankle_boots_male', (.27, .19, .13))], brow='eyebrow006', neck=.12),
    'jonas': dict(smile=.5, m=(1, .97, .4, .46, .5), race=R(0, 1, 0), skin='old_caucasian_male', warm=(1, .93, .85), hair=('short02', (.86, .85, .83)), wear=[('mindfront_knitted_sweater_01', (.68, .62, .5)), ('toigo_wool_pants', (.24, .28, .34)), ('toigo_ankle_boots_male', (.24, .17, .12)), ('rehmanpolanski_beard_viking', (.88, .87, .85)), ('elvs_male_flat_cap1', (.35, .33, .3))], brow='eyebrow012', neck=.1),
}
P = FOLK[WHO]; X = WEAR.get(WHO, {}); info = TargetService.get_default_macro_info_dict(); g, a, mu, we, he = P['m']; info.update(gender=g, age=a, muscle=mu, weight=we, height=he, cupsize=.4, firmness=.4, race=P['race'])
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
for n, t in P['wear']:
  if n not in X.get('drop', ()): add('clothes', n, t, 1024 if any(k in n for k in ('sweat', 'lusek')) else 512, 'Clothes')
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
if X.get('over'): parts = [(o, t, 256 if 'boot' in o.name.lower() or 'shoe' in o.name.lower() else z) for o, t, z in parts]
if X.get('small'): parts = [(o, t, 512 if any(k in o.name for k in X['small']) else z) for o, t, z in parts]
SPOT = {}
for k, z in sorted([(o.name, z) for o, _, z in parts] + [('over%d' % i, q['size']) for i, q in enumerate(X.get('over', []))], key=lambda q: -q[1]): SPOT[k] = room(z) # the big ones first
dg = None; bpy.context.view_layer.update(); eye = next(o for o, *_ in parts if 'low' in o.name.lower() or 'eye' in o.name.lower() and 'brow' not in o.name.lower()); EV = np.array([(eye.matrix_world @ v.co)[:] for v in eye.data.vertices]); SC = float(EV[:, 2].min() + EV[:, 2].max()) / 2 / 1.60; EYE = np.array([0, EV[:, 1].min(), (EV[:, 2].min() + EV[:, 2].max()) / 2]) / SC; CELL = {}; print('  scale %.3f' % SC, 'eyes', EYE)
def paint(co, tris, uv, x, y, size, f, *more): # the pattern f, by where each dot is on the body
    pos, hit = places(co, tris, uv, x, y, size, N); c = col[y:y + size, x:x + size]; k = c[hit]; c[..., :3][hit] = np.clip(f(pos[hit], k[:, :3].mean(1), k[:, :3].copy(), *more), 0, 1); return pos, hit
def about(p, skirt=False): garb.NOW.update(neck=float(np.percentile(p[np.abs(p[:, 0]) < .09][:, 2], 99.5)) - .015 if len(p) and p[:, 2].max() > 1.25 and np.median(p[:, 2]) > .9 and (np.abs(p[:, 0]) < .09).any() else garb.NOW['neck'], skirt=skirt)
def mixed(me): # where the dots really are when a body is made of several shapes blended together
    ks = me.shape_keys; g = lambda k: (lambda a: (k.data.foreach_get('co', a), a.reshape(-1, 3))[1])(np.empty(len(me.vertices) * 3, np.float32)); b = g(ks.reference_key); o = b.copy()
    for k in ks.key_blocks:
        if k != ks.reference_key and k.value and not k.mute: o += (g(k) - g(k.relative_key)) * k.value
    return o
def flat(o, me): me.calc_loop_triangles(); t = np.array([q.vertices[:] for q in me.loop_triangles]); l = np.array([q.loops[:] for q in me.loop_triangles]); u = np.empty(len(me.loops) * 2, np.float32); me.uv_layers.active.data.foreach_get('uv', u); return np.array([(o @ (Vector(c) if me.shape_keys else c.co))[:] for c in (mixed(me) if me.shape_keys else me.vertices)], np.float32) / SC, t, u.reshape(-1, 2)[l]
for o, tint, size in sorted(parts, key=lambda q: -q[2]):
    ms = [m for m in o.data.materials if m]; img = next((image(m, 'Base Color') for m in ms if m.use_nodes and image(m, 'Base Color')), None); nm = next((image(m, 'Normal') for m in ms if m.use_nodes and image(m, 'Normal')), None); x, y = SPOT[o.name]; print(' ', o.name, 'verts', len(o.data.vertices), 'picture', img and tuple(img.size), 'normal', bool(nm), 'at', x, y)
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
    q = (np.clip(q, .002, .998) * size + (x, y)) / N; uv.foreach_set('uv', q.ravel().astype(np.float32)); CELL[o.name] = (x, y, size)
    fn = next((g for k, g in X.get('paint', {}).items() if k in o.name.lower()), None); hairy = P['hair'] and P['hair'][0] in o.name
    if fn or o is body and 'face' in X or hairy and 'hair' in X:
        shade = col[y:y + size, x:x + size, :3].mean(2); w = col[y:y + size, x:x + size, 3] > .3; med = float(np.median(shade[w])) if w.any() else .5; co, tr, uu = flat(o.matrix_world, o.data)
        about(co)
        if fn: pos, hit = paint(co, tr, uu, x, y, size, fn); c = col[y:y + size, x:x + size, :3]; c *= np.clip(shade / max(med, .02), .45, 1.5)[..., None] ** .8; np.clip(c, 0, 1, out=c)
        else: paint(co, tr, uu, x, y, size, X['face'] if o is body else X['hair'], EYE)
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
mat = bpy.data.materials.new('person'); mat.use_nodes = True; outs = []; tris = 0; BASE = {}
# Hair under a hat is pulled in, so that none of it comes through the crown.
from mathutils.bvhtree import BVHTree
def lathe(q): # a hat turned on a wheel, set on the real shape of the head, then bent and dented. In metres.
    b = np.array([(body.matrix_world @ Vector(c))[:] for c in (mixed(body.data) if body.data.shape_keys else [v.co[:] for v in body.data.vertices])][:13380]) / SC; z0 = EYE[2] + q.get('sit', .062); s = b[np.abs(b[:, 2] - z0) < .012]; yc = (s[:, 1].min() + s[:, 1].max()) / 2; NA = 48; th = np.linspace(0, 2 * np.pi, NA + 1); dr = np.stack([np.sin(th), -np.cos(th)], 1); R = ((s[:, :2] - (0, yc)) @ dr.T).max(0); P0 = q['profile']; V3 = []; UV = []; F = []; ln = np.cumsum([0] + [np.hypot(P0[j + 1][1] - P0[j][1] + (P0[j + 1][0] - P0[j][0]) * .09, P0[j + 1][2] - P0[j][2]) for j in range(len(P0) - 1)]); ln = ln / ln[-1]
    for j, (k, d, z) in enumerate(P0):
        for i, a in enumerate(th): r = R[i] * k + d + q.get('gap', .006) * min(1, k); V3.append([np.sin(a) * r, -np.cos(a) * r, z])
    V3 = np.array(V3); n = NA + 1; seam = np.arange(len(P0)) * n; V3 = q['bend'](V3) if 'bend' in q else V3; V3[seam + NA] = V3[seam]; c, s_ = np.cos(q.get('tilt', .1)), np.sin(q.get('tilt', .1)); V3 = np.stack([V3[:, 0], V3[:, 1] * c + V3[:, 2] * s_, -V3[:, 1] * s_ + V3[:, 2] * c], 1); roll = q.get('roll', 0); c, s_ = np.cos(roll), np.sin(roll); V3 = np.stack([V3[:, 0] * c - V3[:, 2] * s_, V3[:, 1], V3[:, 0] * s_ + V3[:, 2] * c], 1) + (0, yc, z0)
    for j in range(len(P0) - 1):
        for i in range(NA): f = [j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i]; F.append(f); UV += [((v % n) / NA, ln[v // n]) for v in f]
    return V3 * SC, F, np.array(UV), Vector((0, yc * SC, (z0 + .015) * SC))
HATS = {i: lathe(q) for i, q in enumerate(X.get('over', [])) if q['kind'] == 'lathe'}
def crown():
    hats = [o for o, *_ in parts if any(k in o.name.lower() for k in ('cap', 'hat', 'beanie', 'fedora')) and 'hair' not in o.name.lower()]
    if not hats and not HATS: return None
    vs, fs = [], []; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
    for h in hats:
        for m in h.modifiers: m.show_viewport = m.type != 'ARMATURE'
        bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); q = h.evaluated_get(dg).to_mesh(); k = len(vs); vs += [h.matrix_world @ v.co for v in q.vertices]; fs += [[i + k for i in p.vertices] for p in q.polygons]
    for v3, f, u, mid in HATS.values(): return BVHTree.FromPolygons([Vector(v) for v in v3], f), mid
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
    if X.get('over') and any(k in o.name.lower() for k in ('sweat', 'lusek', 'pants', 'jacket', 'coat')): BASE[o.name] = (me.copy(), {t: dict(v) for t, v in W.items()}, mw.copy(), CELL[o.name])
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
# ---------- cloaks, waistcoats, skirts and aprons
from mathutils import Matrix
def bumpy(x, y, size, k): # little hollows between the hairs
    l = col[y:y + size, x:x + size, :3].mean(2); gx = np.roll(l, -1, 1) - np.roll(l, 1, 1); gy = np.roll(l, -1, 0) - np.roll(l, 1, 0); v = np.stack([-gx * k, -gy * k, np.ones_like(l)], 2); v /= np.linalg.norm(v, axis=2, keepdims=True); nor[y:y + size, x:x + size, :3] = v * .5 + .5
def piece(name, V3, F, UV, W, x, y, size, q): # a new mesh with bones, painted and cut to shape. V3 in metres
    global tris
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V3], [], [tuple(int(i) for i in f) for f in F]); ul = me.uv_layers.new(name=outs[0].data.uv_layers.active.name); ul.data.foreach_set('uv', np.asarray(UV, np.float32).ravel()); me.materials.append(mat); me.validate(); me.update()
    for p in me.polygons: p.use_smooth = True
    n = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(n)
    for t, vs in W.items():
        g = n.vertex_groups.new(name=t)
        for i, w in vs.items(): g.add([int(i)], float(min(1, w)), 'REPLACE')
    col[y:y + size, x:x + size] = (.5, .5, .5, 1); co, tr, uu = flat(Matrix(), me); pos, hit = paint(co, tr, uu, x, y, size, q['paint']); cut = q.get('cut') or q.get('keep'); al = col[y:y + size, x:x + size, 3]
    if cut: a = np.zeros(hit.shape, np.float32); a[hit] = cut(pos[hit]).astype(np.float32); al[...] = np.where(hit, a, 0)
    g = np.zeros((size, size), np.float32); g[hit] = .86 + .28 * fbm(pos[hit] * 5.); c = col[y:y + size, x:x + size, :3]; c[hit] = np.clip(c[hit] * g[hit][:, None], 0, 1)
    for _ in range(6): # let the colour run over the edge, so no dark rim shows
        m = np.where(hit[..., None], c, 0); k = hit.astype(np.float32); s = sum(np.roll(np.roll(m, i, 0), j, 1) for i in (-1, 0, 1) for j in (-1, 0, 1)); t = sum(np.roll(np.roll(k, i, 0), j, 1) for i in (-1, 0, 1) for j in (-1, 0, 1)); new = ~hit & (t > 0); c[new] = s[new] / t[new][:, None]; hit = hit | new
    if q.get('bump'): bumpy(x, y, size, 2.2)
    d = n.modifiers.new('d', 'DECIMATE'); k = len(me.loop_triangles); d.ratio = min(1, q.get('tris', 5200) / max(1, k)); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); m2 = bpy.data.meshes.new_from_object(n.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); n.modifiers.clear(); n.data = m2; tris += sum(len(p.vertices) - 2 for p in m2.polygons); outs.append(n); print('   +', name, 'faces', len(m2.polygons))
for qi, q in enumerate(X.get('over', [])):
    size = q['size']; x, y = SPOT['over%d' % qi]
    if q['kind'] == 'lathe':
        V3, F, UV, mid = HATS[qi]; garb.NOW['skirt'] = True; piece(WHO + '_over%d' % qi, V3, F, ((x + 2, y + 2) + UV * (size - 4)) / N, {'Head': {i: 1 for i in range(len(V3))}}, x, y, size, {'tris': 9e9, **q}); garb.NOW['skirt'] = False
    elif q['kind'] == 'shell':
        me, W, mw, (bx, by, bs) = next(v for k, v in BASE.items() if q['of'] in k); co = np.array([(mw @ v.co)[:] for v in me.vertices]); r3 = mw.to_3x3().inverted().transposed(); no = np.array([(r3 @ v.normal).normalized()[:] for v in me.vertices]); p = co / SC; about(p); keep = q['keep'](p); near = keep.copy(); F = [f.vertices[:] for f in me.polygons]
        for _ in range(2): # a little cloth past the edge: the picture cuts it exactly
            for f in F:
                if near[list(f)].any() and not near[list(f)].all(): near[[i for i in f]] |= True
        L = [list(f.loop_indices) for f in me.polygons]; use = [i for i, f in enumerate(F) if near[list(f)].all()]; ids = sorted({v for i in use for v in F[i]}); new = {v: i for i, v in enumerate(ids)}; u = np.empty(len(me.loops) * 2, np.float32); me.uv_layers.active.data.foreach_get('uv', u); u = ((u.reshape(-1, 2) * N - (bx, by)) / bs * size + (x, y)) / N
        for _ in range(4): # soften the knitted folds underneath
            acc = np.zeros_like(co); cnt = np.zeros(len(co))
            for e in me.edges: a, b = e.vertices; acc[a] += co[b]; acc[b] += co[a]; cnt[a] += 1; cnt[b] += 1
            co = np.where(cnt[:, None] > 0, co * .5 + acc / np.maximum(cnt, 1)[:, None] * .5, co)
        out = q['out'] + q.get('rough', 0) * 2 * (fbm(p * 21, 3) - .5); V3 = co + no * (out * SC)[:, None] if np.ndim(out) else co + no * out * SC; piece(WHO + '_over%d' % qi, V3[ids], [[new[v] for v in F[i]] for i in use], np.concatenate([u[L[i]] for i in use]), {t: {new[i]: w for i, w in vs.items() if i in new} for t, vs in W.items()}, x, y, size, q)
    else: # rings round the hips and both legs
        pts = np.concatenate([np.array([(mw @ v.co)[:] for v in me.vertices]) for k, (me, W, mw, _) in BASE.items()]) / SC; body0 = pts[np.abs(pts[:, 0]) < .26]; NA, NR = 72, max(3, int((q['top'] - q['low']) / .035)); half = np.radians(q['arc']); full = q['arc'] >= 180; rad = []
        for j in range(NR + 1):
            z = q['top'] + (q['low'] - q['top']) * j / NR; s = next(s for g in (.035, .07, .12, .3) if len(s := body0[(np.abs(body0[:, 2] - max(z, .30)) < g) & (np.abs(body0[:, 0]) < (.20 if z > .95 else .26))]) > 12); th = np.linspace(-np.pi, np.pi, NA, endpoint=False); dirs = np.stack([np.sin(th), -np.cos(th)], 1); sup = (s[:, :2] - (0, .01)) @ dirs.T; h = sup.max(0); r = np.array([min(h[k] / max(.2, np.cos(th[k] - t0)) for k in range(NA) if np.cos(th[k] - t0) > .2) for t0 in th]); rad.append(r)
        rad = np.array(rad)
        for j in range(1, NR + 1): rad[j] = np.maximum(rad[j], rad[j - 1] * q.get('fall', .985))
        for _ in range(3): rad = (np.roll(rad, 1, 1) + 2 * rad + np.roll(rad, -1, 1)) / 4
        TH = np.linspace(-half, half, NA + 1) + q.get('turn', 0); V3 = []; UV = []; F = []; W = {}
        for j in range(NR + 1):
            t = j / NR; z = q['top'] + (q['low'] - q['top']) * t
            for i, a in enumerate(TH):
                r = np.interp((a + np.pi) % (2 * np.pi) - np.pi, np.linspace(-np.pi, np.pi, NA, endpoint=False), rad[j], period=2 * np.pi) + q.get('gap', .014) + q['flare'] * t ** 1.2 + .012 * t * np.sin(a * 11 + 1.3 * np.sin(a * 3)); X0, Y0 = np.sin(a) * r, .01 - np.cos(a) * r; k = len(V3); V3.append((X0 * SC, Y0 * SC, z * SC)); leg = float(np.clip((1.0 - z) / .16, 0, 1)); leg = leg * leg * (3 - 2 * leg); s = float(np.clip((X0 + .07) / .14, 0, 1)); s = s * s * (3 - 2 * s); kn = float(np.clip((.56 - z) / .22, 0, 1)) * .55; W.setdefault('Hips', {})[k] = 1 - leg
                for side, w in (('Left', s), ('Right', 1 - s)): W.setdefault(side + 'UpLeg', {})[k] = leg * w * (1 - kn); W.setdefault(side + 'Leg', {})[k] = leg * w * kn
        w1 = NA + 1
        for j in range(NR):
            for i in range(NA): f = [j * w1 + i, (j + 1) * w1 + i, (j + 1) * w1 + i + 1, j * w1 + i + 1]; F.append(f); UV += [((x + 2 + (v % w1) / NA * (size - 4)) / N, (y + 2 + (1 - (v // w1) / NR) * (size - 4)) / N) for v in f]
        if not q.get('chest'): # moves with the trousers right under it, so knees never poke through
            from mathutils.kdtree import KDTree
            me, W0, mw, _ = next(v for k, v in BASE.items() if 'pants' in k); kd = KDTree(len(me.vertices)); names = sorted(W0); arr = np.zeros((len(me.vertices), len(names)))
            for i, v in enumerate(me.vertices): kd.insert(mw @ v.co, i)
            for k, t in enumerate(names):
                for i, w in W0[t].items(): arr[i, k] = w
            kd.balance(); G = np.zeros((len(V3), len(names)))
            for k, v in enumerate(V3): f = kd.find_n(Vector((v[0], v[1], min(v[2], .985 * SC) if v[2] < 1.0 * SC else v[2])), 14); d = np.array([1 / (.02 + x[2]) ** 2 for x in f]); G[k] = (arr[[x[1] for x in f]] * d[:, None]).sum(0) / d.sum()
            G = G.reshape(NR + 1, NA + 1, -1)
            for _ in range(10): g = np.pad(G, ((1, 1), (1, 1), (0, 0)), 'edge'); G = (g[1:-1, :-2] + g[1:-1, 2:] + 2 * g[1:-1, 1:-1] + .5 * g[:-2, 1:-1] + .5 * g[2:, 1:-1]) / 5; G[:, 0], G[:, -1] = (lambda a, b: (a, b))(*((G[:, 0] + G[:, -1]) / 2,) * 2) if full else (G[:, 0], G[:, -1])
            G = G.reshape(len(V3), -1); G /= np.maximum(G.sum(1, keepdims=True), 1e-6); W = {t: {k: float(G[k, j]) for k in range(len(V3)) if G[k, j] > .01} for j, t in enumerate(names)}
        if q.get('chest'): # hangs on the chest: follows the bones of the cloth right under it
            from mathutils.kdtree import KDTree
            W = {}; kd = KDTree(len(pts)); own = [(W0, i) for me, W0, mw, _ in BASE.values() for i in range(len(me.vertices))]
            for i, v in enumerate(pts): kd.insert(v, i)
            kd.balance(); by = {}
            for me, W0, mw, _ in BASE.values():
                d = by[id(W0)] = {}
                for t, vs in W0.items():
                    for i, w in vs.items(): d.setdefault(i, []).append((t, w))
            for k, v in enumerate(V3):
                W0, i = own[kd.find(Vector(v) / SC)[1]]
                for t, w in by[id(W0)].get(i, [('Spine', 1)]): W.setdefault(t, {})[k] = w
        garb.NOW['skirt'] = True; piece(WHO + '_over%d' % qi, V3, F, UV, W, x, y, size, q); garb.NOW['skirt'] = False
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
