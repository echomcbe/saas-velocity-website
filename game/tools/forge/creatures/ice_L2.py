"""ICE L2. YETHARON, the King Who Walks Alone.
ONE IDEA: he is the mountain in winter, alive. A range with one summit and two lower peaks rises out of the coat over his shoulders; its snow turns into his fur without a border, dawn touches the summit.
His forearms are old glacier with air and cracks in it and one thing frozen deep in each since the beginning: a feather of light, a star flower.
Power: the glacier fists, Glacier Knuckles and Half a Mountain.
ANIMAL: snow ape, knuckle walker, calm slate face in a white ruff. COLOUR: snow white, slate, glacier blue. DIFFERS: the only giant ape; a mountain with a face."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
from forge import field, grads
K = Frost('ice_L2'); S = K.film; b = K.b; B = b.bone; tn = K.tint; rg = np.random.default_rng(22); K.shade = (.60, .66, .92)
tn('ice', ['#0b3488', '#1668c4', '#2fa8e6', '#7cdcf6', '#e4fcff'], glow=(.20, .34), rough=.08); tn('frost', ['#8fc0ee', '#d8f4ff', '#ffffff'], glow=(.08, .25), rough=.25); tn('lid', ['#4f6892', '#5b749e', '#6881aa'])
H = 1.76; hc = V(0, 2.46, .78); K.H, K.hc, K.S, K.L = H, hc, 2.1, .5; h = K.h; K.nb = V(0, 2.10, .34); K.nk = [K.nb, hc]; K.tail = [V(0, .95, -.95), V(0, .85, -1.05)]
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, .98, -.58)); B('spine', 'hips', V(0, 1.36, -.32)); B('chest', 'spine', V(0, 1.76, .02)); B('neck', 'chest', K.nb); B('head', 'neck', h(0, -.06, -.14)); B('jaw', 'head', h(0, -.11, .02))
b.ell('hips', V(0, .98, -.56), [.36, .33, .35], .12); b.ell('spine', V(0, 1.36, -.30), [.52, .46, .48], .16); b.ell('chest', V(0, 1.80, .02), [.80, .56, .54], .16); b.ell('chest', V(0, 2.14, -.10), [.62, .38, .46], .2); b.cap('neck', V(0, 2.02, .24), h(0, -.02, -.10), .38, .27, .16)
b.ell('chest', V(.70, 1.97, .06), [.50, .45, .46], .18); b.ell('chest', V(-.70, 1.97, .06), [.50, .45, .46], .18)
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
cc('head', (0, .082, .175), (.092, .090, .158), .046, .046, .030); cc('head', (.092, .090, .158), (.168, .050, .085), .046, .034, .030)      # the brow
cc('head', (0, .045, .175), (0, -.030, .285), .030, .036, .022); e('head', (0, -.046, .312), (.072, .040, .038), .018); e('head', (.046, -.052, .305), (.034, .030, .034), .012)      # a wide flat nose
for s_ in (1, -1): b.ell('head', h(.036 * s_, -.048, .346), V(.024, .013, .030) * H, .007, rot(0, 30 * s_, 22 * s_), -1)
b.cut('jaw', h(0, -.130, .25), np.array([.095, .0030, .12]) * H, .007); b.cut('head', h(0, -.082, .345), np.array([.0026, .022, .014]) * H, .006)
orb(K, (.082, .022, .167), (.28, -.03, .96), .062, ['#0d3f74', '#2f93d2', '#a4e0fa', '#f4fdff'], pupil=.38, lid='lid', tall=.92, opn=.86, tilt=5, lit=1.5, sink=-.014, hol=.3)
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
# ================================================================ the mountain range: one height field over back and shoulders; geometry, painted snow and the roots of the fur all read the same land
PK = [(.20, -.52, 4.14, 2.62, .5), (.88, -.46, 3.30, 2.35, 2.2), (-.62, -.50, 3.42, 2.45, 3.9), (.50, -.66, 3.36, 2.5, 1.2), (-.18, -.70, 3.40, 2.6, 5.1)]      # x, z, height, steepness, turn of its ridges: main summit, two lower ones, two knees between them
rid_ = lambda q, f, o=3: 1 - 2 * np.abs(noise3(q, f, o) - .5)
def land(x, z):
    q = np.c_[x, np.zeros(len(x)), z]; wx = x + .22 * (noise3(q + 3, 2.2, 3) - .5); wz = z + .22 * (noise3(q + 9, 2.2, 3) - .5); H_ = np.full(len(x), -9.)
    for px, pz, top, s_, ph in PK:
        dx, dz = (wx - px) * .80, wz - pz; r = np.hypot(dx, dz); a = np.arctan2(dz, dx); y = top - s_ * (r * (1 + .30 * np.cos(3 * a + ph) + .14 * np.cos(5 * a + 2.3 * ph))) ** .84; k = .06; m = np.maximum(H_, y); H_ = m + k * np.log1p(np.exp(-np.abs(H_ - y) / k))
    H_ = H_ + .34 * (rid_(q, 2.7) - .80) + .15 * (rid_(q + 5, 6.0) - .75); H_ = H_ + .016 * np.sin(TAU * H_ / .21 + 16 * noise3(q, 2.6, 2)) * smooth(.35, .6, noise3(q + 21, 3.1, 2))      # sharp crests between gullies, broken ledges
    return H_ - 9 * np.maximum(0, -.84 - z) ** 1.4 - 4 * np.maximum(0, np.abs(x) - 1.05) ** 1.3 - 3.5 * np.maximum(0, z + .14) ** 1.4
from scipy.interpolate import RegularGridInterpolator as RGI
gx, gz, gy = np.linspace(-1.5, 1.5, 61), np.linspace(-1.4, .3, 36), np.linspace(3.0, .9, 90)
_q = np.stack(np.meshgrid(gx, gz, gy, indexing='ij'), -1); _f = field(K.base, _q.reshape(-1, 3)).reshape(_q.shape[:3]); _top = np.where((_f < 0).any(2), gy[np.argmax(_f < 0, 2)], .5); bodytop_ = RGI((gx, gz), _top, bounds_error=False, fill_value=.5)
bodytop = lambda x, z: bodytop_(np.c_[x, z])
inland = lambda P: (np.abs(P[:, 0]) < 1.45) & (P[:, 2] < .24) & (P[:, 2] > -1.32)
def landn(x, z, e_=.02): gx_ = (land(x + e_, z) - land(x - e_, z)) / (2 * e_); gz_ = (land(x, z + e_) - land(x, z - e_)) / (2 * e_); return unit3_(np.c_[-gx_, np.ones(len(x)), -gz_])
def fld(P):      # distance to body and mountain together
    d = field(K.base, P); i = inland(P) & (P[:, 1] > 1.3)
    if i.any(): Q = P[i]; n = landn(Q[:, 0], Q[:, 2], .04); d = d.copy(); d[i] = np.minimum(d[i], (Q[:, 1] - land(Q[:, 0], Q[:, 2])) * n[:, 1])
    return d
def push(P, hgt, hold=1.):      # lift points that sank into body or rock; draw free ones a little closer
    d = fld(P); g = grads(K.base, P); i = inland(P) & (P[:, 1] > 1.3)
    if i.any(): Q = P[i]; m = (Q[:, 1] - land(Q[:, 0], Q[:, 2])) < field(K.base, Q); n = landn(Q[:, 0], Q[:, 2], .04); g = g.copy(); gi = g[i]; gi[m] = n[m]; g[i] = gi
    return P - g * np.clip((d - hgt) * np.where(d < hgt, 1., hold), -.25, .25)[:, None]
DAWN = unit(V(.86, .22, .46))
def rangepaint(t, x):
    sh = t.shape; X = (x * 1.45).ravel(); Z = (.24 - 1.56 * t).ravel(); q = np.c_[X, np.zeros(X.size), Z]; H0 = land(X, Z); H_ = H0 + .085 * (rid_(q, 11., 4) - .7) + .012 * (noise3(q, 30., 2) - .5); H2 = H_.reshape(sh)
    dz_, dx_ = np.gradient(H2, 1.56 / sh[0], 2.90 / sh[1]); n = unit3_(np.c_[-dx_.ravel(), np.ones(X.size), dz_.ravel()]); up = H0 - bodytop(X, Z); q3 = np.c_[X, H_, Z]
    s_ = gaussian_filter(n[:, 1].reshape(sh), 2.0).ravel() + .30 * (noise3(q3 * V(1, .35, 1), 5.0, 4) - .5) + .07 * smooth(3.6, 4.05, H0); hi = (up > .30) & (H0 > 2.4); thr = np.quantile(s_[hi], .40)
    snow = smooth(thr - .018, thr + .022, s_ + .9 * smooth(.60, .28, up + .25 * (noise3(q, 5., 2) - .5)))
    lay = noise3(np.c_[X * .9, H_ * 7.5, Z * .9], 1.6, 3); crack = smooth(.035, .006, np.abs(noise3(q3, 6., 3) - .5)); lf = n @ unit(V(.55, .50, .66)); shade = smooth(-.25, .85, lf)
    rock = ramp(['#14264f', '#22407a', '#34599c', '#5b82bf', '#93b3e0'], np.clip(.05 + .55 * shade + .55 * (lay - .5) + .25 * (noise3(q3, 20., 2) - .5), 0, 1)); rock = mix(rock, hexc('#0e1c40'), .55 * crack)
    sn = ramp(['#98a6e2', '#bcc8f3', '#e2e9fd', '#fbfcff', '#ffffff'], np.clip(.10 + .95 * shade + .10 * (noise3(q3, 9., 2) - .5), 0, 1)); sn = lerp(sn, np.broadcast_to(hexc('#edf1ff'), sn.shape), .55 * smooth(.45, .10, up)[:, None])
    c = mix(rock, sn, snow); dw = smooth(.10, .75, n @ DAWN) * smooth(2.95, 3.75, H0); c = mix(c, hexc('#ffc9b4'), .62 * dw * (.35 + .65 * snow)); e_ = c * (.03 + .08 * snow + .12 * dw)[:, None]
    return c.reshape(*sh, 3), np.ones(sh), e_.reshape(*sh, 3)
S.tex('range', 1024, 1536, rangepaint, blend=False, rough=.8)
def mountain(nx=62, nz_=36):
    x, z = np.meshgrid(np.linspace(-1.42, 1.42, nx), np.linspace(.22, -1.28, nz_)); g = np.random.default_rng(4); jx, jz = g.uniform(-.30, .30, (2, nz_, nx)); x = x + jx * 2.84 / nx; z = z + jz * 1.5 / nz_; x, z = x.ravel(), z.ravel()
    i0 = np.argmin(np.hypot(x - .22, z + .44)); r2 = np.random.default_rng(1).uniform(-.12, .12, (900, 2)) + (.22, -.44); j = np.argmax(land(r2[:, 0], r2[:, 1])); x[i0], z[i0] = r2[j]      # the true summit is a corner of the net
    y = land(x, z); n = landn(x, z, .022); i, j = [q.ravel() for q in np.meshgrid(np.arange(nz_ - 1), np.arange(nx - 1), indexing='ij')]; a = i * nx + j; A_, B_, C_, D_ = a, a + 1, a + nx, a + nx + 1; flip = np.abs(y[A_] - y[D_]) < np.abs(y[B_] - y[C_])
    f = np.concatenate([np.where(flip[:, None], np.c_[A_, C_, D_], np.c_[A_, C_, B_]), np.where(flip[:, None], np.c_[A_, D_, B_], np.c_[B_, C_, D_])]); free = y - bodytop(x, z); f = f[(free[f].max(1) > -.05) & (y[f].max(1) > 1.45)]
    v = np.c_[x, np.maximum(y, 1.35), z]; g_ = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); bad = g_[:, 1] < 0; f[bad] = f[bad][:, ::-1]; use = np.unique(f); re_ = np.zeros(len(v), int); re_[use] = np.arange(len(use)); print('mountain', len(f), 'tris, top', y.max())
    S.q.append(('range', v[use], n[use], np.c_[(x[use] / 1.45 + 1) / 2, (.24 - z[use]) / 1.56], re_[f], [('chest', np.ones(len(use)))]))
mountain()
# ================================================================ fur: long silky locks, each a sheaf of fine hairs that runs together into one curved thin tip
def lockpaint(cs, seed, glow, n=9, bend=.22):
    def paint(t, x):
        g = np.random.default_rng(seed); al = np.zeros(t.shape); tone = np.zeros(t.shape); mid = np.ones(t.shape); cen = bend * np.sin(1.9 * t ** 1.4) * t - bend * .5 * t
        for k in g.permutation(n):
            b0 = -.80 + 1.60 * k / (n - 1); end = .99 - .36 * abs(b0) * g.uniform(.2, 1.2) - .08 * g.random(); q = np.clip(t / end, 0, 1); cx = cen + b0 * (1 - .78 * t ** 1.15) + .05 * np.sin(4 * t + 6 * g.random()) * t; hw = (.165 * (1 - q ** 1.35)) * smooth(-.03, .08, t - .06 * abs(np.sin(7 * k + seed))) * (t < end)
            d = hw - np.abs(x - cx); a_ = smooth(0., .03, d); on = a_ > .5; tone = np.where(on, g.uniform(-1, 1), tone); mid = np.where(on, np.clip(np.abs(x - cx) / np.maximum(hw, 1e-3), 0, 1), mid); al = np.maximum(al, a_)
        fi = nz(t, x, 1.6, 26., seed + 4, 2) - .5; c = R3(cs, .02 + 1.02 * t + .09 * tone + .24 * fi - .08 * mid ** 2 * (1 - .6 * t)); return c, al, c * (glow * (.4 + .6 * t))[..., None]
    return paint
FUR = ['#8b96d6', '#b0bbec', '#d6dffc', '#f1f4ff', '#ffffff', '#ffffff']; FUR2 = ['#7a85cc', '#9faae4', '#c3cef8', '#e4eafe', '#f6f9ff', '#ffffff']; SNOW = ['#eef1ff', '#f2f5ff', '#e6ecfe', '#f4f7ff', '#ffffff', '#ffffff']; ICED = ['#a9b4ea', '#dbe4fc', '#ecf6ff', '#bfe8fa', '#7cc8ec', '#4fa6da']
for nm, cs, sd, bd in (('fur0', FUR, 2, .24), ('fur1', FUR, 5, -.26), ('fur2', FUR2, 8, .16), ('snow0', SNOW, 11, .22), ('snow1', SNOW, 14, -.24), ('iced', ICED, 17, .12)): S.tex(nm, 512, 128, lockpaint(cs, sd, .10, bend=bd), blend=False, rough=.85 if nm != 'iced' else .45)
def locks(P, N, d, L, W, tex, bn, lift=.10, grav=.5, mirror=False, hold=.10, m=6):
    """One vaulted card per lock (10 triangles), it bends with its own weight and with slow waves its neighbours share."""
    n = len(P); lift, grav = [np.broadcast_to(np.asarray(q, float), (n,)) for q in (lift, grav)]; T = np.linspace(0, 1, m); d = unit3_(d - N * (d * N).sum(1, keepdims=True)); side0 = unit3_(np.cross(d, N)); wv = (noise3(P, 2.3, 2) - .5) * 2.6 + rg.normal(0, .16, n); c = P - N * .015; C = [c]
    for k in range(1, m):
        t = T[k]; g = (grav * t)[:, None]; dr = unit3_(d * (1 - g) + V(0, -1, 0) * g + side0 * (wv * (.25 + .55 * t))[:, None] * .55); c = c + dr * (L * (T[k] - T[k - 1]))[:, None]; hgt = .012 + L * lift * np.sin(.35 + t * 2.1)
        for _ in range(2): c = push(c, hgt, hold)
        C.append(c)
    C = np.stack(C, 1); C[:, 1:-1] = .5 * C[:, 1:-1] + .25 * (C[:, 2:] + C[:, :-2]); C[:, 1:-1] = push(C[:, 1:-1].reshape(-1, 3), .012, 0.).reshape(n, m - 2, 3); wk = np.interp(T, [0, .25, .6, 1], [.72, 1., .92, .50]); X = np.array([-1., 1]); Tn = np.gradient(C, axis=1)
    for i in range(n):
        Tg = unit3_(Tn[i]); Q = unit3_(np.cross(Tg, N[i])); O = np.cross(Q, Tg); O = O * np.sign((O @ N[i]).sum() + 1e-9); G = C[i][:, None] + Q[:, None] * (W[i] * wk[:, None] * X[None])[..., None]
        Nn = unit3_((.65 * N[i] + .5 * O[:, None] + .45 * X[None, :, None] * Q[:, None] + V(0, .30, 0)).reshape(-1, 3)).reshape(m, 2, 3); S.grid(str(tex[i]), G, Nn, np.tile(T[:, None], (1, 2)), np.tile(X[None] * .5 + .5, (m, 1)), str(bn[i]), mirror)
def thin(P, gap):
    T_ = cKDTree(P); dead = np.zeros(len(P), bool); kp = []
    for k in range(len(P)):
        if not dead[k]: kp.append(k); dead[T_.query_ball_point(P[k], gap[k])] = True
    return np.array(kp, int)
def skinpoints(lo, hi, n0, seed):
    g = np.random.default_rng(seed); P = g.uniform(lo, hi, (n0, 3)); P = P[np.abs(field(K.base, P)) < .05]
    for _ in range(16): P = P - grads(K.base, P) * field(K.base, P)[:, None] * .9
    return P[np.abs(field(K.base, P)) < .008]
def body_keep(P): return (~ishead(P) | (hq(P)[:, 1] < -.185)) & ~isface(P) & (P[:, 1] > .24) & (icemask(P) < .55)
def length(P):      # a great mantle over shoulders and arms, shorter on throat, belly and legs
    y = P[:, 1]; A = ab(P); m = smooth(1.25, 2.05, y); belly = smooth(.15, .5, A[:, 2]) * smooth(1.9, 1.5, y) * smooth(.75, .5, A[:, 0]); L = .40 + .38 * m; L = L * (1 - .22 * belly); du = segd(A, SH, EL)[0]; L = np.where((du < .56) & (A[:, 0] > .80) & (y < 1.9), .66, L)
    throat = smooth(.55, .30, np.linalg.norm(A - V(0, 1.98, .62), axis=1)); L = L * (1 - .35 * throat); return np.minimum(L * (1 + .30 * (noise3(A, 3., 2) - .5)), np.maximum(y * .92, .12))
P = skinpoints((-1.8, .2, -1.2), (1.8, 2.8, 1.0), 420000, 5); P = P[body_keep(P)]; i = inland(P) & (P[:, 1] > 1.35); cov = np.zeros(len(P)); cov[i] = land(P[i, 0], P[i, 2]) - P[i, 1]; P = P[cov < .02]; onrock = np.zeros(len(P), bool)
g = np.random.default_rng(31); x, z = g.uniform(-1.42, 1.42, 60000), g.uniform(-1.25, .22, 60000); y = land(x, z); n = landn(x, z, .05); up = y - bodytop(x, z); lim = .17 + .34 * (noise3(np.c_[x, y, z], 2.6, 2) - .5) + .10 * smooth(-.6, -1.0, z); ok = (up > 0) & (up < np.where(bodytop(x, z) < .6, 9, lim)) & (y > 1.4) & (y < 2.95) & (g.random(60000) < np.clip(.35 / n[:, 1], 0, 1))
P = np.vstack([P, np.c_[x, y, z][ok]]); onrock = np.r_[onrock, np.ones(ok.sum(), bool)]; NR = np.vstack([np.zeros((len(onrock) - ok.sum(), 3)), n[ok]]); o_ = np.random.default_rng(8).permutation(len(P)); P, onrock, NR = P[o_], onrock[o_], NR[o_]
def zone(P):      # where no lock hangs down from above: the shoulder under the mountain's foot, the throat. Denser and whiter there
    near = np.zeros(len(P)); i = inland(P + V(0, 0, -.30)); near[i] = smooth(.95, .15, P[i, 1] - land(P[i, 0], np.minimum(P[i, 2], -.02))) * smooth(2.05, 2.30, P[i, 1]); return np.maximum(near, smooth(.52, .26, np.linalg.norm(ab(P) - V(0, 2.12, .50), axis=1)))
kp = thin(P, (.062 + .122 * np.clip(length(P), 0, .8)) * np.where(onrock, .80, .70 - .22 * zone(P))); P, onrock, NR = P[kp], onrock[kp], NR[kp]; N = np.where(onrock[:, None], NR, grads(K.base, P)); A = ab(P); sx = np.where(P[:, :1] < 0, V(-1, 1, 1), V(1, 1, 1))
du = segd(A, SH, EL)[0]; warm = (smooth(.66, .44, du) * smooth(.60, .86, A[:, 0]))[:, None]; up_ = smooth(.15, .85, N[:, 1])[:, None]
d = unit3_(lerp(np.tile(V(.10, -1, -.22), (len(P), 1)), unit(EL - SH) + V(.16, -.15, -.25), warm) + up_ * np.where((P[:, 2:] > .22) & (A[:, :1] < .62), V(.25, -.60, .55), V(.80, -.25, -.40))) * sx; d = np.where(onrock[:, None], unit3_(N * V(1, 0, 1) * .8 + V(0, -1, 0)), d)
L = length(P) * rg.uniform(.84, 1.22, len(P)); L = np.where(onrock, rg.uniform(.30, .54, len(P)), L)
frozen = (smooth(1.70, 1.42, P[:, 1]) * ((segd(A, EL, WR)[0] < .56) & (A[:, 0] > .92)) > rg.random(len(P)) * .9) & ~onrock; d = np.where(frozen[:, None], ax_ * sx, d); L = np.where(frozen, rg.uniform(.34, .62, len(P)), L)
near = zone(P); white = onrock | (rg.random(len(P)) < near * .7)
tex = np.select([frozen, white], ['iced', np.where(rg.random(len(P)) < .5, 'snow0', 'snow1')], np.where(noise3(A, 2.6, 2) > .56, 'fur2', np.where(rg.random(len(P)) < .5, 'fur0', 'fur1'))); bn = bone_(P); bn = np.where(onrock | ((P[:, 1] > 1.7) & (P[:, 2] < -.2)), 'chest', bn).astype(object)
for i in range(len(P)):
    if P[i, 0] < 0 and bn[i][-1] == 'R': bn[i] = bn[i][:-1] + 'L'
print('body locks', len(P), 'on rock', int(onrock.sum()), 'iced', int(frozen.sum()))
locks(P, N, d, L, np.clip(L * .110, .034, .072) * np.where(frozen, .8, 1.) * np.where(onrock, .85, 1.), tex, bn, lift=np.where(frozen, .035, .10), grav=np.where(frozen, .12, .55))
# ---- the head: hair swept back from the brow into the shoulders, no crown, no helmet
def head_keep(P): q = hq(P); return ishead(P) & ~isface(P) & (q[:, 1] > -.185) & (q[:, 2] < lerp(.17, .30, smooth(.10, .135, q[:, 1])))
P = skinpoints((-.8, 1.8, 0), (.8, 3.1, 1.3), 160000, 9); P = P[head_keep(P)]; q = hq(P); P = P[thin(P, lerp(.090, .056, smooth(-.05, .12, q[:, 2])))]; N = grads(K.base, P); q = hq(P); sx = np.where(P[:, 0] < 0, -1., 1.)
L = lerp(.26, .62, smooth(.13, -.12, q[:, 2])) * rg.uniform(.86, 1.16, len(P)); d = np.c_[sx * (.10 + 2.2 * q[:, 0]), .05 - .9 * smooth(.10, -.06, q[:, 1]), np.full(len(P), -1.)]; print('head locks', len(P))
locks(P, N, d, L, np.clip(L * .125, .028, .062), np.where(rg.random(len(P)) < .45, 'fur0', np.where(rg.random(len(P)) < .6, 'fur1', 'snow0')), np.full(len(P), 'head'), lift=.10, grav=.22)
for row, (rx, ry, z_, l_, cnt) in enumerate(((.172, .182, .085, .20, 25), (.190, .200, .035, .32, 21), (.212, .220, -.035, .40, 17))):      # the ruff: soft white cheeks, never a beard
    for s_ in (1, -1):
        a_ = np.linspace(.06, 2.62, cnt) + row * .07 + rg.uniform(-.03, .03, cnt); P = np.array([h(s_ * rx * np.sin(q_), -.035 + ry * np.cos(q_), z_) for q_ in a_]); P, N = K.snug(P, 4); ck = np.exp(-((a_ - 1.80) / .55) ** 2)
        o = unit3_(np.c_[s_ * np.sin(a_) * (.75 + .5 * ck), np.cos(a_) * .45 - .30, -.60 - .15 * row + .25 * ck]); Lr = l_ * H * .60 * (1 + .45 * ck) * rg.uniform(.88, 1.14, cnt)
        locks(P, N, o + N * .35, Lr, np.clip(Lr * .16, .030, .060), np.where(rg.random(cnt) < .7, 'snow0', 'fur1'), np.full(cnt, 'head'), lift=.15 - .03 * row, grav=.40, m=5)
# ---- slender clear icicles hang from the ends of the brow like braids, clear of the eyes
tn('clear', ['#c4e8fa', '#dff4ff', '#f4fcff', '#b4e2f8', '#8accf0'], glow=(.10, .20), rough=.07)
for s_, x_, y_, z_, l_, r_ in ((1, .188, .060, .085, .50, .021), (1, .212, .030, .040, .72, .025), (1, .226, .000, -.010, .44, .019), (-1, .190, .058, .080, .62, .023), (-1, .214, .026, .034, .46, .020), (-1, .226, .000, -.014, .66, .022)):
    p, n_ = K.snug(h(s_ * x_, y_, z_), 4); p = p[0] + n_[0] * .045; t = np.linspace(0, 1, 12); C = p + np.c_[s_ * .035 * np.sin(2.0 * t), -l_ * t, .035 * np.sin(2.6 * t)]; C[0] = p - n_[0] * .05 + V(0, .03, 0)
    K.rope(C, r_ * np.interp(t, [0, .10, 1], [.8, 1.15, .06]) * (1 + .16 * np.sin(16 * t + 3 * x_ * 50)), 'clear', 'head', seg=6)
# ================================================================ no crystals on the arms: the ice is the arm
ax = unit(EL - WR)
front = np.arctan2(V(.35, .25, .9) @ e2_, V(.35, .25, .9) @ e1_)
# ================================================================ paint
def mix3(n, c): return np.broadcast_to(hexc(c), (n, 3))
def folds(P):
    q = hq(P); x, y, z = q[:, 0], q[:, 1], q[:, 2]; wob = noise3(P, 9., 2) - .5
    return smooth(.018, .002, np.abs(y - .140 + 1.1 * x * x - .012 * wob)) * smooth(.14, .07, x) * smooth(.12, .2, z) * .6
def skinm(P): return smooth(1.16, .98, facer(hq(P)) + .10 * (noise3(P, 14., 2) - .5)) * (hq(P)[:, 2] > 0) * (np.linalg.norm(hq(P), axis=1) < .46)
def skin(A, N, q, P):
    qq = hq(P); c = mix(mix3(len(P), '#526c96'), hexc('#6d87ae'), smooth(.35, .75, noise3(P, 5., 3)))
    c = mix(c, hexc('#89a3c4'), smooth(1.25, .55, np.linalg.norm((qq - V(0, -.085, .28)) / V(.13, .085, .13), axis=1))); c = mix(c, hexc('#9bb6d6'), .7 * smooth(.35, .9, N[:, 1])); c = mix(c, hexc('#33456c'), .6 * folds(P))
    c = c * (1 - .16 * smooth(.60, .80, noise3(P, 38., 2)))[:, None]
    fr = .5 * smooth(.66, .78, noise3(P, 70., 2)) * smooth(.11, .15, qq[:, 1]); c = mix(c, hexc('#e4f4ff'), np.clip(fr, 0, 1))
    return skinm(P), c, .05
def socket(A, N, q, P): d = np.linalg.norm((hq(P) - V(.082, .020, .160)) * V(.95, 1.15, .8), axis=1); return .55 * smooth(.135, .050, d), '#4a6392', .0
def nosepad(A, N, q, P): q_ = hq(P); return .75 * smooth(1.65, .55, np.linalg.norm((q_ - V(0, -.050, .325)) / V(.095, .052, .060), axis=1)), mix(mix3(len(P), '#31436c'), hexc('#56749e'), smooth(.2, .8, N[:, 1])), .0
def lips(A, N, q, P): q_ = hq(P); y0 = -.130 - 5.0 * np.maximum(np.abs(q_[:, 0]) - .045, 0) ** 2; return smooth(.0085, .0025, np.abs(q_[:, 1] - y0)) * smooth(.104, .075, np.abs(q_[:, 0])) * smooth(.13, .19, q_[:, 2]), '#18203c', .0
def hands(A, N, q, P): b_ = (P[:, 1] < .20) & (P[:, 2] > -.40); return b_.astype(float), mix(mix3(len(P), '#2c3c62'), hexc('#5a749e'), smooth(.45, .75, noise3(P, 8., 3))), .0
def armq(P):
    A = ab(P); d, t = segd(A, EL, WR); rel = A - (EL + (WR - EL) * t[:, None]); return t, np.arctan2(rel @ e2_, rel @ e1_)
FRONT = unit(V(.42, .22, .88))
TQ_ = .52; O_ = EL + (WR - EL) * TQ_; SPOTS = []
for d_ in (V(.20, .20, .96), V(-.38, .22, .90)):      # the left arm shows its outer front, the right one its inner front
    aim = unit(d_ - ax_ * (d_ @ ax_)); O_ = EL + (WR - EL) * (.52 if len(SPOTS) < 1 else .64); SPOTS.append((K.rays(O_, aim, .6)[0][0], aim, unit(np.cross(ax_, aim))))
def inside(P, k_=1.12):
    """(shape, halo) of the thing frozen in the arm: left (x > 0) a feather of light, right a small star flower."""
    A = ab(P); left = P[:, 0] > 0; pick = lambda k: np.where(left[:, None], SPOTS[0][k], SPOTS[1][k]); d = A - pick(0); u = d @ ax_ * k_; v = (d * pick(2)).sum(1) * k_; near = smooth(.34, .18, np.abs((d * pick(1)).sum(1)))
    q = np.clip(u / .38, -1, 1); sv = v - .075 * q * q + .03 * q      # feather: a curved quill, a pointed vane of slanted barbs, a bare stem at the elbow end
    hw = .135 * np.clip(1 - ((q - .12) / .88) ** 2, 0, 1) ** .7 * (q > -.62); barb = .5 + .5 * np.cos((u - np.abs(sv) * 1.15) * 105); vane = smooth(1.05, .75, np.abs(sv) / np.maximum(hw, 1e-3)) * (.62 + .38 * smooth(.2, .7, barb)) * (hw > .004)
    quill = smooth(.018, .007, np.abs(sv)) * (np.abs(u) < .40); feather = np.maximum(vane * .88, quill)
    r = np.hypot(u, v); th = np.arctan2(v, u) + .35; k = np.abs(np.cos(2.5 * th)); edge = .070 + .165 * k ** 3.5; petal = smooth(1.08, .86, r / edge) * (.60 + .40 * smooth(.04, .16, r)); heart = smooth(.060, .036, r); flower = np.maximum(petal * (1 - .5 * smooth(.012, .004, np.abs(r - .070))), heart)
    shp = np.where(left, feather, flower) * near; halo = np.exp(-((u / np.where(left, .34, .24)) ** 2 + (v / np.where(left, .22, .24)) ** 2) ** 1.3) * near
    return shp, halo, left, np.where(left, np.abs(sv) < .02, heart > .5)
def flow(P): t, a = armq(P); return np.sin(3 * a - 9.0 * t + 2.2 * noise3(P, 3., 2))
def dust(P, N): return smooth(.52, .92, N[:, 1] + .30 * (noise3(P, 5., 3) - .5) + .34 * (noise3(P, 32., 2) - .5))
def knuck(P): A = ab(P); return np.clip(sum(np.exp(-(((A[:, 0] - (1.14 + (.825 + .138 * i - 1.02) * HS)) / .070) ** 2 + ((A[:, 1] - .40) / .10) ** 2)) for i in range(4)), 0, 1) * smooth(.80, 1.0, A[:, 2])
def bubbles(P):      # small strings of air, frozen while they rose
    out = np.zeros(len(P)); A = ab(P)
    for (c, r) in BUB: dd = np.linalg.norm(A - c, axis=1) / r; out = np.maximum(out, smooth(1.0, .78, dd) * (.35 + .65 * smooth(.45, .85, dd)))
    return out
BUB = []; _g = np.random.default_rng(12)
for ph, t0 in ((-.3, .20), (.9, .42), (-1.1, .52), (.3, .74), (1.6, .25)):
    for k in range(9):
        a_ = front + ph + .10 * np.sin(k * 1.7) + _g.normal(0, .05); t_ = t0 + .030 * k + _g.normal(0, .006); BUB.append((K.rays(EL + (WR - EL) * t_, e1_ * np.cos(a_) + e2_ * np.sin(a_), .6)[0][0], _g.uniform(.007, .019)))
def cracks(P, f, w, sd): wp = P + .10 * np.c_[noise3(P + sd, 4., 2), noise3(P + sd + 7, 4., 2), noise3(P + sd + 13, 4., 2)]; return smooth(w, w * .15, np.abs(noise3(wp * V(1, .55, 1) + sd, f, 2) - .5)) * smooth(.42, .62, noise3(P + 3 * sd, 2.2, 2))
def glacier(A, N, q, P):
    n_ = len(P); Nm = np.c_[N[:, 0] * np.sign(P[:, 0]), N[:, 1:]]; mid = Nm @ FRONT; big = noise3(P, 2.0, 3) - .5; core = smooth(-.20, .80, mid + .9 * big)      # one looks deepest where the surface faces the eye
    c = ramp(['#cfeaf6', '#94cfe8', '#559fcf', '#2a70ab', '#174a83', '#0e2f60'], core); c = mix(c, hexc('#0b2550'), .60 * smooth(.50, .70, noise3(P + 5, 3.4, 3)) * core); c = mix(c, hexc('#5fc4dc'), .30 * smooth(.56, .76, noise3(P + 11, 2.8, 3)))
    c = mix(c, hexc('#3f86bd'), .45 * cracks(P + V(.03, .02, 0), 2.6, .050, 1.)); c = mix(c, hexc('#bfe6f6'), .55 * cracks(P, 2.6, .014, 1.)); c = mix(c, hexc('#8cc9e6'), .30 * cracks(P, 4.2, .016, 4.)) # a crack and its own deep shadow
    shp, halo, left, md = inside(P); c = mix(c, hexc('#0f3a72'), .55 * halo); sm = np.zeros(n_)
    off = [V(0, 0, 0)] + [V(np.cos(k * PI / 4) * r, np.sin(k * PI / 4) * r, 0) for r in (.014, .030) for k in range(8)]
    for o in off: sm += inside(P + o)[0]
    sm = sm / len(off); lit = np.where(left[:, None], mix3(n_, '#d8f0ea'), mix3(n_, '#c4c6f6')); depth = .55 + .45 * smooth(.35, .65, noise3(P, 5., 2)); c = mix(c, lit, .76 * sm * depth); c = mix(c, hexc('#f3e6c0'), .8 * sm * md)
    c = mix(c, hexc('#d4effa'), .55 * bubbles(P)); A_ = ab(P); kn = np.zeros(n_)
    for i in range(3): kn = np.maximum(kn, smooth(.036, .006, np.abs(A_[:, 0] - (1.14 + (.894 + .138 * i - 1.02) * HS))) * smooth(.52, .39, A_[:, 1]) * smooth(.93, 1.05, A_[:, 2]))
    c = mix(c, hexc('#8fd6f0'), .60 * knuck(P)); c = mix(c, hexc('#0c2a58'), .80 * kn)
    fr = .13 * smooth(.40, .75, noise3(P, 11., 3)) + .14 * smooth(1.05, 1.30, P[:, 1]); c = mix(c, hexc('#cfe4f4'), fr); c = mix(c, hexc('#f2f7ff'), .68 * dust(P, N) * (1 - .8 * halo))
    return icemask(P), c, (.035 + .10 * (1 - core) + .06 * knuck(P)) * (1 - .6 * kn) + .34 * sm * depth
K.coat('#d9e1fb', '#c3cef6', '#a9b5ea', 'fur', .05, .35, tone=.08, gap=.18, mouthc='#18203c', marks=[skin, socket, nosepad, lips, hands, glacier])
sk0 = K._skin
def sk(P, N):
    c, hm, ro, em = sk0(P, N); m = icemask(P); s_ = skinm(P); du_ = dust(P, N); kn_ = knuck(P); ro = lerp(ro, lerp(.36 + .22 * (noise3(P, 9., 3) - .5) - .16 * kn_, .85, du_), m); hm = hm * (1 - m) * (1 - s_) + m * (.003 * flow(P) + .010 * (rid_(P, 4.5, 2) - .7) + .0016 * (noise3(P, 45., 2) - .5) + .006 * du_ - .003 * cracks(P, 2.6, .014, 1.)) + s_ * (-.004 * folds(P) - .005 * lips(P, N, None, P)[0] + .0022 * (noise3(P, 40., 2) - .5) + .004 * (noise3(P, 16., 2) - .5)); ro = lerp(ro, .52, s_); return c, hm, ro, em
K._skin = sk
K.nz = .5; K.pose = dict(head=[.16, .22, .03], faL=[.08, 0, 0], fbL=[.06, 0, 0], faR=[.04, 0, 0]); K.extra = dict(lid='#3a4a70'); K.joint = .12
from wonder import wonder
wonder(K, trace='frost', power='ice', reach=.45)
from solid import solid; solid(K)
K.save(res=.0120, tris=10200)
