"""ICE L2. YETHARON, the King Who Walks Alone.
ONE IDEA: a snow king who walks on two glaciers. One great shaggy ape, low and heavy in front; both forearms are clear blue glacier ice, a wild crown of icicles grows from his frozen hair.
Power: the glacier fists, Glacier Knuckles and Half a Mountain.
ANIMAL: snow ape. Short broad muzzle, flat wide nostrils, a brow of bone, knuckle walker, long silky strands, deep slate blue skin.
COLOUR: snow white, slate blue, glacier blue. DIFFERS: the only giant ape; the ice is its own arms."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
from forge import field, grads
K = Frost('ice_L2'); S = K.film; b = K.b; B = b.bone; tn = K.tint; rg = np.random.default_rng(22); K.shade = (.60, .66, .92)
tn('ice', ['#0b3488', '#1668c4', '#2fa8e6', '#7cdcf6', '#e4fcff'], glow=(.20, .34), rough=.08); tn('frost', ['#8fc0ee', '#d8f4ff', '#ffffff'], glow=(.08, .25), rough=.25); tn('lid', ['#141c33', '#2c3b5e', '#4a5f88'])
H = 1.66; hc = V(0, 2.34, .80); K.H, K.hc, K.S, K.L = H, hc, 2.1, .5; h = K.h; K.nb = V(0, 2.10, .34); K.nk = [K.nb, hc]; K.tail = [V(0, .95, -.95), V(0, .85, -1.05)]
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, .98, -.58)); B('spine', 'hips', V(0, 1.36, -.32)); B('chest', 'spine', V(0, 1.76, .02)); B('neck', 'chest', K.nb); B('head', 'neck', h(0, -.06, -.14)); B('jaw', 'head', h(0, -.11, .02))
b.ell('hips', V(0, .98, -.58), [.42, .36, .40], .12); b.ell('spine', V(0, 1.36, -.30), [.52, .44, .48], .16); b.ell('chest', V(0, 1.80, .04), [.74, .52, .52], .16); b.ell('chest', V(0, 2.14, -.08), [.54, .34, .42], .2); b.cap('neck', V(0, 2.02, .24), h(0, -.02, -.10), .36, .27, .16)
b.ell('chest', V(.62, 1.98, .08), [.40, .37, .38], .14); b.ell('chest', V(-.62, 1.98, .08), [.40, .37, .38], .14)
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
b.cut('jaw', h(0, -.130, .25), np.array([.120, .0030, .12]) * H, .007); b.cut('head', h(0, -.082, .345), np.array([.0035, .030, .02]) * H, .006)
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
S.tex('fur', 256, 8, grad(['#4d66b8', '#7792da', '#b4c6f4', '#e8f0ff', '#ffffff'], .08), blend=False, rough=.8)
S.tex('fur2', 256, 8, grad(['#465cae', '#6a83d0', '#9fb4ec', '#d4e0fc', '#f4f8ff'], .06), blend=False, rough=.8)
S.tex('furice', 256, 8, grad(['#7d97dc', '#86b8ee', '#63cbf2', '#a9ecfc', '#f2feff'], .30), blend=False, rough=.18)
S.tex('beard2', 512, 8, grad(['#93a6e0', '#c2d0f6', '#e2eaff', '#d8e4ff', '#9fd8f6', '#4fb4e8', '#bfeefc'], .10), blend=False, rough=.55)
S.tex('beard', 512, 8, grad(['#b9c8f2', '#e4ecff', '#ffffff', '#f1f6ff', '#c2eafc', '#6fcdf2', '#d2f6ff'], .14), blend=False, rough=.55)
WID = [.62, 1.0, .80, .45, .03]
def waves(c): return np.sin(5.6 * c[:, 1] + 3.4 * c[:, 2] + 2.6 * c[:, 0])
def strands(P, N, d, L, W, tex, bn, lift=.06, sag=.07, wave=.050, lean=0., mirror=True):
    """One narrow blade per root (8 triangles), lying close; its normals lean outwards from the body."""
    m = 5; t = np.linspace(0, 1, m); hold = [0, .95, .9, .72, .5]; d = unit3_(d - N * (d * N).sum(1, keepdims=True) * (1 - lean)); Bn = unit3_(np.cross(d, N)); C = []
    wave = np.broadcast_to(np.asarray(wave, float), (len(P),)); sag = np.broadcast_to(np.asarray(sag, float), (len(P),))
    for k in range(m):
        c = P - N * .012 + d * (L * t[k])[:, None] + N * (.014 + L * lift * np.sin(t[k] * 2.3))[:, None] - V(0, 1, 0) * (L * sag * t[k] ** 2)[:, None]; c = c + Bn * (wave * waves(c) * smooth(0, .6, t[k]))[:, None]
        if k:      # lie on the body: every point of the blade is drawn to its own small height over the skin, the tip hangs freer
            hgt = .010 + L * lift * np.sin(t[k] * 2.0) * (1 + .5 * (np.arange(len(P)) % 3 == 0))
            for _ in range(2): fl = field(K.base, c); c = c - grads(K.base, c) * ((fl - hgt) * np.where(fl < hgt, 1., hold[k]))[:, None]
        C.append(c)
    C = np.stack(C, 1); NB_ = np.stack([grads(K.base, C[:, k]) for k in range(m)], 1); X = np.array([-1., 1.])
    for i in range(len(P)):
        T_ = unit3_(np.gradient(C[i], axis=0)); Q = unit3_(np.cross(T_, N[i])); G = C[i][:, None] + Q[:, None] * (W[i] * np.array(WID)[:, None] * X[None])[..., None]; Nn = unit3_(NB_[i][:, None] + .34 * X[None, :, None] * Q[:, None] + .25 * NB_[i][:, None] * 0 + V(0, .30, 0))
        S.grid(str(tex[i]), G, Nn, np.tile(t[:, None], (1, 2)), np.tile(X[None] * .5 + .5, (m, 1)), str(bn[i]), mirror)
def roots(lo, hi, keep, gap, n0, seed):
    g = np.random.default_rng(seed); P = g.uniform(lo, hi, (n0, 3)); P = P[np.abs(field(K.base, P)) < .04]
    for _ in range(8): P = P - grads(K.base, P) * field(K.base, P)[:, None] * .9
    P = P[(np.abs(field(K.base, P)) < .003) & (P[:, 0] > .004)]; P = P[keep(P)]; r = gap(P); T_ = cKDTree(P); dead = np.zeros(len(P), bool); kp = []
    for k in range(len(P)):
        if not dead[k]: kp.append(k); dead[T_.query_ball_point(P[k], r[k])] = True
    return P[kp]
def body_keep(P): return ~ishead(P) & (P[:, 1] > .24) & (icemask(P) < .35)
def length(P):      # a long mantle over shoulders and back, short on belly and legs
    y = P[:, 1]; A = ab(P); m = smooth(1.35, 2.05, y); belly = smooth(.2, .5, A[:, 2]) * smooth(1.9, 1.5, y) * smooth(.75, .5, A[:, 0]); L = .26 + .34 * m; L = L * (1 - .45 * belly); du = segd(A, SH, EL)[0]; L = np.where((du < .42) & (A[:, 0] > .75) & (y < 1.8), .46, L); return np.minimum(L * (1 + .25 * (noise3(A, 3., 2) - .5)), np.maximum(y - .06, .08))
P = roots((0, .2, -1.2), (1.6, 2.8, 1.0), body_keep, lambda P: .050 + .056 * np.clip(length(P), 0, .55), 260000, 5); N = grads(K.base, P); A = ab(P)
du = segd(A, SH, EL)[0]; warm = (smooth(.56, .34, du) * smooth(.55, .80, A[:, 0]))[:, None]; up_ = smooth(.15, .85, N[:, 1])[:, None]
d = unit3_(lerp(np.tile(V(.05, -1, -.42), (len(P), 1)), unit(EL - SH) + V(.05, -.1, -.25), warm) + up_ * V(.30, .10, -1.25))
L = length(P) * rg.uniform(.88, 1.14, len(P)); frozen = smooth(1.72, 1.40, P[:, 1]) * ((segd(A, EL, WR)[0] < .55) & (A[:, 0] > .72)); ice_ = rg.random(len(P)) < frozen * 1.15
d = np.where(ice_[:, None], ax_[None], d); L = np.where(ice_, rg.uniform(.30, .48, len(P)), L)
tex = np.where(ice_, 'furice', np.where(noise3(A, 2.4, 2) > .53, 'fur2', 'fur')); print('body strands', len(P) * 2, 'icy', int(ice_.sum()) * 2)
strands(P, N, d, L, np.clip(L * .090, .022, .042), tex, bone_(P), lift=.11, sag=np.where(ice_, 0., .07), wave=np.where(ice_, 0., .052))
def head_keep(P): q = hq(P); return ishead(P) & ~isface(P) & (q[:, 1] > -.16) & (q[:, 2] < .17)
P = roots((0, 1.8, .1), (.7, 3.0, 1.3), head_keep, lambda P: np.full(len(P), .060), 200000, 9); N = grads(K.base, P); q = hq(P); o = unit3_(q * V(1, 1, 0)); L = lerp(.16, .34, smooth(.12, -.14, q[:, 2])) * rg.uniform(.88, 1.14, len(P)); print('head strands', len(P) * 2)
strands(P, N, o * V(.75, .45, 1) + V(0, -.40, -1.1), L, np.clip(L * .10, .018, .030), np.where(rg.random(len(P)) < .3, 'fur2', 'fur'), np.full(len(P), 'head'), lift=.09, sag=.06, wave=.014)
hy = np.linspace(-2.0, 2.0, 66)
for row, (rx, ry, z_, l_) in enumerate(((.172, .182, .085, .15), (.190, .200, .030, .23), (.212, .222, -.040, .30))):
    a_ = hy + row * .03; a_ = a_[a_ > 0]; P = np.array([h(rx * np.sin(q), -.035 + ry * np.cos(q), z_) for q in a_]); P, N = K.snug(P, 4); P = P + N * (.030 - .006 * row); o = unit3_(np.c_[np.sin(a_) * .55, np.cos(a_) * .55 - .25, -np.full(len(P), .75)])
    strands(P, N, o, l_ * H * .64 * rg.uniform(.92, 1.10, len(P)), np.full(len(P), .026), np.full(len(P), 'fur' if row < 2 else 'fur2'), np.full(len(P), 'head'), lift=.14 - .030 * row, sag=.05, wave=.012, lean=.6)
# ================================================================ the beard: one soft waterfall; its last third runs into clear ice and drips into icicles
def bez3(p0, p1, p2, p3, t): u = 1 - t; return (u ** 3)[:, None] * p0 + (3 * u * u * t)[:, None] * p1 + (3 * u * t * t)[:, None] * p2 + (t ** 3)[:, None] * p3
def guide(u, layer, t):
    au = abs(u); p0 = h(.160 * u, -.168 + .105 * u * u, .232 - .150 * u * u - .022 * layer)
    end = V(.20 * u + .07 * u ** 3, 1.10 + .66 * au ** 1.7 + .05 * layer, 1.20 - .42 * u * u - .07 * layer)
    p1 = p0 + V(.10 * u, -.16, .14 - .02 * layer); p2 = V(.36 * u, lerp(p0[1], end[1], .62), end[2] + .12)
    return bez3(p0, p1, p2, end, t)
def blade(C, out, w, tex, bone):
    T_ = unit3_(np.gradient(C, axis=0)); Q = unit3_(np.cross(T_, out)); X = np.array([-1., 1.]); m = len(C); W = np.interp(np.linspace(0, 1, m), [0, .2, .55, .8, 1], [.6, 1, .95, .6, .03]) * w
    G = C[:, None] + Q[:, None] * (W[:, None] * X[None])[..., None]; Nn = unit3_(out + .30 * X[:, None] * Q[:, None] + V(0, .2, 0)); S.grid(tex, G, Nn, np.tile(np.linspace(0, 1, m)[:, None], (1, 2)), np.tile(X[None] * .5 + .5, (m, 1)), bone)
tt = np.linspace(0, 1, 7); nb_ = 0
for layer, n_ in ((2, 48), (1, 60), (0, 62)):
    for i in range(n_):
        u = lerp(-1, 1, (i + rg.uniform(.15, .85)) / n_); l = rg.uniform(.66, 1.02) if i % 3 else rg.uniform(.92, 1.06); C = guide(u, layer, tt * l)
        C = C + np.c_[.020 * np.sin(8.5 * C[:, 1] + 2.0 * u) * smooth(0, .5, tt), 0 * tt, .016 * np.sin(7 * C[:, 1] + 1.) * smooth(0, .5, tt)]
        for _ in range(2): f_ = field(K.base, C); C[1:] = C[1:] - (grads(K.base, C) * np.minimum(f_ - .035 - .02 * (2 - layer), 0)[:, None])[1:]
        blade(C, unit(V(u * .65, .12, 1)), rg.uniform(.022, .032) * (1 - .25 * abs(u)), 'beard2' if (i + layer) % 3 == 0 else 'beard', 'jaw'); nb_ += 1
print('beard strands', nb_)
def icy(t, x): c = R3(['#e8f8ff', '#62c4ee', '#8fe0fa', '#f4feff'], t + .18 * np.abs(x)); return c, lerp(.95, .74, t), c * (.10 + .25 * smooth(.6, 1, t))[..., None]
S.tex('icicle', 128, 16, icy, blend=True, rough=.06)
def icicle(p, d, L_, r, bone):
    d = unit(d); R = align(d); a = np.linspace(0, TAU, 7); tq = np.array([0, .18, .55, .82, 1.]); rr = np.array([.55, 1., .62, .30, .0]) * r; dirs = R[:, 0] * np.cos(a)[:, None] + R[:, 2] * np.sin(a)[:, None]
    G = p + d * (tq * L_)[:, None, None] + dirs[None] * rr[:, None, None]; S.grid('icicle', G, np.tile(dirs[None], (5, 1, 1)), np.tile(tq[:, None], (1, 7)), np.tile(np.linspace(0, 1, 7)[None], (5, 1)), bone)
for i in range(25):
    u = lerp(-.96, .96, i / 24.) + rg.uniform(-.025, .025); layer = i % 2; C = guide(u, layer, np.array([rg.uniform(.80, 1.0)])); f_ = field(K.base, C); C = C - grads(K.base, C) * np.minimum(f_ - .05, 0)[:, None]
    icicle(C[0] + V(0, 0, .012), V(u * .05, -1, .04), rg.uniform(.18, .36) * (1 - .30 * abs(u)) * (1.45 if i % 4 == 1 else 1.), rg.uniform(.024, .034), 'jaw')
# ================================================================ ice: the wild crown, one root of long crystals on each arm
def cry(p, d, L_, r, bone, mirror=False, tw=0., sides=6, pal='ice'): K.crystal(np.asarray(p, float), unit(V(*d)), L_, r, pal, bone, mirror=mirror, sides=sides, twist=tw)
for i, (x, y, z, l, r, dx, dz) in enumerate(((.005, .235, .055, .56, .066, .05, -.10), (-.075, .225, .075, .30, .046, -.35, .10), (.082, .222, .050, .42, .056, .30, -.15), (-.125, .200, .000, .46, .052, -.75, -.30), (.140, .190, .040, .24, .040, .80, .05), (.165, .150, -.040, .36, .044, 1.25, -.35), (-.170, .140, -.030, .22, .036, -1.4, -.20), (.035, .230, -.060, .34, .050, .15, -.65), (-.055, .225, -.070, .22, .040, -.30, -.85), (.040, .215, .115, .17, .030, .15, .30), (-.030, .220, .110, .12, .026, -.10, .35), (.115, .195, .095, .14, .028, .6, .35), (-.110, .192, .085, .19, .030, -.55, .20))):
    cry(h(x, y - .025, z), (dx, 1, dz), l * H * .80, r, 'head', tw=i * 1.3, pal='ice' if i % 3 else 'frost')
ax = unit(EL - WR); s1 = unit(np.cross(ax, V(0, 0, 1))); s1 = s1 * np.sign(s1[0]); s2 = np.cross(ax, s1); s2 = s2 * np.sign(s2[2])
root_ = lerp(WR, EL, .16) + s1 * .205 - s2 * .02      # one root on the outer side above the wrist: the crystals grow out along the arm towards the elbow
for i, (o1, o2, l, r) in enumerate(((.34, -.02, 1.38, .116), (.70, .22, 1.04, .096), (.42, -.45, .90, .088), (1.08, -.10, .72, .080), (.62, .62, .56, .070), (.86, -.60, .42, .058))):
    cry(root_ + s1 * .012 * i + s2 * (.035 if i % 2 else -.035), ax + s1 * o1 + s2 * o2, l, r, 'fbR', mirror=True, tw=i * .9, sides=6)
# ---- the white veins: three, each one line down the arm with a small branch
def vein_line(ph, turn_, t0, t1, n=40):
    tq = np.linspace(t0, t1, n); ang = ph + turn_ * (tq - t0) + .11 * np.sin(8 * tq + ph * 3); O = EL + (WR - EL) * tq[:, None]; U = e1_ * np.cos(ang)[:, None] + e2_ * np.sin(ang)[:, None]; return K.rays(O, U, .6)[0], np.linspace(0, 1, n)
front = np.arctan2(V(.35, .25, .9) @ e2_, V(.35, .25, .9) @ e1_); VEINS = []
for ph, turn_, t0, t1, w in ((front - .35, 1.1, .03, 1.0, .0105), (front + .75, -.5, .10, .80, .0085), (front - 1.35, .7, .15, .70, .007)):
    C, q = vein_line(ph, turn_, t0, t1); VEINS.append((C, w * np.sin(PI * (q * .86 + .07)) ** .6))
    C2, q2 = vein_line(ph + turn_ * .35, turn_ + 1.9, t0 + (t1 - t0) * .35, t0 + (t1 - t0) * .72, 24); VEINS.append((C2, w * .65 * (1 - q2 * .85)))
# ================================================================ paint
def mix3(n, c): return np.broadcast_to(hexc(c), (n, 3))
def folds(P):
    q = hq(P); x, y, z = q[:, 0], q[:, 1], q[:, 2]; wob = noise3(P, 9., 2) - .5
    return smooth(.018, .002, np.abs(y - .140 + 1.1 * x * x - .012 * wob)) * smooth(.14, .07, x) * smooth(.12, .2, z) * .6
def skinm(P): return smooth(1.16, .98, facer(hq(P)) + .10 * (noise3(P, 14., 2) - .5)) * (hq(P)[:, 2] > 0) * ishead(P)
def skin(A, N, q, P):
    qq = hq(P); c = mix(mix3(len(P), '#48628c'), hexc('#6680a8'), smooth(.35, .75, noise3(P, 5., 3)))
    c = mix(c, hexc('#89a3c4'), smooth(1.25, .55, np.linalg.norm((qq - V(0, -.085, .28)) / V(.13, .085, .13), axis=1))); c = mix(c, hexc('#9bb6d6'), .7 * smooth(.35, .9, N[:, 1])); c = mix(c, hexc('#141d36'), .75 * folds(P))
    c = c * (1 - .16 * smooth(.60, .80, noise3(P, 38., 2)))[:, None]
    fr = .5 * smooth(.66, .78, noise3(P, 70., 2)) * smooth(.11, .15, qq[:, 1]); c = mix(c, hexc('#e4f4ff'), np.clip(fr, 0, 1))
    return skinm(P), c, .05
def socket(A, N, q, P): d = np.linalg.norm((hq(P) - V(.082, .020, .160)) * V(.95, 1.15, .8), axis=1); return .80 * smooth(.128, .048, d), '#2b3c66', .0
def nosepad(A, N, q, P): q_ = hq(P); return .75 * smooth(1.65, .55, np.linalg.norm((q_ - V(0, -.050, .325)) / V(.095, .052, .060), axis=1)), mix(mix3(len(P), '#31436c'), hexc('#56749e'), smooth(.2, .8, N[:, 1])), .0
def lips(A, N, q, P): q_ = hq(P); y0 = -.130 - .9 * np.maximum(np.abs(q_[:, 0]) - .05, 0) ** 2; return smooth(.0085, .0025, np.abs(q_[:, 1] - y0)) * smooth(.118, .085, np.abs(q_[:, 0])) * smooth(.13, .19, q_[:, 2]), '#18203c', .0
def hands(A, N, q, P): b_ = (P[:, 1] < .20) & (P[:, 2] > -.40); return b_.astype(float), mix(mix3(len(P), '#2c3c62'), hexc('#5a749e'), smooth(.45, .75, noise3(P, 8., 3))), .0
def armq(P):
    A = ab(P); d, t = segd(A, EL, WR); rel = A - (EL + (WR - EL) * t[:, None]); return t, np.arctan2(rel @ e2_, rel @ e1_)
def veinm(P):
    A = ab(P); out = np.zeros(len(P))
    for C, w in VEINS:
        fine = catmull(C, 500); wf = np.interp(np.linspace(0, 1, 500), np.linspace(0, 1, len(w)), w); d, j = cKDTree(fine).query(A, workers=2); out = np.maximum(out, smooth(1.15, .45, d / np.maximum(wf[j], 1e-4)))
    return out
FRONT = unit(V(.42, .22, .88))
def flow(P): t, a = armq(P); return np.sin(3 * a - 9.0 * t + 2.2 * noise3(P, 3., 2))
def glacier(A, N, q, P):
    Nm = np.c_[N[:, 0] * np.sign(P[:, 0]), N[:, 1:]]; face_ = Nm @ FRONT + .28 * (noise3(P, 2.6, 2) - .5) + .10 * flow(P)
    c = ramp(['#f0fcff', '#b9ecfc', '#63c6f2', '#2286da', '#0f55b8', '#0a3a94'], smooth(-.15, 1.02, face_))      # deep blue where one looks into it, pale at every edge
    c = mix(c, hexc('#d8f6ff'), .55 * smooth(.45, .95, Nm[:, 1]))
    c = mix(c, hexc('#9fe6fb'), .28 * smooth(.55, .95, flow(P)))
    core = smooth(.46, .74, noise3(P, 2.6, 3)) * smooth(.3, .8, face_); c = mix(c, hexc('#2fc4f0'), .65 * core)
    kn = np.zeros(len(P)); A = ab(P)
    for i in range(3): kn = np.maximum(kn, smooth(.030, .006, np.abs(A[:, 0] - (.894 + .138 * i))) * smooth(.40, .30, A[:, 1]) * smooth(.84, .93, A[:, 2]))
    c = mix(c, hexc('#0a3584'), .75 * kn); tip = np.zeros(len(P))
    for i in range(4): tip = np.maximum(tip, smooth(.085, .030, np.linalg.norm(A - V(.825 + .138 * i, .37, 1.02 - .034 * abs(i - 1.4)), axis=1)))
    c = mix(c, hexc('#cdf2ff'), .65 * tip)
    v = veinm(P); c = mix(c, hexc('#f4feff'), .92 * v)
    return icemask(P), c, .12 + .38 * core + .45 * v + .14 * smooth(.6, .1, face_)
K.coat('#aebfee', '#97abe4', '#7f94d4', 'fur', .05, .35, tone=.08, gap=.18, mouthc='#18203c', marks=[skin, socket, nosepad, lips, hands, glacier])
sk0 = K._skin
def sk(P, N):
    c, hm, ro, em = sk0(P, N); m = icemask(P); s_ = skinm(P); ro = lerp(ro, .07, m); hm = hm * (1 - m) * (1 - s_) + m * (.0035 * flow(P) + .002 * (noise3(P, 6., 2) - .5)) + s_ * (-.004 * folds(P) - .005 * lips(P, N, None, P)[0] + .0022 * (noise3(P, 40., 2) - .5) + .004 * (noise3(P, 16., 2) - .5)); ro = lerp(ro, .52, s_); return c, hm, ro, em
K._skin = sk
K.nz = .5; K.pose = dict(head=[.16, .22, .03], faL=[-.12, 0, 0], fbL=[-.05, 0, 0], faR=[.05, 0, .02]); K.extra = dict(lid='#3a4a70'); K.joint = .12
from wonder import wonder
wonder(K, trace='frost', power='ice', reach=.45)
from solid import solid; solid(K)
K.save(res=.0120, tris=14000)
