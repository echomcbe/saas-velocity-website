"""ICE L2. YETHARON, the King Who Walks Alone.
ONE IDEA: a snow king who carries a mountain. His back and shoulders are its ridge; it starts at his brow as one frozen waterfall flung upward, the snow of his fur falls from it like slopes,
spindrift blows off the summit, and asleep he is a mountain. His forearms are old clear glacier with one thing frozen in each since the beginning: a feather of light, a star flower.
Power: the glacier fists, Glacier Knuckles and Half a Mountain.
ANIMAL: snow ape, knuckle walker, calm slate face in a ruff. COLOUR: snow white, slate, glacier blue. DIFFERS: the only giant ape; a mountain with a face."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
from forge import field, grads
K = Frost('ice_L2'); S = K.film; b = K.b; B = b.bone; tn = K.tint; rg = np.random.default_rng(22); K.shade = (.60, .66, .92)
tn('ice', ['#0b3488', '#1668c4', '#2fa8e6', '#7cdcf6', '#e4fcff'], glow=(.20, .34), rough=.08); tn('frost', ['#8fc0ee', '#d8f4ff', '#ffffff'], glow=(.08, .25), rough=.25); tn('lid', ['#3d4d74', '#506596', '#6880ac'])
H = 1.66; hc = V(0, 2.34, .80); K.H, K.hc, K.S, K.L = H, hc, 2.1, .5; h = K.h; K.nb = V(0, 2.10, .34); K.nk = [K.nb, hc]; K.tail = [V(0, .95, -.95), V(0, .85, -1.05)]
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, .98, -.58)); B('spine', 'hips', V(0, 1.36, -.32)); B('chest', 'spine', V(0, 1.76, .02)); B('neck', 'chest', K.nb); B('head', 'neck', h(0, -.06, -.14)); B('jaw', 'head', h(0, -.11, .02))
b.ell('hips', V(0, .98, -.58), [.42, .36, .40], .12); b.ell('spine', V(0, 1.36, -.30), [.52, .44, .48], .16); b.ell('chest', V(0, 1.80, .04), [.74, .52, .52], .16); b.ell('chest', V(0, 2.14, -.08), [.54, .34, .42], .2); b.cap('neck', V(0, 2.02, .24), h(0, -.02, -.10), .36, .27, .16)
b.ell('chest', V(.62, 1.98, .08), [.40, .37, .38], .14); b.ell('chest', V(-.62, 1.98, .08), [.40, .37, .38], .14)
# the mountain: (bone, foot, top, radius) of its peaks, from the brow over the head to the hips; x > 0 is mirrored
PEAKS = [('head', (0, 2.54, 1.01), (0, 2.96, .74), .105), ('head', (.095, 2.55, .98), (.22, 2.86, .70), .072), ('head', (0, 2.62, .86), (0, 3.16, .42), .150), ('head', (.14, 2.60, .76), (.34, 2.98, .34), .100),
         ('head', (0, 2.56, .62), (0, 3.22, .10), .190), ('neck', (0, 2.30, .30), (0, 3.24, -.26), .280), ('chest', (0, 2.05, -.10), (0, 3.78, -.66), .520),
         ('chest', (.46, 2.00, -.14), (.80, 3.20, -.56), .370), ('chest', (.70, 1.98, -.02), (1.16, 2.66, -.34), .220),
         ('spine', (0, 1.68, -.42), (0, 2.80, -1.14), .400), ('spine', (.34, 1.62, -.44), (.62, 2.26, -1.02), .230), ('hips', (0, 1.28, -.60), (0, 2.02, -1.30), .280)]
for bn_, a_, c_, r_ in PEAKS:
    if bn_ != 'head': b.cap(bn_, V(*a_), lerp(V(*a_), V(*c_), .30), r_ * .78, r_ * .46, .14)
SH, EL, WR = V(.82, 1.92, .10), V(1.14, 1.22, .14), V(1.02, .48, .66)
K.limb('f', 'chest', [SH, EL, WR], [.31, .21, .18], None, bulge=(1.25, 1.15), k=.10); K.pair('fc', 'fb', WR)
# the glacier arm: one smooth muscle that swells under the elbow, draws in at the wrist and ends in a broad ape fist; three soft twisting swells, like water that froze while it ran
ARM_T, ARM_R = [0, .14, .38, .66, .86, 1.0], [.215, .275, .325, .255, .205, .215]
armr = pch(ARM_T, ARM_R); ax_ = unit(WR - EL); e1_ = unit(np.cross(ax_, V(0, 0, 1.))); e2_ = np.cross(e1_, ax_)
ts_ = np.linspace(0, 1, 9)
for i in range(8): b.cap('fbR', lerp(EL, WR, ts_[i]), lerp(EL, WR, ts_[i + 1]), float(armr(ts_[i])), float(armr(ts_[i + 1])), .06)
for ph in (.3, 2.4, 4.5):
    tq = np.linspace(.04, 1.02, 12); C_ = [lerp(EL, WR, t) + (e1_ * np.cos(ph + 2.4 * t) + e2_ * np.sin(ph + 2.4 * t)) * (float(armr(min(t, 1))) - .030) for t in tq]
    for i in range(11): r_ = .052 * np.sin(PI * (i + .6) / 12.2) + .012; b.cap('fbR', C_[i], C_[i + 1], r_, r_, .07)
b.cap('fcR', WR, V(1.02, .36, .74), .215, .235, .07); b.ell('fcR', V(1.02, .345, .755), [.265, .215, .215], .07)
for i in range(4):      # broad soft knuckles, fingers curled under
    x = .825 + .138 * i; z = .945 - .034 * abs(i - 1.4); b.ell('fcR', V(x, .335, z), [.068, .088, .084], .022)
    b.cap('fcR', V(x, .32, z), V(x, .155, z + .014), .064, .058, .012); b.cap('fcR', V(x, .155, z + .014), V(x, .070, z - .085), .058, .048, .010)
b.cap('fcR', V(.84, .37, .70), V(.745, .215, .855), .098, .072, .06); b.cap('fcR', V(.745, .215, .855), V(.815, .105, .935), .072, .046, .030)
K.limb('b', 'hips', [(.34, .94, -.55), (.56, .54, -.26), (.52, .15, -.54)], [.31, .23, .17], None, bulge=(1.2, 1.1), k=.10); b.ell('bbR', V(.53, .11, -.36), [.21, .12, .30], .07)
for i in range(4): b.ell('bbR', V(.40 + .09 * i, .07, -.09 - .02 * abs(i - 1.5)), [.052, .055, .075], .02)
# ================================================================ the head of a snow ape: brow of bone, deep eyes, a short broad muzzle that stands forward
e, cc = K._e, K._c
e('head', (0, .060, -.070), (.200, .205, .200), .06); cc('head', (0, .200, -.10), (0, .130, .060), .075, .070, .06); e('head', (.112, -.050, .040), (.092, .110, .105), .06)
cc('head', (0, -.040, .110), (0, -.075, .255), .118, .092, .045); e('head', (0, -.078, .268), (.112, .070, .072), .03); e('jaw', (0, -.158, .148), (.108, .056, .128), .045); e('head', (.064, -.092, .235), (.055, .048, .070), .025)
cc('head', (0, .082, .175), (.092, .090, .158), .050, .052, .025); cc('head', (.092, .090, .158), (.168, .050, .085), .052, .034, .025)      # the brow
cc('head', (0, .045, .175), (0, -.030, .285), .030, .036, .022); e('head', (0, -.046, .312), (.072, .040, .038), .018); e('head', (.046, -.052, .305), (.034, .030, .034), .012)      # a wide flat nose
for s_ in (1, -1): b.ell('head', h(.036 * s_, -.048, .346), V(.024, .013, .030) * H, .007, rot(0, 30 * s_, 22 * s_), -1)
b.cut('jaw', h(0, -.130, .25), np.array([.095, .0030, .12]) * H, .007); b.cut('head', h(0, -.082, .345), np.array([.0035, .030, .02]) * H, .006)
orb(K, (.082, .022, .167), (.28, -.03, .96), .062, ['#0a4668', '#22a4cc', '#8ef0f4', '#f2fffe'], pupil=.38, lid='lid', tall=.92, opn=.92, tilt=5, lit=1.7, sink=-.014, hol=.3)
# ================================================================ regions
def segd(P, a, c): u = c - a; t = np.clip(((P - a) @ u) / (u @ u), 0, 1); return np.linalg.norm(P - a - t[:, None] * u, axis=1), t
def ab(P): return np.c_[np.abs(P[:, 0]), P[:, 1:]]
def unit3_(v): return v / (np.linalg.norm(v, axis=1, keepdims=True) + 1e-9)
hq = lambda P: (ab(P) - hc) / H
def facer(q): return np.sqrt((q[:, 0] / .170) ** 2 + ((q[:, 1] + .045) / .175) ** 2)
def isface(P): q = hq(P); return (q[:, 2] > .02) & (q[:, 2] < .45) & (facer(q) < 1) & (q[:, 1] < .140)
def ishead(P): q = hq(P); return (np.linalg.norm(q, axis=1) < .36) & (q[:, 2] > -.22)
def forearm(P): d, t = segd(ab(P), EL, WR); d2 = np.linalg.norm(ab(P) - V(1.0, .26, .76), axis=1); return ((d < .50) & (t > .05) & (ab(P)[:, 0] > .62) & (P[:, 1] < 1.34)) | ((d2 < .48) & (ab(P)[:, 0] > .55))
def icemask(P): return smooth(.0, .16, (1.36 + .16 * (noise3(P, 7., 2) - .5) + .14 * (noise3(P, 2.5, 2) - .5)) - P[:, 1]) * forearm(P)
def bone_(P):
    A = ab(P); du = segd(A, SH, EL)[0]; df = segd(A, EL, WR)[0]
    return np.select([ishead(P), (df < .40) & (A[:, 1] < .50), (df < .40) & (A[:, 0] > .70), (du < .40) & (A[:, 0] > .74), (A[:, 1] < .50) & (A[:, 2] < .1), (A[:, 1] < .90) & (A[:, 0] > .2) & (A[:, 2] < .1), A[:, 2] < -.48, A[:, 2] < -.24], ['head', 'fcR', 'fbR', 'faR', 'bbR', 'baR', 'hips', 'spine'], 'chest')
# ================================================================ fur: narrow soft strands, blue at the root and white at the tip, one flow, large slow waves
def grad(cs, glow): return lambda t, x: (R3(cs, t), np.ones(t.shape), R3(cs, t) * (glow * smooth(.1, .9, t))[..., None])
S.tex('fur', 256, 8, grad(['#b4c4ee', '#d2defa', '#ecf2ff', '#fbfdff', '#ffffff'], .30), blend=False, rough=.8)
S.tex('fur2', 256, 8, grad(['#a9baea', '#c8d6f8', '#e4ecff', '#f5f8ff', '#ffffff'], .27), blend=False, rough=.8)
S.tex('furice', 256, 8, grad(['#7f95da', '#4fa8ea', '#2fbdee', '#8fe4fa', '#f2feff'], .28), blend=False, rough=.18)
def waves(c): return np.sin(5.6 * c[:, 1] + 3.4 * c[:, 2] + 2.6 * c[:, 0])
def hair(tex, v, nn, tv, side, bone, mirror):      # one fine point: five corners, three triangles
    f = np.array([[0, 1, 2], [2, 1, 3], [2, 3, 4]]); g = np.cross(v[1] - v[0], v[2] - v[0]); f = f if g @ nn[0] > 0 else f[:, ::-1]; uv = np.c_[side, tv]; S.q.append((tex, v, nn, uv, f, [(bone, np.ones(5))]))
    if mirror: M_ = V(-1, 1, 1); S.q.append((tex, v * M_, nn * M_, uv, f[:, ::-1], [(bone[:-1] + 'L' if bone[-1] == 'R' else bone, np.ones(5))]))
def strands(P, N, d, L, W, tex, bn, lift=.06, sag=.07, wave=.050, lean=0., mirror=True):
    """A forked lock per root, two fine points (6 triangles), lying close; its normals lean outwards from the body."""
    d = unit3_(d - N * (d * N).sum(1, keepdims=True) * (1 - lean)); Bn = unit3_(np.cross(d, N))
    wave = np.broadcast_to(np.asarray(wave, float), (len(P),)); sag = np.broadcast_to(np.asarray(sag, float), (len(P),))
    for side_, long_ in ((-1., 1.0), (1., .80)):
        Ls = L * long_ * rg.uniform(.90, 1.10, len(P)); C = [P - N * .012 + Bn * (side_ * W * .35)[:, None]]
        for t, hold in ((.46, .95), (1.0, .55)):
            c = P - N * .012 + Bn * (side_ * W * (.35 + .75 * t))[:, None] + d * (Ls * t)[:, None] + N * (.014 + Ls * lift)[:, None] - V(0, 1, 0) * (Ls * sag * t ** 2)[:, None]; c = c + Bn * (wave * waves(c) * t)[:, None]
            hgt = .012 + Ls * lift * np.sin(t * 2.0) + (side_ > 0) * .006
            for _ in range(2): fl = field(K.base, c); c = c - grads(K.base, c) * ((fl - hgt) * np.where(fl < hgt, 1., hold))[:, None]
            C.append(c)
        NB_ = [grads(K.base, c) for c in C]; T_ = unit3_(C[2] - C[0]); Q = unit3_(np.cross(T_, N))
        for i in range(len(P)):
            w = W[i] * .62; v = np.array([C[0][i] - Q[i] * w * .8, C[0][i] + Q[i] * w * .8, C[1][i] - Q[i] * w, C[1][i] + Q[i] * w, C[2][i]]); nn = unit3_(np.array([NB_[0][i], NB_[0][i], NB_[1][i], NB_[1][i], NB_[2][i]]) + V(0, .45, 0))
            hair(str(tex[i]), v, nn, np.array([0, 0, .46, .46, 1.]), np.array([0, 1, 0, 1, .5]), str(bn[i]), mirror)
def roots(lo, hi, keep, gap, n0, seed):
    g = np.random.default_rng(seed); P = g.uniform(lo, hi, (n0, 3)); P = P[np.abs(field(K.base, P)) < .04]
    for _ in range(8): P = P - grads(K.base, P) * field(K.base, P)[:, None] * .9
    P = P[(np.abs(field(K.base, P)) < .003) & (P[:, 0] > .004)]; P = P[keep(P)]; r = gap(P); T_ = cKDTree(P); dead = np.zeros(len(P), bool); kp = []
    for k in range(len(P)):
        if not dead[k]: kp.append(k); dead[T_.query_ball_point(P[k], r[k])] = True
    return P[kp]
def body_keep(P): return (~ishead(P) | (hq(P)[:, 1] < -.190)) & (P[:, 1] > .24) & (icemask(P) < .35)
def length(P):      # a long mantle over shoulders and back, short on belly and legs
    y = P[:, 1]; A = ab(P); m = smooth(1.35, 2.05, y); belly = smooth(.2, .5, A[:, 2]) * smooth(1.9, 1.5, y) * smooth(.75, .5, A[:, 0]); L = .26 + .34 * m; L = L * (1 - .45 * belly); du = segd(A, SH, EL)[0]; L = np.where((du < .42) & (A[:, 0] > .75) & (y < 1.8), .46, L); return np.minimum(L * (1 + .25 * (noise3(A, 3., 2) - .5)), np.maximum(y - .06, .08))
P = roots((0, .2, -1.2), (1.6, 2.8, 1.0), body_keep, lambda P: .0445 + .0515 * np.clip(length(P), 0, .55), 260000, 5); N = grads(K.base, P); A = ab(P)
du = segd(A, SH, EL)[0]; warm = (smooth(.56, .34, du) * smooth(.55, .80, A[:, 0]))[:, None]; up_ = smooth(.15, .85, N[:, 1])[:, None]
d = unit3_(lerp(np.tile(V(.05, -1, -.42), (len(P), 1)), unit(EL - SH) + V(.05, -.1, -.25), warm) + up_ * V(.62, -.20, -.80))
L = length(P) * rg.uniform(.88, 1.14, len(P)); frozen = smooth(1.86, 1.52, P[:, 1]) * ((segd(A, EL, WR)[0] < .66) & (A[:, 0] > .70)); ice_ = rg.random(len(P)) < frozen * 1.15
d = np.where(ice_[:, None], ax_[None], d); L = np.where(ice_, rg.uniform(.34, .60, len(P)), L)
tex = np.where(ice_, 'furice', np.where(noise3(A, 2.4, 2) > .53, 'fur2', 'fur')); print('body strands', len(P) * 2, 'icy', int(ice_.sum()) * 2)
strands(P, N, d, L, np.clip(L * .092, .023, .044), tex, bone_(P), lift=.06, sag=np.where(ice_, 0., .07), wave=np.where(ice_, 0., .085))
def head_keep(P): q = hq(P); return ishead(P) & ~isface(P) & (q[:, 1] > -.16) & (q[:, 2] < .17)
P = roots((0, 1.8, .1), (.7, 3.0, 1.3), head_keep, lambda P: np.full(len(P), .052), 200000, 9); N = grads(K.base, P); q = hq(P); o = unit3_(q * V(1, 1, 0)); L = lerp(.16, .34, smooth(.12, -.14, q[:, 2])) * rg.uniform(.88, 1.14, len(P)); print('head strands', len(P) * 2)
strands(P, N, o * V(.75, .45, 1) + V(0, -.40, -1.1), L, np.clip(L * .10, .018, .030), np.where(rg.random(len(P)) < .3, 'fur2', 'fur'), np.full(len(P), 'head'), lift=.05, sag=.06, wave=.014)
hy = np.linspace(-2.45, 2.45, 74)
for row, (rx, ry, z_, l_) in enumerate(((.172, .182, .085, .15), (.190, .198, .035, .24), (.212, .218, -.035, .31))):
    a_ = hy + row * .03; a_ = a_[a_ > 0]; P = np.array([h(rx * np.sin(q), -.035 + ry * np.cos(q), z_) for q in a_]); P, N = K.snug(P, 4); P = P + N * (.030 - .006 * row); ck = np.exp(-((a_ - 1.85) / .50) ** 2)      # longest at the cheeks
    o = unit3_(np.c_[np.sin(a_) * (.75 + .5 * ck), np.cos(a_) * .55 - .10 * ck, -.55 - .2 * row + .25 * ck * np.ones(len(a_))])
    strands(P, N, o, l_ * H * .54 * (1 + .50 * ck) * smooth(2.55, 1.9, a_) ** .5 * rg.uniform(.90, 1.12, len(P)), np.full(len(P), .023), np.full(len(P), 'fur' if row < 2 else 'fur2'), np.full(len(P), 'head'), lift=.08 - .018 * row, sag=.05, wave=.012, lean=.75)
# ================================================================ ice: the wild crown, one root of long crystals on each arm
def cry(p, d, L_, r, bone, mirror=False, tw=0., sides=6, pal='ice'): K.crystal(np.asarray(p, float), unit(V(*d)), L_, r, pal, bone, mirror=mirror, sides=sides, twist=tw)
def crest(t, x):      # the frozen waterfall: clear glacier with long runnels, white where it breaks at the top
    a = x * PI; rid = np.cos(3 * a + 2.0 * t); run = nz(t, x, 2., 13., 5) - .5; c = R3(['#24509c', '#3f86cc', '#86ccee', '#d8f4ff', '#ffffff'], t * 1.18 + .16 * rid * (1 - t) + .55 * run); c = mix(c, hexc('#ffffff'), np.clip(smooth(.08, .26, run) * .8 + smooth(.55, .75, t + .5 * run), 0, 1)); return c, np.ones(t.shape), c * (.11 + .14 * np.clip(rid, 0, 1) * (1 - t) + .10 * smooth(.6, 1, t))[..., None]
def spire(t, x):      # the mountain: blue-slate rock and old ice below, snow lying on it from the top and running down the gullies
    a = x * PI; rid = np.cos(3 * a + 2.0 * t); nn = nz(t, x, 4., 4., 5) - .5; fine = nz(t, x, 13., 12., 8) - .5; gu = nz(t, x, 1.6, 15., 3) - .5
    rock = R3(['#2b3f72', '#3f5c94', '#35508a', '#5d7fb4', '#86a8d4'], t + .9 * fine + .3 * nn); snow = R3(['#c4d6f6', '#e8f0fe', '#ffffff'], .6 + fine * 1.4)
    sn = smooth(-.04, .04, t - .52 + .10 * rid + .65 * nn + .55 * fine + .80 * gu); c = mix(rock, snow, sn); return c, np.ones(t.shape), c * (.05 + .10 * sn)[..., None]
S.tex('spire', 384, 256, spire, blend=False, rough=.55); S.tex('crest', 384, 256, crest, blend=False, rough=.14)
def peak(bone, a, c, r, spin, mirror, n=14, m=8, rock=True):
    a, c = V(*a), V(*c); d = c - a; mid = a + (V(d[0] * .5, d[1] * .56, d[2] * .42) if rock else V(d[0] * .45, d[1] * .74, d[2] * .16)); tq = np.linspace(0, 1, m); C = (1 - tq)[:, None] ** 2 * a + (2 * tq * (1 - tq))[:, None] * mid + (tq ** 2)[:, None] * c
    T_ = unit3_(np.gradient(C, axis=0)); U = unit3_(np.cross(T_, V(1., 0, .001))); W_ = np.cross(T_, U); q = np.linspace(-PI, PI, n + 1); R_ = r * np.interp(tq, [0, .2, .42, .66, .86, 1], [1.12, .86, .66, .40, .18, .0] if rock else [1.05, .74, .50, .28, .11, .0])
    ridge = np.cos(3 * q[None] + 2.0 * tq[:, None]); jit = rg.uniform(-1, 1, (m, n + 1)) * (.27 if rock else .10); jit[:, -1] = jit[:, 0]; rad_ = .90 + .36 * np.abs((ridge + 1) / 2) ** 2.2 + jit
    ang = q + spin; dirs = U[:, None] * np.cos(ang)[None, :, None] + W_[:, None] * np.sin(ang)[None, :, None]
    if rock: C = C + (U * rg.uniform(-1, 1, (m, 1)) + W_ * rg.uniform(-1, 1, (m, 1))) * (r * .13 * np.sin(PI * tq))[:, None]
    G = C[:, None] + dirs * (R_[:, None] * rad_)[..., None]
    Nn = np.cross(np.gradient(G, axis=1), np.gradient(G, axis=0)); Nn = unit3_(Nn * np.sign((Nn * dirs).sum(-1, keepdims=True) + 1e-9)); Nn = unit3_(Nn + (.10 if rock else .30) * dirs); Nn[-1] = T_[-1]
    tt, xx = np.meshgrid(tq, np.linspace(0, 1, n + 1), indexing='ij'); S.grid('spire' if rock else 'crest', G, Nn, tt, xx, bone, mirror)
for i, (bn_, a_, c_, r_) in enumerate(PEAKS):
    a_, c_ = V(*a_), V(*c_); side = a_[0] > 0; rock = bn_ not in ('head', 'neck'); big = r_ > .18
    if rock: c_ = a_ + (c_ - a_) * .93; r_ = r_ * 1.16
    peak(bn_, a_, c_, r_, i * 1.7, side, 14 if big else 9, 9 if big else 7, rock)
    for k, (f_, dx, dz, ln, rr) in enumerate(((.14, .9, .1, .52, .60), (.08, -.8, -.5, .38, .55))):      # smaller shoulders of each peak: one range, not single thorns
        if not side and k: dx = -dx
        o = a_ + (c_ - a_) * f_ + V(dx * r_ * .8, 0, dz * r_); peak(bn_, o, o + (c_ - a_) * ln * rg.uniform(.85, 1.15) + V(dx * r_ * .6, 0, 0), r_ * rr, i + k * 2.1, side or k == 0, 9, 6, rock)
# spindrift off the summit: soft at both ends, never a band
B('veil0', 'chest', V(0, 3.7, -.64))
def drift(t, x):
    lo = nz(t, x, 3.2, 1.3, 2, 3) - .5; th = nz(t, x, 2.2, 5., 9, 3) - .5; h_, w_ = t.shape; g = gaussian_filter((np.random.default_rng(3).random((h_, w_)) > .996).astype(float), (1.1, 1.1)); g = np.clip(g / g.max() * 2.4, 0, 1)
    body = smooth(1., .05, np.abs(x) + .7 * lo) * smooth(0, .18, t) * smooth(1., .35, t); al = np.clip(body * (.60 + .9 * th) + g * body * 1.6, 0, 1); c = R3(['#ffffff', '#eef7ff', '#d4ecfd'], t + lo); return c, al, c * (al * .35)[..., None]
S.tex('drift', 512, 128, drift, blend=True)
for i, (st, dx, dy, ln, w) in enumerate((((0, 3.74, -.65), .12, .14, 1.55, .26), ((0, 3.66, -.63), -.30, -.04, 1.15, .20), ((.80, 3.16, -.55), .36, .12, .95, .15), ((-.80, 3.16, -.55), -.30, .18, .80, .13))):
    st = V(*st); C = line([st, st + V(dx * .25, dy + .08, -ln * .30), st + V(dx * .7, dy + .06, -ln * .65), st + V(dx, dy + .02, -ln)], 10)
    for up_v in (V(.3, 1, 0), V(1, -.25, 0)): S.ribbon('drift', C, unit(up_v), [.015, w * .6, w, w * .8, .03], 'veil0', n=5, cup=.2, ph=i)
# ================================================================ the arms: one root of crystals on each, sweeping up towards the ridge
ax = unit(EL - WR); s1 = unit(np.cross(ax, V(0, 0, 1))); s1 = s1 * np.sign(s1[0]); s2 = np.cross(ax, s1); s2 = s2 * np.sign(s2[2])
root_ = lerp(WR, EL, .16) + s1 * .205 - s2 * .02      # one root on the outer side above the wrist: the crystals grow out along the arm towards the elbow
for i, (o1, o2, l, r) in enumerate(((.24, -.06, 1.14, .104), (.50, .16, .86, .086), (.30, -.42, .72, .078), (.76, -.10, .56, .066), (.46, .46, .40, .054))):
    cry(root_ + s1 * .012 * i + s2 * (.035 if i % 2 else -.035), ax + s1 * o1 + s2 * o2, l, r, 'fbR', mirror=True, tw=i * .9, sides=6)
# ---- the white veins: three, each one line down the arm with a small branch
def vein_line(ph, turn_, t0, t1, n=40):
    tq = np.linspace(t0, t1, n); ang = ph + turn_ * (tq - t0) + .11 * np.sin(8 * tq + ph * 3); O = EL + (WR - EL) * tq[:, None]; U = e1_ * np.cos(ang)[:, None] + e2_ * np.sin(ang)[:, None]; return K.rays(O, U, .6)[0], np.linspace(0, 1, n)
front = np.arctan2(V(.35, .25, .9) @ e2_, V(.35, .25, .9) @ e1_); VEINS = []
for ph, turn_, t0, t1, w in ((front - .35, 1.1, .03, 1.0, .0135), (front + .75, -.5, .10, .80, .011), (front - 1.35, .7, .15, .70, .009)):
    C, q = vein_line(ph, turn_, t0, t1); VEINS.append((C, w * np.sin(PI * (q * .86 + .07)) ** .6))
    C2, q2 = vein_line(ph + turn_ * .35, turn_ + 1.9, t0 + (t1 - t0) * .35, t0 + (t1 - t0) * .72, 24); VEINS.append((C2, w * .65 * (1 - q2 * .85)))
# ================================================================ paint
def mix3(n, c): return np.broadcast_to(hexc(c), (n, 3))
def folds(P):
    q = hq(P); x, y, z = q[:, 0], q[:, 1], q[:, 2]; wob = noise3(P, 9., 2) - .5
    return smooth(.018, .002, np.abs(y - .140 + 1.1 * x * x - .012 * wob)) * smooth(.14, .07, x) * smooth(.12, .2, z) * .6
def skinm(P): return smooth(1.16, .98, facer(hq(P)) + .10 * (noise3(P, 14., 2) - .5)) * (hq(P)[:, 2] > 0) * ishead(P)
def skin(A, N, q, P):
    qq = hq(P); c = mix(mix3(len(P), '#526c96'), hexc('#6d87ae'), smooth(.35, .75, noise3(P, 5., 3)))
    c = mix(c, hexc('#89a3c4'), smooth(1.25, .55, np.linalg.norm((qq - V(0, -.085, .28)) / V(.13, .085, .13), axis=1))); c = mix(c, hexc('#9bb6d6'), .7 * smooth(.35, .9, N[:, 1])); c = mix(c, hexc('#33456c'), .6 * folds(P))
    c = c * (1 - .16 * smooth(.60, .80, noise3(P, 38., 2)))[:, None]
    fr = .5 * smooth(.66, .78, noise3(P, 70., 2)) * smooth(.11, .15, qq[:, 1]); c = mix(c, hexc('#e4f4ff'), np.clip(fr, 0, 1))
    return skinm(P), c, .05
def socket(A, N, q, P): d = np.linalg.norm((hq(P) - V(.082, .020, .160)) * V(.95, 1.15, .8), axis=1); return .75 * smooth(.135, .050, d), '#56709e', .0
def nosepad(A, N, q, P): q_ = hq(P); return .75 * smooth(1.65, .55, np.linalg.norm((q_ - V(0, -.050, .325)) / V(.095, .052, .060), axis=1)), mix(mix3(len(P), '#31436c'), hexc('#56749e'), smooth(.2, .8, N[:, 1])), .0
def lips(A, N, q, P): q_ = hq(P); y0 = -.130 - 5.0 * np.maximum(np.abs(q_[:, 0]) - .045, 0) ** 2; return smooth(.0085, .0025, np.abs(q_[:, 1] - y0)) * smooth(.104, .075, np.abs(q_[:, 0])) * smooth(.13, .19, q_[:, 2]), '#18203c', .0
def hands(A, N, q, P): b_ = (P[:, 1] < .20) & (P[:, 2] > -.40); return b_.astype(float), mix(mix3(len(P), '#2c3c62'), hexc('#5a749e'), smooth(.45, .75, noise3(P, 8., 3))), .0
def armq(P):
    A = ab(P); d, t = segd(A, EL, WR); rel = A - (EL + (WR - EL) * t[:, None]); return t, np.arctan2(rel @ e2_, rel @ e1_)
def veinm(P):
    A = ab(P); out = np.zeros(len(P))
    for C, w in VEINS:
        fine = catmull(C, 500); wf = np.interp(np.linspace(0, 1, 500), np.linspace(0, 1, len(w)), w); d, j = cKDTree(fine).query(A, workers=2); out = np.maximum(out, smooth(1.15, .45, d / np.maximum(wf[j], 1e-4)))
    return out
FRONT = unit(V(.42, .22, .88))
TQ_ = .46; O_ = EL + (WR - EL) * TQ_; SPOTS = []
for d_ in (V(.20, .20, .96), V(-.38, .22, .90)):      # the left arm shows its outer front, the right one its inner front
    aim = unit(d_ - ax_ * (d_ @ ax_)); SPOTS.append((K.rays(O_, aim, .6)[0][0], aim, unit(np.cross(ax_, aim))))
def inside(P):
    """(shape, halo) of the thing frozen in the arm: left (x > 0) a feather of light, right a small star flower."""
    A = ab(P); left = P[:, 0] > 0; pick = lambda k: np.where(left[:, None], SPOTS[0][k], SPOTS[1][k]); d = A - pick(0); u = d @ ax_; v = (d * pick(2)).sum(1); near = smooth(.34, .18, np.abs((d * pick(1)).sum(1)))
    q = np.clip(u / .38, -1, 1); sv = v - .075 * q * q + .03 * q      # feather: a curved quill, a pointed vane of slanted barbs, a bare stem at the elbow end
    hw = .135 * np.clip(1 - ((q - .12) / .88) ** 2, 0, 1) ** .7 * (q > -.62); barb = .5 + .5 * np.cos((u - np.abs(sv) * 1.15) * 105); vane = smooth(1.05, .75, np.abs(sv) / np.maximum(hw, 1e-3)) * (.62 + .38 * smooth(.2, .7, barb)) * (hw > .004)
    quill = smooth(.018, .007, np.abs(sv)) * (np.abs(u) < .40); feather = np.maximum(vane * .88, quill)
    r = np.hypot(u, v); th = np.arctan2(v, u) + .35; k = np.abs(np.cos(2.5 * th)); edge = .070 + .165 * k ** 3.5; petal = smooth(1.08, .86, r / edge) * (.60 + .40 * smooth(.04, .16, r)); heart = smooth(.060, .036, r); flower = np.maximum(petal * (1 - .5 * smooth(.012, .004, np.abs(r - .070))), heart)
    shp = np.where(left, feather, flower) * near; halo = np.exp(-((u / np.where(left, .40, .27)) ** 2 + (v / np.where(left, .20, .27)) ** 2) ** 1.5) * near
    return shp, halo, left, np.where(left, np.abs(sv) < .018, heart > .5)
def flow(P): t, a = armq(P); return np.sin(3 * a - 9.0 * t + 2.2 * noise3(P, 3., 2))
def glacier(A, N, q, P):
    Nm = np.c_[N[:, 0] * np.sign(P[:, 0]), N[:, 1:]]; face_ = Nm @ FRONT + .28 * (noise3(P, 2.6, 2) - .5) + .10 * flow(P)
    c = ramp(['#f0fcff', '#b9ecfc', '#63c6f2', '#2286da', '#0f55b8', '#0a3a94'], smooth(-.34, .98, face_))      # deep blue where one looks into it, pale at every edge
    c = mix(c, hexc('#d8f6ff'), .55 * smooth(.45, .95, Nm[:, 1]))
    c = mix(c, hexc('#9fe6fb'), .28 * smooth(.55, .95, flow(P)))
    core = smooth(.46, .74, noise3(P, 2.6, 3)) * smooth(.3, .8, face_); c = mix(c, hexc('#2fc4f0'), .65 * core)
    kn = np.zeros(len(P)); A = ab(P)
    for i in range(3): kn = np.maximum(kn, smooth(.030, .006, np.abs(A[:, 0] - (.894 + .138 * i))) * smooth(.40, .30, A[:, 1]) * smooth(.84, .93, A[:, 2]))
    c = mix(c, hexc('#0a3584'), .75 * kn)
    v = veinm(P) * (1 - inside(P)[1]); c = mix(c, hexc('#f4feff'), .92 * v)
    shp, halo, left, mid = inside(P); c = mix(c, hexc('#0b3c92'), .80 * halo)      # the old ice is darkest round the thing, so that it shines from inside
    c = mix(c, hexc('#7fd8ff'), .45 * halo ** 4 * (1 - shp))
    lit = np.where(left[:, None], mix(mix3(len(P), '#fff2bc'), hexc('#ffffff'), mid.astype(float)), mix(mix3(len(P), '#f6dcff'), hexc('#ffe9a0'), mid.astype(float)))
    c = mix(c, lit, shp)
    return icemask(P), c, (.12 + .38 * core + .45 * v + .14 * smooth(.6, .1, face_)) * (1 - .8 * halo) + .62 * shp + .10 * halo ** 4
K.coat('#c2d0f4', '#b4c4f0', '#9cb0e6', 'fur', .05, .35, tone=.08, gap=.18, mouthc='#18203c', marks=[skin, socket, nosepad, lips, hands, glacier])
sk0 = K._skin
def sk(P, N):
    c, hm, ro, em = sk0(P, N); m = icemask(P); s_ = skinm(P); ro = lerp(ro, .07, m); hm = hm * (1 - m) * (1 - s_) + m * (.0035 * flow(P) + .002 * (noise3(P, 6., 2) - .5)) + s_ * (-.004 * folds(P) - .005 * lips(P, N, None, P)[0] + .0022 * (noise3(P, 40., 2) - .5) + .004 * (noise3(P, 16., 2) - .5)); ro = lerp(ro, .52, s_); return c, hm, ro, em
K._skin = sk
K.nz = .5; K.pose = dict(head=[.16, .22, .03], faL=[-.12, 0, 0], fbL=[-.05, 0, 0], faR=[.05, 0, .02]); K.extra = dict(lid='#3a4a70'); K.joint = .12
from wonder import wonder
wonder(K, trace='frost', power='ice', reach=.45)
from solid import solid; solid(K)
K.save(res=.0120, tris=12800)
