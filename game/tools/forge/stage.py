"""Hero shot of a creature: posed, low camera, dramatic light. stage.py in.glb out.png size samples pose.json glow_hex [azimuth]"""
import sys, os, json, math, bpy
CLEAN = os.environ.get("LOOK", "clean") == "clean"  # clean: bright soft daylight that hides nothing. LOOK=night: the old dark studio
import numpy as np
from mathutils import Vector, Matrix
src, out, size, spp, pose, col = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), json.loads(sys.argv[5]), sys.argv[6]; az = float(sys.argv[7]) if len(sys.argv) > 7 else 32.; view = sys.argv[8] if len(sys.argv) > 8 else 'hero'
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src); sc = bpy.context.scene; arm = next(o for o in sc.objects if o.type == 'ARMATURE')
for o in list(sc.objects):
    if o.type == 'MESH' and o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
for n, (x, y, z) in pose.items():  # rotations in game axes: x pitch, y yaw, z roll
    b = arm.pose.bones.get(n)
    if b: p = b.head.copy(); R = Matrix.Rotation(z, 4, Vector((0, -1, 0))) @ Matrix.Rotation(y, 4, Vector((0, 0, 1))) @ Matrix.Rotation(x, 4, Vector((1, 0, 0))); b.matrix = Matrix.Translation(p) @ R @ Matrix.Translation(-p) @ b.matrix; bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get(); P = []
for o in sc.objects:
    if o.type == 'MESH': e = o.evaluated_get(dg); m = e.to_mesh(); a = np.empty(len(m.vertices) * 3); m.vertices.foreach_get('co', a); P.append((np.c_[a.reshape(-1, 3), np.ones(len(m.vertices))] @ np.array(e.matrix_world).T)[:, :3])
P = np.vstack(P); DZ = float(P[:, 2].min()) - (json.load(open(src + '.json')).get('lift', 0.) if os.path.exists(src + '.json') else 0.); P[:, 2] -= DZ; arm.location.z -= DZ; bpy.context.view_layer.update(); lo, hi = P.min(0), P.max(0); c = (lo + hi) / 2; h = hi[2]; F_ = P
if view == 'face':
    J = json.load(open(src + '.json')); hb = arm.pose.bones['head']; o_ = Vector((J['hc'][0], -J['hc'][2], J['hc'][1])); w_ = hb.matrix @ hb.bone.matrix_local.inverted() @ o_; d_ = hb.matrix.to_3x3() @ hb.bone.matrix_local.to_3x3().inverted() @ Vector((0, -.12 * J['H'], 0)); hw = np.array(w_ + d_) - np.array([0, 0, DZ]); F_ = P[np.linalg.norm(P - hw, axis=1) < J['H'] * .58]
lin = lambda s: tuple(((int(s[i:i + 2], 16) / 255) ** 2.2) for i in (1, 3, 5)); g = lin(col)
sc.render.threads_mode = 'FIXED'; sc.render.threads = 2; sc.render.engine = 'CYCLES'; sc.cycles.samples = spp; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 3; sc.render.resolution_x = sc.render.resolution_y = size; sc.view_settings.view_transform = 'Khronos PBR Neutral'
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.10, .13, .20, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .42
if CLEAN: w.node_tree.nodes['Background'].inputs[0].default_value = (.66, .76, .92, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .62
def area(loc, e, s, k): l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.size = s; l.color = k; o = bpy.data.objects.new('a', l); o.location = loc; o.rotation_euler = (Vector(c) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o)
r = max(hi - lo) / 3.
if CLEAN: area((3.2 * r, -4.6 * r, 5.0 * r), 520 * r * r, 3.2 * r, (1, .95, .87)); area((-4.8 * r, -2.5 * r, 2.0 * r), 120 * r * r, 5 * r, (.72, .84, 1)); area((-3 * r, 4 * r, 4.4 * r), 420 * r * r, 3.6 * r, (.92, .96, 1))
else: area((3.5 * r, -4.5 * r, 4.5 * r), 520 * r * r, 1.3 * r, (1, .93, .84)); area((-4.5 * r, -1.5 * r, 1.5 * r), 110 * r * r, 3 * r, (.5, .68, 1)); area((-3 * r, 4 * r, 4 * r), 1000 * r * r, 3.6 * r, (.8, .9, 1)); area((3.5 * r, 3.5 * r, 1.2 * r), 620 * r * r, 3.0 * r, tuple(.35 + .65 * k for k in g))
for m_ in bpy.data.materials:  # skin and horn reflect far less than metal or plastic
    if m_.use_nodes and not m_.name.startswith('eye'):
        for q_ in m_.node_tree.nodes:
            if q_.type == 'BSDF_PRINCIPLED': q_.inputs['Specular IOR Level'].default_value = .26
STUDIO = dict(fire='#a98f86 #2f262c', water='#5aa0b4 #0d2238', ice='#93b4cc #263a5c', earth='#b98d5e #38241f', magic='#8562ab #1b1036', sky='#93b9e0 #274579', fairy='#dba6c0 #553462', poison='#86a35f #1f172d', electric='#7780c0 #14153a', light='#dcbd8c #554050', leaf='#93b27d #1b382e', dark='#736fb2 #13132c').get(os.environ.get('ARENA', '')) if not os.environ.get('SCENE') else None
AR = os.environ.get('ARENA') if os.environ.get('SCENE') or STUDIO else None
def mat(n, f): m = bpy.data.materials.new(n); m.use_nodes = True; f(m.node_tree); return m
bpy.ops.mesh.primitive_plane_add(size=max(80, 16 * h)); o = bpy.context.object
ARN = dict(fire=dict(rock=(.020, .014, .017), glow=(.85, .10, .008), hot=(1., .40, .045), low=(.42, .060, .010), mid=(.085, .012, .018), top=(.010, .007, .018), key=(1, .86, .72), fill=(.42, .50, 1.), rim=(1., .42, .12)),
           water=dict(rock=(.030, .070, .085), glow=(.10, .75, .85), hot=(.60, 1., .95), low=(.16, .52, .62), mid=(.030, .16, .27), top=(.010, .035, .095), key=(1, .97, .90), fill=(.40, .75, 1.), rim=(.55, .95, 1.)),
           ice=dict(rock=(.13, .20, .30), glow=(.35, .80, 1.), hot=(.85, 1., 1.), low=(.36, .52, .68), mid=(.10, .20, .38), top=(.045, .085, .24), key=(1, .97, .92), fill=(.60, .78, 1.), rim=(.70, .92, 1.)),
           earth=dict(rock=(.16, .085, .045), glow=(1., .62, .18), hot=(1., .82, .40), low=(.80, .47, .22), mid=(.36, .17, .11), top=(.085, .060, .115), key=(1, .93, .80), fill=(.62, .72, 1.), rim=(1., .75, .42)),
           magic=dict(rock=(.050, .030, .090), glow=(.70, .25, 1.), hot=(1., .75, .30), low=(.52, .22, .60), mid=(.13, .055, .28), top=(.025, .015, .085), key=(1, .94, .92), fill=(.55, .50, 1.), rim=(.95, .60, 1.)),
           sky=dict(rock=(.17, .22, .30), glow=(.55, .80, 1.), hot=(1., .92, .62), low=(.68, .50, .42), mid=(.16, .34, .62), top=(.030, .10, .32), key=(1, .96, .88), fill=(.66, .82, 1.), rim=(1., .90, .70)),
           fairy=dict(rock=(.17, .09, .17), glow=(1., .50, .80), hot=(1., .85, .60), low=(.62, .33, .42), mid=(.26, .13, .34), top=(.060, .045, .20), key=(1, .96, .94), fill=(.80, .78, 1.), rim=(1., .75, .90)),
           poison=dict(rock=(.050, .045, .060), glow=(.45, 1., .10), hot=(.80, 1., .25), low=(.34, .46, .12), mid=(.13, .085, .20), top=(.030, .018, .070), key=(1, .96, .88), fill=(.62, .50, 1.), rim=(.72, 1., .35)),
           electric=dict(rock=(.030, .032, .070), glow=(.25, .55, 1.), hot=(1., .85, .25), low=(.30, .34, .75), mid=(.075, .070, .24), top=(.015, .015, .060), key=(1, .96, .88), fill=(.40, .50, 1.), rim=(1., .85, .35)),
           light=dict(rock=(.20, .14, .10), glow=(1., .75, .25), hot=(1., .85, .45), low=(.72, .42, .17), mid=(.34, .19, .25), top=(.075, .095, .25), key=(1, .95, .85), fill=(.70, .80, 1.), rim=(1., .82, .50)),
           leaf=dict(rock=(.055, .090, .035), glow=(.55, 1., .30), hot=(.90, 1., .50), low=(.46, .62, .32), mid=(.09, .21, .14), top=(.020, .065, .060), key=(1, .96, .84), fill=(.60, .85, 1.), rim=(1., .92, .55)),
           dark=dict(rock=(.022, .024, .060), glow=(.45, .28, 1.), hot=(.60, .90, 1.), low=(.26, .22, .62), mid=(.045, .045, .17), top=(.010, .010, .040), key=(.92, .95, 1), fill=(.45, .50, 1.), rim=(.55, .75, 1.)))
def arena(T):
    """A stage of its own for every element: cracked glowing ground, hexagonal rock pillars, a sky and drifting sparks."""
    rn = np.random.default_rng(5)
    def rock(t, cr):
        N, L = t.nodes, t.links; b = N['Principled BSDF']; b.inputs['Roughness'].default_value = .62; b.inputs['Specular IOR Level'].default_value = .30; g_ = N.new('ShaderNodeNewGeometry'); v = N.new('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = 1.5 / r if cr else 2.6 / r; nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.1 / r; n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 9. / r; n2.inputs['Detail'].default_value = 6.
        ad = N.new('ShaderNodeVectorMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = (.09 * r,) * 3; L.new(n2.outputs['Color'], ad.inputs[0]); L.new(g_.outputs['Position'], ad.inputs[2]); L.new(ad.outputs[0], v.inputs['Vector']); L.new(g_.outputs['Position'], nz.inputs['Vector']); L.new(g_.outputs['Position'], n2.inputs['Vector'])
        m1 = N.new('ShaderNodeMapRange'); m1.inputs[1].default_value = .012; m1.inputs[2].default_value = .055; m1.inputs[3].default_value = 1.; m1.inputs[4].default_value = 0.; L.new(v.outputs['Distance'], m1.inputs[0]); m2 = N.new('ShaderNodeMapRange'); m2.inputs[1].default_value = .44 if cr else .60; m2.inputs[2].default_value = .62 if cr else .72; L.new(nz.outputs['Fac'], m2.inputs[0]); mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L.new(m1.outputs[0], mu.inputs[0]); L.new(m2.outputs[0], mu.inputs[1]); k = N.new('ShaderNodeValToRGB'); k.color_ramp.elements[0].color = (0, 0, 0, 1); k.color_ramp.elements[1].color = (*T['hot'], 1); q_ = k.color_ramp.elements.new(.45); q_.color = (*T['glow'], 1); L.new(mu.outputs[0], k.inputs[0]); L.new(k.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1.05
        c2 = N.new('ShaderNodeValToRGB'); c2.color_ramp.elements[0].position = .3; c2.color_ramp.elements[1].position = .75; c2.color_ramp.elements[0].color = (*[x * .45 for x in T['rock']], 1); c2.color_ramp.elements[1].color = (*[x * 1.7 for x in T['rock']], 1); L.new(n2.outputs['Fac'], c2.inputs[0]); L.new(c2.outputs[0], b.inputs['Base Color']); bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .7; bp.inputs['Distance'].default_value = .06 * r; h1 = N.new('ShaderNodeMath'); h1.operation = 'MULTIPLY_ADD'; h1.inputs[1].default_value = .5; L.new(n2.outputs['Fac'], h1.inputs[0]); m3 = N.new('ShaderNodeMapRange'); m3.inputs[2].default_value = .08; L.new(v.outputs['Distance'], m3.inputs[0]); L.new(m3.outputs[0], h1.inputs[2]); L.new(h1.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
    if STUDIO: A = math.radians(az); f = np.array([math.sin(A), -math.cos(A), 0.]); sd = np.array([math.cos(A), math.sin(A), 0.]); base = np.array([c[0], c[1], 0.]); return lights(T, base, sd, f)
    R1, R2 = mat('ground', lambda t: rock(t, True)), mat('pillar', lambda t: rock(t, False)); o = bpy.context.object; o.data.materials.clear(); o.data.materials.append(R1); A = math.radians(az); f = np.array([math.sin(A), -math.cos(A), 0.]); sd = np.array([math.cos(A), math.sin(A), 0.]); base = np.array([c[0], c[1], 0.])
    for i in range(46):
        x = rn.uniform(-3.6, 3.6); y = rn.uniform(1.15, 2.9); near = max(0., 1.3 - abs(x)); ht = r * rn.uniform(.25, 1.5) * (.35 + .55 * abs(x) / 1.6) * (.55 if near else 1.); p_ = base + sd * x * r * 1.5 - f * y * r * 1.7; w_ = r * rn.uniform(.16, .34); bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=w_, radius2=w_ * rn.uniform(.80, .96), depth=ht * 2, location=(p_[0], p_[1], 0), rotation=(rn.uniform(-.09, .09), rn.uniform(-.09, .09), rn.uniform(0, 3))); q = bpy.context.object; q.data.materials.append(R2); m_ = q.modifiers.new('b', 'BEVEL'); m_.width = .02 * r; m_.segments = 2
    def spark(t): N, L = t.nodes, t.links; e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (*T['hot'], 1); e.inputs[1].default_value = 1.3; L.new(e.outputs[0], N['Material Output'].inputs[0])
    SM = mat('spark', spark); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1); s0 = bpy.context.object; s0.data.materials.append(SM); s0.location = (0, 0, -50)
    for i in range(130):
        q = bpy.data.objects.new('s', s0.data); p_ = base + sd * rn.uniform(-2.6, 2.6) * r + f * rn.uniform(-3., 1.3) * r; z_ = rn.uniform(.02, 1.) ** 1.3 * hi[2] * 1.25; q.location = (p_[0], p_[1], z_); k = r * rn.uniform(.0035, .011); q.scale = (k, k, k * rn.uniform(1, 2.6)); q.rotation_euler = (rn.uniform(-.6, .6), rn.uniform(-.6, .6), 0); q.visible_diffuse = False; q.visible_shadow = False; q.visible_glossy = False; sc.collection.objects.link(q)
    lights(T, base, sd, f)
def lights(T, base, sd, f):
    for l in [q for q in sc.objects if q.type == 'LIGHT']: bpy.data.objects.remove(l)
    w.node_tree.nodes['Background'].inputs[0].default_value = (*[.35 * a_ + .65 * b_ for a_, b_ in zip(T['mid'], T['fill'])], 1); w.node_tree.nodes['Background'].inputs[1].default_value = .30
    if STUDIO:  # natural daylight as in the game: warm sun, soft blue sky, only a hint of the element's colour behind
        w.node_tree.nodes['Background'].inputs[0].default_value = (.70, .80, .95, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .46; tn = lambda k, m: tuple(1 - m + m * q for q in k)
        P_ = lambda x, y, z: tuple(base + sd * x * r + f * y * r + np.array([0, 0, z * r])); area(P_(2.4, 4.2, 5.0), 400 * r * r, 1.7 * r, (1, .95, .86)); area(P_(-4.6, 2.2, 2.4), 105 * r * r, 5 * r, (.76, .87, 1)); area(P_(-2.4, -3.8, 4.4), 300 * r * r, 3.0 * r, tn(T['rim'], .35)); return
    P_ = lambda x, y, z: tuple(base + sd * x * r + f * y * r + np.array([0, 0, z * r])); area(P_(2.2, 4.4, 4.2), 330 * r * r, 2.0 * r, T['key']); area(P_(-4.6, 1.6, 2.0), 105 * r * r, 4 * r, T['fill']); area(P_(-2.6, -3.6, 3.6), 430 * r * r, 2.4 * r, T['rim']); area(P_(3.6, -3.4, 2.4), 330 * r * r, 2.2 * r, T['rim'])
def sky(t, T):
    N, L = t.nodes, t.links; e = N.new('ShaderNodeEmission'); q = N.new('ShaderNodeTexCoord'); s = N.new('ShaderNodeSeparateXYZ'); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 5.; nz.inputs['Detail'].default_value = 7.; mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1., 2.6, 1.); L.new(q.outputs['UV'], mp.inputs[0]); L.new(mp.outputs[0], nz.inputs['Vector']); L.new(q.outputs['UV'], s.inputs[0]); a = N.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = .17; L.new(nz.outputs['Fac'], a.inputs[0]); L.new(s.outputs['Y'], a.inputs[2]); k = N.new('ShaderNodeValToRGB'); E = k.color_ramp.elements; E[0].position = .50; E[0].color = (*T['low'], 1); E[1].position = .80; E[1].color = (*T['top'], 1); m = E.new(.62); m.color = (*T['mid'], 1); L.new(a.outputs[0], k.inputs[0]); L.new(k.outputs[0], e.inputs[0]); L.new(e.outputs[0], N['Material Output'].inputs[0])
def gf(t): b = t.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.10 + g[0] * .08, .13 + g[1] * .08, .19 + g[2] * .08, 1) if CLEAN else (.006, .007, .010, 1); b.inputs['Roughness'].default_value = .55; b.inputs['Specular IOR Level'].default_value = .06
o.data.materials.append(mat('g', gf)); arena(ARN[AR]) if AR else None; A = math.radians(az); d = Vector((math.sin(A), -math.cos(A), 0)); cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.lens = 50; Q = P - c; side = np.array([math.cos(A), math.sin(A), 0]); wd = np.abs(Q @ side).max(); D = max(wd, h * .54) / .36 * 1.05 + np.abs(Q @ np.array(d)).max() * .35; cam.location = Vector((c[0], c[1], 0)) + d * D + Vector((0, 0, h * .24)); cam.rotation_euler = (Vector((c[0], c[1], h * .50)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
def place(D, aim): cam.location = Vector((c[0], c[1], 0)) + d * D + Vector((aim[0], aim[1], h * (.58 if CLEAN else .14) if view != 'face' else aim[2] + (.05 if CLEAN else -.03))); cam.rotation_euler = (Vector(aim) + Vector((c[0], c[1], 0)) - cam.location).to_track_quat('-Z', 'Y').to_euler(); bpy.context.view_layer.update(); M = np.array(cam.matrix_world.inverted()); q = np.c_[F_, np.ones(len(F_))] @ M.T; return q[:, 0] / -q[:, 2], q[:, 1] / -q[:, 2]
aim = np.array([0., 0., h * .5]) if view != 'face' else hw - np.array([c[0], c[1], 0]); D = 2. if view == 'face' else max(2., 3 * h)  # never start inside a giant
for _ in range(14):  # walk the camera until the whole animal fills the frame, centred
    X_, Y_ = place(D, aim); mx, my = (X_.max() + X_.min()) / 2, (Y_.max() + Y_.min()) / 2; aim += (side * mx + np.array([0, 0, 1.]) * my) * D * .8; D *= max(X_.max() - X_.min(), Y_.max() - Y_.min()) / 2 / (.36 * .90) * .6 + .4
place(D, aim)
bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; o.scale = (D * 5, D * 5, 1); o.location = Vector((c[0], c[1], h * .5)) - d * (D * 1.4); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); o.visible_shadow = False; o.visible_diffuse = False; o.visible_glossy = False
def bf(t):
    N, L = t.nodes, t.links; e = N.new('ShaderNodeEmission'); q = N.new('ShaderNodeTexCoord'); m = N.new('ShaderNodeMapping'); m.inputs['Location'].default_value = (-.5, -.5, 0); s = N.new('ShaderNodeVectorMath'); s.operation = 'LENGTH'; k = N.new('ShaderNodeValToRGB'); k.color_ramp.elements[0].color = (.03 + g[0] * .20, .035 + g[1] * .20, .06 + g[2] * .20, 1); k.color_ramp.elements[1].position = .26; k.color_ramp.elements[1].color = (.004, .006, .012, 1)
    if CLEAN: k.color_ramp.elements[0].color = (.30 + g[0] * .22, .36 + g[1] * .22, .46 + g[2] * .22, 1); k.color_ramp.elements[1].color = (.05 + g[0] * .10, .07 + g[1] * .10, .11 + g[2] * .10, 1); k.color_ramp.elements[1].position = .42
    L.new(q.outputs['UV'], m.inputs[0]); L.new(m.outputs[0], s.inputs[0]); L.new(s.outputs['Value'], k.inputs[0]); L.new(k.outputs[0], e.inputs[0]); L.new(e.outputs[0], N['Material Output'].inputs[0])
o.data.materials.append(mat('b', (lambda t: sky(t, ARN[AR])) if AR else bf))
import os
if os.environ.get('WATER'):
    bpy.ops.mesh.primitive_plane_add(size=80); o = bpy.context.object; o.location.z = float(os.environ['WATER'])
    def wf(t):
        N, L = t.nodes, t.links; g_ = N.new('ShaderNodeBsdfGlossy'); g_.inputs['Roughness'].default_value = .06; g_.inputs['Color'].default_value = (.55, .85, .95, 1); tr = N.new('ShaderNodeBsdfTransparent'); tr.inputs['Color'].default_value = (.10, .42, .55, 1); m = N.new('ShaderNodeMixShader'); f = N.new('ShaderNodeFresnel'); f.inputs['IOR'].default_value = 1.6; n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.6; n.inputs['Detail'].default_value = 4; b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .35; b.inputs['Distance'].default_value = .25; q = N.new('ShaderNodeTexCoord'); L.new(q.outputs['Object'], n.inputs['Vector']); L.new(n.outputs[0], b.inputs['Height']); L.new(b.outputs[0], g_.inputs['Normal']); L.new(b.outputs[0], f.inputs['Normal']); L.new(f.outputs[0], m.inputs[0]); L.new(tr.outputs[0], m.inputs[1]); L.new(g_.outputs[0], m.inputs[2]); L.new(m.outputs[0], N['Material Output'].inputs[0])
    o.data.materials.append(mat('w', wf))
if STUDIO:
    o.hide_render = True; fl = next(q for q in sc.objects if q.type == 'MESH' and q.name.startswith('Plane')); fl.is_shadow_catcher = True; sc.render.film_transparent = True; sc.render.image_settings.color_mode = 'RGBA'
import wonder_stage; w_ = wonder_stage.words(src)  # magic marks (wonder.py): windows, dissolving ends. Models without marks: nothing happens
if w_: wonder_stage.dress(sc, arm, cam, src, w_)
sc.render.filepath = out; bpy.ops.render.render(write_still=True)
from PIL import Image, ImageFilter
im = Image.open(out)
if STUDIO:
    k_ = np.asarray(im.convert('RGBA'), float) / 255; e_, u_ = [np.array([int(q[i:i + 2], 16) / 255 for i in (1, 3, 5)]) for q in STUDIO.split()]; yy, xx = np.mgrid[0:size, 0:size] / size; q_ = np.clip(np.hypot((xx - .5) * 1.05, (yy - .46)) / .74, 0, 1); q_ = q_ * q_ * (3 - 2 * q_); u_ = u_ + (e_ - u_) * .38; e_ = e_ + (1 - e_) * .10; e_ = e_ + (e_.mean() - e_) * .22; u_ = u_ + (u_.mean() - u_) * .22; bg = e_ + (u_ - e_) * q_[..., None]; bg = bg + np.random.default_rng(1).uniform(-.004, .004, (size, size, 1)); al = k_[..., 3:]; im = Image.fromarray((np.clip(k_[..., :3] * al + bg * (1 - al), 0, 1) * 255).astype(np.uint8))
im = im.convert('RGB'); a = np.asarray(im, float) / 255; m = np.clip((a.max(2) - .70) / .30, 0, 1) * np.clip((a.max(2) - a.min(2)) * 1.6, 0, 1); gl = Image.fromarray((a * m[..., None] * 255).astype(np.uint8)); o = a.copy()
for r_, k in ((size / 200, .4), (size / 60, .36), (size / 20, .30)): o = 1 - (1 - o) * (1 - np.asarray(gl.filter(ImageFilter.GaussianBlur(r_)), float) / 255 * k)
Image.fromarray((o * 255).astype(np.uint8)).save(out)
