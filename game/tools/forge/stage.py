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
P = np.vstack(P); lo, hi = P.min(0), P.max(0); c = (lo + hi) / 2; h = hi[2]; F_ = P
if view == 'face':
    J = json.load(open(src + '.json')); hb = arm.pose.bones['head']; o_ = Vector((J['hc'][0], -J['hc'][2], J['hc'][1])); w_ = hb.matrix @ hb.bone.matrix_local.inverted() @ o_; d_ = hb.matrix.to_3x3() @ hb.bone.matrix_local.to_3x3().inverted() @ Vector((0, -.12 * J['H'], 0)); hw = np.array(w_ + d_); F_ = P[np.linalg.norm(P - hw, axis=1) < J['H'] * .58]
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
def mat(n, f): m = bpy.data.materials.new(n); m.use_nodes = True; f(m.node_tree); return m
bpy.ops.mesh.primitive_plane_add(size=80); o = bpy.context.object
def gf(t): b = t.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.30 + g[0] * .10, .36 + g[1] * .10, .46 + g[2] * .10, 1) if CLEAN else (.006, .007, .010, 1); b.inputs['Roughness'].default_value = .55; b.inputs['Specular IOR Level'].default_value = .06
o.data.materials.append(mat('g', gf)); A = math.radians(az); d = Vector((math.sin(A), -math.cos(A), 0)); cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.lens = 50; Q = P - c; side = np.array([math.cos(A), math.sin(A), 0]); wd = np.abs(Q @ side).max(); D = max(wd, h * .54) / .36 * 1.05 + np.abs(Q @ np.array(d)).max() * .35; cam.location = Vector((c[0], c[1], 0)) + d * D + Vector((0, 0, h * .24)); cam.rotation_euler = (Vector((c[0], c[1], h * .50)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
def place(D, aim): cam.location = Vector((c[0], c[1], 0)) + d * D + Vector((aim[0], aim[1], h * (.58 if CLEAN else .14) if view != 'face' else aim[2] + (.05 if CLEAN else -.03))); cam.rotation_euler = (Vector(aim) + Vector((c[0], c[1], 0)) - cam.location).to_track_quat('-Z', 'Y').to_euler(); bpy.context.view_layer.update(); M = np.array(cam.matrix_world.inverted()); q = np.c_[F_, np.ones(len(F_))] @ M.T; return q[:, 0] / -q[:, 2], q[:, 1] / -q[:, 2]
aim = np.array([0., 0., h * .5]) if view != 'face' else hw - np.array([c[0], c[1], 0]); D = 2.
for _ in range(14):  # walk the camera until the whole animal fills the frame, centred
    X_, Y_ = place(D, aim); mx, my = (X_.max() + X_.min()) / 2, (Y_.max() + Y_.min()) / 2; aim += (side * mx + np.array([0, 0, 1.]) * my) * D * .8; D *= max(X_.max() - X_.min(), Y_.max() - Y_.min()) / 2 / (.36 * .90) * .6 + .4
place(D, aim)
bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; o.scale = (D * 5, D * 5, 1); o.location = Vector((c[0], c[1], h * .5)) - d * (D * 1.4); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); o.visible_shadow = False; o.visible_diffuse = False; o.visible_glossy = False
def bf(t):
    N, L = t.nodes, t.links; e = N.new('ShaderNodeEmission'); q = N.new('ShaderNodeTexCoord'); m = N.new('ShaderNodeMapping'); m.inputs['Location'].default_value = (-.5, -.5, 0); s = N.new('ShaderNodeVectorMath'); s.operation = 'LENGTH'; k = N.new('ShaderNodeValToRGB'); k.color_ramp.elements[0].color = (.03 + g[0] * .20, .035 + g[1] * .20, .06 + g[2] * .20, 1); k.color_ramp.elements[1].position = .26; k.color_ramp.elements[1].color = (.004, .006, .012, 1)
    if CLEAN: k.color_ramp.elements[0].color = (.62 + g[0] * .2, .70 + g[1] * .2, .80 + g[2] * .2, 1); k.color_ramp.elements[1].color = (.22 + g[0] * .16, .28 + g[1] * .16, .38 + g[2] * .16, 1); k.color_ramp.elements[1].position = .42
    L.new(q.outputs['UV'], m.inputs[0]); L.new(m.outputs[0], s.inputs[0]); L.new(s.outputs['Value'], k.inputs[0]); L.new(k.outputs[0], e.inputs[0]); L.new(e.outputs[0], N['Material Output'].inputs[0])
o.data.materials.append(mat('b', bf))
import os
if os.environ.get('WATER'):
    bpy.ops.mesh.primitive_plane_add(size=80); o = bpy.context.object; o.location.z = float(os.environ['WATER'])
    def wf(t):
        N, L = t.nodes, t.links; g_ = N.new('ShaderNodeBsdfGlossy'); g_.inputs['Roughness'].default_value = .06; g_.inputs['Color'].default_value = (.55, .85, .95, 1); tr = N.new('ShaderNodeBsdfTransparent'); tr.inputs['Color'].default_value = (.10, .42, .55, 1); m = N.new('ShaderNodeMixShader'); f = N.new('ShaderNodeFresnel'); f.inputs['IOR'].default_value = 1.6; n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.6; n.inputs['Detail'].default_value = 4; b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .35; b.inputs['Distance'].default_value = .25; q = N.new('ShaderNodeTexCoord'); L.new(q.outputs['Object'], n.inputs['Vector']); L.new(n.outputs[0], b.inputs['Height']); L.new(b.outputs[0], g_.inputs['Normal']); L.new(b.outputs[0], f.inputs['Normal']); L.new(f.outputs[0], m.inputs[0]); L.new(tr.outputs[0], m.inputs[1]); L.new(g_.outputs[0], m.inputs[2]); L.new(m.outputs[0], N['Material Output'].inputs[0])
    o.data.materials.append(mat('w', wf))
sc.render.filepath = out; bpy.ops.render.render(write_still=True)
from PIL import Image, ImageFilter
im = Image.open(out).convert('RGB'); a = np.asarray(im, float) / 255; m = np.clip((a.max(2) - .70) / .30, 0, 1) * np.clip((a.max(2) - a.min(2)) * 1.6, 0, 1); gl = Image.fromarray((a * m[..., None] * 255).astype(np.uint8)); o = a.copy()
for r_, k in ((size / 200, .4), (size / 60, .36), (size / 20, .30)): o = 1 - (1 - o) * (1 - np.asarray(gl.filter(ImageFilter.GaussianBlur(r_)), float) / 255 * k)
Image.fromarray((o * 255).astype(np.uint8)).save(out)
