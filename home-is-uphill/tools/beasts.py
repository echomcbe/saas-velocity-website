# Builds the wolf, bear, fox, squirrel and goat from nothing: soft shapes along a skeleton, painted fur, and walking, running and resting movements worked out from where the feet go.
# Run with Blender's Python (numpy, scipy and scikit-image too): python beasts.py <output folder> <name> [see]
import bpy, sys, os, math, numpy as np
from mathutils import Matrix, Vector, Quaternion
from skimage.measure import marching_cubes
OUT, WHO = sys.argv[1], sys.argv[2]; SEE = len(sys.argv) > 3; r = np.array; rng = np.random.default_rng(3)
# joints: [forward, up]; r: how thick there; y: how far to the side; sq: how narrow the body is (1 = round)
WOLF = dict(tall=.8, sq=.74, vox=.0125, tris=3000,
  spine=dict(pelvis=(-.44, .70, .125), loin=(-.18, .70, .132), chest=(.12, .655, .178), withers=(.30, .70, .150), neck=(.47, .825, .122), head=(.60, .93, .108), brow=(.69, .905, .076), nose=(.885, .848, .031)),
  tail=[(-.52, .69, .045), (-.63, .57, .062), (-.70, .43, .062), (-.735, .29, .018)],
  fore=[(.24, .69, .085), (.335, .52, .075), (.215, .41, .052), (.235, .20, .030), (.25, .055, .030), (.315, .03, .026)], fy=.085,
  hind=[(-.40, .64, .115), (-.245, .43, .072), (-.485, .235, .036), (-.455, .05, .030), (-.385, .028, .026)], hy=.082,
  ears=(.60, 1.015, .056, .047, .098, .28), eye=(.712, .93, .052, .0125), col='wolf', jaw=((.665, .878), (.90, .826), .0065, .018), fur=dict(body=.95, neck=1.2, tail=1.7, leg=.17, head=.25), gait=dict(reach=.30, lift=.13, hz=2.6, walk=.17))
def make(base, k=1, **o): # a smaller or changed version of another animal
    s = lambda t: tuple(v * k for v in t); d = dict(base); d.update(tall=base['tall'] * k, vox=base['vox'] * k, spine={n: s(v) for n, v in base['spine'].items()}, tail=[s(v) for v in base['tail']], fore=[s(v) for v in base['fore']], hind=[s(v) for v in base['hind']], fy=base['fy'] * k, hy=base['hy'] * k, ears=tuple(v * k for v in base['ears'][:5]) + base['ears'][5:], eye=s(base['eye']), gait={**base['gait'], 'reach': base['gait']['reach'] * k, 'lift': base['gait']['lift'] * k, 'walk': base['gait']['walk'] * k}); d.pop('jaw', 0); d.update(o); return d
FOX = make(WOLF, .5, col='fox', tris=2600, vox=.0065,
  spine=dict(pelvis=(-.215, .335, .058), loin=(-.09, .345, .054), chest=(.06, .325, .073), withers=(.145, .345, .064), neck=(.225, .40, .048), head=(.285, .452, .052), brow=(.335, .438, .034), nose=(.432, .405, .0125)),
  tail=[(-.25, .33, .026), (-.335, .285, .058), (-.44, .225, .068), (-.545, .175, .016)], ears=(.283, .495, .031, .032, .078, .32), eye=(.345, .45, .0245, .0072), fur=dict(body=.62, neck=.7, tail=1.15, leg=.2, head=.2))
FOX['fore'] = [(a, b, c * .82) for a, b, c in FOX['fore']]; FOX['hind'] = [(a, b, c * .82) for a, b, c in FOX['hind']]
BEAR = dict(tall=1.2, sq=.86, vox=.0145, tris=5600,
  spine=dict(pelvis=(-.64, .92, .325), loin=(-.22, .945, .325), chest=(.24, .90, .365), withers=(.48, 1.05, .335), neck=(.76, .99, .25), head=(.98, 1.01, .195), brow=(1.09, .995, .142), nose=(1.375, .875, .062)), stop=(1.175, .945, .096), jaw=((1.07, .90), (1.36, .835), .010, .034),
  tail=[(-.90, .98, .07), (-.96, .94, .06), (-.99, .90, .05), (-1.0, .87, .03)],
  fore=[(.40, .88, .22), (.53, .68, .185), (.38, .50, .145), (.41, .20, .105), (.43, .085, .10), (.57, .06, .072)], fy=.215,
  hind=[(-.58, .82, .26), (-.33, .52, .185), (-.62, .24, .115), (-.56, .08, .095), (-.36, .055, .075)], hy=.20,
  ears=(.94, 1.205, .15, .075, .1, .1), eye=(1.168, 1.028, .075, .0185), col='bear', fur=dict(body=1.55, neck=1.7, tail=1, leg=.95, head=.26), gait=dict(reach=.42, lift=.17, hz=1.9, walk=.24))
GOAT = dict(tall=.78, sq=.8, vox=.0125, tris=3000,
  spine=dict(pelvis=(-.38, .70, .15), loin=(-.12, .67, .185), chest=(.14, .655, .185), withers=(.30, .74, .125), neck=(.42, .90, .085), head=(.50, 1.03, .078), brow=(.58, 1.0, .06), nose=(.735, .885, .038)),
  tail=[(-.50, .78, .03), (-.55, .82, .034), (-.59, .85, .03), (-.62, .86, .012)],
  fore=[(.24, .66, .09), (.30, .52, .068), (.215, .41, .046), (.225, .21, .027), (.225, .055, .024), (.255, .022, .026)], fy=.09,
  hind=[(-.36, .62, .115), (-.235, .43, .068), (-.415, .25, .032), (-.385, .055, .024), (-.35, .022, .026)], hy=.09,
  ears=(.475, 1.055, .075, .035, .11, .25), eye=(.59, 1.02, .053, .013), col='goat', fur=dict(body=2.4, neck=2, tail=1, leg=.5, head=.4), gait=dict(reach=.26, lift=.13, hz=2.6, walk=.16), horns=True)
SQUIRREL = dict(tall=.15, sq=.86, vox=.0032, tris=2200,
  spine=dict(pelvis=(-.052, .052, .038), loin=(-.028, .075, .037), chest=(.012, .092, .031), withers=(.030, .105, .026), neck=(.046, .121, .022), head=(.060, .134, .0215), brow=(.072, .131, .0155), nose=(.090, .122, .0055)),
  tail=[(-.080, .035, .014), (-.118, .068, .027), (-.112, .135, .032), (-.150, .182, .018)],
  fore=[(.020, .090, .019), (.036, .072, .014), (.022, .054, .0095), (.037, .028, .0062), (.042, .010, .0055), (.053, .005, .0045)], fy=.017,
  hind=[(-.046, .054, .032), (-.012, .036, .021), (-.050, .015, .0085), (-.034, .007, .0065), (-.006, .005, .0055)], hy=.022,
  ears=(.055, .152, .0115, .0085, .023, .2), eye=(.0745, .137, .0128, .0036), col='squirrel', fur=dict(body=.16, neck=.16, tail=.5, leg=.07, head=.07), gait=dict(reach=.055, lift=.03, hz=3.6, walk=.03))
S = dict(wolf=WOLF, fox=FOX, bear=BEAR, goat=GOAT, squirrel=SQUIRREL)[WHO]; K = S['tall'] / .8
sp = S['spine']; SN = ['pelvis', 'loin', 'chest', 'withers', 'neck', 'head', 'brow', 'nose']
# ---------- skeleton: name -> (parent, from, to, side)
B = {}; P2 = lambda t: r(t[:2], float)
B['Root'] = (None, P2(sp['pelvis']), P2(sp['loin']), 0); B['Loin'] = ('Root', P2(sp['loin']), P2(sp['chest']), 0); B['Chest'] = ('Loin', P2(sp['chest']), P2(sp['withers']), 0); B['Neck1'] = ('Chest', P2(sp['withers']), P2(sp['neck']), 0); B['Neck2'] = ('Neck1', P2(sp['neck']), P2(sp['head']), 0); B['Head'] = ('Neck2', P2(sp['head']), P2(sp['nose']), 0)
if S.get('jaw'): B['Jaw'] = ('Head', r(S['jaw'][0], float), r(S['jaw'][1], float), 0)
for i in range(3): B['Tail%d' % i] = ('Root' if i == 0 else 'Tail%d' % (i - 1), P2(S['tail'][i]), P2(S['tail'][i + 1]), 0)
for s, n in ((1, 'L'), (-1, 'R')):
    for i, k in enumerate(['Scap', 'Arm', 'Fore', 'Hand', 'Toe']): B[k + n] = ('Chest' if i == 0 else ['Scap', 'Arm', 'Fore', 'Hand'][i - 1] + n, P2(S['fore'][i]), P2(S['fore'][i + 1]), s * S['fy'])
    for i, k in enumerate(['Thigh', 'Shin', 'Foot', 'FToe']): B[k + n] = ('Root' if i == 0 else ['Thigh', 'Shin', 'Foot'][i - 1] + n, P2(S['hind'][i]), P2(S['hind'][i + 1]), s * S['hy'])
NAMES = list(B)
# ---------- the shape
prims = [] # bone, a(3), b(3), ra, rb, squash, softness
def P3(t, y=0): return r([t[0], y, t[1]], float)
for i, b in enumerate(['Root', 'Loin', 'Chest', 'Neck1', 'Neck2', 'Head', 'Head']): a, c = sp[SN[i]], sp[SN[i + 1]]; prims.append((b, P3(a), P3(c), a[2], c[2], S['sq'] if i < 4 else .84 if i < 6 else .8, 1))
if S.get('stop'): q = prims.pop(); s_ = S['stop']; prims.append(('Head', q[1], P3(s_), q[3], s_[2], .82, .8)); prims.append(('Head', P3(s_), q[2], s_[2], q[4], .82, .6))
JB = 'Jaw' if S.get('jaw') else 'Head'; j = sp['brow']; n = sp['nose']; prims.append((JB, P3((j[0], j[1] - j[2] * .55)), P3((n[0] - n[2] * .6, n[1] - n[2] * .55)), j[2] * .6, n[2] * .75, .8, .5)) # jaw
for i in range(3): a, c = S['tail'][i], S['tail'][i + 1]; prims.append(('Tail%d' % i, P3(a), P3(c), a[2], c[2], 1, .6))
for s, nm in ((1, 'L'), (-1, 'R')):
    for i, k in enumerate(['Scap', 'Arm', 'Fore', 'Hand', 'Toe']): a, c = S['fore'][i], S['fore'][i + 1]; prims.append((k + nm, P3(a, s * S['fy'] * (.72 if i == 0 else 1)), P3(c, s * S['fy']), a[2], c[2], .72 if i < 1 else 1, .9 if i < 2 else .35))
    for i, k in enumerate(['Thigh', 'Shin', 'Foot', 'FToe']): a, c = S['hind'][i], S['hind'][i + 1]; prims.append((k + nm, P3(a, s * S['hy'] * (.72 if i == 0 else 1)), P3(c, s * S['hy']), a[2], c[2], .74 if i < 1 else 1, .9 if i < 2 else .35))
def dist(p, q):
    b, a, c, ra, rb, sq, _ = q; x = p - a; x = np.stack([x[..., 0], x[..., 1] / sq, x[..., 2]], -1); d = c - a; d = r([d[0], d[1] / sq, d[2]]); h = np.clip((x @ d) / (d @ d), 0, 1); return np.linalg.norm(x - h[..., None] * d, axis=-1) - (ra + (rb - ra) * h)
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h)
lo = np.min([np.minimum(q[1], q[2]) - max(q[3], q[4]) for q in prims], 0) - 3 * S['vox']; hi = np.max([np.maximum(q[1], q[2]) + max(q[3], q[4]) for q in prims], 0) + 3 * S['vox']; N = np.ceil((hi - lo) / S['vox']).astype(int)
G = np.stack(np.meshgrid(*[lo[i] + np.arange(N[i]) * S['vox'] for i in range(3)], indexing='ij'), -1); F = None
for q in prims: d = dist(G, q); F = d if F is None else smin(F, d, .055 * K * q[6] * (1.5 if WHO == 'bear' else 1))
def slit(p): # the line of the mouth: how far along it, how far above it
    a, c = r(S['jaw'][0], float), r(S['jaw'][1], float); d = (c - a) / np.linalg.norm(c - a); x = np.stack([p[..., 0] - a[0], p[..., 2] - a[1]], -1); return (x @ d) / np.linalg.norm(c - a), x @ r([-d[1], d[0]])
if S.get('jaw'): u_, v_ = slit(G); F = np.maximum(F, -np.maximum(np.abs(v_) - S['jaw'][2], (.22 - u_) * .2))
V, T, _, _ = marching_cubes(F, 0, spacing=(S['vox'],) * 3); V = V + lo; T = T if np.einsum('ij,ij->', np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]), V[T].mean(1) - V.mean(0)) > 0 else T[:, ::-1]
to = lambda p: Vector((p[1], -p[0], p[2])) # forward, left, up -> Blender
bpy.ops.wm.read_factory_settings(use_empty=True); SC = bpy.context.scene
me = bpy.data.meshes.new('body'); me.from_pydata([to(v) for v in V], [], T.tolist()); ob = bpy.data.objects.new('body', me); SC.collection.objects.link(ob); bpy.context.view_layer.objects.active = ob; ob.select_set(True)
m = ob.modifiers.new('s', 'SMOOTH'); m.factor = .5; m.iterations = 3; m = ob.modifiers.new('d', 'DECIMATE'); m.ratio = min(1, S['tris'] / len(T)); m.use_symmetry = True; m.symmetry_axis = 'X'
for m in list(ob.modifiers): bpy.ops.object.modifier_apply(modifier=m.name)
V = r([(-v.co.y, v.co.x, v.co.z) for v in me.vertices]); T = [tuple(p.vertices) for p in me.polygons]; NM = r([(-v.normal.y, v.normal.x, v.normal.z) for v in me.vertices]); nb = len(V)
# which bone moves what
D = np.full((nb, len(NAMES)), 9.)
for q in prims: i = NAMES.index(q[0]); D[:, i] = np.minimum(D[:, i], dist(V, q))
for i, nme in enumerate(NAMES): # a leg never pulls on the other side
    if B[nme][3]: D[:, i] += np.clip(-V[:, 1] * np.sign(B[nme][3]) - .004 * K, 0, 1) * 6
if S.get('jaw'): u_, v_ = slit(V); fr = u_ > .2; D[fr & (v_ > 0), NAMES.index('Jaw')] += 9; D[fr & (v_ <= 0), NAMES.index('Head')] += 9; D[(u_ < -.35), NAMES.index('Jaw')] += 9
W = np.exp(-(D - D.min(1, keepdims=True)) / (.028 * K)); W[W < .04] = 0; W /= W.sum(1, keepdims=True)
# ---------- colours and fur length
def ss(a, b, v): t = np.clip((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
mixc = lambda a, b, t: a + (r(b) - a) * t[:, None]
near = [NAMES[i] for i in D.argmin(1)]; is_ = lambda *k: r([any(n.startswith(x) for x in k) for n in near], float); H = V[:, 2] / S['tall']; up = NM[:, 2]; f = V[:, 0]; head = is_('Head', 'Jaw'); leg = is_('Fore', 'Hand', 'Toe', 'Foot', 'FToe', 'Shin'); tail = is_('Tail'); neck = is_('Neck'); hx = np.clip((f - sp['head'][0]) / (sp['nose'][0] - sp['head'][0]), 0, 1.2); noise = rng.normal(0, 1, nb); C = np.zeros((nb, 3)); fu = S['fur']; L = fu['body'] * (1 - head - leg - tail - neck) + fu['head'] * head + fu['leg'] * leg + fu['tail'] * tail + fu['neck'] * neck; tx = np.clip((sp['pelvis'][0] - f) / (sp['pelvis'][0] - S['tail'][3][0]), 0, 1)
low = ss(.35, -.55, up)
if S['col'] == 'wolf':
    C[:] = (.235, .205, .17); C = mixc(C, (.055, .05, .046), ss(.45, .95, up) * (1 - head * .55) * .85); C = mixc(C, (.60, .55, .47), low * (1 - tail)); C = mixc(C, (.46, .39, .30), leg * .75); C = mixc(C, (.68, .64, .57), head * ss(.02, -.32, up) * ss(.1, .4, hx)); C = mixc(C, (.33, .25, .17), head * ss(.2, .8, up) * ss(.35, .7, hx) * .8); C = mixc(C, (.05, .045, .04), tail * ss(.62, .9, tx))
elif S['col'] == 'fox':
    C[:] = (.56, .175, .035); C = mixc(C, (.42, .10, .02), ss(.55, 1, up)); C = mixc(C, (.80, .76, .70), low * (1 - tail) * ss(.2, .32, H)); C = mixc(C, (.86, .83, .78), head * ss(.12, -.2, up) * ss(.05, .4, hx)); C = mixc(C, (.035, .025, .02), leg * ss(.42, .28, H)); C = mixc(C, (.90, .88, .84), tail * ss(.66, .8, tx))
elif S['col'] == 'bear':
    C[:] = (.115, .062, .030); C = mixc(C, (.20, .118, .06), ss(.3, 1, up) * (1 - head) * .8); C = mixc(C, (.05, .028, .016), np.maximum(leg, low * .6)); C = mixc(C, (.33, .22, .125), head * ss(.42, .75, hx) * .9)
elif S['col'] == 'goat':
    C[:] = (.80, .77, .71); C = mixc(C, (.56, .47, .37), ss(.6, 1, up) * (1 - head) * .55); C = mixc(C, (.30, .20, .13), head * ss(.0, .5, up) * .75); C = mixc(C, (.34, .27, .2), leg * ss(.35, .15, H)); C = mixc(C, (.72, .68, .62), low * .7)
else:
    C[:] = (.36, .115, .035); C = mixc(C, (.21, .065, .025), ss(.4, 1, up)); C = mixc(C, (.86, .81, .73), low * (1 - tail) * (1 - leg)); C = mixc(C, (.45, .15, .05), tail * .7)
C *= (1 + noise * .07)[:, None]; nose = head * ss(.93, 1.0, hx) * ss(-.7, .1, up); C = mixc(C, (.012, .010, .010), nose); L = L * (1 - nose) * (1 - .75 * leg * ss(.16, .06, H)); L *= 1 - .6 * head * ss(.55, .95, hx); ed = np.minimum(np.linalg.norm(V - r([S['eye'][0], S['eye'][2], S['eye'][1]]), axis=1), np.linalg.norm(V - r([S['eye'][0], -S['eye'][2], S['eye'][1]]), axis=1)); L *= np.where(head > 0, ss(S['eye'][3] * 1.6, S['eye'][3] * 7, ed), 1); C = mixc(C, r(C.mean(0)) * .22, head * ss(S['eye'][3] * 3.2, S['eye'][3] * 1.2, ed) * .8); C = np.clip(C, .004, 1)
if S.get('jaw'): m_ = (np.abs(v_) < S['jaw'][2] * 1.7) & (u_ > .2) & (head > 0); C[m_] = (.055, .012, .011); L[m_] = 0; lip = (np.abs(v_) < S['jaw'][2] * 3.2) & (u_ > .15) & (head > 0) & ~m_; C[lip] *= .45; L *= np.where(neck > 0, 1 - .6 * ss(sp['neck'][0], sp['head'][0], f), 1)
if S['col'] == 'bear': C = mixc(C, (.235, .15, .075), ss(.86, 1.06, H) * ss(.2, .9, up) * (1 - head) * .6)
if S['col'] == 'goat': L *= 1 - .45 * ss(.2, .95, up)
# extra pieces: ears, eyes, horns. Each: points, faces, colour, bone, fur
ex = []
def ear(s):
    e = S['ears']; n, k = 6, 5; pts, fs = [], []
    for j in range(k + 1):
        v = j / k; w = e[3] * (1 - v ** (1.6 if WHO != 'bear' else 4)) * (1 + .25 * math.sin(v * 3)) if WHO != 'goat' else e[3] * math.sin((v * .85 + .15) * math.pi) ** .7
        for i in range(n + 1): a = (i / n - .5) * 2.5; pts.append((-abs(math.sin(a)) * -w * .1 + (1 - math.cos(a)) * w * .75 - v * e[4] * .10, math.sin(a) * w, v * e[4]))
    for j in range(k):
        for i in range(n): a = j * (n + 1) + i; fs.append((a, a + 1, a + n + 2)); fs.append((a, a + n + 2, a + n + 1))
    q = Matrix.Rotation(s * (.5 if WHO != 'goat' else 1.0), 3, 'Z') @ Matrix.Rotation(s * -e[5] * (1 if WHO != 'goat' else 5.6), 3, 'X'); p = [q @ Vector((x, y, z)) for x, y, z in pts]; return [(e[0] + v[0], s * e[2] + v[1], e[1] + v[2]) for v in p], fs
ec = dict(wolf=(.13, .10, .08), fox=(.10, .045, .02), bear=(.10, .055, .03), goat=(.45, .34, .26), squirrel=(.26, .08, .03))[WHO]
def ball(c, rad, col, seg=8, squ=(1, 1, 1), bone='Head', fur=0):
    p, fs = [], []
    for j in range(seg // 2 + 1):
        for i in range(seg): a, b = i / seg * 2 * math.pi, j / (seg // 2) * math.pi; p.append((c[0] + rad * squ[0] * math.sin(b) * math.cos(a), c[1] + rad * squ[1] * math.sin(b) * math.sin(a), c[2] + rad * squ[2] * math.cos(b)))
    for j in range(seg // 2):
        for i in range(seg): a, b = j * seg + i, j * seg + (i + 1) % seg; fs += [(a, a + seg, b), (b, a + seg, b + seg)]
    ex.append((p, fs, col, bone, fur))
def cone(a, b, rad, col, bone, bend=(0, 0, 0)): # teeth and claws
    a, b, k = r(a, float), r(b, float), r(bend, float); d = b - a; d = d / np.linalg.norm(d); x = np.cross(d, r([0, 1, 0]) if abs(d[1]) < .9 else r([1, 0, 0])); x /= np.linalg.norm(x); y = np.cross(d, x); p, fs = [], []
    for j in range(4):
        t = j / 4; c = a + (b - a) * t + k * math.sin(t * math.pi); p += [tuple(c + rad * (1 - t) ** .7 * (x * math.cos(q * 1.0472) + y * math.sin(q * 1.0472))) for q in range(6)]
    p.append(tuple(b))
    for j in range(3):
        for i in range(6): q, w = j * 6 + i, j * 6 + (i + 1) % 6; fs += [(q, w, q + 6), (w, w + 6, q + 6)]
    fs += [(18 + i, 18 + (i + 1) % 6, 24) for i in range(6)]; ex.append((p, fs, col, bone, 0))
if WHO == 'bear':
    for s in (1, -1): e = S['ears']; ball((e[0], s * e[2], e[1]), e[3], (.13, .072, .036), 10, (.55, 1, 1.05), 'Head', .42); ball((e[0] + .034, s * e[2], e[1] - .004), e[3] * .6, (.05, .028, .018), 8, (.35, 1, 1.05), 'Head', .16)
else:
    for s in (1, -1): a, b_ = ear(s); ex.append((a, b_, ec, 'Head', .12 * fu['head'] / .35))
if S.get('jaw'):
    a, c = r(S['jaw'][0], float), r(S['jaw'][1], float); d = c - a; nn = r([-d[1], d[0]]) / np.linalg.norm(d); ln_ = np.linalg.norm(d); tw = S['jaw'][3]; bone_ = (.70, .64, .50); at_ = lambda u, up_: a + d * u + nn * up_; tl = ln_ * .15; G_ = S['jaw'][2]
    for s in (1, -1):
        for (u, y, l, rr, dn) in [(.86, .92, 1, .2, 1), (.93, .30, .42, .13, 1), (.90, .62, .42, .13, 1), (.62, 1.12, .5, .2, 1), (.48, 1.2, .5, .22, 1), (.80, .80, .85, .19, -1), (.89, .25, .36, .12, -1), (.56, 1.02, .45, .2, -1), (.42, 1.1, .45, .2, -1)]:
            p_, q_ = at_(u, G_ * 1.2 * dn), at_(u - .02 * (dn > 0), (G_ * 1.0 - tl * l) * dn); cone((p_[0], s * tw * y, p_[1]), (q_[0], s * tw * y * .96, q_[1]), tl * rr, bone_, 'Head' if dn > 0 else 'Jaw')
    t_ = at_(.52, -G_ * 1.0); ball((t_[0], 0, t_[1]), ln_ * .34, (.30, .085, .08), 8, (1, tw * .75 / (ln_ * .34), .1), 'Jaw')
    q = sp['nose']; ball((q[0] + q[2] * .62, 0, q[1] + q[2] * .30), q[2] * .62, (.014, .012, .012), 10, (.75, 1.0, .72))
    for s in (1, -1): ball((q[0] + q[2] * 1.0, s * q[2] * .27, q[1] + q[2] * .24), q[2] * .15, (.002, .002, .002), 6)
if WHO == 'bear':
    for s, nm in ((1, 'L'), (-1, 'R')):
        for i in range(5):
            y = (i - 2) * .031; t_ = S['fore'][5]; cone((t_[0] + .045 - abs(i - 2) * .009, s * S['fy'] + y, t_[1] - .008), (t_[0] + .135 - abs(i - 2) * .012, s * S['fy'] + y * 1.12, .006), .0115, (.10, .075, .05), 'Toe' + nm, (0, 0, .016)); t_ = S['hind'][4]; cone((t_[0] + .05 - abs(i - 2) * .009, s * S['hy'] + y, t_[1] - .008), (t_[0] + .11 - abs(i - 2) * .012, s * S['hy'] + y * 1.1, .006), .0105, (.10, .075, .05), 'FToe' + nm, (0, 0, .012))
e = list(S['eye']); yy = lo[1] + np.arange(N[1]) * S['vox']; col_ = F[int((e[0] - lo[0]) / S['vox']), :, int((e[1] - lo[2]) / S['vox'])]; e[2] = float(yy[col_ < 0].max()) - e[3] * (.35 if WHO != 'bear' else .1); [ball((e[0], s * e[2], e[1]), e[3], dict(wolf=(.42, .25, .05), goat=(.35, .22, .06), bear=(.17, .07, .018)).get(WHO, (.012, .008, .006))) for s in (1, -1)]; [ball((e[0] + e[3] * (.5 if WHO == 'wolf' else .42), s * (e[2] + e[3] * (.62 if WHO == 'wolf' else .5)), e[1] + e[3] * .05), e[3] * (.45 if WHO == 'wolf' else .62), (.004, .004, .004)) for s in (1, -1)] if WHO in ('wolf', 'goat', 'bear') else 0
if S.get('horns'):
    for s in (1, -1):
        p, fs, n, k = [], [], 8, 12
        for j in range(k + 1):
            t = j / k; c = r((.50 - .20 * t - .06 * t * t * 2, s * (.035 + .055 * t), 1.09 + .24 * math.sin(t * 1.9))); R = .024 * (1 - t * .85) * (1 + .09 * math.sin(j * 3.1))
            for i in range(n): a = i / n * 2 * math.pi; p.append(tuple(c + R * r((math.cos(a) * .9, math.sin(a) * .7, math.sin(a) * .2 + math.cos(a) * .6))))
        for j in range(k):
            for i in range(n): a, b = j * n + i, j * n + (i + 1) % n; fs += [(a, b, a + n), (b, b + n, a + n)]
        ex.append((p, fs, (.16, .13, .10), 'Head', 0))
    p = [(.70 - .02 * j, y, .845 - .045 * j) for j in range(4) for y in (-.018 * (1 - j / 4), .018 * (1 - j / 4))]; ex.append((p, [(0, 1, 2), (1, 3, 2), (2, 3, 4), (3, 5, 4), (4, 5, 6), (5, 7, 6)], (.75, .71, .64), 'Head', 1.6))
VV, TT, CC, LL, WW = [V], list(T), [C], [L], [W]
for p, fs, col, bone, fl in ex: o = sum(len(v) for v in VV); VV.append(r(p, float)); TT += [tuple(i + o for i in t) for t in fs]; CC.append(np.tile(r(col, float), (len(p), 1))); LL.append(np.full(len(p), fl)); w = np.zeros((len(p), len(NAMES))); w[:, NAMES.index(bone)] = 1; WW.append(w)
V, C, L, W = np.concatenate(VV), np.concatenate(CC), np.concatenate(LL), np.concatenate(WW); bpy.data.objects.remove(ob)
me = bpy.data.meshes.new(WHO); me.from_pydata([to(v) for v in V], [], TT); me.validate(); ob = bpy.data.objects.new(WHO, me); SC.collection.objects.link(ob); [setattr(p, 'use_smooth', True) for p in me.polygons]
ca = me.color_attributes.new('Color', 'FLOAT_COLOR', 'POINT'); ca.data.foreach_set('color', np.concatenate([C, np.clip(L / 2.5, 0, 1)[:, None]], 1).astype(np.float32).ravel()); me.color_attributes.active_color = ca
for i, n in enumerate(NAMES):
    g = ob.vertex_groups.new(name=n)
    for k in np.nonzero(W[:, i] > .02)[0]: g.add([int(k)], float(W[k, i]), 'REPLACE')
mt = bpy.data.materials.new('fur'); mt.use_nodes = True; nt = mt.node_tree; vc = nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name = 'Color'; nt.links.new(vc.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color']); nt.nodes['Principled BSDF'].inputs['Roughness'].default_value = .9; me.materials.append(mt)
ar = bpy.data.armatures.new('rig'); rig = bpy.data.objects.new('rig', ar); SC.collection.objects.link(rig); bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT')
for n, (par, a, b, y) in B.items():
    e = ar.edit_bones.new(n); e.head = to((a[0], y, a[1])); e.tail = to((b[0], y, b[1])); e.roll = 0; e.align_roll(Vector((1, 0, 0)))
    if par: e.parent = ar.edit_bones[par]
bpy.ops.object.mode_set(mode='POSE'); ob.parent = rig; mo = ob.modifiers.new('a', 'ARMATURE'); mo.object = rig
R0 = {n: ar.bones[n].matrix_local.to_3x3() for n in NAMES}; ang = lambda d: math.atan2(d[1], d[0]); A0 = {n: ang(B[n][2] - B[n][1]) for n in NAMES}; LEN = {n: float(np.linalg.norm(B[n][2] - B[n][1])) for n in NAMES}
# ---------- movement. Each frame gives every bone an angle in the side view (th), plus turning (ps) and rolling (ro), and moves the body.
def key(act, fr, th, ps, mv, ro=0):
    w = {}
    if 'Jaw' in NAMES and 'Jaw' not in th: th['Jaw'] = A0['Jaw'] + th['Head'] - A0['Head']
    if 'Jaw' in NAMES: ps = {**ps, 'Jaw': ps.get('Head', 0)}
    for n in NAMES:
        # a turn upward in the side view (forward to up) is a turn about -X in Blender
        w[n] = (Matrix.Rotation(ro, 3, 'Y') @ Matrix.Rotation(ps.get(n, 0), 3, 'Z') @ Matrix.Rotation(-(th[n] - A0[n]), 3, 'X') @ R0[n]); par = B[n][0]; pb = rig.pose.bones[n]; L0 = (R0[par].inverted() @ R0[n]) if par else R0[n]; L1 = (w[par].inverted() @ w[n]) if par else w[n]; pb.rotation_mode = 'QUATERNION'; q = (L0.inverted() @ L1).to_quaternion(); pb.rotation_quaternion = q; pb.keyframe_insert('rotation_quaternion', frame=fr)
        if not par: pb.location = R0[n].inverted() @ Vector((mv[2] if len(mv) > 2 else 0, -mv[0], mv[1])); pb.keyframe_insert('location', frame=fr)
rot = lambda v, a: r([v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a)])
def body(mv, da): # where the bones start after bending: da = extra angle per spine bone
    th = {}; pos = {}
    for n in ['Root', 'Loin', 'Chest', 'Neck1', 'Neck2', 'Head']: th[n] = A0[n] + da.get(n, 0)
    pos['Root'] = B['Root'][1] + r(mv[:2]); p = pos['Root']
    for a, b in zip(['Root', 'Loin', 'Chest', 'Neck1', 'Neck2'], ['Loin', 'Chest', 'Neck1', 'Neck2', 'Head']): p = p + rot(B[a][2] - B[a][1], th[a] - A0[a]); pos[b] = p
    off = lambda parent, child: pos[parent] + rot(B[child][1] - B[parent][1], th[parent] - A0[parent]); return th, pos, off
def ik(h, t, l1, l2, bend): # two bones from h to t. bend +1: the middle points forward
    d = t - h; Ld = min(np.linalg.norm(d), (l1 + l2) * .995); Ld = max(Ld, abs(l1 - l2) * 1.05 + 1e-6); a = math.acos(np.clip((l1 * l1 + Ld * Ld - l2 * l2) / (2 * l1 * Ld), -1, 1)); b = ang(d); t1 = b + bend * a; k = h + l1 * r([math.cos(t1), math.sin(t1)]); e = h + Ld * r([math.cos(b), math.sin(b)]); return t1, ang(e - k)
def foreleg(th, off, s, paw, tilt=0, lift=0): # paw: where the wrist-to-paw ends; tilt: how much the foot folds back
    h = off('Chest', 'Scap' + s); sc = A0['Scap' + s] + (th['Chest'] - A0['Chest']) + .55 * np.clip(paw[0] - B['Hand' + s][2][0], -.4, .4) / K * .9; th['Scap' + s] = sc; sh = h + LEN['Scap' + s] * r([math.cos(sc), math.sin(sc)]); hd = A0['Hand' + s] - tilt; wr = paw - LEN['Hand' + s] * r([math.cos(hd), math.sin(hd)]); th['Arm' + s], th['Fore' + s] = ik(sh, wr, LEN['Arm' + s], LEN['Fore' + s], -1); th['Hand' + s] = hd; th['Toe' + s] = A0['Toe' + s] - tilt * .9 + lift
def hindleg(th, off, s, paw, tilt=0, lift=0):
    h = off('Root', 'Thigh' + s); ft = A0['Foot' + s] - tilt; hk = paw - LEN['Foot' + s] * r([math.cos(ft), math.sin(ft)]); th['Thigh' + s], th['Shin' + s] = ik(h, hk, LEN['Thigh' + s], LEN['Shin' + s], 1); th['Foot' + s] = ft; th['FToe' + s] = A0['FToe' + s] - tilt * .9 + lift
def tails(th, a, w=0, t=0):
    for i in range(3): th['Tail%d' % i] = A0['Tail%d' % i] + a * (1 - .15 * i) + w * math.sin(t - i * .9)
def swing(p, duty, reach, lift): # one foot through one step: back along the ground, then forward through the air
    if p < duty: q = p / duty; return reach * (1 - 2 * q), 0, .35 * max(0, q - .7) / .3
    q = (p - duty) / (1 - duty); e = q * q * (3 - 2 * q); return reach * (2 * e - 1), lift * math.sin(q * math.pi) ** .8, 1.25 * math.sin(min(1, q * 1.25) * math.pi)
ACTS = {}; FPS = 24
def clip(name, secs, fn, n=None):
    a = bpy.data.actions.new(name); rig.animation_data_create(); rig.animation_data.action = a; a.use_fake_user = True; n = n or max(8, round(secs * 12))
    for i in range(n + 1): u = i / n; th, ps, mv, ro = fn(u); key(a, 1 + u * secs * FPS, th, ps, mv, ro)
    a.use_frame_range = True; a.frame_start, a.frame_end = 1, 1 + secs * FPS; ACTS[name] = secs
g = S['gait']; TA = 2 * math.pi; HF, HH = B['HandL'][2], B['FootL'][2]
def stand_legs(th, off, mvx=0):
    for s in 'LR': foreleg(th, off, s, HF.copy()); hindleg(th, off, s, HH.copy())
def run(u):
    c = math.cos(TA * u); q = math.sin(TA * u); flex = .20 * math.cos(TA * (u - .02)) # + = back rounded, legs gathered
    mv = (0, .055 * K * math.sin(TA * u + 1.2)); th, pos, off = body(mv, dict(Root=flex * .95 + .03, Loin=-.1 * flex, Chest=-flex * .9, Neck1=-.38 - flex * .25, Neck2=-.42 + flex * .2, Head=.10 + flex * .15) if WHO != 'squirrel' else dict(Root=flex * 1.6 - .55, Loin=-.5, Chest=-.55 - flex * 1.4, Neck1=-.35, Neck2=-.2, Head=-.1)); R, LF = g['reach'], g['lift']
    for s, o in (('L', .06), ('R', -.06)): x, z, t = swing((u + .12 + o) % 1, .30, R * 1.15, LF); hindleg(th, off, s, HH + r([x + .05 * K, z]), t * .8); x, z, t = swing((u + .58 - o) % 1, .28, R * 1.1, LF); foreleg(th, off, s, HF + r([x, z]), t)
    tails(th, -.95 if WHO in ('wolf', 'fox') else -.2 if WHO != 'squirrel' else 1.2, .14, TA * u); return th, {}, mv, 0
def walk(u):
    mv = (0, .010 * K * math.cos(TA * u * 2) - .012 * K); nod = .06 * math.sin(TA * u * 2 + .6); th, pos, off = body(mv, dict(Root=.02 * math.sin(TA * u * 2), Chest=-.03, Neck1=-.35 + nod if WHO != 'goat' else nod, Neck2=-.25 - nod * .4 if WHO != 'goat' else 0, Head=.12)); y = .06 * math.sin(TA * u)
    for s, o in (('L', 0), ('R', .5)): x, z, t = swing((u + o) % 1, .62, g['walk'], g['lift'] * .5); hindleg(th, off, s, HH + r([x, z]), t * .55); x, z, t = swing((u + o + .25) % 1, .62, g['walk'], g['lift'] * .55); foreleg(th, off, s, HF + r([x, z]), t * .8)
    tails(th, 0, .1, TA * u); return th, {'Root': y, 'Loin': y * .3, 'Chest': -y, 'Neck1': -y * .6, 'Tail0': -y * 2.4, 'Tail1': -y * 3}, mv, 0
def idle(u):
    b = math.sin(TA * u * 3) * .006; mv = (0, b * K); th, pos, off = body(mv, dict(Chest=b, Neck1=-.05 + .03 * math.sin(TA * u), Neck2=.02, Head=.02 * math.sin(TA * u * 2))); stand_legs(th, off); tails(th, 0, .05, TA * u); y = .16 * math.sin(TA * u); return th, {'Neck1': y * .4, 'Neck2': y * .8, 'Head': y * 1.4, 'Tail0': .1 * math.sin(TA * u * 2), 'Tail1': .16 * math.sin(TA * u * 2 - .6), 'Tail2': .2 * math.sin(TA * u * 2 - 1.2)}, mv, 0
def look(u):
    b = math.sin(TA * u * 2) * .005; mv = (0, b * K); th, pos, off = body(mv, dict(Chest=.03, Neck1=.22, Neck2=.16, Head=-.05) if WHO not in ('wolf', 'bear') else dict(Chest=.02, Neck1=-.02, Neck2=.0, Head=-.02)); stand_legs(th, off); tails(th, .12, .03, TA * u); k = math.sin(TA * u) + .3 * math.sin(TA * u * 3); return th, {'Neck1': .14 * k, 'Neck2': .3 * k, 'Head': .55 * k}, mv, 0
def eat(u):
    c = math.sin(TA * u * 6) * .035; dn = dict(wolf=(-.95, -1.0, -.85), fox=(-.9, -1.0, -.9), bear=(-.62, -.55, -.35), goat=(-1.45, -1.6, -1.15), squirrel=(.05, .1, -.55))[WHO]; dip = -.05 * K if WHO != 'squirrel' else 0; mv = (0, dip); th, pos, off = body(mv, dict(Root=-.06, Chest=-.12, Neck1=dn[0] + c * .5, Neck2=dn[1] + c, Head=dn[2] + c * 2) if WHO != 'squirrel' else dict(Neck1=dn[0], Neck2=dn[1], Head=dn[2] + c * 2)); stand_legs(th, off)
    if WHO == 'squirrel':
        for s in 'LR': foreleg(th, off, s, r([.076, .098 + c * .05]), 1.4)
    tails(th, 0, .05, TA * u); return th, {'Head': .1 * math.sin(TA * u)}, mv, 0
def fall(u):
    k = min(1, u / .55); k = k * k * (3 - 2 * k); mv = (0, -(sp['pelvis'][1] - sp['chest'][2] * .8) * k, .18 * K * k); th, pos, off = body((0, mv[1] * .35), dict(Neck1=-.5 * k, Neck2=-.3 * k, Head=.2 * k)); stand_legs(th, off)
    for s, a in (('L', .25), ('R', -.1)):
        for n in ('Arm', 'Fore', 'Hand', 'Thigh', 'Shin', 'Foot'): th[n + s] = th[n + s] + (a if n in ('Arm', 'Thigh') else a * .5) * k
    tails(th, 0); return th, {}, mv, -1.5 * k
def howl(u): # sitting, head to the sky
    up_ = min(1, u * 5) * min(1, (1 - u) * 5); up_ = up_ * up_ * (3 - 2 * up_); mv = (.02 * K, -.36 * K); th, pos, off = body(mv, dict(Root=.72, Loin=.55, Chest=.42, Neck1=-.1 + .5 * up_, Neck2=-.35 + .85 * up_, Head=-.05 + 1.05 * up_ + .02 * math.sin(TA * u * 9) * up_))
    for s in 'LR': foreleg(th, off, s, HF + r([-.10 * K, 0])); hindleg(th, off, s, HH + r([.16 * K, 0]), -.95, .95)
    tails(th, .75, .04, TA * u); return th, {}, mv, 0
def snap(u): # a lunge
    k = math.sin(math.pi * min(1, u * 1.2)) ** 1.5; mv = (.10 * K * k, .05 * K * k); th, pos, off = body(mv, dict(Root=.14 * k, Loin=.06 * k, Chest=.05 * k, Neck1=-.3 + .1 * k, Neck2=-.3 + .2 * k, Head=.05 + .18 * k)); [(foreleg(th, off, s, HF + r([.28 * K * k, .20 * K * k * (1 if s == 'L' else .7)]), .5 * k), hindleg(th, off, s, HH.copy())) for s in 'LR']; tails(th, .2 * k); return th, {'Head': .15 * math.sin(TA * u * 3) * k}, mv, 0
def rear(u): # the bear stands up
    k = min(1, u * 4) * min(1, (1 - u) * 5); k = k * k * (3 - 2 * k); mv = (.12 * K * k, .10 * K * k); th, pos, off = body(mv, dict(Root=.98 * k, Loin=1.16 * k, Chest=1.0 * k, Neck1=.42 * k, Neck2=.02 * k, Head=-.12 * k + .05 * math.sin(TA * u * 5) * k))
    for s in 'LR': h = off('Chest', 'Scap' + s); foreleg(th, off, s, HF * (1 - k) + (h + r([.52, -.36 + .05 * math.sin(TA * u * 3 + (s == 'L'))]) * K) * k, .8 * k); hindleg(th, off, s, HH + r([.16 * K * k, 0]))
    tails(th, .9 * k); y = .3 * math.sin(TA * u * 2) * k; return th, {'Head': y, 'Neck2': y * .5}, mv, 0
clip('run', 1 / g['hz'], run, 14); clip('walk', {'bear': 1.25, 'squirrel': .4}.get(WHO, .95), walk, 14); clip('idle', 6, idle, 48); clip('look', 5, look, 40); clip('eat', 4, eat, 48); clip('fall', 1.1, fall, 12)
if WHO in ('wolf', 'fox'): clip('howl', 5, howl, 40); clip('snap', .7, snap, 10)
if WHO == 'bear': clip('rear', 3.6, rear, 36); clip('snap', .9, snap, 12)
print(WHO, 'verts', len(V), 'tris', len(TT), 'clips', ACTS)
if SEE:
    SC.render.engine = 'CYCLES'; SC.cycles.samples = 12; SC.cycles.use_denoising = False; SC.render.resolution_x, SC.render.resolution_y = 460, 340; w = bpy.data.worlds.new('w'); SC.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.6, .66, .75, 1); l = bpy.data.lights.new('s', 'SUN'); l.energy = 3; lo_ = bpy.data.objects.new('s', l); lo_.rotation_euler = (.7, .3, .8); SC.collection.objects.link(lo_); c = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', c); SC.collection.objects.link(cam); SC.camera = cam; c.type = 'ORTHO'; c.ortho_scale = S['tall'] * 2.5; SC.render.threads_mode = 'FIXED'; SC.render.threads = 2; os.makedirs(OUT + '/see', exist_ok=True)
    ln = (sp['nose'][0] + S['tail'][3][0]) / 2; shots = [('idle', .1, 0), ('idle', .1, 40), ('walk', .1, 0), ('walk', .5, 0), ('run', 0, 0), ('run', .25, 0), ('run', .5, 0), ('run', .75, 0), ('eat', .3, 20), ('look', .3, 35), ('fall', 1, 30), ({'wolf': 'howl', 'fox': 'howl', 'bear': 'rear'}.get(WHO, 'look'), .5, 20)]
    for i, (a, u, yaw) in enumerate(shots):
        rig.animation_data.action = bpy.data.actions[a]
        try: rig.animation_data.action_slot = bpy.data.actions[a].slots[0]
        except Exception: pass
        SC.frame_set(1, subframe=0); fr = 1 + u * ACTS[a] * FPS; SC.frame_set(int(fr), subframe=fr % 1); y = math.radians(yaw); d = Vector((math.cos(y), -math.sin(y), .12)).normalized(); t = Vector((0, -ln, S['tall'] * (.55 if a != 'rear' else .9))); cam.location = t + d * 8 * K; cam.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); SC.render.filepath = OUT + '/see/%s%02d.png' % (WHO, i); bpy.ops.render.render(write_still=True)
rig.animation_data.action = None
for pb in rig.pose.bones: pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0)
bpy.ops.object.mode_set(mode='OBJECT')
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, WHO + '.glb'), export_format='GLB', export_animation_mode='ACTIONS', export_yup=True, export_force_sampling=True, export_frame_step=2, export_optimize_animation_size=True, export_def_bones=False, export_morph=False, export_vertex_color='ACTIVE', export_all_vertex_colors=False); print(os.path.getsize(os.path.join(OUT, WHO + '.glb')) // 1024, 'KB')
