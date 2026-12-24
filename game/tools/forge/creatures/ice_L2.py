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
b.ell('hips', V(0, .98, -.56), [.36, .33, .35], .12); b.ell('spine', V(0, 1.36, -.30), [.52, .46, .48], .16); b.ell('chest', V(0, 1.80, .02), [.80, .56, .54], .16); b.ell('chest', V(0, 2.14, -.10), [.62, .38, .46], .2); b.cap('neck', V(0, 2.02, .24), h(0, -.02, -.10), .38, .27, .16)
b.ell('chest', V(.70, 1.97, .06), [.50, .45, .46], .18); b.ell('chest', V(-.70, 1.97, .06), [.50, .45, .46], .18)
# the mountain: (bone, foot, top, radius): one summit behind the head and one on each shoulder
PEAKS = [('chest', (0, 1.95, -.52), (0, 3.98, -.90), .80), ('chest', (.66, 2.00, -.30), (1.16, 3.36, -.62), .52)]
for bn_, a_, c_, r_ in PEAKS: b.cap(bn_, V(*a_), lerp(V(*a_), V(*c_), .25), r_ * .66, r_ * .44, .2)
SH, EL, WR = V(.90, 1.90, .08), V(1.26, 1.25, .14), V(1.14, .62, .68)
K.limb('f', 'chest', [SH, EL, WR], [.40, .29, .24], None, bulge=(1.25, 1.15), k=.12); K.pair('fc', 'fb', WR)
# the glacier arm: one smooth muscle that swells under the elbow, draws in at the wrist and ends in a broad ape fist; three soft twisting swells, like water that froze while it ran
ARM_T, ARM_R = [0, .14, .38, .66, .86, 1.0], [.285, .370, .440, .345, .275, .280]
armr = pch(ARM_T, ARM_R); ax_ = unit(WR - EL); e1_ = unit(np.cross(ax_, V(0, 0, 1.))); e2_ = np.cross(e1_, ax_)
ts_ = np.linspace(0, 1, 9)
for i in range(8): b.cap('fbR', lerp(EL, WR, ts_[i]), lerp(EL, WR, ts_[i + 1]), float(armr(ts_[i])), float(armr(ts_[i + 1])), .06)
for ph in (.3, 2.4, 4.5):
    tq = np.linspace(.04, 1.02, 12); C_ = [lerp(EL, WR, t) + (e1_ * np.cos(ph + 2.4 * t) + e2_ * np.sin(ph + 2.4 * t)) * (float(armr(min(t, 1))) - .038) for t in tq]
    for i in range(11): r_ = .066 * np.sin(PI * (i + .6) / 12.2) + .012; b.cap('fbR', C_[i], C_[i + 1], r_, r_, .07)
HS = 1.30
def hd(x, y, z): return V(1.14 + (x - 1.02) * HS, y * HS, .70 + (z - .66) * HS)      # the fist, a third larger than a man would draw it
def hcap(a, c, r0, r1, k): b.cap('fcR', hd(*a), hd(*c), r0 * HS, r1 * HS, k)
def hell(a, r, k): b.ell('fcR', hd(*a), [q * HS for q in r], k)
b.cap('fcR', WR, hd(1.02, .36, .74), .29, .30, .08); hell((1.02, .345, .755), (.265, .215, .215), .09)
for i in range(4):      # broad soft knuckles, fingers curled under
    x = .825 + .138 * i; z = .945 - .034 * abs(i - 1.4); hell((x, .335, z), (.068, .088, .084), .028)
    hcap((x, .32, z), (x, .155, z + .014), .064, .058, .015); hcap((x, .155, z + .014), (x, .070, z - .085), .058, .048, .012)
hcap((.84, .37, .70), (.745, .215, .855), .098, .072, .07); hcap((.745, .215, .855), (.815, .105, .935), .072, .046, .035)
K.limb('b', 'hips', [(.34, .94, -.55), (.56, .54, -.26), (.52, .15, -.54)], [.27, .21, .17], None, bulge=(1.2, 1.1), k=.10); b.ell('bbR', V(.53, .11, -.36), [.21, .12, .30], .07)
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
def forearm(P): d, t = segd(ab(P), EL, WR); d2 = np.linalg.norm(ab(P) - hd(1.0, .26, .76), axis=1); return ((d < .64) & (t > .05) & (ab(P)[:, 0] > .66) & (P[:, 1] < 1.40)) | ((d2 < .64) & (ab(P)[:, 0] > .55))
def icemask(P): return smooth(.0, .16, (1.40 + .16 * (noise3(P, 7., 2) - .5) + .14 * (noise3(P, 2.5, 2) - .5)) - P[:, 1]) * forearm(P)
def bone_(P):
    A = ab(P); du = segd(A, SH, EL)[0]; df = segd(A, EL, WR)[0]
    return np.select([ishead(P), (df < .56) & (A[:, 1] < .64), (df < .52) & (A[:, 0] > .76), (du < .50) & (A[:, 0] > .80), (A[:, 1] < .50) & (A[:, 2] < .1), (A[:, 1] < .90) & (A[:, 0] > .2) & (A[:, 2] < .1), A[:, 2] < -.48, A[:, 2] < -.24], ['head', 'fcR', 'fbR', 'faR', 'bbR', 'baR', 'hips', 'spine'], 'chest')
# ================================================================ fur: thick pointed locks that hang with their own weight, lavender at the root, white at the tip
def lockpaint(cs, seed, glow):
    def paint(t, x):
        st = nz(t, x, 1.4, 7., seed, 3) - .5; fi = nz(t, x, 2., 19., seed + 3, 2) - .5; c = R3(cs, t + .50 * st + .55 * fi); c = c * (1 - .10 * smooth(.55, 1., np.abs(x)))[..., None]; return c, np.ones(t.shape), c * (glow * smooth(.25, 1., t))[..., None]
    return paint
FUR = ['#8f8ed8', '#aab0ec', '#cdd4f8', '#eef1fe', '#ffffff', '#ffffff']
S.tex('fur', 256, 64, lockpaint(FUR, 2, .13), blend=False, rough=.82)
S.tex('fur2', 256, 64, lockpaint(['#8682d0', '#9ea2e6', '#bfc8f6', '#e0e8fe', '#f8faff', '#ffffff'], 5, .11), blend=False, rough=.82)
def locks(P, N, d, L, W, tex, bn, lift=.10, grav=.8, clear=None, mirror=True):
    """One thick lock per root (14 triangles): a raised back, both sides running into one point."""
    n = len(P); d = unit3_(d - N * (d * N).sum(1, keepdims=True)); lift = np.broadcast_to(np.asarray(lift, float), (n,)); grav = np.broadcast_to(np.asarray(grav, float), (n,))
    T = [0, .26, .52, .77, 1.0]; C = [P - N * .020]; c = C[0]
    wav = np.sin(5.0 * P[:, 1] + 4.2 * P[:, 2] + 2.4 * np.abs(P[:, 0])); side0 = unit3_(np.cross(d, N))
    for k in range(1, 5):
        t = T[k]; g = (grav * t ** 1.3)[:, None]; dr = unit3_(d * (1 - g) + V(0, -1, -.06) * g); c = c + dr * (L * (T[k] - T[k - 1]))[:, None] + side0 * (L * .055 * wav * np.sin(t * 4.4))[:, None] * (T[k] - T[k - 1]) * 3
        hgt = .020 + L * lift * np.sin(t * 2.3)
        for _ in range(2): fl = field(K.base, c); c = c - grads(K.base, c) * ((fl - hgt) * np.where(fl < hgt, 1., .12))[:, None]
        C.append(c)
    NB = [grads(K.base, q) for q in C]; rows_t = np.array(T)
    for k in range(4):
        pass
    wk = [.62, 1.0, .86, .54]
    V_, Nn_, UV = [], [], []
    for k in range(4):
        Tg = unit3_(C[min(k + 1, 4)] - C[max(k - 1, 0)]); Q = unit3_(np.cross(Tg, NB[k])); O = unit3_(np.cross(Q, Tg)); w = (W * wk[k])[:, None]
        for x, q in ((-1, C[k] - Q * w), (0, C[k] + O * w * .62), (1, C[k] + Q * w)):
            V_.append(q); Nn_.append(unit3_(NB[k] + .55 * x * Q + .18 * O + V(0, .30, 0))); UV.append((.5 + .5 * x, T[k]))
    V_.append(C[4]); Nn_.append(unit3_(NB[4] + V(0, .30, 0))); UV.append((.5, 1.0))
    V_ = np.stack(V_, 1); Nn_ = np.stack(Nn_, 1); UV = np.array(UV); f = []
    for k in range(3):
        a = 3 * k; f += [[a, a + 3, a + 1], [a + 1, a + 3, a + 4], [a + 1, a + 4, a + 2], [a + 2, a + 4, a + 5]]
    f += [[9, 12, 10], [10, 12, 11]]; f = np.array(f)
    for i in range(n):
        v = V_[i]; nn = Nn_[i]; g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); ff = f if (g * nn[f[:, 0]]).sum() > 0 else f[:, ::-1]
        S.q.append((str(tex[i]), v, nn, UV, ff, [(str(bn[i]), np.ones(13))]))
        if mirror: M_ = V(-1, 1, 1); bo = str(bn[i]); S.q.append((str(tex[i]), v * M_, nn * M_, UV, ff[:, ::-1], [(bo[:-1] + 'L' if bo[-1] == 'R' else bo, np.ones(13))]))
def roots(lo, hi, keep, gap, n0, seed):
    g = np.random.default_rng(seed); P = g.uniform(lo, hi, (n0, 3)); P = P[np.abs(field(K.base, P)) < .04]
    for _ in range(8): P = P - grads(K.base, P) * field(K.base, P)[:, None] * .9
    P = P[(np.abs(field(K.base, P)) < .003) & (P[:, 0] > .004)]; P = P[keep(P)]; r = gap(P); T_ = cKDTree(P); dead = np.zeros(len(P), bool); kp = []
    for k in range(len(P)):
        if not dead[k]: kp.append(k); dead[T_.query_ball_point(P[k], r[k])] = True
    return P[kp]
def body_keep(P): return (~ishead(P) | (hq(P)[:, 1] < -.185)) & (P[:, 1] > .24) & (icemask(P) < .5)
def length(P):      # a great mantle over shoulders and arms, shorter on throat, belly and legs
    y = P[:, 1]; A = ab(P); m = smooth(1.25, 2.05, y); belly = smooth(.15, .5, A[:, 2]) * smooth(1.9, 1.5, y) * smooth(.75, .5, A[:, 0]); L = .36 + .34 * m; L = L * (1 - .28 * belly); du = segd(A, SH, EL)[0]; L = np.where((du < .56) & (A[:, 0] > .80) & (y < 1.9), .58, L)
    throat = smooth(.55, .30, np.linalg.norm(A - V(0, 1.92, .62), axis=1)); L = L * (1 - .40 * throat)
    return np.minimum(L * (1 + .22 * (noise3(A, 3., 2) - .5)), np.maximum(y * .92, .10))
P = roots((0, .2, -1.2), (1.8, 2.8, 1.0), body_keep, lambda P: .047 + .094 * np.clip(length(P), 0, .7), 300000, 5); N = grads(K.base, P); A = ab(P)
du = segd(A, SH, EL)[0]; warm = (smooth(.66, .44, du) * smooth(.60, .86, A[:, 0]))[:, None]; up_ = smooth(.15, .85, N[:, 1])[:, None]
d = unit3_(lerp(np.tile(V(.10, -1, -.25), (len(P), 1)), unit(EL - SH) + V(.16, -.15, -.30), warm) + up_ * V(.75, -.25, -.62))
L = length(P) * rg.uniform(.86, 1.20, len(P)); onarm = (A[:, 0] > .80) & (P[:, 1] < 2.0); L = np.where(onarm, np.minimum(L, np.maximum((P[:, 1] - 1.16) * 1.15, .20)), L);      # the glacier stays free
tex = np.where(noise3(A, 2.6, 2) > .55, 'fur2', 'fur'); print('body locks', len(P) * 2)
locks(P, N, d, L, np.clip(L * .095, .028, .056), tex, bone_(P), lift=.11, grav=.72)
def head_keep(P): q = hq(P); return ishead(P) & ~isface(P) & (q[:, 1] > -.185) & (q[:, 2] < .17) & ~((q[:, 0] < .12) & (q[:, 1] > .13) & (q[:, 2] > -.14))
P = roots((0, 1.8, .1), (.7, 3.0, 1.3), head_keep, lambda P: np.full(len(P), .066), 200000, 9); N = grads(K.base, P); q = hq(P); o = unit3_(q * V(1, 1, 0)); L = lerp(.18, .38, smooth(.12, -.14, q[:, 2])) * rg.uniform(.88, 1.14, len(P)); print('head locks', len(P) * 2)
locks(P, N, o * V(.75, .35, 1) + V(0, -.55, -1.0), L, np.clip(L * .12, .022, .040), np.where(rg.random(len(P)) < .3, 'fur2', 'fur'), np.full(len(P), 'head'), lift=.09, grav=.55)
hy = np.linspace(.62, 2.50, 12)
for row, (rx, ry, z_, l_) in enumerate(((.176, .186, .080, .17), (.202, .212, .015, .30))):      # the ruff: cheeks and jaw, soft, never a beard
    a_ = hy + row * .06; P = np.array([h(rx * np.sin(q_), -.035 + ry * np.cos(q_), z_) for q_ in a_]); P, N = K.snug(P, 4); P = P + N * (.030 - .008 * row); ck = np.exp(-((a_ - 1.85) / .55) ** 2)
    o = unit3_(np.c_[np.sin(a_) * (.80 + .5 * ck), np.cos(a_) * .45 - .35, -.55 - .2 * row + .25 * ck]); Lr = l_ * H * .62 * (1 + .45 * ck) * rg.uniform(.9, 1.12, len(a_))
    locks(P, N, o, Lr, np.clip(Lr * .14, .024, .058), np.full(len(P), 'fur'), np.full(len(P), 'head'), lift=.10 - .02 * row, grav=.45)
# ================================================================ the mountain: three calm summits of one range; snow everywhere, blue rock only in the steep faces
def spire(t, x):
    a = x * PI; rid = np.cos(3 * a + .6 + .6 * np.sin(5 * t)); wob = nz(t, x, 3.5, 3.0, 5, 3) - .5; streak = nz(t, x, 2.2, 18., 3, 4) - .5
    face_ = smooth(.20, -.25, rid + 1.0 * wob + 1.3 * streak) * smooth(.30, .42, t + .4 * wob + .6 * streak) * smooth(.86, .70, t + .25 * wob + .5 * streak)      # steep hollows below the summit
    face_ = np.maximum(face_, .9 * smooth(.16, .26, streak + .5 * wob) * smooth(.45, .55, t) * smooth(.84, .74, t))
    snow = R3(['#aab4ee', '#d2dafa', '#f2f5ff', '#ffffff'], .15 + 1.5 * t + .30 * np.clip(rid, -.4, 1) + .5 * streak)
    rock = R3(['#2a427e', '#3d5a9a', '#5c7ebc', '#8aa6da'], .45 + 1.2 * wob + 1.4 * streak)
    c = mix(snow, rock, face_); return c, np.ones(t.shape), c * (.11 - .08 * face_)[..., None]
S.tex('spire', 384, 256, spire, blend=False, rough=.6)
FOOT = []
def peak(bone, a, c, r, spin, mirror, n=22, m=11):
    a, c = V(*a), V(*c); d = c - a; mid = a + V(d[0] * .42, d[1] * .55, d[2] * .34); tq = np.linspace(0, 1, m); C = (1 - tq)[:, None] ** 2 * a + (2 * tq * (1 - tq))[:, None] * mid + (tq ** 2)[:, None] * c
    T_ = unit3_(np.gradient(C, axis=0)); U = unit3_(np.cross(T_, V(1., 0, .001))); W_ = np.cross(T_, U); q = np.linspace(-PI, PI, n + 1); R_ = r * np.interp(tq, [0, .18, .36, .46, .62, .72, .86, 1], [1.00, .86, .72, .56, .44, .29, .15, .0])
    ridge = np.cos(3 * q[None] + .6 + .6 * np.sin(5 * tq[:, None] + spin)); arete = np.sign(ridge) * np.abs(ridge) ** .7
    rad_ = 1.0 + .34 * arete + .07 * np.sin(2 * q[None] + 7 * tq[:, None] + spin) + rg.uniform(-.075, .075, (m, n + 1)); rad_[:, -1] = rad_[:, 0]
    ang = q + spin; dirs = U[:, None] * np.cos(ang)[None, :, None] + W_[:, None] * np.sin(ang)[None, :, None]
    G = C[:, None] + dirs * (R_[:, None] * rad_)[..., None]
    Nn = np.cross(np.gradient(G, axis=1), np.gradient(G, axis=0)); Nn = unit3_(Nn * np.sign((Nn * dirs).sum(-1, keepdims=True) + 1e-9)); Nn = unit3_(Nn + .06 * dirs); Nn[-1] = T_[-1]
    tt, xx = np.meshgrid(tq, np.linspace(0, 1, n + 1), indexing='ij'); S.grid('spire', G, Nn, tt, xx, bone, mirror); FOOT.append((bone, C, T_, U, W_, R_, spin, mirror))
for i, (bn_, a_, c_, r_) in enumerate(PEAKS): peak(bn_, a_, c_, r_, (.35, 1.9)[i], i > 0)
peak('spine', (0, 1.75, -.55), (0, 2.66, -1.22), .40, 2.6, False, 16, 8)      # the ridge runs out down the back
# the coat's snow climbs a little way up the mountain: locks hang over every foot
for k_, (bone, C, T_, U, W_, R_, spin, mirror) in enumerate(FOOT):
    for row, t_ in enumerate((.20, .30, .39)):
        j = t_ * (len(C) - 1); i0 = int(j); f_ = j - i0; c0 = lerp(C[i0], C[i0 + 1], f_); r0 = lerp(R_[i0], R_[i0 + 1], f_); cnt = int(TAU * r0 / (.165 + .03 * row))
        a_ = np.linspace(-PI, PI, cnt, endpoint=False) + rg.uniform(-.1, .1, cnt) + row * .2; dr = U[i0][None] * np.cos(a_ + spin)[:, None] + W_[i0][None] * np.sin(a_ + spin)[:, None]
        P = c0 + dr * r0 * 1.02 + T_[i0] * rg.uniform(-.06, .08, cnt)[:, None]; keep_ = (field(K.base, P) > .01) & (np.ones(cnt, bool) if mirror else P[:, 0] > .02); P, dr = P[keep_], dr[keep_]
        if not len(P): continue
        down = unit3_(V(0, -1, 0) + dr * .55); L = rg.uniform(.30, .50, len(P)) * (1 - .18 * row); Wd = L * .11; side = unit3_(np.cross(down, dr)); wk = [.7, 1., .8, .48]; vv, nv, uv_ = [], [], []
        for k, tk in enumerate((0, .26, .52, .77)):
            cc_ = P + down * (L * tk)[:, None] + dr * (.06 * L * np.sin(2.6 * tk))[:, None] - dr * (.03 if tk == 0 else 0)
            for x in (-1, 0, 1): vv.append(cc_ + side * (Wd * wk[k] * x)[:, None] + dr * (Wd * wk[k] * .55 * (x == 0))[:, None]); nv.append(unit3_(dr + .5 * x * side + V(0, .5, 0))); uv_.append((.5 + .5 * x, .30 + .70 * tk))
        vv.append(P + down * L[:, None]); nv.append(unit3_(dr + V(0, .5, 0))); uv_.append((.5, 1.0)); vv = np.stack(vv, 1); nv = np.stack(nv, 1); uv_ = np.array(uv_)
        f = []
        for k in range(3): a3 = 3 * k; f += [[a3, a3 + 3, a3 + 1], [a3 + 1, a3 + 3, a3 + 4], [a3 + 1, a3 + 4, a3 + 2], [a3 + 2, a3 + 4, a3 + 5]]
        f = np.array(f + [[9, 12, 10], [10, 12, 11]])
        for i in range(len(P)):
            v = vv[i]; nn = nv[i]; g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); ff = f if (g * nn[f[:, 0]]).sum() > 0 else f[:, ::-1]; S.q.append(('fur', v, nn, uv_, ff, [(bone, np.ones(13))]))
            if mirror: M_ = V(-1, 1, 1); S.q.append(('fur', v * M_, nn * M_, uv_, ff[:, ::-1], [(bone, np.ones(13))]))
# ================================================================ the frozen waterfall: it leaves the summit's flank, pours over the skull and hangs in round curtains to the brow
def fallpaint(t, x):
    lobe = (np.cos(x * PI * 5) * .5 + .5) ** .55; run = nz(t, x, .8, 17., 5, 3) - .5; fine = nz(t, x, 1.6, 52., 8, 2) - .5
    c = R3(['#0d357e', '#1c5cae', '#3b90d0', '#78c2ea', '#c4ecfc'], .10 + .46 * lobe + 1.1 * run + .7 * fine + .14 * t)      # deep in the folds, clear on the backs
    gl = smooth(.60, .95, lobe) * smooth(.06, .14, run + .5 * fine) * smooth(.06, .3, t); c = mix(c, hexc('#eefbff'), np.clip(.85 * gl + .55 * smooth(.88, .99, t), 0, 1))
    c = mix(c, hexc('#eef4ff'), smooth(.22, .04, t + .5 * run))      # it leaves the snow white
    return c, np.ones(t.shape), c * (.05 + .10 * smooth(.7, 1, t) + .08 * gl)[..., None]
S.tex('fall_ice', 384, 192, fallpaint, blend=False, rough=.07)
def pour():
    nu, m = 41, 17; u = np.linspace(-1, 1, nu); au = np.abs(u); lobe = (np.cos(u * PI * 5) * .5 + .5) ** .55; G = np.zeros((m, nu, 3)); dy = np.interp(au, [0, .2, .4, .6, .8, 1], [.090, .115, .120, .075, -.045, -.085])
    for i, x in enumerate(u):
        a = abs(x); ey = dy[i] + .050 * (1 - lobe[i]) - .006; ez = .250 - .12 * a ** 2 - .06 * a ** 6
        pts = [V(x * .13, 3.46 - .16 * a * a, -.66), h(x * .12, .40 - .14 * a * a, -.23), h(x * .175, .315 - .22 * a * a, -.035), h(x * .20, max(.232 - .20 * a * a, ey + .05), min(.125, ez + .01) - .02 * a), h(x * .215, ey, ez)]
        G[:, i] = catmull(pts, m)
    fl = field(K.base, G.reshape(-1, 3)); Gn = grads(K.base, G.reshape(-1, 3)); G = G - (Gn * np.minimum(fl - .045, 0)[:, None]).reshape(G.shape); Gn = unit3_(grads(K.base, G.reshape(-1, 3)) + V(0, .25, .15)).reshape(G.shape)
    t = np.linspace(0, 1, m)[:, None]; bul = (.012 + .052 * lobe[None] * smooth(.10, .55, t) + .022 * smooth(.75, .98, t) * lobe[None]) * smooth(1.02, .80, au)[None]
    G = G + Gn * bul[..., None]
    T_ = unit3_((G[-1] - G[-2])); lip1 = G[-1] + T_ * (.012 + .018 * lobe)[:, None] - Gn[-1] * (.030 * lobe + .006)[:, None]; lip2 = lip1 - Gn[-1] * (.040 * lobe + .006)[:, None] - T_ * .012      # a thick round lip, curled under
    G = np.concatenate([G, lip1[None], lip2[None]]); k = len(G)
    N = np.cross(np.gradient(G, axis=1), np.gradient(G, axis=0)); N = unit3_(N.reshape(-1, 3)).reshape(G.shape); N = N * np.sign((N[:10] * Gn[:10]).sum() + 1e-9)
    tt, xx = np.meshgrid(np.linspace(0, 1, k), np.linspace(0, 1, nu), indexing='ij'); S.grid('fall_ice', G, N, tt, xx, [('head', smooth(.18, .45, tt)), ('chest', 1 - smooth(.18, .45, tt))])
pour()
# ================================================================ no crystals on the arms: the ice is the arm
ax = unit(EL - WR)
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
TQ_ = .58; O_ = EL + (WR - EL) * TQ_; SPOTS = []
for d_ in (V(.20, .20, .96), V(-.38, .22, .90)):      # the left arm shows its outer front, the right one its inner front
    aim = unit(d_ - ax_ * (d_ @ ax_)); SPOTS.append((K.rays(O_, aim, .6)[0][0], aim, unit(np.cross(ax_, aim))))
def inside(P):
    """(shape, halo) of the thing frozen in the arm: left (x > 0) a feather of light, right a small star flower."""
    A = ab(P); left = P[:, 0] > 0; pick = lambda k: np.where(left[:, None], SPOTS[0][k], SPOTS[1][k]); d = A - pick(0); u = d @ ax_; v = (d * pick(2)).sum(1); near = smooth(.34, .18, np.abs((d * pick(1)).sum(1)))
    q = np.clip(u / .38, -1, 1); sv = v - .075 * q * q + .03 * q      # feather: a curved quill, a pointed vane of slanted barbs, a bare stem at the elbow end
    hw = .135 * np.clip(1 - ((q - .12) / .88) ** 2, 0, 1) ** .7 * (q > -.62); barb = .5 + .5 * np.cos((u - np.abs(sv) * 1.15) * 105); vane = smooth(1.05, .75, np.abs(sv) / np.maximum(hw, 1e-3)) * (.62 + .38 * smooth(.2, .7, barb)) * (hw > .004)
    quill = smooth(.018, .007, np.abs(sv)) * (np.abs(u) < .40); feather = np.maximum(vane * .88, quill)
    r = np.hypot(u, v); th = np.arctan2(v, u) + .35; k = np.abs(np.cos(2.5 * th)); edge = .070 + .165 * k ** 3.5; petal = smooth(1.08, .86, r / edge) * (.60 + .40 * smooth(.04, .16, r)); heart = smooth(.060, .036, r); flower = np.maximum(petal * (1 - .5 * smooth(.012, .004, np.abs(r - .070))), heart)
    shp = np.where(left, feather, flower) * near; halo = np.exp(-((u / np.where(left, .34, .24)) ** 2 + (v / np.where(left, .22, .24)) ** 2) ** 1.3) * near
    return shp, halo, left, np.where(left, np.abs(sv) < .02, heart > .5)
def flow(P): t, a = armq(P); return np.sin(3 * a - 9.0 * t + 2.2 * noise3(P, 3., 2))
def glacier(A, N, q, P):
    Nm = np.c_[N[:, 0] * np.sign(P[:, 0]), N[:, 1:]]; face_ = Nm @ FRONT + .30 * (noise3(P, 2.6, 2) - .5) + .12 * flow(P)
    c = ramp(['#d8f6ff', '#86d8f8', '#35a0e6', '#1668c6', '#0b469e', '#083680'], smooth(-.30, 1.02, face_))      # deep where one looks into it, pale only at the thin edges
    c = mix(c, hexc('#e4f9ff'), .60 * smooth(.55, .97, Nm[:, 1]))
    wp = P + .16 * np.c_[noise3(P, 3., 2), noise3(P + 7, 3., 2), noise3(P + 13, 3., 2)]
    deep = smooth(.50, .72, noise3(wp, 3.2, 3)); c = mix(c, hexc('#041c54'), .45 * deep * smooth(.1, .7, face_))      # shadows far inside
    core = smooth(.52, .76, noise3(wp + 3, 2.4, 3)) * (1 - deep); c = mix(c, hexc('#2cc8f4'), .40 * core)
    sheet_ = smooth(.030, .004, np.abs(noise3(wp * V(1, .45, 1), 3.0, 2) - .5)); c = mix(c, hexc('#9fe4fc'), .16 * sheet_)      # old cracks that catch the light
    kn = np.zeros(len(P)); A = ab(P)
    for i in range(3): kn = np.maximum(kn, smooth(.038, .008, np.abs(A[:, 0] - (1.14 + (.894 + .138 * i - 1.02) * HS))) * smooth(.52, .39, A[:, 1]) * smooth(.93, 1.05, A[:, 2]))
    c = mix(c, hexc('#052056'), .92 * kn)
    for i in range(4): c = mix(c, hexc('#c4eefc'), .65 * np.exp(-(((A[:, 0] - (1.14 + (.825 + .138 * i - 1.02) * HS)) / .060) ** 2 + ((A[:, 1] - .42) / .085) ** 2)) * smooth(.3, .8, N[:, 2] + .6 * N[:, 1]))
    v = veinm(P) * (1 - inside(P)[1]); c = mix(c, hexc('#a8e4ff'), .28 * v)
    shp, halo, left, mid = inside(P); c = mix(c, hexc('#072766'), .85 * halo)      # the old ice is darkest round the thing
    sm = np.zeros(len(P))      # seen through ice: the edges swim
    for k, o in enumerate((V(0, 0, 0), V(.022, .012, 0), V(-.022, -.008, 0), V(0, .026, -.012), V(0, -.026, .012))): sm += inside(P + o * np.where(P[:, 0:1] > 0, 1, -1))[0]
    sm = sm / 5; depth = .45 + .55 * smooth(.30, .70, noise3(P, 6., 2))
    lit = np.where(left[:, None], mix(mix3(len(P), '#bfe6e0'), hexc('#fff6d0'), mid.astype(float)), mix(mix3(len(P), '#b9c6fa'), hexc('#f4e2b8'), mid.astype(float)))
    c = mix(c, lit, sm * (.55 + .35 * depth))
    c = mix(c, hexc('#1c6cc0'), .16 * sm * (1 - depth))
    return icemask(P), c, (.07 + .16 * core + .12 * v + .14 * sheet_ + .12 * smooth(.4, -.1, face_)) * (1 - .8 * halo) + .24 * sm
K.coat('#b9bdf0', '#a9aee8', '#989ddc', 'fur', .05, .35, tone=.08, gap=.18, mouthc='#18203c', marks=[skin, socket, nosepad, lips, hands, glacier])
sk0 = K._skin
def sk(P, N):
    c, hm, ro, em = sk0(P, N); m = icemask(P); s_ = skinm(P); ro = lerp(ro, .07, m); hm = hm * (1 - m) * (1 - s_) + m * (.0035 * flow(P) + .002 * (noise3(P, 6., 2) - .5)) + s_ * (-.004 * folds(P) - .005 * lips(P, N, None, P)[0] + .0022 * (noise3(P, 40., 2) - .5) + .004 * (noise3(P, 16., 2) - .5)); ro = lerp(ro, .52, s_); return c, hm, ro, em
K._skin = sk
K.nz = .5; K.pose = dict(head=[.16, .22, .03], faL=[-.12, 0, 0], fbL=[-.05, 0, 0], faR=[.05, 0, .02]); K.extra = dict(lid='#3a4a70'); K.joint = .12
from wonder import wonder
wonder(K, trace='frost', power='ice', reach=.45)
from solid import solid; solid(K)
K.save(res=.0120, tris=10200)
