"""The magic of a marked creature in the studio picture. stage.py calls dress() only for models that carry marks (see wonder.py). The skies are the very text the game uses (js/combat/fx/wonder_sky.js)."""
import re, os, json, struct, math, tempfile
import bpy, numpy as np
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__)); JS = os.path.join(HERE, '..', '..', 'js', 'combat', 'fx', 'wonder_sky.js')
def words(src):
    b = open(src, 'rb').read(); g = json.loads(b[20:20 + struct.unpack('<I', b[12:16])[0]]); return next((q['extras']['wonder'] for q in g['nodes'] if 'wonder' in q.get('extras', {})), None)
def lib(sky):
    t = open(JS).read(); L = re.search(r'SKYLIB = `(.*?)`;', t, re.S).group(1); F = re.search(r"const F = '(.*?)';", t).group(1); S = re.search(r'^  %s: `(.*?)`,?$' % sky, t, re.M | re.S).group(1).replace('${F}', F) if sky else ''
    return '#include "stdosl.h"\n#define vec3 color\n#define WK 1.\nfloat wat(float y,float x){ return atan2(y,x); }\n' + L + S
hexc = lambda h: (lambda c: tuple(np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)))(np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) / 255)
F_, V_, C_ = 'NodeSocketFloat', 'NodeSocketVector', 'NodeSocketColor'
SOCKETS = ([('H', V_), ('right', V_), ('up', V_), *[(q, F_) for q in ('span', 'size', 'ex', 'ey', 't', 'bits')], ('A', C_), ('B', C_), ('C', C_), ('W', F_), ('E', F_)], [('sky', C_), ('cover', F_), ('alpha', F_), ('burn', F_)])
def build(code):
    import _cycles, hashlib; f = tempfile.NamedTemporaryFile('w', suffix='.osl', delete=False); f.write(code); f.close(); o = f.name[:-4] + '.oso'
    if not _cycles.osl_compile(f.name, o): raise RuntimeError('wonder: the sky text does not compile as OSL')
    b = open(o).read(); os.remove(f.name); os.remove(o); return b, hashlib.md5(b.encode(), usedforsecurity=False).hexdigest()
def dress(sc, arm, cam, src, w, time=3.):
    bpy.context.view_layer.update(); sc.cycles.device = 'CPU'; sc.cycles.shading_system = True; M = arm.matrix_world; ch, *o = w['heart']; b = arm.pose.bones[ch]; rest = arm.data.bones[ch]
    place = lambda n, x, y, z: M @ (arm.pose.bones[n].matrix @ arm.data.bones[n].matrix_local.inverted() @ (arm.data.bones[n].head_local + Vector((x, -z, y))))
    H = place(ch, *o); R = cam.matrix_world.to_3x3(); right, up = R @ Vector((1, 0, 0)), R @ Vector((0, 1, 0)); e = cam.location - H; ex, ey = math.atan2(e.x, -e.y), math.atan2(e.z, math.hypot(e.x, e.y)); s = w['size']; A, B, C = [hexc(q) for q in w['colors']]
    code = lib(w['sky']) + ('''
shader wonder(point H=point(0),vector right=vector(1,0,0),vector up=vector(0,0,1),float span=1,float size=1,float ex=0,float ey=0,float t=0,float bits=0,color A=0,color B=0,color C=0,float W=0,float E=0,output color sky=0,output float cover=0,output float alpha=1,output float burn=0){
  vector d=(P-H)/span; float f=1.-abs(dot(N,I)); float fx=dot(N,right); float fy=dot(N,up); cover=wcover(W);
  if(cover>0.) sky=wpane(SKY,W,pow(max(0.,f),2.),C);
  if(backfacing()&&E>.002){ cover=1.; sky=mix(B,C,.35+.5*E)*(.75+.35*f); }
  if(E>.002){ vector q=(P-H)/size*11.; alpha=wend(q[0],q[2],q[1],E,t*.4,bits); burn=E*ss(1.,.35,alpha)*(1.-bits)*.5+bits*E*ss(1.,.2,wend(q[0],q[2],q[1],min(1.,E+.07),t*.4,1.)); }
}''').replace('SKY', 'wsky(dot(d,right)+fx*.07,dot(d,up)+fy*.07,ex,ey,t,A,B,C)' if w['sky'] else 'color(0)')
    prog = build(code); bits = 0. if w['into'] in ('mist', 'smoke', 'light', None) else 1.
    for m in {s_.material for q in sc.objects if q.type == 'MESH' and q.find_armature() == arm for s_ in q.material_slots if s_.material and not s_.material.name.startswith('eye')}:
        N, L = m.node_tree.nodes, m.node_tree.links; out = next(q for q in N if q.type == 'OUTPUT_MATERIAL' and q.is_active_output); body = out.inputs['Surface'].links[0].from_socket; p = next(q for q in N if q.type == 'BSDF_PRINCIPLED')
        k = N.new('ShaderNodeScript'); k.bytecode, k.bytecode_hash = prog
        for n, ty in SOCKETS[0]: k.inputs.new(ty, n)
        for n, ty in SOCKETS[1]: k.outputs.new(ty, n)
        for n, v in dict(H=H, right=right, up=up, span=w['span'], size=s, ex=ex, ey=ey, t=time, bits=bits, A=(*A, 1), B=(*B, 1), C=(*C, 1)).items(): k.inputs[n].default_value = v
        z = next((q for q in N if q.type == 'SEPARATE_COLOR' and any(l.to_node == p and l.to_socket.name == 'Roughness' for l in q.outputs['Green'].links)), None)
        if z and w['sky']: L.new(z.outputs['Blue'], k.inputs['W'])
        a = N.new('ShaderNodeAttribute'); a.attribute_name = '_WONDER'; x = N.new('ShaderNodeSeparateXYZ'); L.new(a.outputs['Vector'], x.inputs[0]); L.new(x.outputs[0], k.inputs['E']); em = N.new('ShaderNodeEmission'); L.new(k.outputs['sky'], em.inputs[0]); mx = N.new('ShaderNodeMixShader'); L.new(k.outputs['cover'], mx.inputs[0]); L.new(body, mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); last = mx
        if w['ends']:
            g = N.new('ShaderNodeEmission'); g.inputs[0].default_value = (*[.35 * q + .65 * r for q, r in zip(B, C)], 1); L.new(k.outputs['burn'], g.inputs[1]); ad = N.new('ShaderNodeAddShader'); L.new(last.outputs[0], ad.inputs[0]); L.new(g.outputs[0], ad.inputs[1]); tr = N.new('ShaderNodeBsdfTransparent'); m2 = N.new('ShaderNodeMixShader'); L.new(k.outputs['alpha'], m2.inputs[0]); L.new(tr.outputs[0], m2.inputs[1]); L.new(ad.outputs[0], m2.inputs[2]); last = m2
        L.new(last.outputs[0], out.inputs['Surface'])
    sc.cycles.transparent_max_bounces = 128
