# Makes the pictures of the twelve finds with Blender. Run: python tools/finds.py <assets folder> <output folder> [names...]
import bpy, sys, math, random, os
from mathutils import Vector
A, OUT = sys.argv[1], sys.argv[2]; ONLY = sys.argv[3:]; TMP = OUT + '/tmp'; os.makedirs(TMP, exist_ok=True)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
def goat(d, x, y, s, legs, ink, w, hat=None):
    d.ellipse((x - 60 * s, y - 34 * s, x + 60 * s, y + 30 * s), outline=ink, width=w); d.ellipse((x + 48 * s, y - 66 * s, x + 96 * s, y - 30 * s), outline=ink, width=w); d.arc((x + 40 * s, y - 104 * s, x + 74 * s, y - 50 * s), 180, 320, fill=ink, width=w); d.line((x + 88 * s, y - 32 * s, x + 84 * s, y - 12 * s), fill=ink, width=w); d.ellipse((x + 74 * s, y - 54 * s, x + 80 * s, y - 48 * s), fill=ink); d.line((x - 60 * s, y - 10 * s, x - 78 * s, y - 24 * s), fill=ink, width=w)
    for i in range(legs): X = x - 44 * s + 88 * s * i / (legs - 1); d.line((X, y + 24 * s, X + 3 * s, y + 66 * s), fill=ink, width=w)
def label(p, big=None):
    m = Image.new('RGB', (900, 640), (226, 205, 160)); d = ImageDraw.Draw(m); r = random.Random(4)
    for _ in range(9000): x, y = r.random() * 900, r.random() * 640; v = r.randint(-9, 9); d.point((x, y), (226 + v, 205 + v, 160 + v))
    d.rounded_rectangle((26, 26, 874, 614), 40, outline=(150, 52, 34), width=9); f = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', s)
    if big:
        for i, t in enumerate(big): d.text((450, 90 + i * 130), t, font=f(84 if i else 100), fill=(40, 44, 70), anchor='mm')
    else: d.text((450, 96), 'TOLLE', font=f(92), fill=(150, 52, 34), anchor='mm'); goat(d, 440, 330, 2.05, 5, (52, 40, 30), 8); d.text((450, 556), 'goat cheese', font=f(58), fill=(150, 52, 34), anchor='mm')
    m.filter(ImageFilter.GaussianBlur(.8)).save(p)
label(TMP + '/label.png'); label(TMP + '/count.png', ['THIS ONE', 'DOESN\u2019T COUNT'])
def chalk(p):
    b = Image.open(A + '/rock.webp').convert('RGB').resize((1200, 1200)).crop((100, 200, 1100, 867)); l = Image.new('L', b.size, 0); d = ImageDraw.Draw(l); w = 13
    d.arc((240, 210, 780, 560), 12, 168, fill=235, width=w); d.line((262, 420, 760, 420), fill=235, width=w); d.line((510, 420, 510, 90), fill=220, width=w); d.line((510, 96, 690, 370, 510, 370), fill=200, width=w)
    for x in (360, 440): d.ellipse((x - 26, 236, x + 26, 288), outline=235, width=w); d.line((x, 288, x, 418), fill=235, width=w); d.line((x - 40, 330, x + 40, 330), fill=235, width=w)
    for i in range(7): d.arc((90 + i * 120, 560, 210 + i * 120, 620), 180, 360, fill=170, width=w)
    r = random.Random(2); n = Image.new('L', (250, 167)); n.putdata([r.randint(60, 255) for _ in range(250 * 167)]); n = n.resize(b.size); g = Image.effect_noise(b.size, 120)
    from PIL import ImageChops, ImageEnhance; fade = Image.new('L', b.size, 255); fd = ImageDraw.Draw(fade); [fd.line((x, 0, x, 667), fill=int(255 - max(0, x - 420) * .36)) for x in range(1000)]; k = ImageChops.multiply(ImageChops.multiply(l.filter(ImageFilter.GaussianBlur(2)), n), fade); k = ImageChops.multiply(k, g.point(lambda v: min(255, v + 90))); b = ImageEnhance.Brightness(b).enhance(.8); b.paste((240, 236, 226), mask=k)
    h = Image.new('L', b.size, 0); hd = ImageDraw.Draw(h); hd.pieslice((328, 212, 392, 288), 180, 360, fill=240); hd.ellipse((351, 200, 369, 218), fill=240); b.paste((190, 44, 32), mask=ImageChops.multiply(h, n)); b.save(p)
chalk(TMP + '/chalk.png')
S = bpy.context.scene
def clear():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
def mat(name, col=(.5, .5, .5), rough=.7, img=None, metal=0, bump=0, scale=1, tint=None, noise=0, sss=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if sss: b.inputs['Subsurface Weight'].default_value = sss
    if img:
        i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(img); u = t.nodes.new('ShaderNodeTexCoord'); g = t.nodes.new('ShaderNodeMapping'); g.inputs['Scale'].default_value = (scale, scale, scale); t.links.new(u.outputs['UV'], g.inputs[0]); t.links.new(g.outputs[0], i.inputs[0]); o = i.outputs[0]
        if tint: x = t.nodes.new('ShaderNodeMixRGB'); x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; x.inputs[2].default_value = (*tint, 1); t.links.new(o, x.inputs[1]); o = x.outputs[0]
        t.links.new(o, b.inputs['Base Color'])
    if noise or bump:
        n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = noise or 40; n.inputs['Detail'].default_value = 8; q = t.nodes.new('ShaderNodeBump'); q.inputs['Strength'].default_value = bump or .3; q.inputs['Distance'].default_value = .02; t.links.new(n.outputs[0], q.inputs['Height']); t.links.new(q.outputs[0], b.inputs['Normal'])
        if not img: r = t.nodes.new('ShaderNodeMixRGB'); r.inputs[1].default_value = (*[v * .55 for v in col], 1); r.inputs[2].default_value = (*[min(1, v * 1.35) for v in col], 1); t.links.new(n.outputs[0], r.inputs[0]); t.links.new(r.outputs[0], b.inputs['Base Color'])
    return m
def obj(verts, faces, m, uv=None, smooth=True):
    me = bpy.data.meshes.new('m'); me.from_pydata(verts, [], faces); o = bpy.data.objects.new('o', me); S.collection.objects.link(o); me.materials.append(m)
    if uv: l = me.uv_layers.new(); [setattr(l.data[i], 'uv', uv[v.vertex_index]) for i, v in enumerate(me.loops)]
    if smooth: [setattr(p, 'use_smooth', True) for p in me.polygons]
    return o
def grid(w, h, n, k, f, m, thick=0):
    V, U, F = [], [], []
    for j in range(k + 1):
        for i in range(n + 1): u, v = i / n, j / k; V.append(f(u, v)); U.append((u, v))
    for j in range(k):
        for i in range(n): a = j * (n + 1) + i; F.append((a, a + 1, a + n + 2, a + n + 1))
    o = obj(V, F, m, U)
    if thick: s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = thick
    return o
def lathe(pts, m, n=64): return grid(1, 1, n, len(pts) - 1, lambda u, v: (lambda p: (p[0] * math.cos(u * 6.2832), p[0] * math.sin(u * 6.2832), p[1]))(pts[round(v * (len(pts) - 1))]), m)
def tube(pts, r, m, cyc=False):
    c = bpy.data.curves.new('c', 'CURVE'); c.dimensions = '3D'; s = c.splines.new('NURBS'); s.points.add(len(pts) - 1); [setattr(s.points[i], 'co', (*p, 1)) for i, p in enumerate(pts)]; s.use_endpoint_u = not cyc; s.use_cyclic_u = cyc; s.order_u = 4; c.bevel_depth = r; c.bevel_resolution = 5; c.resolution_u = 10; o = bpy.data.objects.new('c', c); S.collection.objects.link(o); c.materials.append(m); return o
def stage(rock=True, sun=(-.6, -.5, .62), hx=0, warm=(1, .86, .68)):
    clear(); r = random.Random(7); from mathutils import noise as N
    if rock: grid(1, 1, 160, 160, lambda u, v: ((u - .5) * 4, (v - .5) * 4, N.fractal(Vector((u * 7, v * 7, 3)), 1, 2, 6) * .05 - .035 + abs(u - .5) * .0), mat('rock', img=A + '/rock.webp', scale=1.6, rough=.95, bump=.5, noise=60, tint=(.95, .92, .88)))
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = 4.2; l.angle = .03; l.color = warm; o = bpy.data.objects.new('sun', l); o.rotation_euler = Vector(sun).to_track_quat('Z', 'Y').to_euler(); S.collection.objects.link(o)
    w = bpy.data.worlds.new('w'); w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.42, .56, .8, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .55; S.world = w
def cam(p=(0, -1.25, .95), t=(0, 0, .06), f=62, fs=4):
    c = bpy.data.cameras.new('c'); c.lens = f; c.dof.use_dof = True; c.dof.focus_distance = (Vector(p) - Vector(t)).length; c.dof.aperture_fstop = fs; o = bpy.data.objects.new('c', c); o.location = p; o.rotation_euler = (Vector(p) - Vector(t)).to_track_quat('Z', 'Y').to_euler(); S.collection.objects.link(o); S.camera = o
def turn(o, x=0, y=0, z=0, p=(0, 0, 0)): o.rotation_euler = (x, y, z); o.location = p; return o
def shore0(): stage(); turn(grid(1, 1, 40, 30, lambda u, v: ((u - .5) * .62, (v - .5) * .44, .035 + .05 * (u - .5) ** 2 * 4 + .03 * math.sin(v * 5) * (1 - u) + .06 * max(0, u - .8) * 5 * v), mat('l', img=TMP + '/label.png', rough=.85), .003), z=.22); cam()
def shore1():
    stage(); r = random.Random(3); P = [r.uniform(-.02, .02) for _ in range(30)]
    turn(grid(1, 1, 60, 8, lambda u, v: ((u - .5) * .78 + (P[int(v * 8)] * 3 if u > .97 or u < .03 else 0), (v - .5) * (.17 - .13 * u ** 2), .06 + .03 * math.sin(u * 3)), mat('b', img=A + '/b_plank.webp', rough=.5, scale=.8, tint=(.6, 2.6, 4.6), bump=.4, noise=30), .045), z=-.35); turn(grid(1, 1, 30, 4, lambda u, v: ((u - .5) * .34, (v - .5) * .045 * (1.1 - u), .07), mat('r', img=A + '/b_plank.webp', scale=.6, tint=(3.6, 2.6, 1.7)), .03), z=-.36, p=(.2, -.2, 0)); cam((0, -1.35, 1.05))
def shore2():
    stage(); c = mat('cork', (.5, .3, .16), .9, noise=26, bump=.6); o = lathe([(0, -.2), (.13, -.2), (.17, -.17), (.19, 0), (.17, .17), (.13, .2), (.045, .2), (.045, .1), (0, .1)], c); turn(o, x=1.5, z=.7, p=(0, 0, .16)); k = mat('burn', (.03, .018, .01), 1)
    M = o.matrix_world
    bpy.context.view_layer.update(); f = [((-.06, -.055), (0, .085)), ((0, .085), (.06, -.055)), ((-.037, 0), (.037, 0))]
    for a, b in f: p = [Vector((a[0] + (b[0] - a[0]) * i / 5, a[1] + (b[1] - a[1]) * i / 5, .335)) for i in range(6)]; q = [(v.x * .9, v.y * .9 - .02, math.sqrt(max(0, .191 ** 2 - (v.x * .9) ** 2 * .2 - (v.y) ** 2 * 1.0)) + .162) for v in p]; tube(q, .008, k)
    tube([(.42, .3, .0), (.3, .2, .05), (.2, .1, .14), (.12, .08, .17), (0, 0, .16), (-.16, -.13, .15), (-.3, -.2, .04), (-.42, -.15, .02), (-.6, -.25, .02)], .012, mat('rope', (.6, .5, .32), .95, noise=90, bump=.9)); cam((0, -.75, 1.2), (0, 0, .1))
def shore3():
    stage(); m = mat('tin', (.62, .63, .62), .36, metal=.95, noise=14, bump=.12); o = lathe([(0, .012), (.15, .012), (.165, .02), (.17, .3), (.18, .315), (.186, .305), (.178, .29), (.174, .015), (.16, 0), (0, 0)], m); h = tube([(.17, 0, .25), (.25, 0, .27), (.3, 0, .2), (.28, 0, .1), (.17, 0, .06)], .014, m)
    e = bpy.data.objects.new('e', None); S.collection.objects.link(e); o.parent = h.parent = e; o.modifiers.new('d', 'SUBSURF').levels = 1; [setattr(v, 'co', v.co * (1 - .13 * math.exp(-((v.co.x + .1) ** 2 + (v.co.y + .15) ** 2 + (v.co.z - .17) ** 2) * 160))) for v in o.data.vertices]; turn(e, x=.12, y=-.07, z=-.45, p=(-.04, 0, .0)); cam((0, -1.3, .95), (.02, 0, .13))
def middle0():
    stage(); r = random.Random(5); m = mat('hair', (.86, .82, .74), .6)
    for i in range(420):
        a, s = r.uniform(-.8, .8), r.uniform(.5, 1); x, y = r.gauss(0, .06), r.gauss(0, .04); l = r.uniform(.12, .3) * s; b = r.uniform(-.5, .5); tube([(x - l * math.cos(a), y - l * math.sin(a), .02 + r.random() * .05), (x - l * .4 * math.cos(a), y - l * .4 * math.sin(a), .1 + r.random() * .1), (x + l * .4 * math.cos(a + b), y + l * .4 * math.sin(a + b), .09 + r.random() * .1), (x + l * math.cos(a + b * 2), y + l * math.sin(a + b * 2), .02 + r.random() * .09)], .0013, m)
    cam((0, -1, .7), (0, 0, .07))
def middle1():
    stage(); m = mat('twine', (.55, .38, .2), .95, noise=120, bump=1); K = [(math.sin(t) + 2 * math.sin(2 * t), math.cos(t) - 2 * math.cos(2 * t), -math.sin(3 * t)) for t in [i / 40 * 6.2832 for i in range(3, 39)]]; tube([(-.75, -.32, .03), (-.5, -.2, .035), (-.3, -.02, .05)] + [(x * .052, y * .052, z * .03 + .075) for x, y, z in K] + [(.3, .06, .05), (.5, .2, .035), (.8, .22, .03)], .021, m); cam((0, -.9, .85))
def middle2():
    stage(); y = mat('cheese', (.9, .72, .34), .55, noise=18, bump=.35, sss=.2); w = mat('rind', (.62, .4, .2), .8, noise=30, bump=.5); r = random.Random(9); B = [r.uniform(-.018, .018) for _ in range(80)]
    def f(u, v): a = .5 + u * 2.1; R = .42 - v * (.075 + .03 * abs(math.sin(u * 34)) + B[int(u * 60)]); return (R * math.cos(a), R * math.sin(a) - .3, .055)
    grid(1, 1, 60, 6, f, y, .1); turn(grid(1, 1, 60, 2, lambda u, v: ((.427) * math.cos(.5 + u * 2.1), (.427) * math.sin(.5 + u * 2.1) - .3, .004 + v * .102), w, .012)); cam((0, -1.1, .85), (0, .05, .05))
def middle3(): stage(False, (-.5, -.7, .7)); grid(1, 1, 90, 60, lambda u, v: ((u - .5) * 1.5, (v - .5), .0), mat('c', img=TMP + '/chalk.png', rough=1, bump=.5, noise=50)); cam((0, -.12, 1.75), (0, 0, 0), 60, 11)
def crown0():
    stage(sun=(-.7, -.2, .4)); m = mat('btn', img=A + '/b_plank.webp', scale=.35, tint=(2.9, 1.7, .95), rough=.42); o = lathe([(0, .05), (.17, .05), (.2, .075), (.235, .078), (.25, .06), (.245, .02), (.2, 0), (0, 0)], m); o.data.materials[0] = m; k = mat('hole', (.01, .008, .006), 1); t = mat('thread', (.25, .2, .3), .9)
    for v in o.data.uv_layers[0].data: pass
    for i, d in enumerate(o.data.uv_layers[0].data): p = o.data.vertices[o.data.loops[i].vertex_index].co; d.uv = (p.x * 2 + .5, p.y * 2 + .5)
    e = bpy.data.objects.new('e', None); S.collection.objects.link(e); o.parent = e
    for x, y in ((-.05, -.05), (.05, -.05), (-.05, .05), (.05, .05)): h = lathe([(0, .002), (.026, .002), (.03, 0)], k, 24); h.location = (x, y, .0505); h.parent = e
    q = tube([(-.05, -.05, .05), (-.02, -.02, .075), (.05, .05, .05)], .008, t); q.parent = e; q = tube([(.05, .05, .055), (.16, .12, .09), (.26, .22, .06), (.34, .2, .02), (.42, .27, -.02)], .006, t); q.parent = e; turn(e, x=.28, y=-.1, p=(0, 0, .06)); cam((0, -.9, .85))
def crown1():
    stage(sun=(-.7, -.4, .5)); g = (.12, .36, .16)
    m = bpy.data.materials.new('knit'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .95; u = t.nodes.new('ShaderNodeTexCoord'); w = t.nodes.new('ShaderNodeTexWave'); w.bands_direction = 'X'; w.inputs['Scale'].default_value = 13; w.inputs['Distortion'].default_value = 3.5; w.inputs['Detail Scale'].default_value = 7; t.links.new(u.outputs['Object'], w.inputs[0]); r = t.nodes.new('ShaderNodeMixRGB'); r.inputs[1].default_value = (.03, .12, .045, 1); r.inputs[2].default_value = (.17, .5, .22, 1); t.links.new(w.outputs[1], r.inputs[0]); t.links.new(r.outputs[0], b.inputs['Base Color']); q = t.nodes.new('ShaderNodeBump'); q.inputs['Strength'].default_value = .9; q.inputs['Distance'].default_value = .012; t.links.new(w.outputs[1], q.inputs['Height']); t.links.new(q.outputs[0], b.inputs['Normal'])
    c = bpy.data.metaballs.new('mb'); c.resolution = .012; c.render_resolution = .01; o = bpy.data.objects.new('mb', c); S.collection.objects.link(o); c.materials.append(m)
    for x, y, r0 in [(0, -.12, .15), (0, -.05, .155), (0, .03, .16), (0, .11, .155), (0, .18, .135), (0, .23, .1), (.13, -.02, .085), (.185, .03, .075), (.225, .08, .06)]: e = c.elements.new(); e.co = (x, y, .055); e.radius = r0; e.type = 'ELLIPSOID'; e.size_x = e.size_y = 1; e.size_z = .42
    f = grid(1, 1, 60, 10, lambda u, v: (.1 * math.cos(u * 6.2832) * (1.04 + .03 * math.sin(u * 150)), -.2 - v * .11, .055 + .043 * math.sin(u * 6.2832)), mat('cuff', (.62, .55, .4), .95, noise=80, bump=.8), .012); e = bpy.data.objects.new('e', None); S.collection.objects.link(e); o.parent = f.parent = e; turn(e, z=.45, p=(-.02, .02, .0)); cam((0, -.75, 1.0), (0, 0, .04))
def crown2():
    stage(); r = random.Random(1); y = mat('p', (.72, .1, .06), .4); w = mat('w', (.75, .52, .3), .8, noise=50, bump=.5); k = mat('k', (.03, .03, .035), .4); n = 6
    def body(u, v): a = u * 6.2832; c = 1 - .55 * max(0, .5 - v) * 2 * max(0, math.sin(v * 95 + u * 9)) * .5 if v < .3 else 1; R = .034 * (1 - .06 * math.cos(a * 6)) * c; return ((v - .5) * .62, R * math.cos(a), R * math.sin(a) + .06)
    e = bpy.data.objects.new('e', None); S.collection.objects.link(e); o = [grid(1, 1, 48, 90, body, y)]; o.append(grid(1, 1, 40, 30, lambda u, v: (-.31 - v * .1 + .012 * math.sin(u * 20), (.03 - .008 * v + .006 * math.sin(v * 26 + u * 11)) * math.cos(u * 6.2832), (.03 - .008 * v + .006 * math.sin(v * 21 + u * 14)) * math.sin(u * 6.2832) + .06), w)); o.append(grid(1, 1, 40, 10, lambda u, v: (.31 + v * .1, .033 * (1 - v * .8) * math.cos(u * 6.2832), .033 * (1 - v * .8) * math.sin(u * 6.2832) + .06), w)); o.append(grid(1, 1, 24, 4, lambda u, v: (.405 + v * .03, .0085 * (1 - v) * math.cos(u * 6.2832), .0085 * (1 - v) * math.sin(u * 6.2832) + .06), k))
    for q in o: q.parent = e
    turn(e, z=-.4); cam((0, -1.1, 1.0), (0, 0, .05))
def crown3():
    stage(sun=(-.7, -.4, .5)); m = mat('pp', img=TMP + '/count.png', rough=.85); i = mat('in', (.8, .7, .52), .9); m2 = mat('p2', img=TMP + '/label.png', rough=.85); L, H, B = .42, .21, .13
    e = bpy.data.objects.new('e', None); S.collection.objects.link(e); o = [obj([(-L, 0, H + .05), (0, -B, 0), (L, 0, H + .05), (0, -.02, H * .2)], [(0, 1, 2)], i, None, False), obj([(-L, 0, H + .05), (0, B, 0), (L, 0, H + .05)], [(0, 2, 1)], i, None, False), obj([(-.21, 0, .1), (0, .0, .43), (.21, 0, .1), (0, -.085, .06), (0, .085, .06)], [(0, 3, 1), (3, 2, 1), (0, 1, 4), (4, 1, 2)], i, None, False), obj([(-L, 0, H + .05), (0, -B - .004, .0), (L, 0, H + .05), (0, -B * .7, .13)], [(0, 1, 3), (1, 2, 3)], m, [(.0, 1.0), (.5, -.02), (1.0, 1.0), (.5, .98)], False), obj([(-L, 0, H + .05), (0, B, .0), (L, 0, H + .05), (0, B * .7, .13)], [(0, 3, 1), (1, 3, 2)], i, None, False)]
    for q in o: q.parent = e
    turn(e, z=.18, p=(0, 0, .02)); cam((0, -1.35, 1.0), (0, 0, .16))
S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'; S.cycles.samples = 40; S.cycles.use_denoising = True; S.render.resolution_x, S.render.resolution_y = 540, 360; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.render.image_settings.file_format = 'PNG'; S.render.threads_mode = 'FIXED'; S.render.threads = 2
for n in ONLY or ['%s%d' % (a, b) for a in ('shore', 'middle', 'crown') for b in range(4)]:
    try: globals()[n](); S.render.filepath = TMP + '/' + n + '.png'; bpy.ops.render.render(write_still=True); Image.open(TMP + '/' + n + '.png').convert('RGB').save(OUT + '/' + n + '.webp', quality=82); print('made', n)
    except Exception as e: import traceback; traceback.print_exc()
