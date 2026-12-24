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
b.cap('fbR', lerp(EL, WR, .15), lerp(EL, WR, .80), .22, .25, .06); b.ell('fcR', V(1.02, .36, .72), [.22, .17, .19], .05)
for i in range(4):      # broad ape knuckles
    x = .80 + .145 * i; z = .94 - .035 * abs(i - 1.3); b.cap('fcR', V(x, .40, .78), V(x, .27, z), .060, .060, .022); b.cap('fcR', V(x, .25, z), V(x, .085, z - .09), .052, .046, .014)
b.cap('fcR', V(.80, .42, .66), V(.69, .24, .80), .072, .058, .04); b.cap('fcR', V(.69, .24, .80), V(.74, .10, .87), .056, .040, .02)
K.limb('b', 'hips', [(.34, .94, -.55), (.56, .54, -.26), (.52, .15, -.54)], [.31, .23, .17], None, bulge=(1.2, 1.1), k=.10); b.ell('bbR', V(.53, .11, -.36), [.21, .12, .30], .07)
for i in range(4): b.ell('bbR', V(.40 + .09 * i, .07, -.09 - .02 * abs(i - 1.5)), [.052, .055, .075], .02)
# ================================================================ the head of a snow ape: brow of bone, deep eyes, a short broad muzzle that stands forward
e, cc = K._e, K._c
e('head', (0, .060, -.070), (.200, .205, .200), .06); cc('head', (0, .200, -.10), (0, .130, .060), .075, .070, .06); e('head', (.112, -.050, .040), (.092, .110, .105), .06)
cc('head', (0, -.040, .110), (0, -.075, .255), .118, .092, .045); e('head', (0, -.078, .268), (.112, .070, .072), .03); e('jaw', (0, -.160, .150), (.112, .062, .135), .035); e('head', (.064, -.092, .235), (.055, .048, .070), .025)
cc('head', (0, .082, .175), (.092, .090, .158), .050, .052, .025); cc('head', (.092, .090, .158), (.168, .050, .085), .052, .034, .025)      # the brow
cc('head', (0, .045, .175), (0, -.030, .285), .030, .036, .022); e('head', (0, -.046, .312), (.072, .040, .038), .018); e('head', (.046, -.052, .305), (.034, .030, .034), .012)      # a wide flat nose
for s_ in (1, -1): b.ell('head', h(.036 * s_, -.048, .346), V(.024, .013, .030) * H, .007, rot(0, 30 * s_, 22 * s_), -1)
b.cut('jaw', h(0, -.130, .25), np.array([.135, .0042, .13]) * H, .006, rot(7)); b.cut('head', h(0, -.082, .345), np.array([.0035, .030, .02]) * H, .006)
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
def icemask(P): return smooth(.0, .26, (1.34 + .30 * (noise3(P, 7., 2) - .5) + .24 * (noise3(P, 2.5, 2) - .5)) - P[:, 1]) * forearm(P)
def bone_(P):
    A = ab(P); du = segd(A, SH, EL)[0]; df = segd(A, EL, WR)[0]
    return np.select([ishead(P), (df < .40) & (A[:, 1] < .50), (df < .40) & (A[:, 0] > .70), (du < .40) & (A[:, 0] > .74), (A[:, 1] < .50) & (A[:, 2] < .1), (A[:, 1] < .90) & (A[:, 0] > .2) & (A[:, 2] < .1), A[:, 2] < -.48, A[:, 2] < -.24], ['head', 'fcR', 'fbR', 'faR', 'bbR', 'baR', 'hips', 'spine'], 'chest')
# ================================================================ long silky strands: narrow cards, each cut into five hairs that run out to points
HAIR = ['#5568b4', '#8699dc', '#c8d6fc', '#f8faff', '#ffffff']
for k_, sd in enumerate((3.1, 5.7, 8.9)): S.tex(f'hair{k_}', 512, 192, comb(HAIR, sd, .50, .11, n=5), blend=False, rough=.8)
S.tex('hairice', 512, 192, comb(['#aebdee', '#e6eeff', '#d4f4ff', '#7fd6f6', '#3fa8e6'], 4.4, .50, .20, n=5), blend=False, rough=.35)
def strands(P, N, d, L, W, tex, bn, lift=.07, sag=.10, lean=0., mirror=True):
    """One card per root, four steps long, vaulted a little; its normals lean outwards from the body."""
    m = 4; t = np.linspace(0, 1, m); X = np.array([-1., 0, 1]); d = unit3_(d - N * (d * N).sum(1, keepdims=True) * (1 - lean)); d = unit3_(d + np.cross(N, d) * rg.normal(0, .12, (len(P), 1))); Bn = unit3_(np.cross(d, N)); C = []
    for k in range(m):
        c = P - N * .012 + Bn * (L * .10 * np.sin(t[k] * 3.6 + 9 * P[:, 0] + 7 * P[:, 2]) * t[k])[:, None] + d * (L * t[k])[:, None] + N * (.012 + L * lift * np.sin(t[k] * 2.2))[:, None] - V(0, 1, 0) * (L * sag * t[k] ** 2)[:, None]
        if k: fl = field(K.base, c); c = c - grads(K.base, c) * np.minimum(fl - (.008 + L * .04 * t[k]), 0)[:, None]
        C.append(c)
    C = np.stack(C, 1)
    for i in range(len(P)):
        G = C[i][:, None] + Bn[i] * (W[i] * X)[None, :, None] + N[i] * (W[i] * .35 * (X == 0))[None, :, None]; Nn = unit3_(np.tile(N[i] + .35 * X[:, None] * Bn[i] + V(0, .25, 0), (m, 1))).reshape(m, 3, 3)
        S.grid(str(tex[i]), G, Nn, np.tile(t[:, None], (1, 3)), np.tile(X[None] * .5 + .5, (m, 1)), str(bn[i]), mirror)
def roots(lo, hi, keep, gap, n0, seed):
    g = np.random.default_rng(seed); P = g.uniform(lo, hi, (n0, 3)); P = P[np.abs(field(K.base, P)) < .04]
    for _ in range(8): P = P - grads(K.base, P) * field(K.base, P)[:, None] * .9
    P = P[(np.abs(field(K.base, P)) < .003) & (P[:, 0] > .004)]; P = P[keep(P)]; r = gap(P); T_ = cKDTree(P); dead = np.zeros(len(P), bool); kp = []
    for k in range(len(P)):
        if not dead[k]: kp.append(k); dead[T_.query_ball_point(P[k], r[k])] = True
    return P[kp]
def body_keep(P): return ~ishead(P) & (P[:, 1] > .24) & (icemask(P) < .30)
def length(P):      # a long silky mantle over shoulders and back, short on belly, legs
    y = P[:, 1]; A = ab(P); m = smooth(1.35, 2.05, y); belly = smooth(.2, .5, A[:, 2]) * smooth(1.9, 1.5, y) * smooth(.75, .5, A[:, 0]); L = .24 + .34 * m; L = L * (1 - .55 * belly); du = segd(A, SH, EL)[0]; L = np.where((du < .42) & (A[:, 0] > .75) & (y < 1.8), .42, L); return np.minimum(L * (1 + .5 * (noise3(A, 4., 2) - .5)), np.maximum(y - .06, .08))
P = roots((0, .2, -1.2), (1.6, 2.8, 1.0), body_keep, lambda P: .050 + .082 * np.clip(length(P), 0, .55) , 260000, 5); N = grads(K.base, P); A = ab(P); du = segd(A, SH, EL)[0]
d = np.tile(V(0, -1, -.18), (len(P), 1)); arm = (du < .42) & (A[:, 0] > .75); d[arm] = unit(EL - SH); L = length(P) * rg.uniform(.82, 1.2, len(P)); elbow = (segd(A, EL, WR)[0] < .50) & (P[:, 1] < 1.62) & (A[:, 0] > .72)
tex = np.where(elbow & (rg.random(len(P)) < .8), 'hairice', np.char.add('hair', rg.integers(0, 3, len(P)).astype(str))); print('body strands', len(P) * 2)
strands(P, N, d, L, np.clip(L * .24, .040, .11), tex, bone_(P), lift=.09, sag=.20)
def head_keep(P): q = hq(P); return ishead(P) & ~isface(P) & (q[:, 1] > -.16) & (q[:, 2] < .17)
P = roots((0, 1.8, .1), (.7, 3.0, 1.3), head_keep, lambda P: np.full(len(P), .058), 200000, 9); N = grads(K.base, P); q = hq(P); o = q * V(1, 1, 0); o = unit3_(o); L = lerp(.14, .36, smooth(.12, -.14, q[:, 2])) * rg.uniform(.8, 1.2, len(P)); print('head strands', len(P) * 2)
strands(P, N, o * V(.8, .5, 1) + V(0, -.45, -1.0), L, np.clip(L * .20, .030, .065), np.char.add('hair', rg.integers(0, 3, len(P)).astype(str)), np.full(len(P), 'head'), lift=.14, sag=.08)
hy = np.linspace(-1.95, 1.95, 62)
for row, (rx, ry, z_, l_) in enumerate(((.172, .182, .085, .15), (.190, .200, .030, .24), (.212, .222, -.040, .32))):
    a_ = hy + row * .03; P = np.array([h(rx * np.sin(q), -.035 + ry * np.cos(q), z_) for q in a_[a_ > 0]]); P, N = K.snug(P, 4); P = P + N * (.030 - .006 * row); o = unit3_(np.c_[np.sin(a_[a_ > 0]) * .55, np.cos(a_[a_ > 0]) * .55 - .25, -np.full(len(P), .75)])
    strands(P, N, o, l_ * H * .62 * rg.uniform(.85, 1.15, len(P)), np.full(len(P), .048), np.char.add('hair', rg.integers(0, 3, len(P)).astype(str)), np.full(len(P), 'head'), lift=.20 - .04 * row, sag=.06, lean=.6)
# ================================================================ the beard: one waterfall of silver from cheeks and chin, its ends freezing to ice
S.tex('beard', 1024, 256, comb(['#aab8e6', '#dce4fc', '#ffffff', '#f4f8ff', '#cfeefd', '#86d4f6'], 6.3, .62, .14, n=6), blend=False, rough=.55)
def fall(p, L, w, out, bone, side=0.):
    C = line([p, p + V(out * .5, -L * .16, .10), p + V(out, -L * .50, .13), p + V(out * 1.1 + side, -L * .80, .11), p + V(out * 1.1 + side * 1.6, -L, .07)], 9)
    for _ in range(2): f_ = field(K.base, C); C = C - grads(K.base, C) * np.minimum(f_ - .05 - np.linspace(0, .13, len(C)), 0)[:, None]
    C[0] = p; S.ribbon('beard', C, unit(V(1, 0, -out * 2.2)), [w * .45, w, w, w * .85, w * .6], bone, n=3, cup=.45, wave=.05, ph=rg.uniform(0, 6)); return C
for row, (n_, a1, yy, zz, Ln, ww) in enumerate(((13, 1.0, -.150, .225, .72, .082), (11, .86, -.180, .170, 1.22, .092), (15, 1.0, -.100, .140, .52, .072))):
    for i in range(n_):
        u = lerp(-1, 1, i / (n_ - 1.)) * a1
        if row == 2: u = np.sign(u or 1) * lerp(.62, 1.05, abs(u)); p = h(.165 * u, -.035 - .10 * (1 - abs(u)) - .02, .175 - .14 * (abs(u) - .6))
        else: p = h(.140 * u, yy + .055 * u * u, zz - .07 * u * u)
        l = Ln * (1 - .58 * abs(u) ** 1.1) * rg.uniform(.74, 1.24) * H * .64; C = fall(p, l, ww * rg.uniform(.85, 1.15), u * .10, 'jaw', side=.04 * rg.normal())
        if row < 2: K.crystal(C[-2], unit(V(u * .1, -1, .05)), rg.uniform(.14, .34), .024, 'frost', 'jaw', mirror=False, sides=5, twist=i)
# ================================================================ ice: the wild crown, the glaciers of the arms
def cry(p, d, L_, r, bone, mirror=False, tw=0., sides=6, pal='ice'): K.crystal(np.asarray(p, float), unit(V(*d)), L_, r, pal, bone, mirror=mirror, sides=sides, twist=tw)
for i, (x, y, z, l, r, dx, dz) in enumerate(((.005, .235, .055, .56, .066, .05, -.10), (-.075, .225, .075, .30, .046, -.35, .10), (.082, .222, .050, .42, .056, .30, -.15), (-.125, .200, .000, .46, .052, -.75, -.30), (.140, .190, .040, .24, .040, .80, .05), (.165, .150, -.040, .36, .044, 1.25, -.35), (-.170, .140, -.030, .22, .036, -1.4, -.20), (.035, .230, -.060, .34, .050, .15, -.65), (-.055, .225, -.070, .22, .040, -.30, -.85), (.040, .215, .115, .17, .030, .15, .30), (-.030, .220, .110, .12, .026, -.10, .35), (.115, .195, .095, .14, .028, .6, .35), (-.110, .192, .085, .19, .030, -.55, .20))):
    cry(h(x, y - .025, z), (dx, 1, dz), l * H * .80, r, 'head', tw=i * 1.3, pal='ice' if i % 3 else 'frost')
ax = unit(EL - WR); s1 = unit(np.cross(ax, V(0, 0, 1))); s1 = s1 * np.sign(s1[0]); s2 = np.cross(ax, s1); s2 = s2 * np.sign(s2[2])
root_ = lerp(WR, EL, .12) + s1 * .26 + s2 * .02      # one root on the outer side of each wrist, the shards fan out of it along the arm
for i, (o1, o2, l, r) in enumerate(((.30, -.05, 1.25, .175), (.68, .25, .90, .130), (.45, -.55, 1.00, .140), (1.00, -.05, .62, .110), (.30, .60, .62, .100))):
    cry(root_ + s1 * .04 * i - s2 * .02 * i, ax + s1 * o1 + s2 * o2, l, r, 'fbR', mirror=True, tw=i * .9, sides=6)
for i in range(4): x = .80 + .145 * i; cry(V(x, .34, .93), (.12 * (i - 1.5), .75, .65), .11 - .015 * abs(i - 1.5), .034, 'fcR', mirror=True, tw=i, pal='frost')
def facets(C, R, sides, tone, bone, jit=.16, squash=1.):
    """A shell of flat ice planes round the line C: every triangle keeps its own corners, so it shines as one cut face."""
    T_ = unit3_(np.gradient(C, axis=0)); a0 = np.cross(T_, V(0, 0, 1.) if abs(T_[:, 2]).max() < .9 else V(1., 0, 0)); a0 = unit3_(a0); a1 = np.cross(T_, a0); n = len(C)
    rings = [np.array([C[k] + (a0[k] * np.cos(q) + a1[k] * np.sin(q) * squash) * R[k] * (1 + jit * rg.uniform(-1, 1)) for q in (np.arange(sides) + .12 * k) / sides * TAU]) for k in range(n)]
    vv, tt = [], []
    for k in range(n - 1):
        for i in range(sides):
            A_, B_, D_, E_ = rings[k][i], rings[k][(i + 1) % sides], rings[k + 1][i], rings[k + 1][(i + 1) % sides]
            for tri in ((A_, B_, D_), (B_, E_, D_)) if not k % 2 else ((A_, E_, D_), (A_, B_, E_)):
                tri = list(tri); nn = np.cross(tri[1] - tri[0], tri[2] - tri[0]); mid = np.mean(tri, 0)
                if nn @ (mid - (C[k] + C[k + 1]) / 2) < 0: tri = tri[::-1]
                j = .20 * np.sin(2.4 * i + 1.3 * k) + (.30 if sides == 7 and i == (k + 1) % sides else 0); vv += tri; tt += [float(np.clip(tone[k if q is A_ or q is B_ else k + 1] + j + rg.uniform(-.015, .015), 0, .99)) for q in tri]
    K.parts.append(((np.array(vv), np.arange(len(vv)).reshape(-1, 3), np.c_[np.array(tt) + 2 * K.T('ice'), np.zeros(len(vv))]), 8, bone, True))
facets(line([lerp(EL, WR, t) for t in (.02, .40, .74, 1.02)], 4), [.25, .40, .42, .26], 7, [.92, .60, .34, .16], 'fbR', .13)
facets(np.array([V(1.02, .52, .66), V(1.02, .40, .72), V(1.02, .28, .78), V(1.02, .17, .80)]), [.24, .34, .30, .16], 9, [.22, .30, .22, .12], 'fcR', .10, .82)
for i in range(4):
    x = .80 + .145 * i; z = .94 - .035 * abs(i - 1.3); facets(np.array([V(x, .42, z - .13), V(x, .34, z - .01), V(x, .25, z + .045), V(x, .13, z - .02), V(x, .06, z - .09)]), [.05, .100, .102, .085, .045], 6, [.55, .60, .40, .20, .10], 'fcR', .10)
facets(np.array([V(.84, .44, .66), V(.69, .26, .80), V(.71, .13, .88), V(.77, .06, .90)]), [.11, .105, .078, .035], 6, [.45, .42, .25, .12], 'fcR', .10)
# ================================================================ paint
def mix3(n, c): return np.broadcast_to(hexc(c), (n, 3))
def folds(P):
    q = hq(P); x, y, z = q[:, 0], q[:, 1], q[:, 2]; wob = noise3(P, 9., 2) - .5
    brow = sum(smooth(.010, .003, np.abs(y - c + 1.1 * x * x - .014 * wob)) for c in (.140,)) * smooth(.14, .08, x) * smooth(.12, .2, z)
    under = sum(smooth(.009, .003, np.abs(np.hypot((x - .082) * .9, y - .030) - r + .01 * wob)) for r in (.068, .088)) * smooth(.022, -.002, y)
    muz = sum(smooth(.009, .003, np.abs(x - c - .55 * np.maximum(-.03 - y, 0) + .012 * wob)) for c in (.074, .100)) * smooth(-.120, -.100, y) * smooth(-.020, -.045, y) * smooth(.16, .22, z)
    top = smooth(.008, .002, np.abs(y + .012 - .35 * x * x + .010 * wob)) * smooth(.07, .05, x) * smooth(.24, .29, z)
    return np.clip(brow + under + muz + top, 0, 1)
def skinm(P): return smooth(1.16, .98, facer(hq(P)) + .10 * (noise3(P, 14., 2) - .5)) * (hq(P)[:, 2] > 0) * ishead(P)
def skin(A, N, q, P):
    qq = hq(P); c = mix(mix3(len(P), '#48628c'), hexc('#6680a8'), smooth(.35, .75, noise3(P, 5., 3)))
    c = mix(c, hexc('#89a3c4'), smooth(1.25, .55, np.linalg.norm((qq - V(0, -.085, .28)) / V(.13, .085, .13), axis=1))); c = mix(c, hexc('#9bb6d6'), .7 * smooth(.35, .9, N[:, 1])); c = mix(c, hexc('#141d36'), .75 * folds(P))
    c = c * (1 - .16 * smooth(.60, .80, noise3(P, 38., 2)))[:, None]
    fr = .5 * smooth(.66, .78, noise3(P, 70., 2)) * smooth(.11, .15, qq[:, 1]); c = mix(c, hexc('#e4f4ff'), np.clip(fr, 0, 1))
    return skinm(P), c, .05
def socket(A, N, q, P): d = np.linalg.norm((hq(P) - V(.082, .024, .158)) * V(1, 1.25, .8), axis=1); return smooth(.088, .068, d), '#2a3a5e', .0
def nosepad(A, N, q, P): q_ = hq(P); return smooth(1.2, .85, np.linalg.norm((q_ - V(0, -.045, .325)) / V(.085, .042, .050), axis=1)), mix(mix3(len(P), '#2a3a60'), hexc('#56749e'), smooth(.2, .8, N[:, 1])), .0
def lips(A, N, q, P): q_ = hq(P); y0 = -.130 - .45 * q_[:, 0] ** 2; return smooth(.010, .003, np.abs(q_[:, 1] - y0)) * smooth(.15, .10, q_[:, 0]) * smooth(.14, .2, q_[:, 2]), '#141a34', .0
def hands(A, N, q, P): b_ = (P[:, 1] < .20) & (P[:, 2] > -.40); return b_.astype(float), mix(mix3(len(P), '#2c3c62'), hexc('#5a749e'), smooth(.45, .75, noise3(P, 8., 3))), .0
def glacier(A, N, q, P):
    w = noise3(P, 2.2, 3); k = np.clip((P[:, 1] - .05) / 1.25 + .60 * (w - .5) + .20 * N[:, 1], 0, 1); c = ramp(['#0a2f7e', '#1257b4', '#1e8ad6', '#52c4ee', '#b4eefc', '#eef8ff'], k)
    core = smooth(.42, .70, noise3(P, 3.4, 3)); c = mix(c, hexc('#8ff0ff'), .55 * core * smooth(1.2, .8, P[:, 1]))
    wp = P + .12 * np.c_[noise3(P, 3., 2), noise3(P + 7, 3., 2), noise3(P + 13, 3., 2)]; vein = smooth(.016, .004, np.abs(noise3(wp, 1.7, 2) - .50)); c = mix(c, hexc('#bfeeff'), .25 * vein)
    return icemask(P), c, .16 + .30 * core + .25 * vein
K.coat('#eef2ff', '#d6e0fc', '#b4c0f0', 'fur', .05, .5, tone=.08, gap=.18, mouthc='#0e1428', marks=[skin, socket, nosepad, lips, hands, glacier])
sk0 = K._skin
def sk(P, N):
    c, hm, ro, em = sk0(P, N); m = icemask(P); s_ = skinm(P); ro = lerp(ro, .08, m); hm = hm * (1 - m) * (1 - s_) + m * .004 * (noise3(P, 6., 2) - .5) + s_ * (-.006 * folds(P) + .0022 * (noise3(P, 40., 2) - .5) + .004 * (noise3(P, 16., 2) - .5)); ro = lerp(ro, .52, s_); return c, hm, ro, em
K._skin = sk
K.nz = .5; K.pose = dict(head=[.16, .22, .03], faL=[-.12, 0, 0], fbL=[-.05, 0, 0], faR=[.05, 0, .02]); K.extra = dict(lid='#3a4a70'); K.joint = .12
from wonder import wonder
wonder(K, trace='frost', power='ice', reach=.45)
from solid import solid; solid(K)
K.save(res=.0120, tris=12500)
