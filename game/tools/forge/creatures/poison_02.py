"""POISON 2. SCORVIAL, the scorpion. One idea: a glassblower who keeps its venom in the finest bottles in the world, its own tail.
It lives like the real one: flat and wide so it fits under a stone, plates that slide over each other, claws first and sting last, awake at night. People made glass from the
same sand; this animal grew it. Calm, exact, a little vain about its work; it holds a claw up the way a chemist holds a flask to the light.
From nature: carapace with a notch between two brow lobes, one main pair of eyes and three small ones at each side, two little pincers for a mouth, seven back plates, eight legs
in four matching pairs, keels on the tail that end in a tooth, a crusher and a cutter for claws.
Its ring: the tail curls round until the sting nearly meets its own beginning.
Motif: the drop. Big in the flasks, medium in the crusher and the marks on the plates, small in the eyes and at the sting. Colour 60 ink violet, 30 purple, 10 venom green (all that glows).
Power: the flasks of the tail, where the venom boils and breathes, and the sting, from which it falls in glowing drops that hiss on the ground."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import kit, struct
from plans import *
K = Beast('poison_02'); GLOW = '#5a6a2a'; B = K.b.bone; rad = np.radians; PI = np.pi
K.H = H = .50; K.hc = V(0, .315, .52); K.S, K.L = .5, .6; h = K.h
for n_, p_, at_ in (('root', None, (0, 0, 0)), ('hips', 'root', (0, .29, -.40)), ('spine', 'hips', (0, .30, -.10)), ('chest', 'spine', (0, .30, .20)), ('head', 'chest', (0, .30, .34)), ('jaw', 'head', (0, .26, .60))): B(n_, p_, at_)
K.nk = [K.hc]; K.tail = [V(0, .35, -.5)] * 2
# ------------------------------------------------------------------ outline of the body: half width, top and lower edge of the armour at every z
ZS = [-.60, -.50, -.36, -.18, .02, .20, .40, .56]; WZ = PchipInterpolator(ZS, [.128, .188, .262, .318, .336, .318, .280, .236]); YT = PchipInterpolator(ZS, [.395, .415, .440, .460, .468, .462, .448, .425]); YB = PchipInterpolator(ZS, [.270, .262, .250, .240, .235, .235, .240, .245])
for z0, z1, bn in ((.42, .20, 'chest'), (.20, 0., 'chest'), (0., -.20, 'spine'), (-.20, -.38, 'hips'), (-.38, -.55, 'hips')): K.b.slab(bn, V(0, .272, z0), V(0, .272, z1), WZ(z0) * .93, WZ(z1) * .93, V(0, 1, 0), .44, .05)
# ------------------------------------------------------------------ head: the face under the brow of the carapace
e, c = K._e, K._c
e('head', (0, -.03, .02), (.40, .17, .30), .06); e('head', (.17, -.030, .20), (.205, .128, .135), .06); e('head', (0, -.025, .250), (.080, .100, .105), .05); e('head', (.225, .055, .10), (.135, .078, .145), .05); e('head', (.30, -.10, .13), (.13, .10, .14), .05)
c('jaw', (.085, -.115, .26), (.078, -.150, .385), .088, .070, .02); e('jaw', (.078, -.158, .395), (.064, .060, .060), .02)
EYES['glass'] = [(-1.12, -.30), (-.60, .0), (.0, .17), (.62, .24), (1.24, .34), (.98, .02), (.46, -.27), (-.15, -.40), (-.74, -.42)]
K.look('glass', at=(.205, .006, .33), look=(.46, .06, .88), size=.118, top='#5fae00', low='#f2ff5c', glow=.75, slit=.21, tall=.84, tilt=7, lid=0, iris=(.02, -.09, .56), pupil='#120a1c', lash='#0e0818')
# ------------------------------------------------------------------ eight legs: four pairs, one gesture, opened like a fan
LEGS = [[(.21, .235, .30), (.42, .385, .395), (.585, .420, .470), (.715, .165, .580), (.755, .012, .640)], [(.23, .235, .17), (.470, .400, .200), (.660, .435, .225), (.815, .170, .270), (.865, .012, .300)],
        [(.23, .235, .04), (.475, .400, -.040), (.670, .435, -.100), (.830, .170, -.185), (.885, .012, -.230)], [(.21, .235, -.09), (.445, .390, -.260), (.625, .425, -.400), (.775, .165, -.575), (.830, .012, -.660)]]
LR = [(.050, .061, .046), (.038, .050, .040), (.029, .036, .026), (.0175, .0165, .0085)]  # thin start, swelling, joint
for i, l in enumerate(LEGS):
    P = [V(*q) for q in l]; par = 'chest'
    for j in range(4):
        q = f'l{i}' + 'abcd'[j]; K.pair(q, par, P[j]); par = q; a, b_ = P[j], P[j + 1]; r0, rm, r1 = LR[j]; m = lerp(a, b_, .42) + V(0, .012 if j < 2 else 0, 0) + (unit(V(a[0], 0, a[2])) * .010 if j == 2 else 0); sd = unit(np.cross(b_ - a, V(0, 1, .01)))
        K.b.slab(q + 'R', a, m, r0 * .86, rm, sd, .74, .018 if j else .05); K.b.slab(q + 'R', m, b_, rm, r1, sd, .74, .012)
        if j < 3: K.b.ell(q + 'R', b_, V(1, 1, 1) * r1 * 1.10, .010)
# ------------------------------------------------------------------ arms of the claws (the hands are two different sculptures, below)
AR = [V(.16, .235, .47), V(.445, .350, .620), V(.545, .370, .880)]; K.pair('fa', 'chest', AR[0]); K.pair('fb', 'fa', AR[1]); K.pair('fc', 'fb', AR[2])
K.b.cap('faR', AR[0], lerp(AR[0], AR[1], .5), .055, .068, .05); K.b.cap('faR', lerp(AR[0], AR[1], .5), AR[1], .068, .050, .03); m = lerp(AR[1], AR[2], .48) + V(.012, .012, 0); K.b.cap('fbR', AR[1], m, .046, .074, .014); K.b.cap('fbR', m, AR[2], .074, .044, .03); K.b.ell('fbR', AR[2], V(.047, .047, .047), .012)
K.freeze()
# ------------------------------------------------------------------ colours of the added parts (the real pictures are painted further down)
for n_, col, k_ in (('plate', '#241a3c', {}), ('carap', '#241a3c', {}), ('chela', '#241a3c', {}), ('venom', '#8ef01f', {}), ('rib', ['#2b1c48', '#4a2a7c', '#8a4fd6'], dict(rough=.42)), ('cuff', ['#1c142e', '#3a2464', '#6d3bb4'], dict(rough=.42)), ('cord', ['#c07cff', '#e2c2ff'], dict(glow=.15)),
                    ('bub', ['#b9f54a', '#f0ffc4', '#ffffff'], dict(glow=.55, rough=.2)), ('tooth', ['#7b4ab4', '#d9c4f4', '#ffffff'], dict(rough=.35)), ('sting', ['#2b1c48', '#4a2a7c', '#7a3fd0', '#b6f04a', '#efffb0'], dict(rough=.25, glow=(0, .25))), ('drop', ['#7fdc14', '#d2ff4a', '#f6ffc4'], dict(glow=.6, rough=.15)), ('claw', ['#4a2a7c', '#1c142e', '#120c1e'], dict(rough=.35)), ('eyelet', ['#2b4a06', '#a9f02a', '#f4ffc0'], dict(glow=.45, rough=.15))): K.pal(n_, col, **k_)
# ------------------------------------------------------------------ armour: one surface S(a, t), a = side to side, t = front to rear, given a round rim
def shellplate(S, th, pal, bone, na=31, nt=11, t0=0.):
    a = np.sin(np.linspace(-1, 1, na) * PI / 2 * .985); t = t0 + (1 - t0) * np.sin(np.linspace(0, 1, nt) * PI / 2) ** 1.0; A_, T_ = np.meshgrid(a, t, indexing='ij'); X = S(A_, T_); e_ = 1e-3; du = S(np.clip(A_ + e_, -1, 1), T_) - S(np.clip(A_ - e_, -1, 1), T_); dv = S(A_, np.clip(T_ + e_, 0, 1)) - S(A_, np.clip(T_ - e_, 0, 1)); N_ = unit3(np.cross(dv, du)); N_ = N_ * np.sign((N_ @ V(0, 1, .0)).sum()); w = th * np.sqrt(np.clip(1 - np.abs(A_) ** 14, 0, 1)) * np.sqrt(np.clip(1 - T_ ** 20, 0, 1)); w[[0, -1]] = 0; w[:, -1] = 0
    v = np.concatenate([(X + N_ * w[..., None]).reshape(-1, 3), (X - N_ * w[..., None]).reshape(-1, 3)]); n0 = na * nt; f = []
    for i in range(na - 1):
        for j in range(nt - 1): p, q, r_, s_ = i * nt + j, (i + 1) * nt + j, i * nt + j + 1, (i + 1) * nt + j + 1; f += [[p, r_, q], [q, r_, s_], [n0 + p, n0 + q, n0 + r_], [n0 + q, n0 + s_, n0 + r_]]
    f = np.array(f); g = f[(na // 2 * (nt - 1) + nt // 2) * 4]; nn = np.cross(v[g[1]] - v[g[0]], v[g[2]] - v[g[0]]); f = f if nn[1] > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.tile(T_.ravel() * .999, 2) + 2 * K.T(pal), np.concatenate([np.abs(A_).ravel(), np.abs(A_).ravel() + 2])]), 8, bone, False))
def arch(a, z, up=0.):
    """Point on the armour: a flat, broad vault with a soft keel."""
    f_ = np.abs(a) * PI / 2; w, y0, y1 = WZ(z) + up * .8, YB(z), YT(z) + up; return np.stack([np.sign(a) * w * np.sin(f_) ** .86, y0 + (y1 - y0) * np.cos(f_) ** .70 + .010 * np.exp(-(a / .075) ** 2), z], -1)
TZ = [.245, .150, .045, -.065, -.175, -.280, -.375, -.470, -.565]  # seven back plates (and one short last one), each slides under the one before
for i in range(8):
    z0, z1 = TZ[i] + .045, TZ[i + 1]
    def S(a, t, z0=z0, z1=z1, i=i): edge = -.020 * (1 - a * a) - .040 * np.exp(-((np.abs(a) - .90) / .085) ** 2) * (1 - .06 * i); z = z0 + (z1 - z0) * t + edge * t ** 3; return arch(a, z, -.010 + .030 * t ** 1.5)
    shellplate(S, .0085, 'plate', 'chest' if i < 1 else 'spine' if i < 4 else 'hips')
# the carapace: vault over the head, two brow lobes with the notch between them, front edge bent down like the peak of a cap
def carap(a, t):
    aa = np.abs(a); zf = .700 - .060 * np.exp(-(a / .10) ** 2) - .120 * aa ** 2.6; z = zf + (.215 - zf) * t - .035 * np.exp(-((aa - .90) / .09) ** 2) * t ** 4; fr = smooth(.36, 0., t); p = arch(a * (1 - .34 * smooth(.80, .02, t)), np.minimum(z, .56), -.004 + .022 * t ** 2); p[..., 2] = z
    lobe = np.exp(-((aa - .43) / .22) ** 2); p[..., 1] += fr * (.038 * lobe - .040 * np.exp(-(a / .13) ** 2) - .012) - .050 * smooth(.16, 0., t) ** 1.6; return p
shellplate(carap, .011, 'carap', 'head', na=49, nt=26)
# ------------------------------------------------------------------ small eyes, a row of three at each side, and the two little pincers of the mouth
for q, r_ in (((.40, .000, .270), .0155), ((.425, -.050, .235), .0125), ((.435, -.092, .195), .0098)): p, n = K.hit(h(0, q[1], q[2] - .12), V(q[0], .0, .12), .4); K.ball(p + n * r_ * .25, r_, 'eyelet', 'head')
for q, w_ in (([(.100, -.150, .420), (.112, -.190, .452), (.094, -.232, .462), (.060, -.252, .450)], (.036, .032, .020, .002)), ([(.050, -.155, .425), (.044, -.186, .450), (.034, -.212, .452), (.022, -.224, .440)], (.026, .021, .013, .002))): K.hard2([h(*z) for z in q], np.array(w_) * H, 'claw', 'jaw', n=18, seg=12)
# ------------------------------------------------------------------ the claws: each is its own little sculpture in its own space (x: across the pincer, y: thickness, z: forward)
CL = {}
def chela(prims, o, R, bone, name, res=.0052, tris=7000):
    from skimage.measure import marching_cubes
    q = kit.Body(); prims(q); A2 = q.arrays(); lo, hi = V(-.20, -.13, -.06), V(.20, .13, .66); n = np.ceil((hi - lo) / res).astype(int); g = np.stack(np.meshgrid(*[lo[i] + np.arange(n[i]) * res for i in range(3)], indexing='ij'), -1).reshape(-1, 3); d = field(A2, g + V(1, 0, 0)).reshape(n); v, f, _, _ = marching_cubes(d, 0.); v = v * res + lo; f = f[:, ::-1]; v, f = kit.fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=tris, agg=2); v = v.astype(float); vol = np.einsum('ij,ij->i', v[f[:, 0]], np.cross(v[f[:, 1]], v[f[:, 2]])).sum(); f = f if vol > 0 else f[:, ::-1]
    CL[name] = (V(*o), R); K.parts.append(((V(*o) + v @ R.T * CS, f, np.c_[np.full(len(v), .5) + 2 * K.T('chela'), np.full(len(v), dict(crP=0., crF=.1, cuP=.2, cuF=.3)[name])]), 8, bone, False))
CS = 1.32
def frame(d, x): d = unit(V(*d)); x = unit(V(*x) - d * np.dot(V(*x), d)); return np.stack([x, np.cross(d, x), d], 1)
def fing(q, pts, rr, flat, k=.02, m=26):
    C = catmull([V(*p) + V(1, 0, 0) for p in pts], m); R_ = np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(rr)), rr)
    for i in range(m - 1): q.slab('x', C[i], C[i + 1], R_[i], R_[i + 1], V(0, 1, 0), flat, k if i < 3 else .0015)
CRF, CRM = [(-.050, 0, .19), (-.098, 0, .285), (-.092, 0, .375), (-.020, 0, .452)], [(.058, 0, .185), (.112, 0, .275), (.104, 0, .365), (.030, 0, .440)]; CUF, CUM = [(-.030, 0, .16), (-.075, 0, .285), (-.078, 0, .420), (-.010, 0, .560)], [(.034, 0, .155), (.090, 0, .275), (.096, 0, .405), (.034, 0, .540)]
def cr_palm(q): q.ell('x', V(1.0, 0, .125), V(.118, .088, .135), .04); q.ell('x', V(.955, 0, .160), V(.078, .070, .105), .05); q.cap('x', V(1, 0, -.012), V(1, 0, .05), .040, .055, .04); fing(q, CRF, (.056, .046, .036, .005), .92, .045)
def cr_fin(q): fing(q, CRM, (.044, .042, .032, .005), .92)
def cu_palm(q): q.ell('x', V(1.0, 0, .100), V(.066, .056, .120), .04); q.cap('x', V(1, 0, -.012), V(1, 0, .05), .038, .046, .04); fing(q, CUF, (.036, .031, .022, .003), .78, .04)
def cu_fin(q): fing(q, CUM, (.030, .029, .020, .003), .78)
RC, RU = frame((-.16, .74, .62), (1, .16, .06)), frame((-.62, .46, .64), (.35, .90, -.10)); oR, oL = AR[2], AR[2] * V(-1, 1, 1)
# the cutter is built folded up, so the game reads it as an arm, and the pose opens it out to the side
d0, d1 = unit(V(-.20, .86, .47)), RU[:, 2]; w = np.cross(d0, d1); WX = np.array([[0, -w[2], w[1]], [w[2], 0, -w[0]], [-w[1], w[0], 0]]); RO = np.eye(3) + WX + WX @ WX / (1 + d0 @ d1); RU = RO.T @ RU; OPEN = [float(np.arctan2(RO[2, 1], RO[2, 2])), float(-np.arcsin(RO[2, 0])), float(np.arctan2(RO[1, 0], RO[0, 0]))]
for s_, o, R, m in (('R', oR, RC, CRM[0]), ('L', oL, RU, CUM[0])): B('fd' + s_, 'fc' + s_, o + R @ V(*m) * CS)
chela(cr_palm, oR, RC, 'fcR', 'crP', tris=4600); chela(cr_fin, oR, RC, 'fdR', 'crF', tris=2300); chela(cu_palm, oL, RU, 'fcL', 'cuP', tris=4000); chela(cu_fin, oL, RU, 'fdL', 'cuF', tris=2300)
def saw(pts, rr, o, R, bone, sg, n, L_, w, rake, blunt):
    """Teeth along the inner edge of a finger, in even steps, growing smaller to the tip."""
    C = catmull([V(*p) for p in pts], 60); T = unit3(np.gradient(C, axis=0)); R_ = np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, len(rr)), rr)
    for t in np.linspace(.26, .90, n): j = int(t * 59); k_ = 1.12 - .62 * t; inn = -unit(np.cross(T[j], V(0, 1, 0))) * sg; p = C[j] + inn * R_[j] * .80; d = unit(inn - T[j] * rake); l = L_ * k_; q = [p, p + d * l * .45, p + d * l * .82, p + d * l]; K.hard2([o + R @ z * CS for z in q], np.array([w, w * .94, w * .66, w * .16] if blunt else [w, w * .62, w * .26, w * .04]) * k_ * CS, 'tooth', bone, False, n=9 if blunt else 6, seg=10 if blunt else 8)
for pts, rr, sg, bn in ((CRF, (.056, .046, .036, .005), 1, 'fcR'), (CRM, (.044, .042, .032, .005), -1, 'fdR')): saw(pts, rr, oR, RC, bn, sg, 6, .030, .0165, .15, True)
for pts, rr, sg, bn in ((CUF, (.036, .031, .022, .003), 1, 'fcL'), (CUM, (.030, .029, .020, .003), -1, 'fdL')): saw(pts, rr, oL, RU, bn, sg, 13, .030, .0095, .75, False)
# ------------------------------------------------------------------ the tail: five flasks and the great drop, held in keels of horn, curled into a ring
FI = np.linspace(-97, -455, 15); RR_ = np.interp(FI, [-455, -350, -240, -97], [.215, .360, .405, .425]); TL = catmull([V(0, .345, -.46), V(0, .335, -.55)] + [V(0, .760 + r_ * np.sin(rad(f_)), -.61 + r_ * np.cos(rad(f_))) for f_, r_ in zip(FI, RR_)], 900); TS = 1.27; TB = V(0, .335, -.55); TL = TB + (TL - TB) * V(1, TS, TS); al = np.r_[0, np.cumsum(np.linalg.norm(np.diff(TL, axis=0), axis=1))]; ats = lambda s_: np.array([np.interp(s_, al, TL[:, i]) for i in range(3)])
SEG = [.085, .330, .590, .860, 1.135, 1.405, 1.700]; SEG = [q * TS for q in SEG]; RB = [q * TS for q in (.112, .127, .137, .139, .131, .150)]; J = [ats(s_) for s_ in SEG]; LV = [.70, .62, .66, .60, .56, .90]; GL = []
for i in range(6): B(f'tail{i}', f'tail{i-1}' if i else 'hips', J[i])
K.b.cap('hips', V(0, .325, -.50), J[0], .098, .074, .05); K.freeze()
prof = lambda t, R0, last=False: .062 + (R0 - .062) * np.clip(np.sin(PI * np.clip(t, 0, 1) ** (.92 if not last else .80)), 0, 1) ** .72 * (1 - (.0 if not last else .10) * t)
def lathe(a, b_, r, nt=30, ns=40, u=None):
    """Surface of revolution between two points; r: function of t. Returns points (nt x ns), t and angle, and faces."""
    d = unit(b_ - a); u = V(1, 0, 0) if u is None else u; u = unit(u - d * np.dot(u, d)); w = np.cross(d, u); t = np.linspace(0, 1, nt); th = np.arange(ns) / ns * 2 * PI; rr = r(t); v = a + d * (t * np.linalg.norm(b_ - a))[:, None, None] + (u[None] * np.cos(th)[:, None] + w[None] * np.sin(th)[:, None])[None] * rr[:, None, None]; f = []
    for i in range(nt - 1):
        for j in range(ns): k = (j + 1) % ns; p, q, m_, o = i * ns + j, i * ns + k, (i + 1) * ns + j, (i + 1) * ns + k; f += [[p, q, m_], [q, o, m_]]
    f = np.array(f); v = v.reshape(-1, 3); g = f[nt // 2 * ns * 2]; nn = np.cross(v[g[1]] - v[g[0]], v[g[2]] - v[g[0]]); mid = lerp(a, b_, .5); f = f if np.dot(nn, v[g[0]] - mid) > 0 else f[:, ::-1]; return v, f, np.repeat(t, ns), np.tile(th, nt)
def pearl(p, r_, pal, bone):  # a small ball that costs little
    n, m = 6, 8; a, b = np.linspace(-PI / 2, PI / 2, n), np.arange(m) / m * 6.283; v = np.stack([np.outer(np.cos(a), np.cos(b)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(b))], 2).reshape(-1, 3) * r_ + p; f = [[i * m + j, (i + 1) * m + j, i * m + (j + 1) % m] for i in range(n - 1) for j in range(m)] + [[i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m] for i in range(n - 1) for j in range(m)]; K.parts.append(((v, np.array(f), np.c_[np.repeat(np.linspace(0, .99, n), m) + 2 * K.T(pal), np.zeros(n * m)]), 8, bone, False))
TC = TB + (V(0, .760, -.61) - TB) * TS; LIGHT = unit(V(.55, .62, .56)); rg = np.random.default_rng(4)
for i in range(6):
    a, b_ = J[i], J[i + 1]; d = unit(b_ - a); l = np.linalg.norm(b_ - a); bn = f'tail{i}'; last = i == 5; a1, b1 = a + d * .030, b_ - d * (.022 if not last else .0); r = lambda t: prof(t, RB[i], last); inn = unit(np.cross(d, V(1, 0, 0))); inn = inn if np.dot(inn, TC - lerp(a, b_, .5)) > 0 else -inn
    GL.append((lathe(a1, b1, r, 20, 32, LIGHT), bn, b1 - a1))
    # venom with a level surface
    q0, q1 = lerp(a1, b1, .05), lerp(a1, b1, .95); v, f, t, th = lathe(q0, q1, lambda t: np.maximum(prof(.05 + .9 * t, RB[i], last) - .017, .004) * np.sqrt(np.clip(1 - np.abs(2 * t - 1) ** 9, 0, 1)), 21, 28); lo, hi = v[:, 1].min(), v[:, 1].max(); lv = lerp(lo, hi, LV[i]); depth = np.clip((v[:, 1] - lo) / (lv - lo), 0, 1); v[:, 1] = np.minimum(v[:, 1], lv); K.parts.append(((v, f, np.c_[depth * .998 + 2 * K.T('venom'), np.full(len(v), i * .1)]), 8, bn, False))
    # bubbles: a few pearls that rest under the glass and a froth on the surface
    for z in range(9):
        th_ = rg.uniform(0, 6.283); t_ = rg.uniform(.2, .8); up_ = V(1, 0, 0); w = np.cross(d, up_); o_ = unit(up_ * np.cos(th_) + w * np.sin(th_)); r_ = rg.choice([.007, .0105, .015]); p = lerp(a1, b1, t_) + o_ * (r(t_) - .013 - r_ * .45)
        if p[1] < lv + .004: pearl(p, r_, 'bub', bn)
    # joint: a flared cuff in front of every flask
    cu = lathe(a - d * .030, a + d * .048, lambda t: np.interp(t, [0, .10, .38, .60, .82, .96, 1], np.array([.030, .058, .068, .060, .072, .066, .050]) * 1.22), 14, 26); K.parts.append(((cu[0], cu[1], np.c_[cu[2] * .999 + 2 * K.T('cuff'), np.zeros(len(cu[0]))]), 8, bn, False)); K.hard2([a1, lerp(a1, b1, .5), b1], [.013, .013, .013], 'cord', bn, False, n=6, seg=8)
    # keels: four ribs of horn that hold the glass, the inner pair ends in a tooth
    if not last:
        for sg, an in ((1, 38), (-1, 42)):
            o_ = unit(inn * sg * np.cos(rad(an)) + V(1, 0, 0) * np.sin(rad(an))); tt = np.linspace(0, 1, 9); pts = [a1 + d * (t * np.linalg.norm(b1 - a1)) + o_ * (r(t) + .004) for t in tt]; rr = [.020, .0165, .0135, .0125, .0125, .0135, .0155, .019, .020]
            if sg > 0: pts = pts[:-1] + [pts[-2] + d * .036 + o_ * .030, pts[-2] + d * .058 + o_ * .070]; rr = rr[:-1] + [.0155, .0012]
            K.hard2(pts, rr, 'rib', bn, True, n=18, seg=7)
    else:
        for an in (0, 72, 144): o_ = unit(inn * np.cos(rad(an)) + V(1, 0, 0) * np.sin(rad(an))); tt = np.linspace(0, .62, 7); K.hard2([a1 + d * (t * l) + o_ * (r(t) + .003) for t in tt], [.022, .020, .017, .014, .011, .007, .001], 'rib', bn, an != 0, n=16, seg=7)
# the sting: horn that grows out of the last drop and turns to clear green at the point, where one drop waits
e_ = [ats(s_ * TS) for s_ in (1.670, 1.74, 1.86, 2.02, 2.17, 2.30)]; K.hard2(e_, [.080, .063, .044, .028, .0145, .0014], 'sting', 'tail5', False, n=44, seg=20); q_ = e_[-1]; r_ = .0215; K.hard2([q_ + V(0, .004, .004), q_ + V(0, -r_ * .5, 0), q_ + V(0, -r_ * 1.2, 0), q_ + V(0, -r_ * 2.0, 0), q_ + V(0, -r_ * 2.6, 0), q_ + V(0, -r_ * 2.95, 0)], [.002, .006, r_ * .62, r_, r_ * .72, r_ * .05], 'drop', 'tail5', False, n=22, seg=14)
# feet: two fine hooks
for i, l in enumerate(LEGS):
    a, b_ = V(*l[3]), V(*l[4]); d = unit((b_ - a) * V(1, 0, 1))
    for sg in (-1, 1): s_ = np.cross(d, V(0, 1, 0)) * sg; K.hard2([b_ + V(0, .008, 0), b_ + d * .018 + s_ * .010 + V(0, .008, 0), b_ + d * .036 + s_ * .016 - V(0, .010, 0)], [.0085, .0065, .0008], 'claw', f'l{i}dR', n=7, seg=6)
# ------------------------------------------------------------------ paint
ink, ink2, vio, pur, lil, pale = [hexc(q) for q in ('#171127', '#2c1e4c', '#53308c', '#8a3fe0', '#c79bff', '#eadcff')]
def drop(x, y, w):  # a drop on its side: round in front (y = -1), drawn out to a point behind (y = 1). < 1 is inside
    y = np.asarray(y); k = np.sqrt(np.clip(1 - y * y, 0, 1)) * (1 - .62 * smooth(-.6, 1., y)); return np.where(np.abs(y) < 1, np.abs(x) / (w * k + 1e-4), 9.)
def stain(c, m, core='#7a2fd4', lite='#b56bff', line='#dcbcff', y=None):
    c = c * (1 - .45 * smooth(1.7, 1.0, m))[:, None]; q = mix(hexc(core), hexc(lite), smooth(1., -1., y) if y is not None else smooth(1, 0, m)); q = mix(q, hexc(line), smooth(.72, .84, m)); return mix(c, q, smooth(1.05, .93, m))
LN = []; LT = []
for i, l in enumerate(LEGS):
    P = np.array(l)
    for j in range(4): q = np.linspace(0, 1, 30); LN.append(P[j] + (P[j + 1] - P[j]) * q[:, None]); LT.append(np.c_[np.full(30, i), j + q])
q = np.linspace(0, 1, 40); LN += [AR[0] + (AR[1] - AR[0]) * q[:, None], AR[1] + (AR[2] - AR[1]) * q[:, None]]; LT += [np.c_[np.full(40, 9), q], np.c_[np.full(40, 9), 1 + q]]; LP = np.vstack(LN); LG = np.vstack([np.gradient(z, axis=0) for z in LN]); LG = unit3(LG); LX = unit3(np.cross(LG, V(0, 1, 0))); LU = np.cross(LX, LG); LS = np.concatenate([np.full(len(z), np.linalg.norm(z[-1] - z[0])) for z in LN]); LK, LT = cKDTree(LP), np.vstack(LT)
def _skin(P, N):
    n = len(P); q = K.hp(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; em = np.zeros((n, 3)); hm = np.zeros(n); big = noise3(P, 5., 3) - .5; ro = np.full(n, .46)
    # soft skin between the armour: folds that follow the plates
    c = mix(hexc('#5b3a86'), hexc('#8d68b8'), smooth(.10, -.9, N[:, 1] + .4 * big)); fo = np.sin(P[:, 2] * 118 + 2. * np.abs(P[:, 0]) * 9); c = c * (1 + .16 * fo)[:, None]; hm += .0030 * fo; c = c * (.62 + .38 * smooth(.36, .24, P[:, 1]))[:, None]
    # legs and arms: ink on the thigh, purple that wakes towards the foot, a pale cuff at every joint
    d, j = LK.query(A, workers=-1); L_ = LT[j].copy(); L_[:, 1] += np.clip(((A - LP[j]) * LG[j]).sum(1) / LS[j], -.6 / 29, .6 / 29); leg = smooth(.080, .066, d) * smooth(.215, .255, A[:, 0]); arm = (L_[:, 0] == 9); s = L_[:, 1]; fr = s % 1; k = np.floor(s)
    top = smooth(-.3, .7, N[:, 1] + .3 * big); lc = mix(mix(hexc('#3c2468'), ink, top), mix(hexc('#7a49b8'), hexc('#4a2880'), top), smooth(1.2, 3.0, s) * ~arm); lc = mix(lc, mix(hexc('#7d52bd'), hexc('#b48ae6'), smooth(3.0, 3.55, s)), smooth(2.55, 3.15, s) * ~arm); lc = mix(lc, ink, smooth(3.72, 3.98, s) * ~arm)
    jd = np.abs(s - np.round(s)) * (np.round(s) > .5) + 9. * (np.round(s) < .5); lc = mix(lc, hexc('#a878e6'), .85 * smooth(.034, .018, np.abs(jd - .070)) * (s % 1 > .5)); lc = lc * (1 - .62 * smooth(.040, .012, jd))[:, None]; hm = lerp(hm, -.004 * smooth(.045, .010, jd), leg)
    o_ = A - LP[j]; lx, lu = (o_ * LX[j]).sum(1), (o_ * LU[j]).sum(1); y = (fr - .43) / .29; run = np.where(np.where(arm, k < 2, k == 1), drop(lx, -y, np.where(arm, .036, .026)) + 3 * smooth(.012, -.004, lu), 9.); lc = stain(lc, run, y=y); c = mix(c, lc, leg)
    # the face: a dark mask, a purple drop round each eye that runs out to the temple
    hd = smooth(-.10, .04, q[:, 2]) * (1 - leg); fc = mix(hexc('#3a2466'), hexc('#1b1330'), smooth(-.20, .10, q[:, 1])); m = np.linalg.norm((Q - V(.205, .005, .33)) / V(.185, .125, .30), axis=1); fc = mix(fc, hexc('#7d38c8'), .85 * smooth(1.05, .80, m)); fc = mix(fc, lil, .8 * smooth(.055, .030, np.abs(m - .98)) * smooth(.09, .02, q[:, 1]));
    fc = mix(fc, hexc('#20143a'), smooth(.030, .078, q[:, 1]) * smooth(.04, .12, Q[:, 0])); ch = smooth(.104, .096, kit.seg_d(Q, V(.085, -.115, .27), V(.078, -.152, .385))[1] + .02 * smooth(.32, .26, q[:, 2])) * smooth(.23, .25, q[:, 2]); cc = mix(hexc('#4a2688'), hexc('#a070e6'), smooth(.28, .46, q[:, 2])); cc = cc * (1 - .5 * smooth(.020, .004, Q[:, 0]))[:, None]; dg = np.minimum(np.linalg.norm(Q - V(.106, -.172, .440), axis=1), np.linalg.norm(Q - V(.050, -.172, .440), axis=1)); cc = mix(cc, hexc('#2a1850'), smooth(.066, .040, dg)); cc = mix(cc, lil, .8 * smooth(.006, .003, np.abs(dg - .066))); fc = mix(fc, cc, ch); c = mix(c, fc, hd)
    for e_ in K.dec: so = np.exp(-(np.linalg.norm(A - e_['o'], axis=1) / (e_['z'] * 1.10)) ** 4); c = c * (1 - .55 * so)[:, None]
    return c, hm, ro, em
_hard0 = K._hard; LOC = {0: 'crP', 1: 'crF', 2: 'cuP', 3: 'cuF'}
def _plate(t, x, P, N, car):
    n = len(t); und = x > 1.5; x = np.where(und, x - 2, x); big = noise3(P, 4., 3) - .5; c = mix(ink, hexc('#38245f'), smooth(.45, 1., x + .25 * big)); c = mix(c, hexc('#3f2a6c'), .6 * smooth(.35, .95, t) * (1 - car)); hm = np.zeros(n); z = P[:, 2]; ax = np.abs(P[:, 0])
    if not car:
        zc = np.interp(z, [-.60, -.42, -.20, .02, .20], [.030, .070, .128, .150, .120]); wd = np.interp(z, [-.60, -.30, .05, .20], [.026, .044, .056, .050]); y = (t - .56) / .31; c = stain(c, drop(ax - zc + .012 * y, -y, wd), y=y); kl = smooth(.0075, .004, ax) * smooth(.2, .35, t); c = mix(c, hexc('#6d30c0'), .8 * kl)
    else:
        y = (t - .57) / .40; c = stain(c, drop(x - .44 + .10 * y, -y, .125), y=y); y2 = (t - .62) / .33; c = stain(c, drop(x, -y2, .050), y=y2)
        g = smooth(.030, .010, np.abs(x - .72 - .05 * np.sin(t * 5))) * smooth(.12, .2, t) * smooth(.95, .85, t); c = c * (1 - .5 * g)[:, None]; hm -= .004 * g
    ed = np.maximum(smooth(.880, .905, t), smooth(.955, .97, x)); ed = np.maximum(ed, smooth(.075, .05, t) * car); c = mix(c, hexc('#6d30c0'), ed); li = np.maximum(smooth(.018, .008, np.abs(t - .895)) * smooth(.97, .95, x), smooth(.010, .004, np.abs(x - .957)) * smooth(.90, .88, t)); li = np.maximum(li, car * smooth(.016, .006, np.abs(t - .068))); c = mix(c, lil, li); hm += .0022 * ed
    if not car: c = c * (1 - .65 * smooth(.30, .05, t))[:, None]
    c = np.where(und[:, None], mix(hexc('#6a30b4'), hexc('#20143a'), smooth(.14, .50, x)), c); return c, hm, np.full(n, .40), np.zeros((n, 3))
def _chela(x, P, N):
    n = len(P); i = np.round(x * 10).astype(int); c = np.zeros((n, 3)); hm = np.zeros(n)
    for j in np.unique(i):
        z = i == j; o, R = CL[LOC[int(j)]]; q = (P[z] - o) @ R / CS; nl = N[z] @ R; cr = j < 2; tip = .45 if cr else .56; big = noise3(P[z], 6., 3) - .5; t = q[:, 2] / tip; k = mix(hexc('#3d2568'), ink, smooth(-.1, .5, t + .3 * big)); k = mix(k, hexc('#5c2fa6'), smooth(.55, .98, t)); k = mix(k, lil, smooth(.93, 1.02, t) * .8)
        if cr and j == 0: k = stain(k, drop(q[:, 0] - .012, (q[:, 2] - .145) / .115, .066), y=(q[:, 2] - .145) / .115)
        if not cr and j == 2: k = stain(k, drop(q[:, 0], (q[:, 2] - .115) / .100, .034), y=(q[:, 2] - .115) / .100)
        pts = dict(zip((0, 1, 2, 3), (CRF, CRM, CUF, CUM)))[int(j)]; C = catmull([V(*p) for p in pts], 80); D, jj = cKDTree(C[:, [0, 2]]).query(q[:, [0, 2]], workers=-1); sg = 1 if j in (0, 2) else -1; T = unit3(np.gradient(C, axis=0)); inn = np.c_[-T[:, 2], T[:, 0] * 0, T[:, 0]] * -1 * sg; w = np.interp(jj / 79., [0, .33, .66, 1], (.056, .046, .036, .005) if cr else (.036, .031, .022, .003)); io = ((q - C[jj]) * inn[jj]).sum(1) / w; f_ = smooth(.18, .30, jj / 79.) * smooth(1.9, 1.5, D / w)
        k = mix(k, hexc('#7d38d0'), .9 * f_ * smooth(.20, .55, io)); k = mix(k, lil, .8 * f_ * smooth(.10, .05, np.abs(io - .32))); ck = smooth(.010, .003, np.abs(q[:, 2] - .012)); k = k * (1 - .5 * ck)[:, None]; c[z] = k
    return c, hm, np.full(n, .38), np.zeros((n, 3))
def _hard(k, P, sv, N, ed):
    c, h_, r, e_ = _hard0(k, P, sv, N, ed); nm = list(K.pi); i = np.clip(np.floor(sv / 2 + 1e-4), 0, len(nm) - 1).astype(int); t = np.clip(sv - 2 * i, 0, 1); x = K.sidev
    for j in np.unique(i):
        z = i == j; a = nm[j]
        if a in ('plate', 'carap'): c[z], h_[z], r[z], e_[z] = _plate(t[z], x[z], P[z], N[z], a == 'carap')
        elif a == 'chela': c[z], h_[z], r[z], e_[z] = _chela(x[z], P[z], N[z])
        elif a == 'venom': u = t[z]; w = noise3(P[z] * V(1, 1.6, 1), 13., 3); q = ramp(['#1f5a06', '#4fae0c', '#8cec1c', '#c8ff46'], np.clip(u * .92 + .30 * (w - .5), 0, 1)); q = mix(q, hexc('#f2ffb4'), smooth(.965, .995, u) * .75); c[z] = q; e_[z] = q * (.30 + .42 * u)[:, None]; r[z] = .25
    return c, h_, r, e_
K._skin, K._hard = _skin, _hard; K.alive = .06; K.shade = (.50, .42, .70)
# ------------------------------------------------------------------ real glass: a clear shell over every flask, painted once with its reflections, added to the file as a see-through material
def glass(bn, bi, one, S):
    from PIL import Image
    v, n, uv, f, w, o = [], [], [], [], [], 0
    ns = 32; u = np.linspace(0, 1, ns + 1)
    for (q, g, t, th), bone, ax in GL:
        nt = len(q) // ns; wrap = lambda a: np.concatenate([a, a[:, :1]], 1); p = wrap(q.reshape(nt, ns, 3)).reshape(-1, 3); nn = wrap(kit.normals(q, g).reshape(nt, ns, 3)).reshape(-1, 3); m = nt * (ns + 1)
        G = np.array([k for i in range(nt - 1) for j in range(ns) for k in ([i * (ns + 1) + j, i * (ns + 1) + j + 1, (i + 1) * (ns + 1) + j], [i * (ns + 1) + j + 1, (i + 1) * (ns + 1) + j + 1, (i + 1) * (ns + 1) + j])]); z = G[ns * nt]; G = G if np.cross(p[z[1]] - p[z[0]], p[z[2]] - p[z[0]]) @ nn[z[0]] > 0 else G[:, ::-1]
        T_ = t.reshape(nt, ns)[:, 0]; v.append(p); n.append(nn); uv.append(np.c_[np.tile(u, nt), np.repeat(T_ * .98 + .01, ns + 1)]); f.append(G + o); o += m; w.append(one(m, bone))
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); X = lambda c0: np.abs((x - c0 + .5) % 1 - .5); band = lambda c0, wd, a, b_: smooth(wd, wd * .55, X(c0 + .02 * np.sin(y * 3))) * smooth(a, a + .10, y) * smooth(b_, b_ - .16, y); neck = np.maximum(smooth(.16, .02, y), smooth(.86, .98, y)); hi = np.maximum.reduce([band(0., .034, .20, .74), .55 * band(.075, .010, .26, .66), .85 * smooth(.030, .018, np.hypot(X(0.) * 1.0, (y - .83) * .55)), .38 * band(.55, .020, .30, .78)]); al = np.clip(.10 + .34 * neck + hi * .86, 0, 1); col = mix(np.broadcast_to(hexc('#c9f7a8'), (S, S, 3)), hexc('#ffffff'), smooth(.1, .5, hi)); col = mix(col, hexc('#a78ad0'), neck * .5 * (1 - hi)); em = Image.fromarray((srgb(col * (hi * .55)[..., None]).clip(0, 1) * 255).astype(np.uint8))
    return dict(name='glass', v=np.vstack(v), n=np.vstack(n), uv=np.vstack(uv), f=np.vstack(f), w=np.vstack(w), color=Image.fromarray((np.dstack([srgb(col), al]).clip(0, 1) * 255 + .5).astype(np.uint8), 'RGBA'), emit=em, rough=.08, blend=True)
K.extra = [glass]; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + [glass(bn, bi, one, 512)], quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] == 'glass': m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
import hero; from eyes import alive; _ep = hero.eye_paint
def eye_paint(x, y, shape, **k):  # the pupil is a drop too: round below, drawn out to a point above
    pu = hexc(k.get('pupil', '#120a1c')); sl, tl = k.get('slit', .2), k.get('tall', .8); c, e = _ep(x, y, shape, **{**k, 'slit': 0, 'spark': 0.}); ix, iy, ir = k['iris']; Y = (y - iy + .10 * ir) / (tl * ir); m = smooth(1.10, .92, drop(x - ix - .02 * Y, Y, sl * ir * 1.35)) * (c[..., 3] > 0); ins = smooth(.012, -.012, hero.poly(x.ravel(), y.ravel(), hero.catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2] if len(shape) > 5 else shape).reshape(x.shape) + .02); m = m * ins
    q = mix(c[..., :3], pu, m); e = e * (1 - m)[..., None]; return alive(np.dstack([q, c[..., 3]]), e, x, y, iris=(.02, -.03, .60), pupil=(.24, .92), light=(-.34, .20))
hero.eye_paint = eye_paint; _ey = K._eyes
def _eyes(iris, one, S=512):  # the eye always lies on top of the face, never cut by it
    p = _ey(iris, one, S); A = K.b.arrays(); v = p['v']
    for _ in range(3): f_ = field(A, v); v = v + p['n'] * np.clip(.0035 - f_, 0, .02)[:, None]
    p['v'] = v; p['rough'] = .85; return p
K._eyes = _eyes
K.pose = dict(chest=[-.04, .05, 0], head=[.03, .10, 0], tail0=[0, -.32, 0], tail1=[0, -.24, 0], tail2=[0, -.16, 0], tail3=[0, -.10, 0], faR=[-.04, .16, 0], faL=[.02, -.06, 0], fcL=OPEN, l0aR=[0, -.10, 0], l1aL=[0, .08, 0], l2aR=[0, -.06, 0])
# ============================================================ the power at work: venom that glows, runs and hisses, and the breath that rises from it
import struct
from PIL import Image
PI2 = 6.283185; SOL, MIS = [[], [], [], [], 0], [[], [], [], [], 0]; K.b.bone('perch', 'root', [0, 0, 0]); RX = np.random.default_rng(17)
def putx(M, v, f, u, w): M[0].append(np.asarray(v, float)); M[1].append(np.asarray(f, int) + M[4]); M[2].append(u); M[3].append((w, len(v))); M[4] += len(v)
def gridx(n, m): return np.array([k for i in range(n - 1) for j in range(m - 1) for k in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1])])
def dropx(p, r, w, st=1.5, t0=0., t1=.9, n=8, m=9): a, q = np.linspace(-PI2 / 4, PI2 / 4, n), np.arange(m + 1) / m * PI2; k = np.sin(a); wd = np.cos(a) * (np.where(k > 0, 1 - .72 * np.clip(k, 0, 1) ** 1.3, 1) if st > 1.05 else 1.); putx(SOL, np.stack([np.outer(wd, np.cos(q)), np.outer(k * st, np.ones(m + 1)), np.outer(wd, np.sin(q))], 2).reshape(-1, 3) * r + p, gridx(n, m + 1), np.c_[np.tile(np.arange(m + 1) / m, n) * .34 + .02, np.repeat(np.linspace(t0, t1, n), m + 1)], w)
def tubex(P, r, w, u0=.42, u1=.66, seg=6): n = len(P); T = unit3(np.gradient(P, axis=0)); A2 = unit3(np.cross(T, V(.31, .27, .91))); B2 = np.cross(T, A2); a = np.arange(seg + 1) / seg * PI2; r = np.broadcast_to(r, (n,)); putx(SOL, (P[:, None] + (A2[:, None] * np.cos(a)[None, :, None] + B2[:, None] * np.sin(a)[None, :, None]) * r[:, None, None]).reshape(-1, 3), gridx(n, seg + 1), np.c_[np.tile(lerp(u0, u1, np.arange(seg + 1) / seg), n), np.repeat(np.linspace(.01, .99, n), seg + 1)], w)
def leafx(q, d, L_, w_, up, w, n=9): C = q + d * (np.linspace(0, 1, n) * L_)[:, None] + V(0, 1, 0) * (.10 * L_ * np.sin(PI2 / 2 * np.linspace(0, 1, n)))[:, None]; s_ = unit(np.cross(d, up)); x = np.linspace(-1, 1, 5); W_ = w_ * np.sin(PI2 / 2 * np.linspace(.03, 1, n) ** .8); nn = np.cross(s_, d); putx(SOL, (C[:, None] + s_ * (x[None] * W_[:, None])[..., None] + nn * (.35 * W_[:, None] * np.abs(x)[None] ** 1.6)[..., None]).reshape(-1, 3), gridx(n, 5), np.c_[np.tile(.70 + .28 * (x * .5 + .5), n), np.repeat(np.linspace(.01, .99, n), 5)], w)
PUDS = []
def glasspud(bn, bi, one, S):  # flat shining puddles: a soft edge that runs out into nothing, and rings that spread where a drop has landed
    v, f, u, o_ = [], [], [], 0; m, g = 32, 8; tau = 2 * np.pi; a = np.arange(m + 1) / m * tau; r = np.linspace(0, 1., g); i, j = np.meshgrid(np.arange(g - 1), np.arange(m), indexing='ij'); q0 = (i * (m + 1) + j).ravel(); F0 = np.vstack([np.c_[q0, q0 + m + 1, q0 + 1], np.c_[q0 + 1, q0 + m + 1, q0 + m + 2]])
    for c0, R_, sd in PUDS:
        ed = 1 + .10 * np.cos(2 * a + sd) + .07 * np.cos(3 * a + 2 * sd) + .03 * np.cos(5 * a - sd); y = .0018 + .0030 * np.exp(-((r - .36) / .06) ** 2) + .0018 * np.exp(-((r - .64) / .07) ** 2); q = np.stack([c0[0] + (r[:, None] * R_ * 1.25 * ed[None]) * np.sin(a)[None], c0[1] + y[:, None] * np.ones(m + 1)[None], c0[2] + (r[:, None] * R_ * 1.25 * ed[None]) * np.cos(a)[None] * .92], -1).reshape(-1, 3)
        z = q[F0[len(F0) // 2]]; F = F0 if np.cross(z[1] - z[0], z[2] - z[0])[1] > 0 else F0[:, ::-1]; v.append(q); f.append(F + o_); o_ += len(q); u.append(np.c_[(.5 + .495 * r[:, None] * np.sin(a)[None]).ravel(), (.5 - .495 * r[:, None] * np.cos(a)[None]).ravel()])
    v, f, u = np.vstack(v), np.vstack(f), np.vstack(u); T_ = 512; y, x = np.mgrid[0:T_, 0:T_] / (T_ - 1.) * 2 - 1; r = np.hypot(x, y); n1 = noise3(np.c_[x.ravel() * 3, y.ravel() * 3, 0 * x.ravel()], 1., 3).reshape(T_, T_); sw = .55 + .45 * np.cos(np.arctan2(-y, x) - 2.1); rg = .62 * np.exp(-((r - .34) / .020) ** 2) * sw + .34 * np.exp(-((r - .60) / .022) ** 2) * sw[::-1] + .55 * np.exp(-(r / .07) ** 2); hl = np.exp(-((r - .52) / .07) ** 2) * smooth(.75, .2, np.abs(np.angle(np.exp(1j * (np.arctan2(-y, x) - 2.3)))))
    c = ramp(['#f2ff9a', '#b8f24a', '#63d85a', '#2fb890'], np.clip(r * .95 + .35 * (n1 - .5), 0, 1).ravel()).reshape(T_, T_, 3); c = mix(c, hexc('#fbffd8'), np.clip(.70 * rg + .85 * hl, 0, .92)); al = np.clip(.68 * smooth(.93, .70, r + .16 * (n1 - .5)) + .30 * rg * smooth(1., .7, r) + .4 * hl, 0, .92); im = lambda q: (srgb(np.clip(q, 0, 1)) * 255 + .5).astype(np.uint8)
    return dict(name='glasspud', v=v, n=kit.normals(v, f), uv=u, f=f, w=one(len(v), 'perch'), color=Image.fromarray(np.dstack([im(c), (al * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(im(c * (.08 + .16 * np.clip(rg, 0, 1))[..., None])), rough=.05, blend=True)
def puddlex(c0, R_, sd, w='perch'):  # a flat mirror of venom with a few drops that jump where one has landed
    PUDS.append((np.asarray(c0, float), R_, sd))
    for k in range(5 if R_ > .06 else 3): a_ = sd + k * PI2 / 5; dropx(c0 + V(np.sin(a_), 0, np.cos(a_)) * R_ * (.20 + .10 * (k % 2)) + V(0, .024 + .022 * ((k * 3) % 5), 0), .0056 + .0016 * (k % 3), w, 1.25, n=6, m=7)
def wispx(C, wd, w, sd, twist=1.2, n=34, m=6):  # a breath: two thin veils that cross and turn round each other
    C = catmull(C, n); t = np.linspace(0, 1, n); T = unit3(np.gradient(C, axis=0)); U = unit3(np.cross(T, V(.2, .1, .97))); Q = np.cross(T, U); W_ = np.interp(t, np.linspace(0, 1, len(wd)), wd); x = np.linspace(-1, 1, m)
    for k in range(2): a = twist * PI2 * t * .5 + k * PI2 / 4 + sd; S_ = U * np.cos(a)[:, None] + Q * np.sin(a)[:, None]; N_ = np.cross(T, S_); v = (C[:, None] + S_[:, None] * (x[None] * W_[:, None])[..., None] + N_[:, None] * (.30 * W_[:, None] * np.cos(x * 2.4 + 6 * t[:, None] + sd))[..., None]).reshape(-1, 3); putx(MIS, v, gridx(n, m), np.c_[np.repeat(t, m) * .98 + .01, (np.tile(x * .5 + .5, n) + (int(sd * 7 + k) % 2)) / 2], w)
def _pack(M, one): return dict(v=np.vstack(M[0]), n=kit.normals(np.vstack(M[0]), np.vstack(M[1])), uv=np.vstack(M[2]), f=np.vstack(M[1]), w=np.vstack([one(n, w) for w, n in M[3]]))
def _im(q): return (srgb(np.clip(q, 0, 1)) * 255 + .5).clip(0, 255).astype(np.uint8)
def venomx(one, S=512):
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); R = lambda cs, q: ramp(cs, np.clip(q, 0, 1).ravel()).reshape(S, S, 3); g = R(['#f3ff8a', '#d4fb4c', '#98ee3a', '#48d468', '#1fa08a', '#0f5a78'], y); g = mix(g, V(1, 1, 1), .8 * np.exp(-((x - .13) / .025) ** 2 - ((y - .62) / .10) ** 2)); c, e = g * .82, g * (.34 - .14 * y)[..., None]; L = (x >= .40) & (x < .69); g = R(STEM, y); c[L] = g[L]; e[L] = (g * (.05 + .30 * smooth(.6, 1., y))[..., None])[L]; L = x >= .69; xs = np.abs((x - .84) / .14); g = R(LEAF, y * .8 + .2 * xs); g = mix(g, X_LINE, .8 * np.maximum(smooth(.10, .03, xs), smooth(.86, .97, xs))); c[L] = g[L]; e[L] = (g * .06)[L]
    print('venom', sum(len(q) for q in SOL[1])); return dict(name='venom', color=Image.fromarray(_im(c)), emit=Image.fromarray(_im(e)), rough=.35, double=True, **_pack(SOL, one))
def hazex(one, S=512):
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); b_ = (y * 2) % 1; k = (y > .5) * 1.; wv = b_ + .13 * np.sin(x * 15 + 3 * k) + .06 * np.sin(x * 37 + 1); n1 = noise3(np.c_[x.ravel() * 9 + 5 * k.ravel(), wv.ravel() * 3.2, k.ravel() * 3], 1., 3).reshape(S, S); n2 = noise3(np.c_[x.ravel() * 5, wv.ravel() * 11, k.ravel() * 7 + 2], 1., 3).reshape(S, S); al = smooth(0, .42, b_) * smooth(1, .58, b_) * smooth(0, .06, x) * smooth(1., .45, x) * (.12 + .88 * smooth(.36, .68, .7 * n1 + .3 * n2)) * MISTA; c = ramp(MIST, np.clip(x * .95 + .25 * (n1 - .5), 0, 1).ravel()).reshape(S, S, 3)
    return dict(name='hazex', color=Image.fromarray(np.dstack([_im(c), (al.clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(_im(c * .30)), rough=.9, blend=True, double=True, **_pack(MIS, one))
_wx = kit.write_glb
def write_glbx(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wx(path, bones, parts + [venomx(one), hazex(one), glasspud(bn, bi, one, 512)], quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] in ('hazex', 'glasspud'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glbx; K.extra = list(getattr(K, 'extra', [])) + [lambda bn, bi, one, S: venomx(one), lambda bn, bi, one, S: hazex(one), glasspud]
def Rmx(p, y, r): cx, sx, cy, sy, cz, sz = np.cos(p), np.sin(p), np.cos(y), np.sin(y), np.cos(r), np.sin(r); return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1.]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
def posed(bone, p):  # where a point of the rest pose is in the picture
    pr = {q[0]: q[1] for q in K.b.bones}; a_ = {q[0]: np.asarray(q[2], float) for q in K.b.bones}; ch = []; n = bone
    while n: ch.append(n); n = pr[n]
    R, o, pm = np.eye(3), None, None
    for m in ch[::-1]: o = a_[m] if o is None else o + R @ (a_[m] - a_[pm]); R = Rmx(*K.pose.get(m, [0, 0, 0])) @ R; pm = m
    return o + R @ (np.asarray(p, float) - a_[bone])
def toperch(p): return Rmx(*K.pose.get('root', [0, 0, 0])).T @ np.asarray(p, float)  # a place in the picture, for things on the ground
def sproutx(x, z_, L_, sg, face):  # a strange sprout that curls up where venom fell
    t = np.linspace(0, 1, 40); fi = PI2 / 4 + sg * PI2 * 1.35 * np.clip((t - .30) / .70, 0, 1) ** 1.5; dx = np.cumsum(np.c_[np.cos(fi), np.sin(fi)] * (L_ * 2.6 / 40 * (1 - .78 * t))[:, None], 0); ax = V(np.cos(face), 0, -np.sin(face)); C = V(x, -.004, z_) + ax * dx[:, :1] + V(0, 1, 0) * dx[:, 1:]; Rr = Rmx(*K.pose.get('root', [0, 0, 0])).T; C2 = C @ Rr.T; tubex(C2, L_ * np.interp(t, [0, .2, .9, 1], [.085, .062, .032, .044]), 'perch')
    for j, s2 in ((6, 1), (10, -1), (14, 1), (18, -1)): d_ = unit(ax * s2 + V(0, .5, 0)) @ Rr.T; q = C2[j]; tt = np.linspace(0, 1, 5); tubex(q + d_ * (tt * L_ * .20)[:, None], L_ * .034 * (1 - .96 * tt), 'perch', .42, .66, 5)
    for s2 in (1, -1): d_ = unit(ax * .8 * s2 + V(0, .55, 0) + np.cross(ax, V(0, 1, 0)) * .45 * s2) @ Rr.T; leafx(C2[4], d_, L_ * .72, L_ * .17, V(0, 1, .4), 'perch')
STEM, LEAF, X_LINE = ['#2a1850', '#4a2688', '#7d38d0', '#b8ff4a'], ['#2a1850', '#4a2688', '#7d38d0'], hexc('#c79bff'); MIST, MISTA = ['#f0ffa0', '#c4f86a', '#92e870', '#b49cf6', '#d0aaff'], 1.
for i, L_ in ((1, .30), (2, .36), (3, .42), (4, .42), (5, .50)):  # warm breath that slips out at the necks of the flasks and curls up
    a = J[i]; sd = 1 if i % 2 else -1; wispx([a + V(.05 * sd, .03, 0), a + V(.085 * sd, .08 + .1 * L_, -.01), a + V(.055 * sd, .06 + .45 * L_, -.03), a + V(.10 * sd, .05 + .75 * L_, -.045), a + V(.06 * sd, .05 + 1.1 * L_, -.05)], [.024, .056, .076, .082, .046], f'tail{i}', i * .9)
q_ = e_[-1] - V(0, r_ * 2.95, 0); y0 = posed('tail5', q_)[1]; y = .075
for k in range(2): dropx(q_ - V(0, y, 0), .0165 - .0018 * k, 'tail5', 1.8, n=7, m=8); y += .075 + .022 * k
for x, z_, R_, sd in ((-.30, 1.04, .115, 2.), (-.50, .90, .044, 5.), (-.10, 1.16, .036, 8.), (.72, .84, .062, 3.)): puddlex(V(x, 0, z_), R_, sd)  # where the sting has been
for x, z_, k, sd in ((-.30, 1.04, 1., .4), (-.34, 1.02, .8, 2.3), (.72, .84, .6, 1.2)): wispx([V(x, .01, z_), V(x + .05 * k, .08 * k, z_), V(x - .03 * k, .15 * k, z_ - .01), V(x + .03 * k, .24 * k, z_ - .02)], [.05 * k, .055 * k, .05 * k, .026 * k], 'perch', sd)
from wonder import wonder
wonder(K, power='tail5', trace='bubbles', colors=['#53308c', '#8cec1c', '#eaffb0'])
K.save(res=.0068, tris=40000, head_tex=1.6)
