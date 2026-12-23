# Pictures of everything you can carry, drawn with Blender (Cycles). Run: python tools/pics.py <folder with the free models> <out folder> [names...]
# Free models by Poly Haven (CC0). Everything else is modelled here.
import bpy, sys, os, math, random
from mathutils import Vector, Matrix, noise
PH, OUT, ONLY = sys.argv[1], sys.argv[2], sys.argv[3:]
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(OUT, exist_ok=True)
C, D = bpy.context, bpy.data
tau = math.tau

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = C.scene; s.render.engine = 'CYCLES'; s.cycles.samples = 110; s.cycles.use_denoising = True; s.cycles.max_bounces = 10; s.render.film_transparent = True
    s.render.resolution_x = s.render.resolution_y = 288; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Punchy'; s.view_settings.exposure = -.28
    w = D.worlds.new('w'); s.world = w; w.use_nodes = True; n = w.node_tree; bg = n.nodes['Background']; g = n.nodes.new('ShaderNodeTexGradient'); m = n.nodes.new('ShaderNodeMapping'); c = n.nodes.new('ShaderNodeTexCoord'); r = n.nodes.new('ShaderNodeValToRGB')
    m.inputs['Rotation'].default_value = (0, math.radians(90), 0); n.links.new(c.outputs['Generated'], m.inputs['Vector']); n.links.new(m.outputs['Vector'], g.inputs['Vector']); n.links.new(g.outputs['Color'], r.inputs['Fac']); r.color_ramp.elements[0].color = (.10, .075, .055, 1); r.color_ramp.elements[1].color = (.75, .82, .95, 1); n.links.new(r.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = .55
    for loc, size, power, col in [((-3.2, -2.2, 4.6), 2.2, 420, (1, .86, .68)), ((3.6, 1.6, 2.2), 2.6, 170, (.62, .76, 1)), ((1.5, -4.2, .8), 3, 60, (1, .92, .8))]:
        l = D.lights.new('a', 'AREA'); l.size = size; l.energy = power; l.color = col; o = D.objects.new('a', l); C.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector((0, 0, 0)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()

def mat(col, rough=.6, metal=0, sss=0, trans=0, coat=0, bump=0, scale=20, col2=None, mix=.5, ior=1.45, detail=6, sheen=0, stretch=None, vol=None):
    m = D.materials.new('m'); m.use_nodes = True; n = m.node_tree; b = n.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.12, .05, .03); b.inputs['Subsurface Scale'].default_value = .6; b.inputs['Transmission Weight'].default_value = trans; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .12; b.inputs['IOR'].default_value = ior; b.inputs['Sheen Weight'].default_value = sheen
    tc = n.nodes.new('ShaderNodeTexCoord'); mp = n.nodes.new('ShaderNodeMapping'); n.links.new(tc.outputs['Object'], mp.inputs['Vector']); mp.inputs['Scale'].default_value = stretch or (1, 1, 1)
    t = n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = scale; t.inputs['Detail'].default_value = detail; t.inputs['Roughness'].default_value = .62; n.links.new(mp.outputs['Vector'], t.inputs['Vector'])
    if col2:
        r = n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = mix - .16; r.color_ramp.elements[1].position = mix + .16; r.color_ramp.elements[0].color = (*col, 1); r.color_ramp.elements[1].color = (*col2, 1); t2 = n.nodes.new('ShaderNodeTexNoise'); t2.inputs['Scale'].default_value = scale * .35; t2.inputs['Detail'].default_value = 8; t2.inputs['Roughness'].default_value = .68; n.links.new(mp.outputs['Vector'], t2.inputs['Vector']); n.links.new(t2.outputs['Fac'], r.inputs['Fac']); n.links.new(r.outputs['Color'], b.inputs['Base Color'])
    if bump:
        q = n.nodes.new('ShaderNodeBump'); q.inputs['Strength'].default_value = bump; q.inputs['Distance'].default_value = .03; n.links.new(t.outputs['Fac'], q.inputs['Height']); n.links.new(q.outputs['Normal'], b.inputs['Normal'])
    if vol:
        a = n.nodes.new('ShaderNodeVolumeAbsorption'); a.inputs['Color'].default_value = (*vol, 1); a.inputs['Density'].default_value = 2.6; n.links.new(a.outputs['Volume'], n.nodes['Material Output'].inputs['Volume'])
    return m

def mesh(name, V, F, m=None, smooth=True):
    d = D.meshes.new(name); d.from_pydata(V, [], F); d.update(); o = D.objects.new(name, d); C.collection.objects.link(o)
    if m: d.materials.append(m)
    if smooth: d.polygons.foreach_set('use_smooth', [True] * len(d.polygons))
    return o
def lathe(prof, m, seg=48, wob=0, seed=0):
    V, F = [], []; k = len(prof)
    for i in range(seg):
        a = i / seg * tau
        for r, z in prof: s = 1 + (noise.noise(Vector((math.cos(a) * 1.3 + seed, math.sin(a) * 1.3, z * 1.5))) * wob if wob else 0); V.append((math.cos(a) * r * s, math.sin(a) * r * s, z))
    for i in range(seg):
        for j in range(k - 1): a, b = i * k + j, (i + 1) % seg * k + j; F.append((a, b, b + 1, a + 1))
    return mesh('lathe', V, F, m)
def tube(pts, r, m, res=10, cyc=False, tilt=0):
    c = D.curves.new('c', 'CURVE'); c.dimensions = '3D'; s = c.splines.new('NURBS'); s.points.add(len(pts) - 1); s.use_cyclic_u = cyc; s.use_endpoint_u = not cyc; s.order_u = 4
    for p, q in zip(s.points, pts): p.co = (*q[:3], 1); p.radius = q[3] if len(q) > 3 else 1
    c.bevel_depth = r; c.bevel_resolution = 4; c.resolution_u = res; c.use_fill_caps = True; o = D.objects.new('c', c); C.collection.objects.link(o); o.data.materials.append(m); return o
def ico(r, loc, m, sub=4, wob=0, freq=2, sc=(1, 1, 1), seed=0, rot=None):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=1); o = C.object
    for v in o.data.vertices: p = v.co.copy(); s = 1 + wob * noise.fractal(p * freq + Vector((seed * 7.1, seed * 3.3, 0)), 1, 2, 4); v.co = Vector((p.x * s * sc[0], p.y * s * sc[1], p.z * s * sc[2])) * r
    o.location = loc; o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons))
    if rot: o.rotation_euler = rot
    return o
def box(size, loc, m, rot=(0, 0, 0), bev=.02):
    bpy.ops.mesh.primitive_cube_add(size=1); o = C.object; o.scale = size; bpy.ops.object.transform_apply(scale=True, location=False, rotation=False); o.location = loc; o.rotation_euler = rot; o.data.materials.append(m); b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 3; return o
def cyl(r1, r2, h, loc, m, rot=(0, 0, 0), bev=.01, seg=40): bpy.ops.mesh.primitive_cone_add(vertices=seg, radius1=r1, radius2=r2, depth=h, location=loc, rotation=rot); o = C.object; o.data.materials.append(m); b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 3; b.limit_method = 'ANGLE'; o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); s = o.modifiers.new('s', 'WEIGHTED_NORMAL'); return o
def grp(fn, loc=(0, 0, 0), rot=(0, 0, 0), s=1):
    a = set(D.objects); fn(); e = D.objects.new('g', None); C.collection.objects.link(e)
    for o in set(D.objects) - a - {e}:
        if o.parent is None: o.parent = e
    e.location = loc; e.rotation_euler = rot; e.scale = (s, s, s); return e
def ph(name, s=1, loc=(0, 0, 0), rot=(0, 0, 0), tint=None):
    a = set(D.objects); bpy.ops.import_scene.gltf(filepath=f'{PH}/{name}/{name}.gltf'); new = set(D.objects) - a; e = D.objects.new('g', None); C.collection.objects.link(e)
    for o in new:
        if o.parent is None: o.parent = e
        if tint and o.type == 'MESH':
            for m in o.data.materials:
                n = m.node_tree; b = n.nodes['Principled BSDF']; l = b.inputs['Base Color'].links
                if l: h = n.nodes.new('ShaderNodeHueSaturation'); x = n.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; x.inputs[7].default_value = (*tint, 1); h.inputs['Saturation'].default_value = .25; h.inputs['Value'].default_value = 2; src = l[0].from_socket; n.links.new(src, h.inputs['Color']); n.links.new(h.outputs['Color'], x.inputs[6]); n.links.new(x.outputs[2], b.inputs['Base Color'])
    e.location = loc; e.rotation_euler = rot; e.scale = (s, s, s); return e

LEATHER = lambda c=(.23, .105, .045), c2=(.33, .165, .075): mat(c, .62, bump=.45, scale=34, col2=c2, coat=.12)
CORD = lambda c=(.42, .30, .17): mat(c, .9, bump=.6, scale=60)
WOOD = lambda c=(.26, .14, .065), c2=(.40, .24, .12): mat(c, .55, bump=.35, scale=9, col2=c2, stretch=(1, 1, .09), coat=.1)
STEEL = lambda r=.32: mat((.42, .43, .45), r, 1, bump=.12, scale=30, col2=(.26, .255, .25))
BRASS = lambda r=.26: mat((.70, .45, .16), r, 1, bump=.10, scale=22, col2=(.42, .25, .09), mix=.56)
LEAF = lambda c=(.06, .17, .03), c2=(.12, .26, .05): mat(c, .5, sss=.15, bump=.3, scale=12, col2=c2)

def leaf(l, w, m, loc, rot, lobes=0, curl=.18):
    V, F = [], []; n, k = 22, 8
    for i in range(n + 1):
        t = i / n; ww = w * math.sin(math.pi * min(1, t * 1.02) ** .75) * (1 + (.32 * math.sin(t * math.pi * lobes) if lobes else 0) + .06 * math.sin(t * 60))
        for j in range(-k, k + 1): u = j / k; V.append((u * ww, t * l, -curl * l * t * t + abs(u) * ww * .35 + .012 * math.sin(t * 26 - abs(u) * 5)))
    for i in range(n):
        for j in range(2 * k): a = i * (2 * k + 1) + j; F.append((a, a + 1, a + 2 * k + 2, a + 2 * k + 1))
    o = mesh('leaf', V, F, m); o.location = loc; o.rotation_euler = rot; s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .008; return o
def twist(pts, r, m1, m2=None, turns=14, k=3):
    L = [Vector(p) for p in pts]; n = len(L)
    for s in range(k):
        P = []
        for i in range((n - 1) * 8 + 1):
            t = i / 8; a = min(n - 2, int(t)); f = t - a; p = L[a].lerp(L[a + 1], f); d = (L[min(n - 1, a + 2)] - L[max(0, a - 1)]).normalized(); u = d.cross(Vector((.1, .2, 1))).normalized(); v = d.cross(u); w = i / ((n - 1) * 8) * turns * tau + s / k * tau; P.append(tuple(p + (u * math.cos(w) + v * math.sin(w)) * r * .62))
        tube(P, r * .62, m2 if m2 and s == 0 else m1, 2)

def glass():
    for loc, r, sc, v, sd in [((0, 0, .3), .62, (1, .74, .46), (.10, .55, .46), 1), ((.78, -.36, .2), .40, (1, .8, .5), (.55, .78, .72), 2), ((-.55, -.52, .17), .32, (.9, 1.05, .52), (.20, .42, .70), 3), ((.28, -.82, .13), .22, (1, .8, .6), (.62, .45, .16), 4)]: ico(r, loc, mat((.86 * v[0] ** .35, .95 * v[1] ** .3, .95 * v[2] ** .3), .38, trans=.92, bump=.18, scale=44, ior=1.4, vol=v), 5, .13, 1.4, sc, sd, (0, .1, sd))
def feather():
    q = mat((.80, .78, .73), .5, sss=.1); b1, b2 = mat((.56, .53, .48), .72, sss=.1, sheen=.3), mat((.12, .10, .09), .7, sheen=.3); L = 3.0
    def ax(t): return Vector((.26 * math.sin(t * 2.2) - .1, t * L - L / 2, .24 * math.sin(t * 2.6)))
    tube([(*ax(i / 14), 1.25 - i / 14) for i in range(15)], .020, q); rnd = random.Random(4)
    for s in (-1, 1):
        for i in range(330):
            t = .16 + .84 * i / 330; gap = 1 if not (.44 < t < .455 or (.70 < t < .712 and s > 0)) else .3; w = (.36 if s < 0 else .25) * min(1, (t - .13) * 7) ** .6 * (1 - max(0, t - .80) / .215) ** .55 * gap; p = ax(t); dn = i < 26; tip = p + Vector((s * w * (.9 + rnd.random() * .06), .34 * w + .05 + (rnd.random() * .02), .05 * w * rnd.random() + .07 * w)); mid = p.lerp(tip, .5) + Vector((s * w * .06, -.035, .045)); 
            if dn: tip += Vector((rnd.uniform(-.06, .06), rnd.uniform(-.1, .05), rnd.uniform(0, .1)))
            band = (math.sin(t * 34) > .15 and t > .28) or t > .9; tube([(*p, 1), (*mid, .9), (*tip, .25)], .0085, b2 if band else b1, 3)
def wood():
    bark = D.materials.new('b'); bark.use_nodes = True; n = bark.node_tree; im = n.nodes.new('ShaderNodeTexImage'); im.image = D.images.load(HERE + '/assets/bark.webp'); im.projection = 'BOX'; tc = n.nodes.new('ShaderNodeTexCoord'); mp = n.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.9, .9, .9); n.links.new(tc.outputs['Object'], mp.inputs[0]); n.links.new(mp.outputs[0], im.inputs[0]); b = n.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .95; n.links.new(im.outputs[0], b.inputs[0]); bu = n.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = 1; bu.inputs['Distance'].default_value = .08; n.links.new(im.outputs[0], bu.inputs['Height']); n.links.new(bu.outputs[0], b.inputs['Normal'])
    cut = mat((.58, .38, .19), .75, bump=.5, scale=8, col2=(.74, .54, .31), stretch=(.12, 1, 1)); ring = D.materials.new('r'); ring.use_nodes = True; n = ring.node_tree; w = n.nodes.new('ShaderNodeTexWave'); w.wave_type = 'RINGS'; w.rings_direction = 'X'; w.inputs['Scale'].default_value = 5; w.inputs['Distortion'].default_value = 1.6; w.inputs['Detail'].default_value = 3; tc = n.nodes.new('ShaderNodeTexCoord'); n.links.new(tc.outputs['Object'], w.inputs[0]); r = n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (.46, .28, .13, 1); r.color_ramp.elements[1].color = (.76, .56, .33, 1); n.links.new(w.outputs[0], r.inputs[0]); n.links.new(r.outputs[0], n.nodes['Principled BSDF'].inputs[0]); n.nodes['Principled BSDF'].inputs['Roughness'].default_value = .8
    def log(r, a0, a1, l, loc, rot, sd):
        k = 26; V, F, M = [], [], []; pts = [(0, 0)] if a1 - a0 < tau - .01 else []
        for i in range(k + 1): a = a0 + (a1 - a0) * i / k; q = r * (1 + .07 * noise.noise(Vector((math.cos(a) * 1.5, math.sin(a) * 1.5, sd)))); pts.append((math.cos(a) * q, math.sin(a) * q))
        if not (a1 - a0 < tau - .01): pts.pop()
        m = len(pts); nx = 14
        for x in range(nx + 1):
            for y, z in pts: V.append(((x / nx - .5) * l, y + .02 * noise.noise(Vector((x * .5, y * 3, sd))), z + .02 * noise.noise(Vector((x * .5, z * 3, sd + 5)))))
        for x in range(nx):
            for j in range(m): a, b = x * m + j, x * m + (j + 1) % m; F.append((a, b, b + m, a + m)); M.append(1 if len(pts) != k and (j == 0 or j == m - 1) else 0)
        F.append(tuple(range(m))[::-1]); M.append(2); F.append(tuple(range(nx * m, nx * m + m))); M.append(2); o = mesh('log', V, F, bark, False); o.data.materials.append(cut); o.data.materials.append(ring)
        for p, q in zip(o.data.polygons, M): p.material_index = q; p.use_smooth = q == 0
        o.location = loc; o.rotation_euler = rot
    log(.40, 0, tau, 2.3, (0, -.36, .38), (0, 0, .03), 1); log(.50, .25, .25 + math.pi * .93, 2.35, (.04, .46, .10), (0, 0, -.05), 2); log(.52, .7, .7 + math.pi * .62, 2.2, (-.04, .02, .58), (0, 0, .02), 3)
    c = CORD((.55, .42, .25))
    for x in (-.52, .56): twist([(x, -.80, .36), (x, -.66, .74), (x, -.30, .92), (x, .0, 1.02), (x, .30, 1.0), (x, .62, .62), (x, .98, .30), (x, .97, .05), (x, .5, -.02), (x, 0, -.04), (x, -.4, -.06), (x, -.72, .08), (x, -.80, .36)], .034, c, turns=30)
def quartz():
    q = mat((.95, .94, .98), .07, trans=.82, bump=.06, scale=7, ior=1.54, col2=(.98, .90, .93)); m = mat((.97, .95, .97), .2, sss=.3, trans=.3, bump=.25, scale=12)
    def cr(r, h, loc, rot, sd):
        V = []; R = random.Random(sd)
        for z, s in ((0, 1.02), (h * .80, .94), ): V += [(math.cos(i / 6 * tau) * r * s * (1 + R.uniform(-.12, .12) * (z == 0) * 0), math.sin(i / 6 * tau) * r * s, z + (R.uniform(-.09, .09) if z else 0)) for i in range(6)]
        V.append((r * .12, r * .08, h)); F = [(i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i) for i in range(6)] + [(6 + i, 6 + (i + 1) % 6, 12) for i in range(6)] + [tuple(range(6))[::-1]]; o = mesh('q', V, F, q, False); o.location = loc; o.rotation_euler = rot; b = o.modifiers.new('b', 'BEVEL'); b.width = .012; b.segments = 2
    for r, h, loc, rot, s in [(.25, 1.7, (0, 0, 0), (.04, .06, .2), 1), (.19, 1.2, (.34, -.08, 0), (.10, .42, .7), 2), (.17, 1.05, (-.32, -.05, 0), (.06, -.46, .1), 3), (.13, .8, (.1, -.36, 0), (.52, .1, .4), 4), (.12, .66, (-.22, -.32, 0), (.46, -.42, .9), 5), (.15, .9, (.12, .32, 0), (-.40, .2, .3), 6), (.09, .5, (.46, -.32, 0), (.5, .62, .3), 7)]: cr(r, h, loc, rot, s)
    ico(.62, (.02, 0, -.1), mat((.33, .31, .30), .9, bump=.9, scale=7, col2=(.55, .52, .49)), 5, .35, 1.8, (1.1, .95, .42), 9)
def berry():
    m, m2 = mat((.93, .36, .035), .24, sss=.65, coat=.5), mat((.90, .22, .03), .24, sss=.65, coat=.5); L = LEAF()
    for i, (x, y, z, s) in enumerate([(0, -.1, .42, 1), (.74, -.26, .32, .84), (-.66, -.38, .34, .88), (.18, -.86, .26, .74), (-.1, .62, .3, .8)]):
        for lay, n, r, h in ((0, 9, .34, -.02), (1, 8, .285, .19), (2, 5, .16, .34), (3, 1, 0, .40)):
            for j in range(n): a = j / n * tau + lay * .4 + i; ico(.145 * s, (x + math.cos(a) * r * s, y + math.sin(a) * r * s, z + h * s), m2 if (i + j) % 4 == 0 else m, 3, .03, 2, seed=j)
    for a in (.3, 1.7, 2.9, 4.2, 5.4): leaf(1.25, .52, L, (0, 0, .08), (.12, 0, a), 5, .1)
def mush():
    cap, stem, por = mat((.21, .085, .03), .34, sss=.12, coat=.25, bump=.12, scale=14, col2=(.36, .17, .06)), mat((.72, .60, .42), .7, sss=.3, bump=.4, scale=16, col2=(.82, .73, .56), stretch=(1, 1, .3)), mat((.66, .58, .34), .8, sss=.2, bump=.9, scale=60)
    def one(s, loc, rot, sd):
        def f(): lathe([(.001, 0), (.24, .02), (.31, .15), (.29, .36), (.21, .62), (.18, .84), (.001, .86)], stem, wob=.16, seed=sd); lathe([(.001, .80), (.2, .79), (.42, .76), (.56, .74), (.585, .765)], por, wob=.10, seed=sd + 3); lathe([(.56, .738), (.60, .76), (.615, .82), (.58, .94), (.47, 1.07), (.29, 1.17), (.11, 1.205), (.001, 1.21)], cap, 64, wob=.10, seed=sd + 3)
        grp(f, loc, rot, s)
    one(1, (0, .1, 0), (.06, -.10, 0), 1); one(.72, (.70, -.28, 0), (.05, .26, .5), 5); one(.55, (-.55, -.42, 0), (.20, -.26, .8), 9); L = LEAF((.035, .10, .02), (.08, .19, .035)); R = random.Random(2)
    for i in range(150): a = R.random() * tau; r = R.random() ** .6 * .95; x, y = math.cos(a) * r, math.sin(a) * r - .05; tube([(x, y, -.05, 1), (x + R.uniform(-.07, .07), y + R.uniform(-.07, .07), .12, .8), (x + R.uniform(-.16, .16), y + R.uniform(-.16, .16), R.uniform(.14, .32), .2)], .013, L, 3)
def fishy(s=1, loc=(0, 0, 0), rot=(0, 0, 0), baked=False):
    def f():
        n, k = 60, 28; V, F, M = [], [], []; H = lambda t: .40 * math.sin(math.pi * min(1, t ** .72 * 1.0)) ** .8 * (1 - .28 * t) + .055 + .035 * max(0, t - .86) * 6
        for i in range(n + 1):
            t = i / n; h = H(t) if t > .012 else .06; w = h * .46 * (1 - .55 * max(0, t - .8) / .2)
            for j in range(k): a = j / k * tau; V.append((t * 2.5 - 1.25, math.cos(a) * w, math.sin(a) * h * (1.05 if math.sin(a) < 0 else .92)))
        for i in range(n):
            for j in range(k): a, b = i * k + j, i * k + (j + 1) % k; F.append((a, a + k, b + k, b))
        F += [tuple(range(k)), tuple(range(n * k, n * k + k))[::-1]]; back, side, belly = ((.20, .10, .035), (.47, .26, .09), (.62, .42, .20)) if baked else ((.055, .075, .055), (.42, .40, .34), (.80, .76, .70)); m = D.materials.new('fish'); m.use_nodes = True; q = m.node_tree; b = q.nodes['Principled BSDF']; g = q.nodes.new('ShaderNodeTexCoord'); sp = q.nodes.new('ShaderNodeSeparateXYZ'); r = q.nodes.new('ShaderNodeValToRGB'); mp = q.nodes.new('ShaderNodeMapRange'); q.links.new(g.outputs['Object'], sp.inputs[0]); q.links.new(sp.outputs['Z'], mp.inputs[0]); mp.inputs[1].default_value = -.36; mp.inputs[2].default_value = .36; q.links.new(mp.outputs[0], r.inputs[0]); e = r.color_ramp.elements; e[0].color = (*belly, 1); e[0].position = .18; e[1].color = (*back, 1); e[1].position = .78; x = e.new(.5); x.color = (*side, 1)
        v = q.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 11; q.links.new(g.outputs['Object'], v.inputs[0]); sr = q.nodes.new('ShaderNodeValToRGB'); sr.color_ramp.elements[0].position = .17; sr.color_ramp.elements[1].position = .23; q.links.new(v.outputs['Distance'], sr.inputs[0]); mk = q.nodes.new('ShaderNodeMix'); mk.data_type = 'RGBA'; q.links.new(sr.outputs[0], mk.inputs[0]); mk.inputs[6].default_value = (.10, .05, .03, 1); q.links.new(r.outputs[0], mk.inputs[7]); q.links.new(mk.outputs[2], b.inputs[0]); b.inputs['Roughness'].default_value = .5 if baked else .22; b.inputs['Metallic'].default_value = 0 if baked else .35; b.inputs['Coat Weight'].default_value = .5; vv = q.nodes.new('ShaderNodeTexVoronoi'); vv.inputs['Scale'].default_value = 46; q.links.new(g.outputs['Object'], vv.inputs[0]); bu = q.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .35; bu.inputs['Distance'].default_value = .02; q.links.new(vv.outputs['Distance'], bu.inputs['Height']); q.links.new(bu.outputs[0], b.inputs['Normal']); mesh('body', V, F, m)
        fin = mat((.30, .16, .06) if baked else (.38, .27, .19), .5, sss=.2, bump=.8, scale=9, stretch=(.2, 6, 6))
        def fn(P): o = mesh('fin', P, [tuple(range(len(P)))], fin, False); s2 = o.modifiers.new('s', 'SOLIDIFY'); s2.thickness = .02
        fn([(1.17, 0, .10), (1.42, 0, .34), (1.68, 0, .50), (1.60, 0, .20), (1.54, 0, 0), (1.60, 0, -.22), (1.68, 0, -.50), (1.42, 0, -.34), (1.17, 0, -.10)]); fn([(-.22, 0, .33), (-.10, 0, .60), (.10, 0, .56), (.34, 0, .31)]); fn([(.72, 0, .19), (.84, 0, .32), (.92, 0, .28), (.90, 0, .15)]); fn([(.42, 0, -.28), (.56, 0, -.50), (.72, 0, -.42), (.74, 0, -.20)]); fn([(-.10, -.02, -.36), (.04, -.06, -.56), (.20, -.06, -.52), (.18, -.02, -.34)]); fn([(-.66, -.17, -.12), (-.42, -.30, -.30), (-.26, -.30, -.26), (-.42, -.19, -.08)])
        if not baked: ico(.062, (-1.00, -.105, .075), mat((.62, .48, .16), .1, .4, coat=1), 3, sc=(1, .55, 1)); ico(.034, (-1.00, -.138, .075), mat((.004, .004, .004), .04, coat=1), 3)
        gl = mat((.12, .07, .04), .6); tube([(-.80, -.15, .24), (-.73, -.20, .08), (-.75, -.19, -.10), (-.86, -.13, -.24)], .009, gl)
    return grp(f, loc, rot, s)
def fish(): fishy(1, (0, 0, .3), (.10, .32, 0))
def meat():
    fat, bone = mat((.74, .56, .36), .38, sss=.3, coat=.3, bump=.25, scale=12), mat((.86, .80, .66), .5, sss=.2, bump=.2, scale=18); m = D.materials.new('meat'); m.use_nodes = True; n = m.node_tree; b = n.nodes['Principled BSDF']; tc = n.nodes.new('ShaderNodeTexCoord'); w = n.nodes.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = 2.4; w.inputs['Detail'].default_value = 7; w.inputs['Distortion'].default_value = 1.9; n.links.new(tc.outputs['Object'], w.inputs[0]); r = n.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .38; e[0].color = (.20, .014, .010, 1); e[1].position = .74; e[1].color = (.66, .36, .24, 1); x = e.new(.60); x.color = (.30, .028, .018, 1); n.links.new(w.outputs[0], r.inputs[0]); n.links.new(r.outputs[0], b.inputs[0]); b.inputs['Roughness'].default_value = .3; b.inputs['Subsurface Weight'].default_value = .3; b.inputs['Subsurface Scale'].default_value = .12; b.inputs['Coat Weight'].default_value = .45; b.inputs['Coat Roughness'].default_value = .2
    def slab(th, sc, mm, z, sd):
        V, F = [], []; k = 72; R = [(.001, 1), (.55, 1), (.9, 1), (.975, .86), (1, .5), (1, -.5), (.975, -.86), (.9, -1), (.001, -1)]
        for i in range(k):
            a = i / k * tau; q = sc * (1.0 + .20 * math.cos(a) + .11 * math.sin(2 * a + .4) - .16 * math.exp(-((a - 4.2) ** 2) * 3) + .03 * noise.noise(Vector((math.cos(a) * 3, math.sin(a) * 3, sd))))
            for s, h in R: V.append((math.cos(a) * q * s * 1.12, math.sin(a) * q * s * .84, z + h * th + .03 * noise.noise(Vector((math.cos(a) * s * 2, math.sin(a) * s * 2, sd + h)))))
        l = len(R)
        for i in range(k):
            for j in range(l - 1): a, c = i * l + j, (i + 1) % k * l + j; F.append((a, c, c + 1, a + 1))
        return mesh('slab', V, F, mm)
    def cut(z, sd): slab(.17, 1.0, fat, z, sd); slab(.178, .945, m, z, sd); lathe([(.001, .20), (.10, .20), (.13, .19), (.16, .16), (.16, -.1)], bone, 24).location = (.46, .16, z)
    grp(lambda: cut(0, 1), (.10, .22, .30), (.62, .06, .2)); grp(lambda: cut(0, 7), (-.02, -.42, .16), (.30, -.04, -.34), .92); L = LEAF((.05, .11, .045), (.10, .19, .08)); tube([(-1.2, -.95, .02), (-.7, -1.05, .10), (-.1, -1.22, .12), (.5, -1.28, .06)], .016, mat((.16, .09, .04), .8)); R = random.Random(5)
    for i in range(46): t = i / 46; tube([(-1.15 + t * 1.6, -.97 - t * .30, .06, 1), (-1.05 + t * 1.6 + R.uniform(-.04, .04), -.97 - t * .3 + R.choice((-1, 1)) * R.uniform(.12, .2), .12 + R.uniform(-.05, .09), .5)], .02, L, 3)
def acorn():
    nut, cap = mat((.42, .22, .055), .22, coat=.6, sss=.1, bump=.12, scale=10, col2=(.56, .33, .10), stretch=(4, 4, .3)), mat((.17, .10, .05), .85, bump=.3, scale=20); kn = mat((.26, .165, .09), .85)
    def one():
        lathe([(.001, 0), (.02, .012), (.05, .06), (.20, .11), (.31, .26), (.355, .48), (.35, .72), (.001, .74)], nut); lathe([(.36, .63), (.41, .645), (.425, .72), (.38, .86), (.26, .96), (.06, 1.0), (.045, 1.02), (.04, 1.2), (.001, 1.21)], cap)
        for lay in range(6):
            q = lay / 6; r = [.422, .418, .385, .325, .235, .13][lay]; z = [.68, .745, .82, .89, .945, .985][lay]; n = int(max(5, r * 58))
            for i in range(n): a = (i + lay % 2 * .5) / n * tau; ico(.036, (math.cos(a) * r, math.sin(a) * r, z), kn, 1, sc=(1, 1, .7))
    grp(one, (0, .1, .36), (0, 1.75, .5)); grp(one, (.62, -.5, .33), (0, 1.66, 2.2), .92); grp(one, (-.66, -.45, .32), (0, 1.7, -1.0), .88); L = LEAF((.11, .17, .03), (.24, .24, .05)); leaf(1.7, .42, L, (.1, .3, .04), (.10, 0, -.7), 7); leaf(1.6, .40, L, (-.1, .3, .04), (.10, 0, .85), 7)
def rowan():
    m, st = mat((.72, .035, .012), .2, sss=.35, coat=.7), mat((.24, .11, .05), .7); R = random.Random(3); P = []
    for i in range(60):
        for _ in range(60):
            a, r = R.random() * tau, R.random() ** .5 * .80; p = Vector((math.cos(a) * r, math.sin(a) * r * .9 - .15, .55 + .32 * (1 - r) - .25 * R.random()))
            if all((p - q).length > .185 for q in P): P.append(p); break
    for i, p in enumerate(P): ico(.112, p, m, 3, .03, 2, seed=i); ico(.024, p + Vector((.02, -.03, .108)), mat((.02, .012, .01), .9), 1); tube([(0, .25, .12), tuple(p * .55 + Vector((0, .08, .02))), tuple(p + Vector((0, 0, -.08)))], .014, st, 3)
    L = LEAF((.045, .13, .025), (.10, .21, .045))
    for s, a in ((1, -.95), (-1, 1.05)):
        tube([(0, .2, .12), (-math.sin(a) * .8, .2 + math.cos(a) * .55, .2), (-math.sin(a) * 1.65, .2 + math.cos(a) * 1.0, .08)], .017, st)
        for i in range(7):
            t = .22 + i * .125; x, y = -math.sin(a) * 1.65 * t, .2 + math.cos(a) * 1.0 * t
            for q in (1, -1): leaf(.60, .125, L, (x, y, .17 - .08 * t), (.05, 0, a + q * 1.05), 0, .12)
def wick(loc, rot, m, s=1):
    def f():
        lathe([(.13, .055), (.17, .075), (.40, .055), (.47, .06), (.50, .085), (.56, .085), (.585, .055), (.585, -.055), (.56, -.085), (.50, -.085), (.17, -.075), (.13, -.055), (.13, .055)], m, 64)
        for i in range(24): a = i / 24 * tau; ico(.017, (math.cos(a) * .455, math.sin(a) * .455, .062), m, 2)
        for i in range(4):
            a = i / 4 * tau + .4; x, y = math.cos(a) * .30, math.sin(a) * .30; ico(.05, (x, y, .062), m, 3, sc=(.75, 1.5, .5), rot=(0, 0, a + math.pi / 2 * 0 + math.pi / 2)); 
    return grp(f, loc, rot, s)
def coin(): m, m2 = BRASS(.24), BRASS(.34); wick((0, .35, .09), (0, 0, .2), m2); wick((.05, .33, .27), (.02, .03, .9), m); wick((-.03, .36, .45), (-.03, .02, 1.6), m2); wick((.02, .33, .63), (.03, -.02, .1), m); wick((-.55, -.52, .30), (1.0, .22, .3), m); wick((.66, -.55, .10), (.03, .06, 1.1), m2); wick((.08, -1.02, .09), (0, 0, .4), m)
def peg():
    r1, r2 = mat((.50, .13, .045), .85, bump=.7, scale=50), mat((.72, .55, .32), .85, bump=.7, scale=50)
    P = []
    for i in range(150): a = i / 30 * tau; r = .72 + .05 * math.sin(i * .7) - (i // 30) % 2 * .12; P.append((math.cos(a) * r, math.sin(a) * r * .92 + .15, .10 + i / 150 * .42 + .02 * math.sin(i * 1.3)))
    twist(P, .072, r1, r2, 95); twist([(.16, -.62, .50), (.10, -.72, .20), (.12, -.50, .02), (.14, .4, .0), (.12, .92, .12), (.12, .90, .45), (.13, .72, .60), (.14, .52, .58), (.16, .40, .5)], .06, r1, r2, 16); st = STEEL(.38)
    def piton(): o = box((.13, .035, 1.25), (0, 0, -.55), st, bev=.012); [setattr(v, 'co', Vector((v.co.x * (1 - .65 * max(0, -v.co.z - .1) / .52), v.co.y * (1 - .5 * max(0, -v.co.z) / .6), v.co.z))) for v in o.data.vertices]; box((.26, .10, .10), (.04, 0, .10), st, bev=.02); bpy.ops.mesh.primitive_torus_add(major_radius=.13, minor_radius=.028, location=(.09, -.02, -.10), rotation=(1.5, .2, 0)); C.object.data.materials.append(st); bpy.ops.object.shade_smooth()
    grp(piton, (.62, -.62, .20), (1.42, .25, .75)); grp(piton, (.98, -.32, .16), (1.45, -.1, 1.05), .95)
def hide():
    out, ins = LEATHER((.17, .068, .024), (.28, .125, .048)), mat((.52, .36, .22), .95, bump=.6, scale=40, col2=(.64, .47, .31), sheen=.5)
    def sheet(prof, l, sd):
        V, F = [], []; n = len(prof); k = 44
        for i, (y, z) in enumerate(prof):
            for j in range(k + 1): t = j / k * 2 - 1; e = 1 + .06 * noise.noise(Vector((i * .16, math.copysign(3, t), sd))) + .03 * noise.noise(Vector((i * .5, math.copysign(5, t), sd))); q = noise.fractal(Vector((t * 1.6, i * .08, sd)), 1, 2, 3); V.append((t * l * e, y + .025 * q, z + .035 * q))
        for i in range(n - 1):
            for j in range(k): a = i * (k + 1) + j; F.append((a, a + 1, a + k + 2, a + k + 1))
        o = mesh('hide', V, [f[::-1] for f in F], ins if sd == 8 else out); o.data.materials.append(out if sd == 8 else ins); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .045; s.offset = 1; s.material_offset = 1; s.material_offset_rim = 1; b = o.modifiers.new('sub', 'SUBSURF'); b.levels = b.render_levels = 1; return o
    P = []
    for i in range(130): a = i / 130 * tau * 3.1; r = .10 + i / 130 * .40; P.append((math.cos(a) * r, .52 + math.sin(a) * r))
    y, z = P[-1]; a = 3.1 * tau; dy, dz = -math.sin(a), math.cos(a)
    for i in range(1, 26): t = i / 25; P.append((y + .02 - t * t * 1.1 * (1), z - .60 * math.sin(min(1, t * 1.3) * math.pi / 2) + .02 * math.sin(t * 9)))
    sheet(P, 1.12, 2).location = (0, .28, 0); c = CORD((.62, .48, .30))
    for x in (-.55, .52): twist([(x + .02 * math.sin(i), .28 + math.cos(i / 14 * tau) * .565, .52 + math.sin(i / 14 * tau) * .565) for i in range(15)], .032, c, turns=26)
    sheet([(-1.25 + i * .10, .03 + .035 * math.sin(i * .7)) for i in range(24)], 1.05, 8).rotation_euler = (0, 0, .24)
def letter():
    p = mat((.72, .60, .40), .85, bump=.25, scale=16, col2=(.80, .70, .52)); w = mat((.42, .02, .018), .22, sss=.2, coat=.5); ink = mat((.05, .03, .03), .7); o = box((2.0, 1.35, .035), (0, 0, .10), p, bev=.01); f = mesh('f', [(-1.0, .675, .122), (1.0, .675, .122), (.06, -.10, .145), (-.06, -.10, .145)], [(0, 1, 2, 3)], p, False); s = f.modifiers.new('s', 'SOLIDIFY'); s.thickness = .02; ico(.20, (0, -.06, .165), w, 4, .16, 2, (1, 1, .26), 3); bpy.ops.mesh.primitive_torus_add(major_radius=.115, minor_radius=.014, location=(0, -.06, .212)); C.object.data.materials.append(w)
    for x, y, l in ((-.55, -.36, .5), (-.6, -.46, .7), (.45, -.44, .5)): tube([(x + i / 14 * l, y + .02 * math.sin(i * 2.1), .125) for i in range(15)], .007, ink, 3)
def bellshape(m, s=1): lathe([(.001, 1.02), (.12, 1.02), (.24, .98), (.31, .86), (.345, .62), (.41, .36), (.54, .12), (.62, .02), (.60, -.03), (.54, -.01), (.44, .16), (.33, .40), (.27, .70), (.001, .88)], m, 64); tube([(-.12, 0, 1.0), (-.12, 0, 1.18), (0, 0, 1.27), (.12, 0, 1.18), (.12, 0, 1.0)], .042, m); ico(.10, (.05, -.05, .02), STEEL(), 3); tube([(0, 0, .8), (.05, -.05, .02)], .02, STEEL())
def bell(): grp(lambda: bellshape(BRASS(.3)), (0, 0, 0), (-.34, .22, 0))
def goatbell():
    def f(): lathe([(.001, .86), (.18, .86), (.28, .80), (.36, .5), (.44, .06), (.46, 0), (.42, .0), (.33, .45), (.001, .8)], BRASS(.36), 48).scale = (1.1, .78, 1); ico(.09, (.04, -.02, .0), STEEL(), 3)
    grp(f, (0, -.1, 0), (-.28, .12, .1)); s = LEATHER((.16, .06, .028), (.25, .11, .05)); V, F = [], []; n = 60
    for i in range(n + 1): a = i / n * tau; x, z = math.cos(a) * .98, .98 + math.sin(a) * .60 + .5; V += [(x, .02 - .12, z), (x, .02 + .14, z)]
    for i in range(n): F.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2))
    o = mesh('strap', V, F, s); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .055; o.location = (0, -.05, -.05); box((.34, .10, .30), (.0, -.10, .905), BRASS(), bev=.03)
def shot():
    b, lead = BRASS(.2), mat((.36, .24, .18), .38, 1, bump=.1)
    def one(): lathe([(.001, 0), (.10, 0), (.105, .02), (.19, .02), (.205, .035), (.205, .075), (.165, .09), (.165, .12), (.195, .14), (.195, 1.02), (.165, 1.12), (.160, 1.30), (.001, 1.30)], b, 48); lathe([(.155, 1.28), (.156, 1.42), (.135, 1.58), (.09, 1.72), (.04, 1.77), (.001, 1.775)], lead, 40)
    for x, y, r in ((-.50, .12, .05), (0, .16, -.03), (.50, .12, .02)): grp(one, (x, y, 0), (0, r, 0))
    grp(one, (-.55, -.48, .20), (0, 1.571, -.32)); l = LEATHER(); V, F = [], []; n = 90
    for i in range(n + 1): t = i / n; x = -.95 + 1.9 * t; b2 = .23 * abs(math.cos((x) / .5 * math.pi)) ** .7 if abs(x) < .76 else 0; V += [(x, .13 - b2 - .04, .34), (x, .13 - b2 - .04, .72)]
    for i in range(n): F.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1))
    o = mesh('loop', V, F, l); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .05
def rod():
    w, cork, br, line = mat((.50, .30, .11), .28, coat=.7, bump=.15, scale=10, col2=(.36, .19, .07)), mat((.62, .42, .24), .9, bump=.7, scale=26), BRASS(), mat((.85, .85, .8), .4); d = Vector((1, 0, .02)); L = 3.6
    def f():
        cyl(.05, .014, L, (0, 0, 0), w, (0, math.pi / 2, 0)); cyl(.085, .078, .78, (-1.75, 0, 0), cork, (0, math.pi / 2, 0), .03)
        for x in (-1.35, -.55, .30, 1.0, 1.55): cyl(.058 - (x + 1.35) * .011, .058 - (x + 1.35) * .011, .05, (x, 0, 0), br, (0, math.pi / 2, 0))
        for x, s in ((-.55, .08), (.30, .06), (1.0, .045), (1.55, .035), (1.79, .03)): bpy.ops.mesh.primitive_torus_add(major_radius=s, minor_radius=.010, location=(x, 0, -.045 - s), rotation=(0, math.pi / 2, 0)); C.object.data.materials.append(br)
        grp(lambda: (lathe([(.001, .09), (.26, .09), (.29, .07), (.29, .045), (.10, .035), (.10, -.035), (.29, -.045), (.29, -.07), (.26, -.09), (.001, -.09)], br, 48), lathe([(.10, .036), (.20, .036), (.20, -.036), (.10, -.036)], line, 40)), (-1.15, 0, -.30), (math.pi / 2, 0, 0)); cyl(.018, .018, .16, (-1.02, -.16, -.40), br, (math.pi / 2, 0, 0)); ico(.045, (-1.02, -.26, -.40), cork, 3); tube([(-1.0, 0, -.16), (-.55, 0, -.125), (.30, 0, -.105), (1.0, 0, -.09), (1.79, 0, -.075), (1.95, 0, -.5), (1.93, 0, -.80)], .006, line); tube([(1.93, 0, -.80), (1.92, 0, -1.0), (1.86, 0, -1.08), (1.80, 0, -1.02), (1.81, 0, -.95)], .012, STEEL()); ico(.075, (1.94, 0, -.62), mat((.65, .04, .03), .3, coat=.6), 3)
    grp(f, (0, 0, .2), (0, -.72, 0))
def bow():
    w, st, g, red = mat((.46, .25, .10), .34, coat=.5, bump=.2, scale=8, col2=(.33, .16, .06)), mat((.86, .82, .70), .7), LEATHER(), mat((.60, .055, .03), .8, bump=.5, scale=30)
    def f():
        P = [(.38, 0, -1.56, .55), (.20, 0, -1.50, .7), (.02, 0, -1.2, .95), (-.20, 0, -.62, 1.15), (-.16, 0, -.18, 1.3), (-.16, 0, .18, 1.3), (-.20, 0, .62, 1.15), (.02, 0, 1.2, .95), (.20, 0, 1.50, .7), (.38, 0, 1.56, .55)]; tube(P, .052, w); tube([(.27, 0, -1.53), (.27, 0, 1.53)], .009, st); cyl(.085, .085, .42, (-.165, 0, 0), g, bev=.03)
        def ar(): cyl(.017, .017, 2.3, (0, 0, 0), w); lathe([(.001, 0), (.05, -.16), (.02, -.17), (.018, -.24)], STEEL(.25), 4).location = (0, 0, 1.36); [(lambda a: (lambda o: setattr(o, 'rotation_euler', (0, 0, a)))(mesh('v', [(.015, 0, -1.08), (.10, 0, -1.12), (.115, 0, -.80), (.015, 0, -.62)], [(0, 1, 2, 3)], red, False)))(i * tau / 3 + .5) for i in range(3)]
        grp(ar, (.40, -.12, .02), (0, -.13, 0)); grp(ar, (.56, -.16, -.03), (0, -.05, .7)); grp(ar, (.72, -.12, .04), (0, .05, 1.4))
    grp(f, (-.1, 0, 0), (0, .62, 0))
def arrow():
    w, red, cr, l = mat((.52, .32, .15), .5, bump=.2, scale=10, col2=(.38, .20, .08)), mat((.62, .06, .03), .8, bump=.5, scale=30), mat((.80, .74, .62), .85, bump=.5, scale=30), LEATHER()
    def ar():
        cyl(.034, .034, 2.7, (0, 0, 0), w); lathe([(.001, 0), (.10, -.30), (.04, -.32), (.036, -.44)], STEEL(.25), 4).location = (0, 0, 1.72)
        for i in range(3): o = mesh('v', [(.03, 0, -1.30), (.17, 0, -1.40), (.20, 0, -.92), (.03, 0, -.62)], [(0, 1, 2, 3)], cr if i == 0 else red, False); o.rotation_euler = (0, 0, i * tau / 3 + .5)
    def f(): grp(ar, (-.10, .05, .10), (0, -.13, 0)); grp(ar, (.06, -.06, -.05), (0, .06, .7)); grp(ar, (.16, .10, .06), (0, .20, 1.4)); grp(ar, (-.02, .16, -.12), (0, -.02, 2.2)); cyl(.20, .20, .16, (.02, .05, -.10), l, bev=.03)
    grp(f, (0, 0, 0), (0, .72, 0))
def lantern(): ph('Lantern_01', 1); l = D.lights.new('p', 'POINT'); l.energy = 0
def chalk():
    c, cc, w = mat((.115, .20, .19), .92, bump=.5, scale=46, col2=(.085, .15, .145), sheen=.4), CORD((.75, .62, .40)), mat((.93, .93, .91), .95, bump=.7, scale=14); V, F = [], []; k, n = 96, 26
    for j in range(n + 1):
        t = j / n
        for i in range(k): a = i / k * tau; r = .60 * (1 - .10 * (2 * t - .9) ** 2) * (1 if t > .06 else .80 + t * 3.3) * (1 - .17 * math.exp(-((t - .84) ** 2) * 260)) * (1 + (.045 * math.sin(a * 13 + 2) * max(0, t - .45) * 1.8 + .04 * noise.noise(Vector((math.cos(a) * 1.6, math.sin(a) * 1.6, t * 2))))); V.append((math.cos(a) * r, math.sin(a) * r, t * 1.35))
    for j in range(n):
        for i in range(k): a, b = j * k + i, j * k + (i + 1) % k; F.append((a, b, b + k, a + k))
    F.append(tuple(range(k))[::-1]); o = mesh('bag', V, F, c); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .05; s.offset = -1; ico(.50, (0, 0, 1.14), w, 5, .20, 2.6, (1, 1, .42), 2); twist([(math.cos(i / 20 * tau) * .56, math.sin(i / 20 * tau) * .56, 1.135) for i in range(21)], .032, cc, turns=36); twist([(.05, -.56, 1.13), (.10, -.68, .90), (.06, -.66, .62), (.12, -.68, .42)], .028, cc, turns=9); ico(.07, (.12, -.69, .40), WOOD(), 3)
    R = random.Random(1)
    for i in range(16): a = R.random() * tau; ico(R.uniform(.02, .055), (math.cos(a) * R.uniform(.7, 1.0), math.sin(a) * R.uniform(.7, 1.0), .03), w, 2, .2, 3, seed=i)
    box((.30, .012, .34), (-.10, -.605, .56), LEATHER(), (0, 0, -.02), .01)
def flask():
    e, st, l = mat((.05, .115, .085), .2, coat=.8, bump=.05, scale=8, col2=(.06, .14, .105)), STEEL(.24), LEATHER(); lathe([(.001, 0), (.44, 0), (.48, .03), (.48, 1.42), (.46, 1.50), (.36, 1.62), (.32, 1.66)], e, 72); lathe([(.475, .02), (.495, .03), (.495, .15), (.475, .16)], st, 72); lathe([(.335, 1.62), (.36, 1.64), (.36, 1.70), (.40, 1.71), (.40, 2.10), (.375, 2.16), (.001, 2.17)], st, 72); lathe([(.484, .50), (.505, .51), (.505, 1.02), (.484, 1.03)], l, 72); tube([(.40, 0, 1.98), (.62, 0, 1.96), (.66, 0, 1.84), (.60, 0, 1.76), (.40, 0, 1.76)], .028, st); twist([(-.42, 0, 1.62), (-.80, -.1, 1.1), (-.86, -.2, .45), (-.70, -.5, .05), (-.15, -.75, .03), (.35, -.78, .03)], .028, CORD((.55, .20, .08)), turns=30)
def ribbon():
    m = mat((.50, .012, .012), .42, sheen=.1, bump=.1, scale=40, stretch=(1, 1, 8)); 
    def strip(P, w, up=(0, 0, 1)):
        V, F = [], []; P = [Vector(p) for p in P]; n = len(P)
        for i, p in enumerate(P): d = (P[min(n - 1, i + 1)] - P[max(0, i - 1)]).normalized(); u = Vector(up); s = (u - d * u.dot(d)).normalized(); V += [tuple(p - s * w), tuple(p), tuple(p + s * w)]
        for i in range(n - 1): F += [(3 * i, 3 * i + 1, 3 * i + 4, 3 * i + 3), (3 * i + 1, 3 * i + 2, 3 * i + 5, 3 * i + 4)]
        o = mesh('r', V, F, m); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .02; b = o.modifiers.new('b', 'SUBSURF'); b.levels = b.render_levels = 2
    for s in (1, -1): strip([(s * .02, 0, .02)] + [(s * (.10 + .98 * math.sin(t / 10 * math.pi) ** .8 * (1 if t < 6 else .92)), -.05 + .09 * math.sin(t), (.42 * math.sin(t / 10 * tau) * -1) + .22 * math.sin(t / 10 * math.pi)) for t in range(1, 10)] + [(s * .02, -.05, 0)], .17, (0, 1, .25)); strip([(s * .03, -.06, -.02), (s * .22, -.10, -.35), (s * .30, .02, -.72), (s * .52, -.12, -1.05), (s * .50, 0, -1.42)], .17, (1, .15, .3))
    ico(.19, (0, -.08, .02), m, 4, .14, 3, (.85, .8, 1.05), 4)
def gloves():
    y1, y2 = mat((.13, .035, .032), .95, bump=1, scale=30, col2=(.18, .055, .045), sheen=.5), mat((.50, .44, .34), .95, bump=1, scale=30, sheen=.5)
    def one(s, open_):
        b = D.metaballs.new('g'); b.resolution = b.render_resolution = .035; o = D.objects.new('g', b); C.collection.objects.link(o)
        def cap(p, q, r0, r1, n=9):
            for i in range(n + 1): t = i / n; e = b.elements.new(); e.co = Vector(p).lerp(Vector(q), t); e.radius = (r0 + (r1 - r0) * t) * 1.62; e.stiffness = 3
        cap((0, -.1, 0), (0, .55, 0), .30, .34); cap((-.17, .1, 0), (-.20, .55, 0), .22, .24); cap((.17, .1, 0), (.20, .55, 0), .22, .24)
        for i, (x, l) in enumerate(((-.33, .50), (-.115, .62), (.10, .60), (.31, .46))): a = (i - 1.5) * .11 * open_; cap((x, .70, 0), (x + math.sin(a) * l, .72 + l, .05 + .06 * l), .115, .10, 12)
        cap((s * .30, .18, .02), (s * .66, .70, .12), .15, .115, 12); C.view_layer.update(); dg = C.evaluated_depsgraph_get(); m = D.meshes.new_from_object(o.evaluated_get(dg)); D.objects.remove(o); g = D.objects.new('gl', m); C.collection.objects.link(g); m.materials.clear(); m.materials.append(y1); m.materials.append(y2)
        for p in m.polygons: p.use_smooth = True; c = p.center; p.material_index = 1 if c.y > 1.12 or (c.x * s > .56 and c.y > .5) else 0
        for v in m.vertices: v.co.z = v.co.z * .62 + .2
        V, F = [], []; k = 80
        for i in range(10):
            for j in range(k): a = j / k * tau; q = 1 + .035 * (1 if j % 4 < 2 else -1); V.append((math.cos(a) * (.40 - .02 * math.sin(i / 9 * math.pi)) * q, -.62 + i / 9 * .66, .2 + math.sin(a) * .215 * q))
        for i in range(9):
            for j in range(k): a, c = i * k + j, i * k + (j + 1) % k; F.append((a, c, c + k, a + k))
        w = mesh('cuff', V, F, y2); q = w.modifiers.new('s', 'SOLIDIFY'); q.thickness = .05
    grp(lambda: one(1, 1), (-.52, -.3, 0), (.06, 0, .22)); grp(lambda: one(-1, .7), (.55, -.36, .16), (.10, .08, -.26))
def mitts():
    # soft tan leather, a fringe at the cuff, a small bead diamond on the back
    l, l2 = LEATHER((.33, .165, .066), (.44, .24, .105)), LEATHER((.28, .135, .052), (.38, .20, .085)); st = mat((.75, .62, .42), .8); B = [mat(c, .25, coat=.6) for c in ((.80, .74, .60), (.55, .05, .035), (.04, .20, .28))]
    def one(s):
        n, k = 40, 40; V, F = [], []; R = random.Random(5 + int(s)); hz = lambda t: .22 + .16 * t * t
        def wh(t): w = .40 + .14 * math.sin(min(1, t * 1.15) * math.pi * .62) if t < .8 else .53 * math.sqrt(max(.002, 1 - ((t - .8) / .2) ** 2.2)); h = .17 + .07 * math.sin(t * math.pi); return w, h if t < .8 else h * math.sqrt(max(.01, 1 - ((t - .8) / .2) ** 2.2))
        for i in range(n + 1):
            t = i / n; w, h = wh(t)
            for j in range(k): a = j / k * tau; q = 1 + .05 * noise.noise(Vector((math.cos(a) * 2, t * 4, s))); V.append((math.cos(a) * w * q, t * 1.7, math.sin(a) * h * q + hz(t)))
        for i in range(n):
            for j in range(k): a, b = i * k + j, i * k + (j + 1) % k; F.append((a, b, b + k, a + k))
        mesh('m', V, F, l); ico(.21, (s * .54, .78, .27), l, 4, .05, 2, (.95, 1.9, .85), 3, (0, 0, -s * .55)); lathe([(.42, -.16), (.52, -.12), (.50, .10), (.42, .16)], l2, 48, .05, 4)
        o = [q for q in C.collection.objects if q.name.startswith('lathe')][-1]; o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, .05, .22); o.scale = (1, .52, 1)
        for i in range(34): # the fringe
            a = i / 34 * tau + .05; x, z = math.cos(a) * .485, .22 + math.sin(a) * .245; ln = R.uniform(.34, .46); dx = R.uniform(-.04, .04); w = .030; f = Vector((-math.sin(a), 0, math.cos(a) * .5)).normalized() * w; u = Vector((math.cos(a), 0, math.sin(a) * .5)).normalized() * .012; P = [Vector((x, -.06, z)), Vector((x * 1.05 + dx * .4, -.06 - ln * .5, z * .96)), Vector((x * 1.08 + dx, -.06 - ln, max(.03, z * .84)))]; VV, FF = [], []
            for p in P: VV += [tuple(p - f - u), tuple(p + f - u), tuple(p + f + u), tuple(p - f + u)]
            for q in range(2):
                for c in range(4): FF.append((q * 4 + c, q * 4 + (c + 1) % 4, q * 4 + 4 + (c + 1) % 4, q * 4 + 4 + c))
            FF.append((8, 9, 10, 11)); mesh('fr', VV, FF, l2 if i % 3 else l)
        for i in range(17): t = i / 16; x = s * (.50 - .02 * t); ico(.016, (-x, .28 + t * 1.05, .235 + .11 * t * t + .12), st, 2, sc=(.7, 2, .7))
        for i in range(-4, 5):
            for j in range(-4, 5):
                d = abs(i) + abs(j)
                if d < 5: x, y = i * .046, .92 + j * .052; t = y / 1.7; w, h = wh(t); ico(.024, (x, y, hz(t) + h * math.sqrt(max(0, 1 - (x / w) ** 2)) + .012), B[0 if d in (0, 4) else 1 if d in (1, 3) else 2], 2, sc=(1, 1, .7))
    grp(lambda: one(1), (-.55, -.45, 0), (.10, 0, .16)); grp(lambda: one(-1), (.62, -.35, .10), (.10, .10, -.20))
def spikes():
    st, l = STEEL(.4), LEATHER()
    def one():
        for y, w in ((.75, .30), (.25, .34), (-.35, .27), (-.72, .24)):
            for s in (1, -1): lathe([(.001, -.30), (.055, .0), (.055, .05), (.001, .06)], st, 5).location = (s * w, y, .22)
            box((w * 2 + .10, .09, .05), (0, y, .27), st, bev=.012)
        for s in (1, -1): tube([(s * .24, -.76, .27), (s * .27, -.35, .27), (s * .34, .25, .27), (s * .30, .75, .27), (s * .14, 1.05, .27)], .032, st); lathe([(.001, -.30), (.05, 0), (.05, .05), (.001, .06)], st, 5).location = (s * .13, 1.02, .22); D.objects[-1]
        for y, w in ((.62, .36), (-.55, .30)): 
            V, F = [], []; n = 30
            for i in range(n + 1): a = math.pi * i / n; x, z = math.cos(a) * w, .28 + math.sin(a) * .52; V += [(x, y - .07, z), (x, y + .07, z)]
            for i in range(n): F.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1))
            o = mesh('s', V, F, l); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .035; box((.18, .16, .05), (w * .5, y, .28 + .52 * .87), BRASS(), (0, .55, 0), .015)
    grp(one, (-.45, 0, .10), (0, 0, .16)); grp(one, (.50, -.10, .10), (0, 0, -.10))
def skis():
    w, red, st, le = mat((.40, .20, .075), .34, coat=.55, bump=.35, scale=9, col2=(.27, .12, .04), stretch=(9, 9, .5)), mat((.42, .035, .02), .42, coat=.5, bump=.3, scale=14), STEEL(.35), mat((.13, .06, .03), .7, bump=.8, scale=60)
    def one(s):
        def prof(t): return .105 - .022 * math.sin(t * math.pi) - (.10 * max(0, (t - .91) / .09) ** 1.7) - (.03 * max(0, (.04 - t) / .04)), .40 * max(0, (t - .84) / .16) ** 1.7 + .05 * max(0, (.07 - t) / .07) ** 1.5
        n = 90; V, F = [], []
        for i in range(n + 1):
            t = i / n; a, y = prof(t); a = max(.006, a); z = -1.55 + 3.1 * t; h = .03 + .03 * math.exp(-((t - .46) ** 2) / .02)
            for x, q in [(-a, 0), (-a, h * .6), (-a * .5, h), (a * .5, h), (a, h * .6), (a, 0)]: V.append((x, -(y + q), z))
        for i in range(n):
            for j in range(6): p, q = i * 6 + j, i * 6 + (j + 1) % 6; F.append((p, p + 6, q + 6, q))
        F += [tuple(range(5, -1, -1)), tuple(n * 6 + j for j in range(6))]; o = mesh('ski', V, F, w); o.data.materials.append(red)
        for k, p in enumerate(o.data.polygons):
            t = (k // 6) / n
            if .70 < t < .775 or .795 < t < .812 or t < .10: p.material_index = 1
        for z in (-.16, .10):
            def strap(): tube([(-.115, -.01, z), (-.10, -.12, z), (0, -.20, z), (.10, -.12, z), (.115, -.01, z)], .022, le)
            strap()
        box((.17, .02, .52), (0, -.075, -.06), le); cyl(.02, .02, .06, (.06, -.17, .10), st, (math.pi / 2, 0, 0))
    grp(lambda: one(0), (-.17, .04, 0), (0, .16, 0)); grp(lambda: one(1), (.17, -.10, .04), (0, -.15, 0))
def crank():
    ir, rd = mat((.09, .09, .095), .42, 1, bump=.7, scale=22, col2=(.17, .085, .04), mix=.62), mat((.44, .045, .025), .45, coat=.4, bump=.3, scale=16)
    box((.15, .15, .42), (0, -.02, .16), ir, bev=.02); cyl(.13, .13, .16, (0, -.02, 0), ir); box((1.15, .11, .16), (.52, -.02, 0), ir, bev=.04); cyl(.12, .12, .16, (1.08, -.02, 0), ir); lathe([(.001, -.05), (.05, -.05), (.05, -.12), (.10, -.14), (.125, -.32), (.115, -.52), (.09, -.68), (.06, -.72), (.001, -.73)], rd).location = (1.08, -.02, 0)
    tube([(0, -.02, .30), (-.10, -.1, .42), (-.30, -.14, .40), (-.42, -.12, .24)], .012, mat((.5, .38, .2), .9)); box((.40, .02, .24), (-.52, -.12, .10), mat((.62, .50, .31), .9, bump=.4, scale=40), (0, .35, 0), bev=.004)
def toy():
    # Mina's toy boat, whittled out of one piece. The mast has snapped and hangs by its string.
    pw, dk, rd = mat((.62, .47, .28), .7, bump=.35, scale=14, col2=(.44, .30, .16), stretch=(1, 9, 9)), mat((.30, .19, .10), .8, bump=.3, scale=16), mat((.52, .07, .04), .6, bump=.5, scale=30, col2=(.55, .40, .24), mix=.62)
    def f():
        N, K = 30, 14; V, F = [], []
        def ring(t, r, up): # t along the boat, r the size of the ring
            w = .40 * (1 - abs(2 * t - .92) ** 2.6 * (1 if t > .46 else .45)) * r; w = max(w, .004); x = -1.15 + 2.35 * t; sheer = .18 * (2 * t - .9) ** 2; return [(x, math.cos(a) * w, sheer + (.0 if up else -.42 * r * math.sin(a) ** .75 * (1 - .35 * (2 * t - 1) ** 4))) for a in [math.pi * j / K for j in range(K + 1)]]
        for i in range(N + 1): V += ring(i / N, 1, False)
        for i in range(N): F += [(i * (K + 1) + j, i * (K + 1) + j + 1, (i + 1) * (K + 1) + j + 1, (i + 1) * (K + 1) + j) for j in range(K)]
        o = mesh('hull', V, F, rd); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .085; s.offset = 1; b = o.modifiers.new('b', 'BEVEL'); b.width = .012; b.segments = 2
        dv, df = [], []
        for i in range(N + 1): t = i / N; w = max(.004, .40 * (1 - abs(2 * t - .92) ** 2.6 * (1 if t > .46 else .45)) * .93); x = -1.15 + 2.35 * t; z = .18 * (2 * t - .9) ** 2 - .07; dv += [(x, -w, z), (x, w, z)]
        for i in range(N): df.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1))
        mesh('deck', dv, df, pw, False); box((.06, .78, .07), (-1.12, 0, .08), dk, bev=.015); box((.10, .62, .05), (-.45, 0, .02), pw, bev=.012)
        cyl(.045, .042, .52, (.18, 0, .20), dk); ico(.05, (.18, .01, .46), pw, 2, .5, 6); grp(lambda: (cyl(.040, .024, 1.05, (0, 0, .52), dk), tube([(-.30, 0, .55), (.32, 0, .60)], .016, dk)), (.24, -.05, .36), (.55, 1.12, .2))
        tube([(.18, -.03, .42), (.14, -.16, .34), (.24, -.22, .30), (.36, -.12, .40)], .013, mat((.72, .62, .44), .95)); box((.42, .26, .006), (.86, -.42, .30), mat((.80, .72, .56), .95, bump=.4, scale=50), (.9, .5, .35), .002)
    grp(f, (0, 0, .1), (.42, -.12, .42))
def axe():
    st, w, l = STEEL(.28), WOOD((.30, .17, .075), (.44, .27, .13)), LEATHER()
    def f():
        cyl(.062, .055, 2.5, (0, 0, 0), w, (0, 0, 0), .02).scale = (1.35, .85, 1); cyl(.085, .03, .32, (0, 0, -1.38), st, (math.pi, 0, 0)); lathe([(.001, -.2), (.03, 0), (.03, .02)], st, 12).location = (0, 0, -1.52)
        P = [(-.02 - i / 20 * 1.15, 1.30 - .36 * (i / 20) ** 2 * 1.2 + .02, .155 * (1 - i / 20) ** .7 + .012) for i in range(21)]; V, F = [], []
        for i, (x, z, h) in enumerate(P): th = .055 * (1 - i / 24); V += [(x, -th, z + h), (x, th, z + h), (x, th * .7, z - h), (x, -th * .7, z - h)]
        for i in range(20): F += [(4 * i + j, 4 * i + (j + 1) % 4, 4 * i + 4 + (j + 1) % 4, 4 * i + 4 + j) for j in range(4)]
        F += [(80, 81, 82, 83), (3, 2, 1, 0)]; o = mesh('pick', V, F, st, False); b = o.modifiers.new('b', 'BEVEL'); b.width = .01
        for i in range(8): x, z, h = P[11 + i]; box((.03, .045, .05), (x, 0, z - h - .008), st, (0, .6, 0), .004)
        box((.30, .17, .30), (.02, 0, 1.30), st, bev=.03); a = mesh('adze', [(.12, -.05, 1.40), (.12, .05, 1.40), (.62, .24, 1.22), (.62, -.24, 1.22), (.12, -.05, 1.24), (.12, .05, 1.24), (.62, .24, 1.20), (.62, -.24, 1.20)], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 3, 7, 4), (1, 5, 6, 2), (3, 2, 6, 7), (0, 4, 5, 1)], st, False); cyl(.09, .085, .55, (0, 0, -.90), l, bev=.02).scale = (1.2, .85, 1); tube([(.0, .0, 1.05), (.30, -.05, .7), (.34, -.08, .1), (.22, -.08, -.5), (.02, -.08, -.65)], .03, l)
    grp(f, (0, 0, 0), (0, .60, .12))
def bowl(): return ph('wooden_bowl_01', 1 / .1)
def soupy(col, col2, z, r, coat=.6): o = lathe([(.001, z), (r * .5, z + .004), (r * .9, z), (r, z + .018)], mat(col, .22, sss=.2, coat=coat, bump=.2, scale=7, col2=col2), 64, .0); return o
MEAL = {}
def dish(fill):
    a = set(D.objects); e = ph('wooden_bowl_01', 1); C.view_layer.update(); lo, hi = bounds([o for o in set(D.objects) - a if o.type == 'MESH']); w = max(hi.x - lo.x, hi.y - lo.y); s = 2 / w; e.scale = (s, s, s); e.location = (-(lo.x + hi.x) / 2 * s, -(lo.y + hi.y) / 2 * s, -lo.z * s); fill((hi.z - lo.z) * s)
def steam(): pass
def herb(n, z, r, seed, m=None):
    m = m or LEAF((.045, .15, .02), (.09, .25, .04)); R = random.Random(seed)
    for i in range(n): a, q = R.random() * tau, R.random() ** .5 * r; leaf(R.uniform(.09, .18), R.uniform(.03, .055), m, (math.cos(a) * q, math.sin(a) * q, z + .02), (R.uniform(-.1, .3), 0, R.random() * tau), 0, .2)
def m_soup():
    def f(h):
        z = h * .74; soupy((.30, .165, .065), (.42, .26, .12), z, .84); cap, fl = mat((.24, .11, .04), .35, coat=.4), mat((.80, .66, .44), .45, sss=.35, coat=.3); R = random.Random(7)
        for i in range(15):
            a, q = R.random() * tau, R.random() ** .5 * .62
            def sl(): o = mesh('c', [(math.cos(t / 20 * math.pi) * .20, math.sin(t / 20 * math.pi) * .16, z2) for z2 in (0, .05) for t in range(21)], [tuple(range(21))[::-1], tuple(range(21, 42))] + [(t, t + 1, t + 22, t + 21) for t in range(20)], cap, False); f2 = mesh('f', [(math.cos(t / 20 * math.pi) * .165, .012 + math.sin(t / 20 * math.pi) * .128, z2) for z2 in (-.004, .054) for t in range(21)], [tuple(range(21))[::-1], tuple(range(21, 42))] + [(t, t + 1, t + 22, t + 21) for t in range(20)], fl, False); box((.085, .17, .056), (0, -.07, .025), fl, bev=.015)
            grp(sl, (math.cos(a) * q, math.sin(a) * q, z + .01), (R.uniform(-.2, .2), R.uniform(-.2, .2), R.random() * tau), 1.05)
        herb(26, z + .01, .7, 3); ph('wooden_spoon', 5.2, (.34, .10, z + .28), (0, -.55, .5)) if 0 else None
    dish(f)
def m_stew():
    def f(h):
        z = h * .74; soupy((.17, .055, .02), (.27, .105, .04), z, .84, .9); mt, ca, po = mat((.17, .062, .03), .45, coat=.6, bump=.8, scale=9, col2=(.27, .11, .055)), mat((.78, .27, .035), .3, sss=.4, coat=.5), mat((.78, .62, .32), .5, sss=.35, coat=.35); R = random.Random(11)
        for i in range(12): a, q = R.random() * tau, R.random() ** .5 * .62; ico(R.uniform(.13, .19), (math.cos(a) * q, math.sin(a) * q, z + .05), mt, 4, .35, 1.6, (1.15, .85, .8), i, (0, 0, a))
        for i in range(8): a, q = R.random() * tau, R.random() ** .5 * .64; cyl(.105, .095, .10, (math.cos(a) * q, math.sin(a) * q, z + .06), ca, (R.uniform(-.7, .7), R.uniform(-.7, .7), 0), .012)
        for i in range(6): a, q = R.random() * tau, R.random() ** .5 * .62; box((.22, .20, .18), (math.cos(a) * q, math.sin(a) * q, z + .05), po, (R.random(), R.random(), a), .045)
        herb(24, z + .10, .68, 5)
    dish(f)
def m_jam():
    def f(h):
        z = h * .70; soupy((.72, .22, .02), (.86, .36, .05), z, .82, 1); m = mat((.92, .34, .03), .16, sss=.6, coat=.9); R = random.Random(5)
        for i in range(17):
            a, q = R.random() * tau, R.random() ** .5 * .60; c = Vector((math.cos(a) * q, math.sin(a) * q, z + .05))
            for lay, n, r, hh in ((0, 7, .105, 0), (1, 5, .07, .07), (2, 1, 0, .10)):
                for j in range(n): b = j / n * tau + lay; ico(.056, c + Vector((math.cos(b) * r, math.sin(b) * r, hh)), m, 2)
        L = LEAF(); leaf(.42, .20, L, (.05, .05, z + .20), (.2, 0, .5), 5, .1); leaf(.36, .17, L, (.02, .02, z + .20), (.2, 0, 2.6), 5, .1)
    dish(f)
def m_bread():
    cr, fl = mat((.40, .19, .06), .6, bump=.7, scale=10, col2=(.62, .36, .15)), mat((.86, .82, .74), .95); o = ico(1, (0, .15, .42), cr, 6, .05, 2.2, (1.02, .98, .56), 2)
    for v in o.data.vertices:
        if v.co.z < -.3: v.co.z = -.3 - (v.co.z + .3) * .1
        for k in (-.45, 0, .45):
            d = abs(v.co.x + .25 * v.co.y - k)
            if v.co.z > .1 and d < .075 and abs(v.co.y) < .62: v.co.z -= .085 * (1 - (d / .075) ** 2)
    R = random.Random(2)
    for i in range(420): a, q = R.random() * tau, R.random() ** .5 * .8; x, y = math.cos(a) * q, math.sin(a) * q; ico(R.uniform(.006, .016), (x, y + .15, .42 + .56 * math.sqrt(max(0, 1 - x * x - y * y)) + .004), fl, 1)
    ph('wooden_cutting_board', 1); C.view_layer.update(); B = [q for q in D.objects if q.type == 'MESH' and 'board' in q.name.lower()]
    lo, hi = bounds(B); s = 2.7 / max(hi.x - lo.x, hi.y - lo.y); e = B[0].parent or B[0]; e.scale = (s, s, s); C.view_layer.update(); lo, hi = bounds(B); e.location = Vector((-(lo.x + hi.x) / 2, -(lo.y + hi.y) / 2, .10 - hi.z)); nut = acornsmall
    grp(acornsmall, (.86, -.62, .12), (0, 0, .4), .36); grp(acornsmall, (-.9, -.58, .12), (0, 0, 2.4), .34)
def acornsmall(): nut, cap = mat((.42, .22, .055), .22, coat=.6), mat((.17, .10, .05), .85, bump=1, scale=26); grp(lambda: (lathe([(.001, 0), (.02, .012), (.05, .06), (.20, .11), (.31, .26), (.355, .48), (.35, .72), (.001, .74)], nut), lathe([(.36, .63), (.41, .645), (.425, .72), (.38, .86), (.26, .96), (.06, 1.0), (.04, 1.2), (.001, 1.21)], cap)), (0, 0, .36), (0, 1.72, 0))
def m_fish(): st = mat((.16, .16, .165), .85, bump=.8, scale=9, col2=(.27, .265, .26)); ico(1.45, (0, 0, 0), st, 6, .10, 1.6, (1.05, .74, .11), 6); fishy(.92, (0, -.06, .32), (1.30, 0, .12), True); herb(26, .16, .95, 4, LEAF((.06, .14, .05), (.12, .22, .09))); red = mat((.72, .035, .012), .18, sss=.35, coat=.8); R = random.Random(8); [ico(.055, (.62 + R.uniform(-.3, .25), -.50 + R.uniform(-.14, .14), .21), red, 3) for _ in range(14)]
def m_roast():
    def f(h):
        z = h * .66; soupy((.20, .06, .025), (.30, .10, .04), z, .80, .9); crust, pink = mat((.15, .06, .03), .5, bump=.8, scale=14, col2=(.25, .11, .055), coat=.4), mat((.50, .15, .095), .35, sss=.35, coat=.5, bump=.3, scale=9, col2=(.60, .24, .16)); R = random.Random(3); red = mat((.72, .035, .012), .18, sss=.35, coat=.8)
        for i in range(6):
            def sl(): lathe([(.44, .05), (.47, .03), (.47, -.03), (.44, -.05)], crust, 40, .10, i); lathe([(.001, .055), (.42, .055), (.455, .035), (.455, -.035), (.42, -.055), (.001, -.055)], pink, 40, .10, i)
            grp(sl, (-.38 + i * .15, .02 * i, z + .26), (0, .62, .1 + i * .03), .95)
        for i in range(24): a = R.random() * tau; q = R.uniform(.25, .68); ico(.062, (math.cos(a) * q, math.sin(a) * q * .9 - .1, z + .09 + (.22 if q < .4 else 0)), red, 3)
        herb(18, z + .08, .74, 9)
    dish(f)

# A stone warmed by a fire: smooth and dark, with a little of the fire still in its cracks, and red wool round it so it can be carried.
def EMBER():
    m = mat((.17, .165, .17), .62, bump=.35, scale=9, col2=(.27, .26, .255), detail=9); n = m.node_tree; b = n.nodes['Principled BSDF']; tc = n.nodes.new('ShaderNodeTexCoord'); v = n.nodes.new('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = 1.5; z = n.nodes.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value = 3; mx = n.nodes.new('ShaderNodeMixRGB'); mx.inputs['Fac'].default_value = .16; n.links.new(tc.outputs['Object'], mx.inputs['Color1']); n.links.new(tc.outputs['Object'], z.inputs['Vector']); n.links.new(z.outputs['Color'], mx.inputs['Color2']); n.links.new(mx.outputs['Color'], v.inputs['Vector'])
    r = n.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = 0; e[0].color = (1, .30, .045, 1); e[1].position = .075; e[1].color = (0, 0, 0, 1); q = e.new(.028); q.color = (.42, .055, .006, 1); n.links.new(v.outputs['Distance'], r.inputs['Fac']); n.links.new(r.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 3.4; return m
def warm1(s=1, sd=3, wool=True):
    sc = (1.12, .92, .66); o = ico(1, (0, 0, 0), EMBER(), 6, .085, 1.15, sc, sd)
    if wool:
        from mathutils.bvhtree import BVHTree
        T = BVHTree.FromPolygons([v.co.copy() for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons]); w = CORD((.50, .035, .03))
        def ring(ax, off): 
            P = []; ax = Vector(ax).normalized(); u = ax.orthogonal().normalized(); v = ax.cross(u)
            for i in range(64):
                a = i / 64 * tau; d = (u * math.cos(a) + v * math.sin(a)); h = T.ray_cast(ax * off + d * 4, -d); P.append(tuple(h[0] + h[1] * .035) if h[0] else tuple(ax * off + d))
            tube(P, .042, w, 10, True)
        ring((1, .12, .05), .10); ring((.05, 1, .10), -.04); h = T.ray_cast(Vector((.1, -.04, 4)), Vector((0, 0, -1)))[0]
        for q in ((.24, .10, .5), (-.22, .16, -.4)): tube([tuple(h + Vector((0, 0, .04))), tuple(h + Vector((q[0], q[1], .20))), tuple(h + Vector((q[0] * 1.9, q[1] * .2, .10))), tuple(h + Vector((q[0] * .7, -.12, .06))), tuple(h + Vector((0, 0, .05)))], .036, w)
        tube([tuple(h + Vector((0, 0, .05))), tuple(h + Vector((.10, -.34, .06))), tuple(h + Vector((.02, -.62, -.12))), tuple(h + Vector((.10, -.80, -.42)))], .034, w); ico(.085, tuple(h + Vector((0, 0, .06))), w, 3)
def warmstone(): warm1()
def warmsack():
    for x, y, z, r, sd in ((-.98, .30, .10, .5, 5), (.95, .42, .06, 2.2, 8), (.02, .85, .10, 1.2, 11), (-.42, -.62, .02, 3.1, 14), (.72, -.58, .04, 4.2, 17)): grp(lambda sd=sd: warm1(1, sd, False), (x, y, z), (.1, .06, r), .74)
    grp(lambda: warm1(1, 3), (.02, .10, .78), (.12, -.1, .3), .80)
# Brown paper, string, a label and a harbour stamp.
def parcel():
    p = mat((.36, .22, .11), .82, bump=.5, scale=5, col2=(.42, .27, .14), detail=9); c = CORD((.62, .55, .42)); o = box((2.0, 1.45, .95), (0, 0, .475), p, bev=.05); s = o.modifiers.new('s', 'SUBSURF'); s.subdivision_type = 'SIMPLE'; s.levels = s.render_levels = 5; t = D.textures.new('t', 'CLOUDS'); t.noise_scale = .55; d = o.modifiers.new('d', 'DISPLACE'); d.texture = t; d.strength = .055
    for sx in (-1, 1):
        for k in (0, 1): z = .33 + k * .32; mesh('f', [(sx * 1.012, -.62 + k * .1, z), (sx * 1.03, .62 - k * .1, z), (sx * 1.03, 0, .1 + k * .75)], [(0, 1, 2)], p, False)
    def band(a, b, ax):
        P = [(-a, 0, -.0), (-a, 0, b), (a, 0, b), (a, 0, 0)] if ax == 0 else [(0, -a, 0), (0, -a, b), (0, a, b), (0, a, 0)]; Q = []
        for i in range(3):
            for j in range(9): u = j / 9; Q.append(tuple(P[i][m] * (1 - u) + P[i + 1][m] * u for m in range(3)))
        Q.append(P[3]); twist(Q, .034, c, None, 34)
    grp(lambda: band(1.045, .995, 0), (0, .06, 0)); grp(lambda: band(.77, .995, 1), (-.16, 0, 0)); k = Vector((-.16, .06, 1.04)); ico(.075, tuple(k), c, 3)
    for q in ((.42, .20), (-.40, .22)): twist([tuple(k), tuple(k + Vector((q[0] * .6, q[1], .26))), tuple(k + Vector((q[0] * 1.25, q[1] * .3, .12))), tuple(k + Vector((q[0] * .5, -.14, .02))), tuple(k)], .030, c, None, 10)
    pp = mat((.80, .72, .56), .9, bump=.2, scale=12); ink = mat((.05, .06, .12), .8); red = mat((.45, .03, .02), .6); box((.72, .46, .012), (.48, -.40, 1.0), pp, (.0, 0, .10), .004)
    for i in range(3): box((.46 - i * .10, .022, .004), (.44 - i * .03, -.30 - i * .10, 1.01), ink, (0, 0, .10), .002)
    lathe([(.095, 0), (.115, 0), (.115, .004), (.095, .004)], red); D.objects[-1]
    r = [q for q in D.objects if q.type == 'MESH'][-1]; r.location = (.74, -.24, 1.008)
def bounds(obs):
    lo, hi = Vector((1e9,) * 3), Vector((-1e9,) * 3); dg = C.evaluated_depsgraph_get()
    for o in obs:
        e = o.evaluated_get(dg)
        for c in e.bound_box: p = e.matrix_world @ Vector(c); lo = Vector(map(min, lo, p)); hi = Vector(map(max, hi, p))
    return lo, hi
def shoot(name, el=33, az=-14):
    C.view_layer.update(); dg = C.evaluated_depsgraph_get(); P = []
    for o in D.objects:
        if o.type in ('MESH', 'CURVE'):
            e = o.evaluated_get(dg); m = e.to_mesh(); W = e.matrix_world; k = max(1, len(m.vertices) // 1500); P += [W @ v.co for v in list(m.vertices)[::k]]; e.to_mesh_clear()
    a, b = math.radians(az), math.radians(el); d = Vector((math.sin(a) * math.cos(b), -math.cos(a) * math.cos(b), math.sin(b))); c = D.cameras.new('c'); o = D.objects.new('c', c); C.collection.objects.link(o); C.scene.camera = o; c.type = 'ORTHO'; q = d.to_track_quat('Z', 'Y'); r, u = q @ Vector((1, 0, 0)), q @ Vector((0, 1, 0)); X, Y = [p.dot(r) for p in P], [p.dot(u) for p in P]; s = max(max(X) - min(X), max(Y) - min(Y)); mid = r * (max(X) + min(X)) / 2 + u * (max(Y) + min(Y)) / 2
    k = s / 2.6; # the lights keep their distance to the thing, whatever its size
    for l in D.objects:
        if l.type == 'LIGHT': l.location = l.location * k + mid; l.data.size *= k; l.data.energy *= k * k
    o.location = mid + d * 30 * max(1, k); o.rotation_euler = q.to_euler(); c.ortho_scale = s * 1.06; c.clip_end = 1000 * max(1, k); C.scene.render.filepath = f'{OUT}/{name}.png'; bpy.ops.render.render(write_still=True)
ALL = dict(warmstone=(warmstone, 38, -18), warmsack=(warmsack, 40), parcel=(parcel, 40, -28), glass=glass, feather=feather, wood=wood, quartz=quartz, berry=berry, mush=mush, fish=(fish, 8, 0), meat=meat, acorn=acorn, rowan=rowan, coin=(coin, 40), peg=(peg, 42), hide=hide, letter=(letter, 58), bell=(bell, 14), shot=(shot, 20), rod=(rod, 6, 0), bow=(bow, 6, 0), arrow=(arrow, 6, 0), lantern=(lantern, 14), chalk=(chalk, 28), flask=(flask, 14), ribbon=(ribbon, 10, 0), gloves=(gloves, 60), spikes=(spikes, 40), axe=(axe, 8, 0), goatbell=(goatbell, 12), mitts=(mitts, 48), skis=(skis, 6, 10), crank=(crank, 30, -20), toy=(toy, 34, 0), m_fish=(m_fish, 40), m_soup=(m_soup, 44), m_stew=(m_stew, 44), m_jam=(m_jam, 44), m_bread=(m_bread, 34), m_roast=(m_roast, 40))
for k, f in ALL.items():
    if ONLY and k not in ONLY: continue
    try: reset(); f, *v = f if isinstance(f, tuple) else (f,); f(); shoot(k, *v); print('ok', k, flush=True)
    except Exception as e: import traceback; print('BAD', k, traceback.format_exc()[-500:], flush=True)
