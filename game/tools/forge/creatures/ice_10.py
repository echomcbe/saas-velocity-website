"""ICE 10. PUFFALIER, the Knight of the Sea Cliffs.
ONE IDEA: a puffin knight whose armour grew on it: his beak is a tall shield of clear blue ice with a slow aurora frozen inside and one warm spark deep in it; at shoulder, breast and paddles
his feathers lie broad and turn into thin clear plates; one paddle blade is held across the breast in salute; a long cape of frosted feathers.
Power: the beak, Banded Beak and Nested Rings.
ANIMAL: puffin. Upright stout egg, big round head, pale face with the dark triangle round great amber eyes. COLOUR: deep sea navy, snow, clear glacier; one spark of orange.
DIFFERS: the small proud one of the class."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
K = Frost('ice_10'); S = K.film; b = K.b; B = b.bone; tn = K.tint; rg = np.random.default_rng(10); K.shade = (.60, .64, .90)
tn('lid', ['#141f4c', '#121d48', '#121d48']); tn('claw', ['#8fd4f2', '#e8fbff', '#ffffff'], glow=(.1, .35), rough=.12); tn('quill', ['#2a5aa8', '#8fd8f6', '#f2feff'], glow=(.08, .3), rough=.2); tn('rim', ['#bfeeff', '#eafcff', '#bfeeff'], glow=(.2, .25), rough=.1)
H = 1.0; hc = V(0, .99, .085); K.H, K.hc, K.S, K.L = H, hc, .8, .25; h = K.h; K.nb = V(0, .72, .02); K.nk = [K.nb, hc]; K.tail = [V(0, .26, -.26), V(0, .18, -.40)]
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, .30, -.02)); B('spine', 'hips', V(0, .43, 0)); B('chest', 'spine', V(0, .57, .02)); B('neck', 'chest', K.nb); B('head', 'neck', h(0, -.12, -.03)); B('jaw', 'head', h(0, -.09, .12)); B('tail0', 'hips', V(0, .28, -.22))
b.ell('hips', V(0, .34, -.03), [.215, .225, .225], .07); b.ell('chest', V(0, .57, .060), [.262, .245, .242], .09); b.cap('neck', V(0, .68, .03), h(0, -.07, -.02), .185, .180, .08); b.slab('tail0', V(0, .30, -.20), V(0, .19, -.38), .10, .08, V(0, 1, .4), .35, .05)
J0, J1, J2 = V(.215, .640, .005), V(.305, .465, .030), V(.350, .170, -.005)      # shoulder, wrist, tip of the paddle (rest)
K.pair('wa', 'chest', J0); K.pair('wb', 'wa', J1); b.cap('waR', J0, J1, .070, .046, .045); b.cap('wbR', J1, lerp(J1, J2, .45), .046, .022, .025)
K.pair('ba', 'hips', V(.12, .20, 0)); b.cap('baR', V(.115, .24, 0), V(.145, .055, .03), .060, .034, .025)
toes = [V(.152 + .135 * np.sin(a), .022, .045 + .165 * np.cos(a)) for a in (-.55, .08, .72)]
for q in toes: b.cap('baR', V(.145, .038, .03), q, .030, .019, .02)
for i in range(2): b.slab('baR', V(.147, .024, .05), (toes[i] + toes[i + 1]) / 2 * V(1, 1, .93), .032, .058, V(0, 1, 0), .28, .012)
e, cc = K._e, K._c; K.nz = .2
e('head', (0, .012, -.005), (.252, .245, .242), .05); e('head', (.100, -.062, .070), (.140, .128, .125), .08)
lids_ = K.lids; K.lids = lambda L_, pal, bone='head', k=1.06, out=1.12: lids_(L_, pal, bone, k=1.035, out=1.01)
orb(K, (.152, .038, .156), (.54, .03, .84), .090, ['#7a3404', '#d87810', '#ffb834', '#fff0b0'], pupil=.42, lid='lid', tall=1.0, opn=1.02, tilt=0, lit=1.95, top=.56)
# ================================================================ the pose: breast out, head high, the left paddle across the breast
chest_p = [-.10, 0, 0]; K.pose = dict(chest=chest_p, head=[-.04, .40, .02]); M_ = V(-1, 1, 1)
G2 = aim_chain(K, ['waL', 'wbL'], [J0 * M_, J1 * M_, J2 * M_], [(-.74, -.42, .52), (-.46, .06, .88)], G0=eulerm(*chest_p))
K.pose['waR'] = [.16, 0, .12]; K.pose['wbR'] = [.08, 0, .06]
# ================================================================ the beak: a tall shield of clear blue ice
U_ = [0, .2, .45, .7, .9, 1]; pz = pch(U_, [.150, .272, .392, .486, .548, .570]); ptop = pch(U_, [.110, .122, .092, .025, -.060, -.138]); pbot = pch(U_, [-.205, -.228, -.222, -.196, -.166, -.142]); pmid = pch(U_, [-.078, -.090, -.104, -.120, -.136, -.139]); pw = pch(U_, [.112, .108, .090, .062, .030, .001])
def sm_(u): return (ptop(u) - pmid(u)) / np.maximum(ptop(u) - pbot(u), 1e-4)
def aurora(t, x):
    s = (x + 1) / 2; n = nz(t, x, 2.0, 2.2, 3, 3) - .5; n2 = nz(t, x, 5., 1.4, 9, 3) - .5
    ph = 2.3 * t + .24 * np.sin(5.2 * s + 2.0 * t) + .45 * n; c = R3(['#0a2a86', '#1560c8', '#35c8e6', '#7df0c4', '#3aa8ee', '#4a4ad8', '#8a78f0', '#3f8ee8', '#a8e8ff', '#eefcff'], np.clip(ph / 2.5 + .03, 0, 1))
    c = mix(c, hexc('#d8fbff'), .45 * smooth(.20, .45, n2) * smooth(.1, .5, t))      # veils inside the ice
    edge = np.maximum(smooth(.11, .0, s), smooth(.89, 1.0, s)); c = mix(c, hexc('#e6fbff'), .85 * edge)
    seam = s - sm_(t); c = mix(c, hexc('#08185a'), smooth(.030, .008, np.abs(seam + .012))); c = mix(c, hexc('#dff8ff'), .8 * smooth(.022, .006, np.abs(seam - .028)))
    d = np.hypot((t - .34) / .19, (s - .36) / .17); halo_ = np.exp(-d * d * 1.3); core = np.exp(-d * d * 9)
    c = mix(c, hexc('#ff8a1c'), np.clip(halo_ * 1.15, 0, 1)); c = mix(c, hexc('#ffe9a8'), core)
    em = c * (.20 + .14 * edge + .55 * halo_ + .6 * core)[..., None]; return c, np.ones(t.shape), em
S.tex('beak', 256, 256, aurora, blend=False, rough=.06)
def loft(s0, s1, bone, n):
    u = np.linspace(0, 1, 15); q = np.linspace(0, 1, n); a0, a1 = (np.broadcast_to(s0(u) if callable(s0) else s0, u.shape), np.broadcast_to(s1(u) if callable(s1) else s1, u.shape)); s = a0[:, None] + (a1 - a0)[:, None] * q[None]
    y = ptop(u)[:, None] + (pbot(u) - ptop(u))[:, None] * s; x = pw(u)[:, None] * np.sin(PI * np.clip(s, .0, 1.) ** 1.3) ** .48; z = pz(u)[:, None] - .030 * ((s - sm_(u)[:, None]) ** 2) * u[:, None]
    P = np.stack([x * H, hc[1] + y * H, hc[2] + z * H], -1); Nn = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0)); Nn = unit3(Nn.reshape(-1, 3)).reshape(P.shape); Nn = Nn * np.sign(Nn[7, n // 2, 0] or 1.)
    S.grid('beak', P, Nn, np.tile(u[:, None], (1, n)), s, bone, True); return P
Pu = loft(0., sm_, 'head', 9); Pl = loft(sm_, 1., 'jaw', 7)
for C_ in (Pu[:, 0], Pl[:, -1]): K.rope(C_, [.009, .010, .009, .007, .004, .001], 'rim', 'head' if C_[5, 1] > hc[1] + pmid(.3) else 'jaw', seg=6, up=V(1, 0, 0))
u_ = np.linspace(0, 1, 13); K.rope(np.c_[pw(.02) * np.sin(PI * u_ ** 1.3) ** .48 * 1.04, hc[1] + lerp(ptop(.04), pbot(.04), u_), np.full(13, hc[2] + pz(.04))], [.006, .014, .016, .016, .014, .006], 'rim', 'head', seg=7, up=V(0, 0, 1), mirror=True)
# ================================================================ feathers as painted pieces
def grad(cs, glow, al=(1., 1.), rimc=None):
    def paint(t, x):
        c = R3(cs, t); ax = np.abs(x)
        if rimc is not None: c = mix(c, hexc(rimc), smooth(.55, .95, ax) * smooth(.15, .6, t)); c = mix(c, hexc(rimc), .6 * smooth(.14, .0, ax) * smooth(.2, .7, t))      # ice catches light at its edges and on its rib
        return c, lerp(al[0], al[1], smooth(.4, 1, t)), c * (glow * smooth(.2, .95, t))[..., None]
    return paint
S.tex('dnv', 128, 16, grad(['#0c1540', '#14245c', '#213a7e', '#3a62ac'], .02), blend=False, rough=.8)
S.tex('dwh', 128, 16, grad(['#e0e9fc', '#f2f6ff', '#fdfeff', '#ffffff'], .14), blend=False, rough=.85)
S.tex('plate', 256, 32, grad(['#122462', '#1c4a9c', '#4fb4ea', '#b4eafc'], .30, (1., .86), '#eafcff'), blend=True, rough=.08)
S.tex('blade', 256, 32, grad(['#1c4a9c', '#3c9ce4', '#96e2fa', '#f0fdff'], .40, (1., .80), '#f4feff'), blend=True, rough=.05)
S.tex('cape', 256, 32, grad(['#8ea6e0', '#d4e2fc', '#ffffff', '#c6ecfc', '#74c8f0'], .14, rimc='#ffffff'), blend=False, rough=.6)
S.tex('frost', 256, 32, grad(['#f2f8ff', '#c6ecfc', '#6fc6f0', '#e8fcff'], .32, (1., .92), '#ffffff'), blend=True, rough=.08)
def plate(tex, p, d, n, L_, w, bone, shape=(.62, 1., .80, .05), curl=.10, mirror=True):
    """One broad feather: twelve triangles, a raised rib, lifting a little at the tip."""
    d = unit(V(*d)); n = unit(V(*n) - d * (V(*n) @ d)); q = np.cross(d, n); t = np.linspace(0, 1, len(shape)); C = V(*p) + d * (t * L_)[:, None] + n * (curl * L_ * t ** 2)[:, None]; X = np.array([-1., 0, 1]); W = np.array(shape) * w
    G = C[:, None] + q[None, None] * (W[:, None] * X[None])[..., None] + n * (W * .30)[:, None, None] * (X == 0)[None, :, None]; Nn = unit3(n + .35 * X[:, None] * q); S.grid(tex, G, np.tile(Nn[None], (len(t), 1, 1)), np.tile(t[:, None], (1, 3)), np.tile(X[None] * .5 + .5, (len(t), 1)), bone, mirror)
def on(p, off=0.):
    q, n = K.snug(V(*p), 5); return q[0] + n[0] * off, n[0]
# ---- down: short soft rounded feathers over the whole body, shaded like the skin under them, so no tiles show
def roots(lo, hi, keep, gap, n0, seed):
    g = np.random.default_rng(seed); P = g.uniform(lo, hi, (n0, 3)); P = P[np.abs(field(K.base, P)) < .035]
    for _ in range(9): P = P - grads(K.base, P) * field(K.base, P)[:, None] * .9
    P = P[(np.abs(field(K.base, P)) < .002) & (P[:, 0] > .004)]; P = P[keep(P)]; r = gap(P); T_ = cKDTree(P); dead = np.zeros(len(P), bool); kp = []
    for k in range(len(P)):
        if not dead[k]: kp.append(k); dead[T_.query_ball_point(P[k], r[k])] = True
    return P[kp]
EYE = V(.150, .038, .158)
def tri_m(q):      # the puffin's dark triangle round the eye, with its streak running back
    dz = q[:, 2] - .155; dy = q[:, 1] - .040; return np.abs(dz) / np.where(dz > 0, .112, .240) + np.abs(dy + .08 * np.minimum(dz, 0)) / np.where(dy > 0, .146, .118)
def qa(P): return np.c_[np.abs(P[:, 0] - 0) / H, (P[:, 1:] - hc[1:]) / H]
def whitem(P):
    q = qa(P); face_ = smooth(1.08, .92, np.linalg.norm((q - V(.130, -.020, .13)) / V(.215, .220, .26), axis=1) + .0) * smooth(.95, 1.10, tri_m(q)) * (P[:, 1] > .76)
    belly = smooth(-.06, .06, P[:, 2] - .035 - .28 * np.abs(P[:, 0])) * smooth(.70, .62, P[:, 1]) * smooth(.25, .20, np.abs(P[:, 0])); return np.maximum(face_, belly)
def bk(P): q = qa(P); return (P[:, 1] > .14) & (np.linalg.norm((q - EYE) / V(.105, .105, .12), axis=1) > 1) & ~((q[:, 2] > .14) & (q[:, 0] < .10) & (q[:, 1] > -.22) & (q[:, 1] < .13))
P = roots((0, .12, -.45), (.45, 1.28, .50), bk, lambda P: np.where(P[:, 1] > .80, .033, .042), 90000, 5); N = grads(K.base, P); face = P[:, 1] > .80; q = qa(P)
d = np.tile(V(0, -1, -.35), (len(P), 1)); d[face] = unit3((P - (hc + V(0, .02, .25) * H))[face] * V(1.8, 1., .6)) + V(0, -.25, -.5); d = unit3(d - N * (d * N).sum(1, keepdims=True)); Bn = unit3(np.cross(d, N))
isw = whitem(P) > .5; soft = isw & ~face; L = np.where(face, .066, np.where(soft, .145, .125)) * rg.uniform(.85, 1.2, len(P)); W = L * np.where(soft, .21, .26); X = np.array([-1., 0, 1]); print('down', len(P) * 2)
C = [P - N * .006]
for t_, hgt in ((.5, .005), (1., .006)):
    c = P + d * (L * t_)[:, None]; fl = field(K.base, c); C.append(c - grads(K.base, c) * (fl - hgt * np.where(face, .7, np.where(soft, .35, 1.)))[:, None])
NB_ = [grads(K.base, c) for c in C]
bn = np.select([P[:, 1] > .78, P[:, 1] > .42], ['head', 'chest'], 'hips')
for i in range(len(P)):
    G = np.stack([C[k][i] + Bn[i] * (W[i] * s_ * X)[:, None] for k, s_ in enumerate((.80, 1., .42) if soft[i] else (.80, 1., .0))]); Nn = np.stack([np.tile(NB_[k][i], (3, 1)) for k in range(3)])
    S.grid('dwh' if isw[i] else 'dnv', G, Nn, np.tile(np.array([0, .55, 1.])[:, None], (1, 3)), np.tile(X[None] * .5 + .5, (3, 1)), str(bn[i]), True)
# ---- armour of feathers: a gorget along the edge of the breast, three rows on each shoulder
for i in range(9):
    u = i / 8.; p, n = on((lerp(.018, .235, u), .715 - .02 * u - .10 * u * u, lerp(.30, .06, u ** 1.3)), .022); plate('plate', p, (lerp(-.05, .45, u), -1, lerp(.18, -.1, u)), n, lerp(.135, .115, u), .040, 'chest', curl=.06)
for row, (yy, n_, Ln, off) in enumerate(((.745, 6, .135, .030), (.695, 7, .165, .045), (.645, 6, .190, .058))):
    for i in range(n_):
        u = i / (n_ - 1.); a = lerp(-2.25, -.55, u) if False else lerp(.55, 2.45, u); p, n = on((.235 * np.sin(a) + .02, yy, .235 * np.cos(a) + .02), off * .6); plate('plate', p, unit(V(.60, -1, -.15 - .25 * u)), n, Ln * rg.uniform(.92, 1.08) * (1 - .15 * abs(u - .5)), .050, 'chest', curl=.16)
# ---- the paddles: broad feathers along arm and hand that run out into clear blades
def wing(sx, nrm, out=0.):
    m = V(sx, 1, 1); j0, j1, j2 = J0 * m, J1 * m, J2 * m; bn_a, bn_b = ('waR', 'wbR') if sx > 0 else ('waL', 'wbL'); n = unit(nrm); hand = unit(j2 - j1); acr = unit(np.cross(n, hand)); acr = acr * (1 if acr[2] < 0 else -1)      # acr: towards the trailing edge
    for side_ in (1, -1):
        nn = n * side_
        for row, (cnt, a_, c_, Ln, w_, lift) in enumerate(((6, j0, j1, .150, .048, .062), (5, lerp(j0, j1, .75), lerp(j1, j2, .30), .170, .046, .050))):
            for i in range(cnt):
                u = i / (cnt - 1.); p = lerp(a_, c_, u) + nn * (lift + out - .006 * i) + acr * (.010 + .02 * rg.random()); plate('dnv' if row == 0 else 'plate', p, unit(hand + acr * (.45 - .25 * u)), nn, Ln * rg.uniform(.9, 1.1), w_, bn_a if row == 0 else bn_b, curl=-.04, mirror=False)
    sc = .55 if sx > 0 else .50
    for i, (spread, ln, st, w_) in enumerate(((-.16, .50, .10, .050), (.02, .45, .08, .050), (.22, .36, .06, .046), (.42, .27, .04, .040), (.66, .19, .02, .034))):
        p = lerp(j1, j2, st) + acr * (.016 * i) + n * (.030 + out - .007 * i); plate('blade', p, unit(hand + acr * spread), n, ln * sc, w_, bn_b, shape=(.55, .95, 1., .86, .55, .02), curl=0., mirror=False)
    K.rope(line([j0 + n * .06, j1 + n * .055, j1 + hand * .14 + n * .035, j1 + unit(hand - acr * .16) * .55 + n * .03], 14), [.012, .011, .008, .001], 'rim', bn_b if False else bn_a, seg=6, up=n) if False else None
    if sx > 0: K.rope(line([lerp(j1, j2, .12) + n * .042, j1 + unit(hand - acr * .15) * .30 + n * .034, j1 + unit(hand - acr * .16) * .58 + n * .030], 12), [.011, .009, .006, .001], 'rim', bn_b, seg=6, up=n)
wing(1, (1, .25, .35)); wing(-1, G2.T @ unit(V(.12, -.05, 1)), .050)
# the guard: a long blade of clear ice, held out beside the body, clear of it, tip up
Gc = eulerm(*chest_p); G1 = eulerm(*K.pose['waL']) @ Gc; m_ = V(-1, 1, 1); piv = V(0, .57, .02); wr = piv + Gc @ (J0 * m_ - piv) + G1 @ ((J1 - J0) * m_)      # where the wrist is after the pose
def back_(q): return J1 * m_ + G2.T @ (V(*q) - wr)      # a place as one sees it -> where to build it on the paddle's bone
hand_ = wr + G2 @ (unit(J2 * m_ - J1 * m_) * .17); print('wrist', np.round(wr, 3), 'hand', np.round(hand_, 3))
def ice(t, x):
    a = x * PI; ed = np.abs(np.sin(a)); run = nz(t, x, 2.0, 5., 4, 3) - .5
    c = R3(['#0e2c80', '#1c66c8', '#44b4ea', '#a4e8fc', '#f4feff'], .16 + .55 * t + .55 * run + .28 * np.cos(a)); c = mix(c, hexc('#ffffff'), np.clip(smooth(.90, .99, np.abs(np.cos(a * .5 + 0))) * 0 + smooth(.93, 1.0, ed) + .7 * smooth(.9, 1, t), 0, 1)); return c, np.ones(t.shape), c * (.30 + .30 * smooth(.93, 1.0, ed))[..., None]
S.tex('sword', 256, 64, ice, blend=False, rough=.05)
d_ = unit(V(-.30, .93, .16)); foot = hand_ - d_ * .06; LB = .68; q_ = unit(np.cross(d_, V(.16, 0, 1))); f_ = unit(np.cross(q_, d_)); f_ = f_ if f_[2] > 0 else -f_
tq = np.array([0, .10, .16, .34, .60, .80, .92, 1.0]); wd = np.array([.022, .030, .070, .082, .074, .056, .032, .001])
G = np.array([[back_(foot + d_ * LB * t + q_ * w * cx + f_ * w * .30 * cz) for cx, cz in ((1, 0), (0, 1), (-1, 0), (0, -1), (1, 0))] for t, w in zip(tq, wd)])
for k in range(4):      # four flat faces, each with its own light
    P_ = G[:, k:k + 2]; nn = unit3(np.cross(P_[2, 1] - P_[2, 0], P_[3, 0] - P_[2, 0])[None])[0]; mid = P_[2].mean(0) - G[2, :4].mean(0); nn = nn if nn @ mid > 0 else -nn
    S.grid('sword', P_, np.tile(nn, (8, 2, 1)), np.tile(tq[:, None], (1, 2)), np.tile(np.array([k / 4., (k + 1) / 4.])[None], (8, 1)), 'wbL')
for sd in (1, -1):      # the guard of the hilt: two short points
    c0 = foot + d_ * LB * .12; plate('plate', back_(c0), unit(G2.T @ unit(q_ * sd + d_ * .35)), unit(G2.T @ f_), .14, .030, 'wbL', shape=(.8, 1., .6, .02), curl=0., mirror=False)
for k in range(5): a_ = k / 5 * 2.6 - 1.6; o = f_ * np.cos(a_) * .050 - q_ * np.sin(a_) * .050; plate('plate' if k % 2 else 'dnv', back_(hand_ + o + d_ * (.02 * k - .05) - V(-.05, .02, .06)), unit(G2.T @ unit(V(-.55, .25 + .05 * k, .5) * .4 + d_ * .1 - q_ * .5)), unit(G2.T @ unit(o)), .12, .038, 'wbL', curl=-.08, mirror=False)      # the paddle closes round the grip
# ---- the cape of frosted feathers: from the nape to the ground, wider as it falls, its hem turned to frost
def capepaint(t, x):
    u = (x + 1) / 2; rows = 7.; r = t * rows; row = np.floor(r); uu = u * 11 + .5 * (row % 2); fx = np.abs((uu % 1) - .5) * 2; edge = (r - row) - (1 - fx ** 1.6) * .55; k = (edge % 1.0)
    c = R3(['#3f62b8', '#8aa4e6', '#d8e6ff', '#ffffff'], .06 + 1.0 * k); c = mix(c, hexc('#7fd0f4'), smooth(.55, 1.0, t) * .65); c = mix(c, hexc('#ffffff'), smooth(.10, .02, fx) * .5)
    c = mix(c, hexc('#2f8ad8'), smooth(.86, .96, np.abs(x))); c = mix(c, hexc('#f2fdff'), np.clip(smooth(.95, .99, np.abs(x)) + smooth(.95, .99, t), 0, 1)); return c, np.ones(t.shape), c * (.08 + .12 * smooth(.6, 1, t))[..., None]
S.tex('mantle', 384, 256, capepaint, blend=False, rough=.6)
def mantle():
    nu, m = 43, 15; u = np.linspace(-1, 1, nu); pt = np.abs(((u * 5.25 + .5) % 1) - .5) * 2; G = np.zeros((m, nu, 3))      # pt: 0 at the middle of a hem point, 1 between two
    for j, v in enumerate(np.linspace(0, 1, m)):
        hw = np.interp(v, [0, .2, .5, .8, 1], [.22, .40, .58, .76, .90]); x = hw * np.sin(u * 1.35) / np.sin(1.35)
        y = np.interp(v, [0, .2, .5, .8, .9, 1], [.765, .61, .31, .050, .022, .015]) - .035 * u * u * (1 - v)
        zc = np.interp(v, [0, .2, .5, .8, 1], [-.17, -.31, -.45, -.58, -.86]); ze = np.interp(v, [0, .2, .5, .8, 1], [-.02, -.02, -.01, -.04, -.16]); z = lerp(zc, ze, np.abs(u) ** 2.2)
        fold = np.cos(u * PI * 4.0) * .035 * smooth(.05, .6, v); z = z - fold; y = y + .012 * np.clip(fold / .035, -1, 1) * (v < .85)
        if j >= m - 2: z = z + (.085 if j == m - 1 else .03) * pt; x = x * (1 - .02 * pt)
        G[j] = np.stack([x, np.maximum(y, .012), z], 1)
    N = np.cross(np.gradient(G, axis=1), np.gradient(G, axis=0)); N = unit3(N.reshape(-1, 3)).reshape(G.shape); N = N * (-np.sign(N[7, nu // 2, 2]) or 1.); N = unit3((N + V(0, .25, 0)).reshape(-1, 3)).reshape(G.shape)
    tt, xx = np.meshgrid(np.linspace(0, 1, m), (u + 1) / 2, indexing='ij'); v_ = tt
    S.grid('mantle', G, N, tt, xx, [('chest', 1 - smooth(.15, .75, v_)), ('hips', smooth(.15, .75, v_))])
mantle()
def capefeather(p0, end, w, tex, bone, out):
    p0, end = V(*p0), V(*end); mid = lerp(p0, end, .45) + V(*out); t = np.linspace(0, 1, 5); C = (1 - t)[:, None] ** 2 * p0 + (2 * t * (1 - t))[:, None] * mid + (t ** 2)[:, None] * end
    T_ = unit3(np.gradient(C, axis=0)); n = unit(V(end[0] * 1.2, .25, -1)); Q = unit3(np.cross(T_, n)); X = np.array([-1., 0, 1]); W = np.array([.60, 1.05, 1.15, .85, .06]) * w
    G = C[:, None] + Q[:, None] * (W[:, None] * X[None])[..., None] + n * (W * .25)[:, None, None] * (X == 0)[None, :, None]; Nn = unit3((n + V(0, .25, 0) + .3 * X[:, None, None] * Q[None, :]).transpose(1, 0, 2).reshape(-1, 3)).reshape(5, 3, 3)
    S.grid(tex, G, Nn, np.tile(t[:, None], (1, 3)), np.tile(X[None] * .5 + .5, (5, 1)), bone, False)
for i in range(11):      # a collar of long feathers over its top
    u = lerp(-1, 1, i / 10.); p0 = V(.20 * u, .775 - .05 * u * u, -.13 - .07 * (1 - u * u)); end = V(.36 * u, .52 + .04 * u * u + rg.uniform(-.02, .02), -.38 + .24 * u * u)
    capefeather(p0, end, .062, 'cape' if i % 2 else 'frost', 'chest', (.03 * u, .03, -.10))
# ================================================================ the plume: long frost feathers swept back from the brows
S.tex('plume', 256, 64, lambda t, x: (lambda st: (lambda c: (c, np.ones(t.shape), c * (.10 + .16 * smooth(.5, 1, t))[..., None]))(mix(R3(['#1f62c0', '#48aee8', '#a8e2fa', '#eefbff', '#ffffff'], t * .9 + .08 + .55 * st), hexc('#ffffff'), smooth(.20, .02, np.abs(x)) * .5)))(nz(t, x, 1.5, 9., 6, 3) - .5), blend=False, rough=.45)
CREST = [(0, .185, .150), (0, .400, .060), (0, .520, -.170), (0, .525, -.460), (0, .445, -.730), (0, .320, -.940), (0, .170, -1.090)]
def plume(off, ln, w, ph):
    C = line([h(*p) for p in CREST], 40); n = 9; q = np.linspace(0, ln, n); C = np.array([C[int(round(a * 39))] for a in q]); t = np.linspace(0, 1, n)
    C = C + np.c_[off[0] * np.sin(PI * np.clip(t * .85, 0, 1)) + off[0] * t * .4, off[1] * smooth(0, .35, t), np.zeros(n)]
    C[:, 0] += .40 * smooth(.12, 1., t) ** 1.4
    T_ = unit3(np.gradient(C, axis=0)); Q = unit3(np.cross(T_, V(1., 0, 0))); X = np.array([-1., 0, 1]); W = np.interp(t, [0, .18, .42, .66, .86, 1], [.35, .90, 1.15, .95, .55, .02]) * w
    G = C[:, None] + Q[:, None] * (W[:, None] * X[None])[..., None]; G[:, 1, 0] += W * .42 * (1 if off[0] >= 0 else -1)
    N = np.stack([unit3(np.tile(V(1. if off[0] >= 0 else -1., .25, 0), (n, 1)) + .45 * x * Q) for x in X], 1); S.grid('plume', G, N, np.tile(t[:, None], (1, 3)), np.tile(X[None] * .5 + .5, (n, 1)), 'head')
for sd in (1, -1):
    for off, ln, w, ph in (((.012, .000), 1.0, .100, 0), ((.050, -.050), .88, .078, 1), ((.030, .045), .80, .066, 2), ((.072, -.105), .66, .056, 3)): plume((off[0] * sd, off[1]), ln * (1 if sd > 0 else .97), w, ph)
# ---- frost claws
for q in toes: d_ = unit(q - V(.145, .03, .03)); K.crystal(q + d_ * .004 + V(0, -.004, 0), unit(d_ + V(0, -.25, 0)), .058, .011, 'claw', 'baR', sides=5)
# ================================================================ paint
def mix3(n, c): return np.broadcast_to(hexc(c), (n, 3))
def white(A, N, q, P): return whitem(P), '#fbfdff', .05
def marks(A, N, q, P): x = qa(P); return smooth(1.06, .90, tri_m(x)) * (P[:, 1] > .76) * (x[:, 2] > -.09), '#121d48', .0
def feet(A, N, q, P): return smooth(.135, .105, A[:, 1]), mix(mix3(len(P), '#2c3858'), hexc('#5a709c'), smooth(.1, .9, N[:, 1])), .0
K.coat('#101a44', '#172a62', '#24407e', 'feather', .035, .35, tone=.05, gap=.12, marks=[white, marks, feet])
K.extra = dict(lid='#1a2650')
from wonder import wonder
wonder(K, trace='frost', power='jaw', reach=.40)
from solid import solid; solid(K)
K.save(res=.0060, tris=6400)
