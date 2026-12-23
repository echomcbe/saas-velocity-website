"""DARK 3. SNAGWRAITH, the potoo who believes you cannot see it.
One idea: the ghost of a dead tree. All day it is a broken trunk; then two eclipses open in the bark and look at you.
Real potoo: sits bolt upright on the end of a snag, breast feathers over its feet, tail pressed along the wood, bark-coloured streaks, lids half shut so the huge eyes do not give it away.
Famous feature, exaggerated: the eyes, each a black sun in a ring of pale gold; second, the mouth, as wide as its face, shut in one thin crooked line.
Ring: every eye is a ringed eclipse: dark pupil, bright corona, black ring, and a wreath of small feathers standing round it.
Habitat: night forest (bark and ash plumage, lichen, splintered crown like a snapped trunk, its own stump) and what it eats: a moth has settled on its chest and has no idea.
Motif: the splinter (crown, feather ends, wing and tail tips, stump rim) against the one perfect circle, the eye.
Colour: 60 ash grey, 30 black bark, 10 pale gold (only the eyes)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit
GLOW = '#8f7f5a'
X = hexc
def clean_unwrap(v, f, n, size, _lib=kit.unwrap):
    """The library atlas, plus an honest overlap check by position: a triangle whose own middle texel was painted from more than 2 cm away gets its own clean spot."""
    m, i, uv = _lib(v, f, n, size)
    if os.environ.get('DRAFT'): return m, i, uv
    P = v[m]; O, _ = kit.raster(uv[i].reshape(-1, 2), np.arange(len(i) * 3).reshape(-1, 3), P[i].reshape(-1, 3).astype(np.float32), size)
    c = np.clip((uv[i].mean(1) * size).astype(int), 0, size - 1); far = np.linalg.norm(O[c[:, 1], c[:, 0]] - P[i].mean(1), axis=1); ar = np.linalg.norm(np.cross(P[i[:, 1]] - P[i[:, 0]], P[i[:, 2]] - P[i[:, 0]]), axis=1) / 2; bad = (far > .02) & (ar > 1e-7)
    k = int(bad.sum()); print('overlap', k, 'tris', round(ar[bad].sum() / ar.sum() * 100, 4), '%, moved to clean texels'); CE, ST = 11, 77  # cell and strip in texels
    if not k or k > (ST // CE) * (size // CE): return m, i, uv
    uv = uv * (1 - ST / size); T = P[i[bad]]; X_ = unit3(T[:, 1] - T[:, 0]); Y = unit3(np.cross(np.cross(X_, T[:, 2] - T[:, 0]), X_)); q = np.stack([np.stack([((T[:, j] - T[:, 0]) * A).sum(1) for A in (X_, Y)], 1) for j in range(3)], 1)
    q -= q.min(1, keepdims=True); e1, e2 = uv[i[:, 1]] - uv[i[:, 0]], uv[i[:, 2]] - uv[i[:, 0]]; den = np.sqrt((np.abs(e1[:, 0] * e2[:, 1] - e2[:, 0] * e1[:, 1]).sum() / 2) / ar.sum()) * size; q *= np.minimum(den, (CE - 5) / np.maximum(q.max((1, 2)), 1e-9))[:, None, None]
    o = np.stack([np.arange(k) % (size // CE) * CE + 2.5, size - ST + np.arange(k) // (size // CE) * CE + 2.5], 1); nu = ((q + o[:, None]) / size).reshape(-1, 2).astype(uv.dtype)
    i = i.copy(); mb = m[i[bad]].reshape(-1); i[bad] = (len(m) + np.arange(k * 3)).reshape(-1, 3).astype(i.dtype); return np.r_[m, mb], i, np.r_[uv, nu]
kit.unwrap = clean_unwrap
class Potoo(Beast):
    def _eyes(s, iris, one, S=640):
        """Two real eyeballs, one painted eclipse. The lids are built separately, so each eye opens as far as it likes."""
        n, m = 22, 40; a = np.linspace(0, 1.75, n); q = np.linspace(0, 2 * np.pi, m + 1); A_, Q_ = np.meshgrid(a, q, indexing='ij'); d = np.stack([np.sin(A_) * np.cos(Q_), np.sin(A_) * np.sin(Q_), np.cos(A_)], 2).reshape(-1, 3); r = np.minimum(A_ / 1.75, 1).ravel(); uv0 = np.c_[.5 + .495 * r * np.cos(Q_.ravel()), .5 - .495 * r * np.sin(Q_.ravel())]; f = np.array([t for i in range(n - 1) for j in range(m) for t in ([i * (m + 1) + j, (i + 1) * (m + 1) + j, i * (m + 1) + j + 1], [i * (m + 1) + j + 1, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1])]); v, nn, uv, F = [], [], [], []
        for k, sg in enumerate((1, -1)): l = unit(GAZE * V(sg, 1, 1)); x = unit(np.cross(V(0, 1, 0), l)); R = np.stack([x, np.cross(l, x), l], 1); p = d @ R.T; v.append(p * ER + EC * V(sg, 1, 1)); nn.append(p); uv.append(uv0); F.append(f + k * len(d))
        y, x = np.mgrid[0:S, 0:S] / (S - 1) * 2 - 1; r = np.hypot(x, y) * 1.75 / 1.0; th = np.arctan2(y, x); st_ = noise3(np.stack([np.cos(th) * 9, np.sin(th) * 9, r * .7], -1).reshape(-1, 3), 1.6, 3).reshape(S, S); st2 = noise3(np.stack([np.cos(th) * 26, np.sin(th) * 26, r * .5], -1).reshape(-1, 3), 1.6, 2).reshape(S, S)
        gold = mix(X('#f6eac2'), X('#d9bf78'), smooth(.46, .70, r)); gold = mix(gold, X('#2b2010'), smooth(.64, .93, r)); gold = gold * (.80 + .22 * st_ + .20 * st2)[..., None]; c = mix(np.broadcast_to(X('#090708'), gold.shape), gold, smooth(.455, .475, r + .010 * (st2 - .5))); g = smooth(.455, .50, r) * (.22 - .18 * smooth(.50, .78, r)); c = mix(c, X('#0c090a'), smooth(.965, .985, r)); g = g * (1 - smooth(.965, .985, r)); em = c * g[..., None]
        top = smooth(.10, -.20, y) * .72 + (1 - smooth(.10, -.20, y)) * smooth(.20, .42, y) * .5; c = c * (1 - top)[..., None]; em = em * (1 - top)[..., None]; h = .85 * smooth(.044, .012, np.hypot(x + .100, y + .022)); c = mix(c, V(1, 1, 1), h); em = mix(em, V(1, 1, 1), h * .25); f_ = lambda z: Image.fromarray((srgb(z.clip(0, 1)) * 255 + .5).astype(np.uint8))
        return dict(name='eye', v=np.vstack(v), n=np.vstack(nn), uv=np.vstack(uv), f=np.vstack(F), w=one(2 * len(d), 'head'), color=f_(c), emit=f_(em), rough=.62)
K = Potoo('dark_03'); b = K.b; K.alive = .10; K.shade = (.50, .46, .50); rg = np.random.default_rng(5)
# ============================================================ the body: one stretched column, no waist, no neck: a trunk
H = .66; K.H = H; K.S = 1.3; K.L = .2; hc = V(0, 1.255, .045); K.hc = hc; B = b.bone; ST = .195  # height of the stump
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .46, -.05]); B('spine', 'hips', [0, .64, -.02]); B('chest', 'spine', [0, .86, 0]); B('neck', 'chest', [0, 1.05, .01]); B('head', 'neck', hc + V(0, -.16, -.05) * H); B('jaw', 'head', hc + V(0, -.09, .0) * H); B('tail0', 'hips', [0, .42, -.17]); B('tail1', 'tail0', [0, .22, -.26])
K.nk = [V(0, 1.0, .01), V(0, 1.12, .02)]; K.nb = K.nk[0]
b.ell('hips', [0, .455, -.055], [.140, .150, .150], .10); b.ell('spine', [0, .66, -.015], [.180, .230, .178], .10); b.ell('chest', [0, .90, .015], [.196, .215, .182], .10); b.ell('neck', [0, 1.090, .010], [.196, .160, .172], .10); b.cap('tail0', [0, .44, -.15], [0, .33, -.23], .060, .034, .06)
b.ell('chest', [.145, .985, -.02], [.075, .110, .105], .08)
# short hidden legs, long toes that hold the rim of the stump
P_ = [V(.080, .44, .02), V(.095, .345, .075), V(.085, .270, .035), V(.092, ST + .030, .085)]
for n_, q, j in (('ba', 'hips', 0), ('bb', 'ba', 1), ('bc', 'bb', 2)): K.pair(n_, q, P_[j])
b.cap('baR', P_[0], P_[1], .070, .048, .05); b.cap('bbR', P_[1], P_[2], .040, .026, .03); b.cap('bcR', P_[2], P_[3], .022, .024, .02)
for a, L_ in ((-.42, .105), (.02, .125), (.46, .105), (2.9, .075)): d = V(np.sin(a), 0, np.cos(a)); p = P_[3] - V(0, .006, 0); q = p + d * L_ * .55 + V(0, .010, 0); z = p + d * L_ + V(0, -.012, 0); b.cap('bcR', p, q, .017, .0145, .012); b.cap('bcR', q, z, .0145, .0105, .008); K.claws.append(('bcR', z, unit(d + V(0, -.75, 0)), .85))
# ============================================================ head: flat, wide, almost all eyes and mouth
c, e = K._c, K._e; h = K.h; LOOK = V(.46, .0, .89); GAZE = V(.25, -.02, .965)
e('head', (0, .030, -.030), (.275, .195, .240), .07); e('head', (.135, -.045, .060), (.125, .110, .150), .06); e('head', (0, -.010, .175), (.105, .080, .080), .06); e('jaw', (0, -.150, .035), (.272, .088, .222), .06); e('head', (0, .110, .10), (.15, .085, .12), .06)
EC = h(.158, .042, .128); ER = .128 * H; b.cut('head', EC + unit(LOOK) * .022, V(1, 1, 1) * ER * 1.03, .012); b.ell('head', EC - unit(LOOK) * ER * .55, V(1, 1, 1) * ER * 1.12, .05)
YZ = lambda x: np.interp(np.abs(x), [0, .045, .10, .155, .205, .26, .32], [-.100, -.105, -.101, -.107, -.103, -.107, -.106])
for i in range(8): x0, x1 = i * .035, (i + 1) * .035; b.cut('jaw', h((x0 + x1) / 2, (YZ(x0) + YZ(x1)) / 2, .175), V(.0195, .0034, .200) * H, .005 * H, rot(0, 0, np.degrees(np.arctan2(YZ(x1) - YZ(x0), .035))))
K.my = lambda P: hc[1] + YZ(P[:, 0] / H) * H
K.dec = [dict(o=EC, z=ER * .9)]; K.freeze()
# ============================================================ colours
bark = dict(rough=.8)
K.pal('claw', ['#1c181a', '#4a4442', '#8c857c'], rough=.4); K.pal('beak', ['#3a3434', '#1c181a'], rough=.35); K.pal('hair', ['#1c181a', '#57504c'])
K.pal('ash', ['#4b4541', '#7d766e', '#a39b90'], **bark); K.pal('pale', ['#5d5650', '#a0978b', '#cfc7b8'], **bark); K.pal('dusk', ['#2a2527', '#544d49', '#857d74'], **bark); K.pal('night', ['#151214', '#2c2729', '#57504c'], **bark)
K.pal('prim', ['#3a3434', '#6a625b', '#8f877c'], **bark); K.pal('face', ['#4a4340', '#8c857c', '#c9c1b2'], **bark); K.pal('halo', ['#1a1618', '#57504c', '#c9c1b2'], **bark); K.pal('halo2', ['#0f0c0e', '#1a1618', '#2c2628'], **bark); K.pal('lid', ['#a59c90', '#8a8178', '#5d5550'], **bark)
K.pal('lidf', ['#3a3432', '#8c857c', '#bdb4a6'], **bark); K.pal('wood', ['#8a7a66', '#b8a88e', '#d9ccb4'], **bark); K.pal('heart', ['#1a1416', '#3a2e2a', '#7a6856'], **bark); K.pal('bark', ['#3b3533', '#6d655d', '#8f877c'], **bark); K.pal('cut', ['#3b3430', '#857a6c', '#a89c8a'], **bark)
K.pal('snag', ['#3a3432', '#6d655d', '#9a9186'], **bark); K.pal('snagd', ['#231f20', '#4a4340', '#7d756c'], **bark); K.pal('heartw', ['#1a1416', '#4a3a32', '#8d7862'], **bark); K.pal('lich', ['#56604f', '#848c78', '#a9b098'], **bark); K.pal('moth', ['#4a3f31', '#8f7f60', '#cdbd98'], **bark); K.pal('mbody', ['#a08e6a', '#d8c9a6'], **bark)
WOODY = {K.pi[q] for q in ('ash', 'pale', 'dusk', 'night', 'prim', 'face', 'halo', 'lidf', 'wood', 'heart', 'bark')}
# ============================================================ splinter feathers: flat blades whose vanes end at different lengths, like torn wood
XF = np.array([-1, -.62, -.25, .25, .62, 1.]); PROF = PchipInterpolator([0, .15, .45, .80, 1], [.55, .88, 1., .92, .62]); LK = []
def ends(k=1.): u = rg.uniform(0, 1, 6); e_ = np.array([.62, .84, .97, 1., .86, .64]) + (u - .5) * np.array([.26, .22, .10, .10, .22, .26]) * k; return e_
def blade_(C, N, W_, pal, bone, mirror, two, fold=.10, th=.0025, E_=None):
    """C: centre line (m, 3), N: its normals. Vanes end at E_."""
    m = len(C); t = np.linspace(0, 1, m); E_ = ends() if E_ is None else E_; tt = np.outer(E_, t); T = unit3(np.gradient(C, axis=0)); N = unit3(N - T * (N * T).sum(1, keepdims=True)); B_ = np.cross(T, N); at_ = lambda A, q: np.stack([np.interp(q, t, A[:, a]) for a in range(3)], -1); V_ = []
    for j, x in enumerate(XF): q = tt[j]; w = PROF(q) * W_ * np.interp(q, [0, .72, 1.], [1, 1, .45]); V_.append(at_(C, q) + at_(B_, q) * (w * x)[:, None] + at_(N, q) * (-fold * W_ * abs(x) ** 1.5 + th * (1 - abs(x))))
    v = np.concatenate(V_); f = np.array([z for j in range(5) for i in range(m - 1) for z in ([j * m + i, (j + 1) * m + i, j * m + i + 1], [(j + 1) * m + i, (j + 1) * m + i + 1, j * m + i + 1])]); a0 = v[f[2 * (m - 1) * 2]]; g = np.dot(np.cross(a0[1] - a0[0], a0[2] - a0[0]), N[0]); f = f if g > 0 else f[:, ::-1]; sl = np.concatenate([t] * 6); sd = np.repeat(np.abs(XF), m)
    if two: v = np.vstack([v, v - np.tile(at_(N, t), (6, 1)) * .003]); f = np.vstack([f, f[:, ::-1] + 6 * m]); sl = np.r_[sl, sl]; sd = np.r_[sd, sd]
    K.parts.append(((v, f, np.c_[sl + 2 * K.T(pal), sd]), 8, bone, mirror))
def lk(p, n, d, L_, w, pal, bone, lift=.05, d2=None, free=.8, sink=.008):
    p = np.asarray(p, float); mid = abs(p[0]) < .004 and bone[-1] != 'R'
    if mid: p = p * V(0, 1, 1); n = unit(np.asarray(n) * V(0, 1, 1)); d = V(*d) * V(0, 1, 1); d2 = None if d2 is None else V(*d2) * V(0, 1, 1)
    LK.append((p, np.asarray(n, float), unit(V(*d)), unit(V(*(d if d2 is None else d2))), L_, w, pal, bone, lift, free, sink, mid))
def grow(m=6):
    n_ = len(LK); P = np.array([q[0] for q in LK]); N = np.array([q[1] for q in LK]); D1, D2 = np.array([q[2] for q in LK]), np.array([q[3] for q in LK]); Le, LF, FR, SI = [np.array([q[i] for q in LK]) for i in (4, 8, 9, 10)]; md = np.array([q[11] for q in LK]); C, Q = np.zeros((m, n_, 3)), np.zeros((m, n_, 3)); pos = P.copy(); hist = N.copy()
    for k in range(m):
        t = k / (m - 1); C[k] = pos + hist * (-SI * max(0., 1 - t * 4) + LF * Le * t ** 1.15 + .003)[:, None]; Q[k] = hist; g = grads(K.base, pos); hug = smooth(FR + .25, FR, t); d = unit3(D1 + (D2 - D1) * smooth(0, 1, t)); dn = (d * g).sum(1); d = unit3(d - g * (dn * np.where(dn < 0, 1., hug))[:, None]); pos = pos + d * (Le / (m - 1))[:, None]; f = field(K.base, pos); g = grads(K.base, pos); pos = pos - g * (np.where(f < 0, f, f * hug))[:, None]; hist = unit3(hist + (g - hist) * (.55 * hug)[:, None]); hist[md] *= V(0, 1, 1); pos[md] *= V(0, 1, 1)
    for i, q in enumerate(LK): blade_(C[:, i], Q[:, i], q[5], q[6], q[7] if not q[11] else q[7].replace('R', ''), not q[11], False)
def quill(p, d, n, L_, w, pal, bone, bend=0., side=0., mirror=True, m=8, fold=.10, E_=None, two=True):
    """A long free feather or splinter. bend: tip towards n, side: sideways."""
    p, d, n = np.asarray(p, float), unit(V(*d)), V(*n); n = unit(n - d * (n @ d)); q = np.cross(d, n); t = np.linspace(0, 1, m); C = p + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2)[:, None] + q * (side * L_ * t ** 2)[:, None]; blade_(C, np.tile(n, (m, 1)), w, pal, bone, mirror, two, fold, E_=E_)
# ---- body rows, laid from the belly up so every row covers the roots of the one below. Broad on the trunk, fine at the face
for i, y in enumerate(np.linspace(.40, 1.135, 13)):
    n_ = 11; w = lerp(.046, .034, i / 12); L_ = lerp(.165, .115, i / 12)
    for j in range(n_ + 1):
        a = np.pi * (j + (.5 if i % 2 else 0)) / n_
        if a > np.pi + .01: continue
        p, n = K.hit(V(0, y, 0), V(np.sin(a), 0, np.cos(a)), .5); p[0] = 0 if min(a, abs(np.pi - a)) < .02 else p[0]; f_ = np.cos(a); pal = ('pale' if (i + j) % 3 else 'ash') if f_ > .45 else ('ash' if (i * 2 + j) % 3 else 'dusk') if f_ > -.35 else ('dusk' if (i + j) % 2 else 'night'); bn = 'hips' if y < .55 else 'spine' if y < .76 else 'chest' if y < 1.02 else 'neck'
        lk(p, n, V(0, -1, .10 * f_), L_ * rg.uniform(.85, 1.2), w * rg.uniform(.9, 1.1), pal, bn, .05, V(rg.uniform(-.06, .06), -1, 0))
# ---- breast feathers fall over the feet
for r in (0, 1):
    for i, a in enumerate(np.linspace(0 if r else .16, 2.5, 9)): p, n = K.hit(V(0, .455 + .05 * r, -.03), V(np.sin(a), 0, np.cos(a)), .4); lk(p, n, V(np.sin(a) * .15, -1, .22 * np.cos(a)), .225 - .03 * r, .037, ('pale' if (i + r) % 2 else 'ash') if a < 1.2 else 'dusk', 'hips', .05, V(0, -1, .22 * np.cos(a)), .30)
# ---- head: small feathers sweep back from the mouth and brow
for i, y in enumerate(np.linspace(-.17, .12, 6)):
    for j in range(8):
        a = .30 + (j + .5 * (i % 2)) * .36; p, n = K.hit(h(0, y, -.02), V(np.sin(a), 0, np.cos(a)), .4); q = K.hp(p[None])[0]
        if np.linalg.norm(p - EC) < ER * 1.38 or (-.022 < q[1] - YZ(q[0]) < .040 and q[2] > -.08): continue
        lk(p, n, V(np.sin(a) * .5, (-1. if q[1] < YZ(q[0]) else -.12) if y < 0 else .10, -1. + .2 * np.cos(a)), .085, .0185, 'face' if a < 1.6 else 'dusk', 'head' if q[1] > YZ(q[0]) else 'jaw', .05, V(0, -.7, -.8))
for r_, y in enumerate((-.205, -.180, -.155, -.132)):  # the chin: short bristly rows right under the lip
    for j in range(8): a = (j + .5 * (r_ % 2)) * .27; p, n = K.hit(h(0, y, .0), V(np.sin(a), 0, np.cos(a)), .4); lk(p, n, V(np.sin(a) * .2, -1, .1), .055 - .006 * r_, .0155 - .0012 * r_, 'face' if (j + r_) % 3 else 'ash', 'jaw', .06, V(0, -1, -.3), .6, .005)
for y, a, L_, o in ((1.02, 1.25, .20, .30), (.94, 1.75, .22, .26), (.86, 1.05, .19, .22), (.74, 1.30, .21, .24), (.66, .95, .19, .20), (.58, 1.45, .20, .26)):  # loose splinters break the outline
    p, n = K.hit(V(0, y, 0), V(np.sin(a), 0, np.cos(a)), .5); quill(p + n * .012, V(np.sin(a) * o, -1, np.cos(a) * o), n, L_, .021, 'dusk' if y > .8 else 'ash', 'chest' if y > .76 else 'spine' if y > .6 else 'hips', .06, 0, True, 7, .2)
for x, z, L_ in ((0, .235, .075), (.045, .215, .075), (.088, .215, .070), (.022, .175, .085), (.068, .165, .085), (.115, .165, .080), (0, .12, .09), (.045, .11, .09), (.092, .10, .09)): p, n = K.hit(h(x, 0, z * .6), V(x * 2.0, 1, z * 2.6), .4); lk(p, n, V(x * .8, .5, -1), L_, .018, 'face', 'head', .06, V(x, .7, -1))
for i, y in enumerate((.150, .115, .080, .045, .010, -.022)):
    for x in ((0, .042) if i % 2 else (.021, .062)): p, n = K.hit(h(x, y, .02), V(x * .5, .10, 1), .4); lk(p, n, V(x * 3, 1, -.4), .050, .0125, 'face' if (i + int(x > .03)) % 3 else 'ash', 'head', .05, V(x * 3, 1, -.8), .6, .005)
# ---- the wreath of the eclipse: small feathers stand round each eye like a corona
lk_, uk = unit(LOOK), unit(np.cross(V(0, 1, 0), LOOK)); vk = np.cross(lk_, uk)
for r, (pal, R0, L_, w, n_, tl) in enumerate((('ash', 1.06, .046, .0135, 26, -.15), ('halo2', .99, .024, .0110, 26, .30))):
    for i in range(n_):
        a = 6.283 * (i + .5 * r) / n_; d = uk * np.cos(a) + vk * np.sin(a); p = EC + lk_ * ER * (.10 + .10 * r) + d * ER * R0; k_ = 1 + .30 * max(0, np.cos(a)) + .15 * np.sin(a)
        if p[0] < (.040, .058)[r] or np.sin(a) > .30: continue
        quill(p, unit(d + lk_ * tl), lk_, L_ * k_ * rg.uniform(.9, 1.12), w, pal, 'head', -.18, 0, m=5, fold=.2)
# ---- heavy bark lids: both eyes level and half shut, cut off in one straight line, so the look comes from deep inside the trunk
def lid(h0, tilt, up=1):
    l, u = lk_, uk; n, m = 12, 28; v_ = unit(vk + u * tilt); u_ = unit(u - v_ * (u @ v_)); l_ = np.cross(u_, v_); l_ = l_ * np.sign(l_ @ l); lat = np.arcsin(h0) + (up * 1.5 - np.arcsin(h0)) * np.linspace(0, 1, n); lon = np.linspace(-1.7, 1.7, m); LO, LA = np.meshgrid(lon, lat); R_ = ER * (1.075 + .030 * np.exp(-((np.arange(n) - 1.2) / 1.1) ** 2))[:, None]
    q = EC + ((np.cos(LA) * np.cos(LO))[..., None] * l_ + (np.cos(LA) * np.sin(LO))[..., None] * u_ + np.sin(LA)[..., None] * v_) * R_[..., None]; q0 = EC + v_ * ER * h0 + (q[0] - EC - v_ * ((q[0] - EC) @ v_)[:, None]) * .90; vv = np.concatenate([q0[None], q]).reshape(-1, 3); N_ = n + 1
    f = np.array([t for i in range(N_ - 1) for j in range(m - 1) for t in ([i * m + j, i * m + j + 1, (i + 1) * m + j], [i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j])]); a0 = vv[f[len(f) // 2]]; f = f if np.dot(np.cross(a0[1] - a0[0], a0[2] - a0[0]), a0.mean(0) - EC) > 0 else f[:, ::-1]; tt = np.r_[np.zeros(m), np.repeat(np.linspace(.03, 1, n), m)]; K.parts.append(((vv, f, np.c_[1 - tt * .999 + 2 * K.T('lid'), np.tile((lon + 1.7) / 3.4, N_)]), 8, 'head', True))
lid(.16, .07); lid(-.60, .0, -1)
# ---- planks: thick splinters of real wood with a ridge, long grain and one torn end
def plank(C, N, W_, th, pal, bone, mirror, prof=None, torn=.25, m=10):
    C = catmull([V(*q) for q in C], m) if len(C) != m else np.array(C); t = np.linspace(0, 1, m); T = unit3(np.gradient(C, axis=0)); N = np.tile(unit(V(*N)), (m, 1)) if np.ndim(N) == 1 else np.array(N); N = unit3(N - T * (N * T).sum(1, keepdims=True)); B_ = np.cross(T, N); XR = np.array([-1, -.74, -.38, -.05, .30, .70, 1, .5, -.5]); ZR = np.array([0, .55, .80, 1.05, .72, .60, 0, -.5, -.5]) * np.r_[rg.uniform(.75, 1.25, 7), 1, 1]; XR = XR + np.r_[0, rg.uniform(-.08, .08, 5), 0, 0, 0]; E_ = 1 - torn * rg.uniform(0, 1, 9) * np.r_[1, .8, .3, .1, .5, .9, 1.2, .6, .6]; at_ = lambda A, q: np.stack([np.interp(q, t, A[:, a]) for a in range(3)], -1); w = prof or PchipInterpolator([0, .3, .75, 1], [.9, 1, .72, .34]); k = 9; V_ = []
    for j in range(k): q = t * E_[j]; V_.append(at_(C, q) + at_(B_, q) * (w(q) * W_ * XR[j])[:, None] + at_(N, q) * (th * ZR[j] * np.minimum(1, w(q) + .15))[:, None])
    v = np.concatenate(V_ + [(C[-1] * .4 + at_(C, np.array([E_.min() * .92]))[0] * .6)[None]]); f = [z for j in range(k) for i in range(m - 1) for z in ([j * m + i, (j + 1) % k * m + i, j * m + i + 1], [(j + 1) % k * m + i, (j + 1) % k * m + i + 1, j * m + i + 1])] + [[j * m + m - 1, (j + 1) % k * m + m - 1, k * m] for j in range(k)]; f = np.array(f); a0 = v[f[2 * (m - 1) * 3 + 6]]; f = f if np.dot(np.cross(a0[1] - a0[0], a0[2] - a0[0]), N[3]) > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.r_[np.tile(t * .999, k), .999] + 2 * K.T(pal), np.r_[np.repeat(np.clip((XR + 1) / 2, 0, 1), m), .5]]), 8, bone, mirror))
# ---- the brow: two broad splinters lean over the eyes and meet over the beak
plank([h(.004, .046, .270), h(.070, .084, .293), h(.155, .122, .289), h(.240, .146, .227), h(.318, .162, .122)], (.18, .62, .78), .052 * H, .020 * H, 'snag', 'head', True, PchipInterpolator([0, .10, .30, .65, 1], [.10, .52, .95, 1., .70]), .20, 12)
plank([h(.085, .150, .262), h(.170, .180, .225), h(.255, .198, .135), h(.310, .196, .030)], (.35, .75, .58), .040 * H, .014 * H, 'snagd', 'head', True, PchipInterpolator([0, .2, .6, 1], [.4, .9, 1., .5]), .35, 9)
# ---- a small sharp hook over a very wide closed mouth
K.hard2([h(0, -.038, .215), h(0, -.046, .285), h(0, -.072, .318), h(0, -.108, .320), h(0, -.138, .304)], np.array([.030, .027, .019, .010, .0008]) * H, 'beak', 'head', mirror=False, up=(1, 0, 0), n=18, seg=12)
K.claw(1.0)
# ============================================================ the snapped crown: a few thick splinters round a dark hollow; three long ones stand at the left, the rest broke off low
for a, R0, L_, w, pal, lean in ((236, .150, .42, .046, 'snag', .10), (268, .165, .27, .034, 'snagd', .16), (205, .150, .31, .030, 'heartw', .04), (180, .170, .165, .042, 'snag', .10), (302, .150, .135, .036, 'snag', .20), (150, .165, .105, .040, 'snagd', .14), (120, .165, .150, .026, 'snag', .20), (88, .160, .080, .042, 'snag', .22), (52, .125, .060, .036, 'snagd', .10), (336, .115, .085, .034, 'snagd', .08), (12, .105, .050, .038, 'snag', .02), (220, .060, .19, .030, 'heartw', .02), (100, .060, .075, .034, 'heartw', .0), (320, .050, .10, .030, 'heartw', .0)):
    a = np.radians(a); d = V(np.sin(a), 0, np.cos(a)); p = h(d[0] * R0 * 1.12, .115 if R0 > .1 else .13, d[2] * R0 - .050); q = p + V(d[0] * lean, 1, d[2] * lean - .06) * L_; plank([p - V(0, .045, 0), lerp(p, q, .35) + d * .004, lerp(p, q, .7) + d * .003, q], d, w, .013, pal, 'head', False, None, .42 if L_ < .2 else .30, 8)
# ============================================================ folded wings: bark plates that end in long splinters
A, E, W, T_ = V(.165, 1.045, -.010), V(.215, .760, -.105), V(.232, .985, .055), V(.236, .780, .040); K.pair('wa', 'chest', A); K.pair('wb', 'wa', E); K.pair('wc', 'wb', W)
b.cap('waR', A, E, .050, .034, .06); b.cap('wbR', E, W, .030, .030, .05); b.cap('wcR', W, T_, .030, .018, .05); K.freeze()
for i in range(8): u = i / 7; quill(lerp(W, T_, .25 + .75 * u) + V(.014 - .016 * i, 0, -.026 * i), V(-.20 + .010 * i, -1, -.20 - .012 * i), V(1 - .55 * u, 0, .25 - 1.15 * u), lerp(.52, .66, np.sin(u * 2.2) ** .8), .036, 'prim' if i % 2 else 'dusk', 'wcR', -.03, .05, fold=.14, m=9)
for i in range(7): u = i / 6; quill(lerp(W, E, u) + V(.022, -.02, -.01), V(-.20, -1, -.20 - .04 * u), V(1 - .4 * u, 0, .1 - .95 * u), lerp(.40, .34, u), .040, 'ash' if i % 2 else 'prim', 'wbR', -.04, .02, fold=.14, m=8)
for r, (y, L_, w, n_) in enumerate(((.80, .19, .036, 6), (.88, .18, .035, 6), (.96, .165, .034, 6), (1.04, .150, .032, 5), (1.105, .13, .030, 5))):
    for i in range(n_): a = lerp(.95, 2.75, (i + .5 * (r % 2)) / (n_ - .5)); p, n = K.hit(V(.02, y, -.01), V(np.sin(a), 0, np.cos(a)), .5); lk(p + n * .012, n, V(0, -1, -.12), L_ * rg.uniform(.9, 1.15), w, ('pale' if r in (2, 3) and i < 3 else 'ash' if (i + r) % 2 else 'dusk'), 'waR' if r > 1 else 'wbR', .05, V(-.04, -1, -.16), .7, .004)
# ---- the tail lies along the wood
for i, (x, L_) in enumerate(((.082, .33), (.058, .37), (.032, .40), (0, .42))): p = V(x, .47 + .012 * i, -.190 - .008 * i); quill(p, V(x * .35, -1, -.32), V(0, .1, -1), L_, .040, 'dusk' if i % 2 else 'prim', 'tail0' + ('' if x == 0 else ''), .10, 0, x > 0, 9, .14)
grow()
# ============================================================ its own stump
def stump():
    na, ny = 120, 15; a = np.arange(na) / na * 6.283; y = np.r_[np.linspace(0, 1, ny) ** .9]; r = np.random.default_rng(3); lob = (.5 + .5 * np.cos(a * 5 + .6 + .9 * np.sin(a) + .6 * np.sin(a * 2 + 1))) * (.62 + .38 * np.sin(a * 2 + .8)); rim = ST + .012 + .045 * np.abs(noise3(np.c_[np.cos(a) * 3, np.sin(a) * 3, a * 0], 2.2, 3) - .5) * 2 * smooth(.2, -.6, np.cos(a)) + .05 * (r.random(na) ** 3) * smooth(.3, -.5, np.cos(a)); v, sl, sd = [], [], []
    for q in y:
        fl = (1 - q) ** 2.4; fis = np.abs(noise3(np.c_[np.cos(a) * 6, np.sin(a) * 6, a * 0 + q * .8], 1.6, 2) - .5) * 2; R_ = .228 + fl * (.060 + .20 * lob ** 1.6) - .024 * smooth(.26, .0, fis) + .0075 * np.abs(np.sin(a * 17 + 1.6 * np.sin(q * 3 + a * 2))) * (1 - .5 * fl) - .012 * smooth(.16, .0, np.abs(noise3(np.c_[np.cos(a) * 13, np.sin(a) * 13, a * 0 + q * 1.4], 1.6, 2) - .5) * 2); v.append(np.c_[np.sin(a) * R_, q * rim, np.cos(a) * R_ * .95 - .005]); sl.append(np.full(na, .15 + .7 * q)); sd.append(np.full(na, .5))
    for k, (R_, yy) in enumerate(((.200, -.004), (.185, -.014), (.10, -.020), (.0, -.016))): v.append(np.c_[np.sin(a) * R_, (rim if k == 0 else np.full(na, ST)) + yy, np.cos(a) * R_ * .95 - .005])
    n_ = ny + 4; vv = np.vstack(v); f = np.array([t for i in range(n_ - 1) for j in range(na) for t in ([i * na + j, i * na + (j + 1) % na, (i + 1) * na + j], [i * na + (j + 1) % na, (i + 1) * na + (j + 1) % na, (i + 1) * na + j])]); a0 = vv[f[0]]; f = f if np.dot(np.cross(a0[1] - a0[0], a0[2] - a0[0]), a0.mean(0) * V(1, 0, 1)) > 0 else f[:, ::-1]; i0 = (ny - 1) * na * 2; o = (ny - 1) * na
    K.parts.append(((vv[:ny * na], f[:i0], np.c_[np.concatenate(sl) + 2 * K.T('bark'), np.concatenate(sd)]), 8, 'root', False)); g = f[i0:] - o; top = vv[o:]; K.parts.append(((top, g, np.c_[np.clip(np.hypot(top[:, 0], top[:, 2]) / .23, 0, .999) + 2 * K.T('cut'), np.zeros(len(top))]), 8, 'root', False))
stump()
for a, y, L_, w in ((3.5, .15, .22, .028), (3.95, .15, .16, .024), (2.9, .15, .17, .026), (4.5, .15, .10, .022), (2.3, .15, .12, .022)): d = V(np.sin(a), 0, np.cos(a)); quill(d * .205 + V(0, y, 0), V(d[0] * .08, 1, d[2] * .08), d, L_, w, 'bark', 'root', .0, .05, False, 6, .3)
# ---- lichen: small ruffled rosettes on the stump, one shoulder and the crown
def rosette(p, n, R_, bone):
    n = unit(V(*n)); u = unit(np.cross(n, V(.3, 1, .2))); w = np.cross(n, u); k = 6
    for r in range(2):
        for i in range(k - 3 * r): a = 6.283 * (i + rg.uniform(-.25, .25)) / (k - 3 * r); d = u * np.cos(a) + w * np.sin(a) * .8; Rr = R_ * rg.uniform(.55, 1.15) * (1 - .4 * r); K.leaf(V(*p) + n * .002 * r, d + n * (.10 + .30 * r), n, Rr, Rr * rg.uniform(.34, .50), 'lich', bone, 'fan', rg.uniform(.05, .35), .0, .3, mirror=False, m=5, thick=.0012)
for a, y, R_ in ((.62, .120, .030), (.80, .098, .018), (.55, .082, .012), (.95, .128, .011), (-.35, .075, .015), (-.75, .10, .024), (-1.05, .13, .016), (2.0, .10, .026), (3.6, .09, .022)): d = V(np.sin(a), .15, np.cos(a)); f0 = [q for q in K.parts if q[2] == 'root'][0][0][0]; j = np.argmin(((f0 - (d * V(1, 0, 1) * .26 + V(0, y, 0))) ** 2).sum(1)); rosette(f0[j], d, R_, 'root')
for x, y, z, R_ in ((-.150, 1.020, .30, .026), (-.185, .965, .30, .020), (-.118, .975, .30, .016)): p, n = K.hit(V(0, y, 0), V(x, 0, .10), .5); rosette(p + n * .018, n, R_, 'chest')
# ---- the moth that has not noticed: wings flat on the bark, an eclipse on each
MP, MN = K.hit(V(0, .840, 0), V(.115, 0, .17), .5); MP = MP + MN * .020; MU = unit(V(-.62, 1, 0) - MN * (V(-.62, 1, 0) @ MN)); MS = np.cross(MU, MN)
for sg in (1, -1): quill(MP + MU * .010, MS * sg * 1. + MU * .34 + MN * .10, MN, .060, .023, 'moth', 'chest', .05, -.10 * sg, False, 7, .05, np.array([.80, .93, 1., .98, .92, .84])); quill(MP - MU * .008 + MN * -.002, MS * sg * .75 - MU * .75 + MN * .06, MN, .042, .0185, 'moth', 'chest', .05, 0, False, 6, .05, np.array([.88, .95, 1., 1., .95, .88])); K.hard2([MP + MU * .026 + MN * .008, MP + MU * .046 + MS * sg * .014 + MN * .012, MP + MU * .058 + MS * sg * .032 + MN * .012], [.0011, .0016, .0004], 'mbody', 'chest', mirror=False, n=8, seg=5)
K.hard2([MP - MU * .034 + MN * .004, MP - MU * .012 + MN * .008, MP + MU * .010 + MN * .009, MP + MU * .027 + MN * .008], [.002, .0085, .0095, .005], 'mbody', 'chest', mirror=False, n=16, seg=10)
MW = [MP + MU * .010 + (MS * sg + MU * .34) * .040 for sg in (1, -1)]
# ============================================================ painting: bark runs over every feather, so bird and tree are one thing
def barkmap(P):
    f1 = np.abs(noise3(P * V(1, .16, 1) + 3, 13., 3) - .5) * 2; f2 = np.abs(noise3(P * V(1, .22, 1) + 9, 30., 2) - .5) * 2; bl = noise3(P * V(1, .5, 1) + 1, 3.4, 3); return smooth(.17, .03, f1), smooth(.14, .03, f2), bl
LICH = lambda P: smooth(.60, .66, noise3(P + 5, 9., 3)) * smooth(.52, .60, noise3(P + 11, 2.6, 2))
def hard(k, P, sv, N, ed):
    c, hm, r, e_ = Beast._hard(K, k, P, sv, N, ed); i = np.floor(sv / 2 + 1e-4).astype(int); t = sv - 2 * i; x = K.sidev; z = np.isin(i, list(WOODY))
    if z.any():
        P_, t_, x_ = P[z], t[z], x[z]; a, a2, bl = barkmap(P_); q = c[z] * (.80 + .45 * bl)[:, None]; shaft = np.exp(-(x_ / .16) ** 2) * smooth(.95, .55, t_) * smooth(.0, .2, t_) * (noise3(P_, 24., 2) > .42); barb = np.sin(t_ * 66 - x_ * 26 + 2.2 * bl) * smooth(.05, .25, x_) * smooth(.0, .15, t_); q = q * (1 + .11 * barb)[:, None]; bars = smooth(.62, .72, noise3(np.c_[t_ * 14, x_ * 2.2, i[z] + P_[:, 0] * 3], 1., 2)) * smooth(.1, .4, x_)
        q = mix(q, X('#171315'), a * .80); q = mix(q, X('#241f20'), a2 * .45); q = mix(q, X('#1a1618'), shaft * .75); q = mix(q, X('#3a3432'), bars * .40); q = q * (.34 + .74 * smooth(.22, .72, t_))[:, None]; q = mix(q, X('#d3dcea'), np.maximum(smooth(.90, .99, t_), .75 * smooth(.86, .98, x_) * smooth(.45, .8, t_)) * np.where(i[z] == K.pi['face'], .28, .52)); lc = LICH(P_); q = mix(q, X('#98a58a'), lc * .55); c[z] = q; hm[z] = hm[z] + .0008 * barb - .0030 * a - .0014 * a2 - .001 * shaft
    z = i == K.pi['moth']
    if z.any():
        rr = np.min([np.linalg.norm(P[z] - m_, axis=1) for m_ in MW], 0); q = c[z]; q = mix(q, X('#4a3a2c'), smooth(.0105, .0092, rr)); q = mix(q, X('#f3e2a8'), smooth(.0074, .0062, rr)); q = mix(q, X('#141013'), smooth(.0043, .0032, rr)); q = mix(q, X('#6a5844'), smooth(.80, .86, t[z]) * smooth(.95, .90, t[z]) * .8); c[z] = q
    z = np.isin(i, [K.pi[q] for q in ('snag', 'snagd', 'heartw')])
    if z.any():  # grain runs along the splinter; torn end pale, edges catch the moon
        P_, t_, x_ = P[z], t[z], x[z]; k_ = P_[:, 0] * 5 + P_[:, 2] * 5; q = c[z]; g1 = np.abs(noise3(np.c_[x_ * 5, t_ * 1.3, k_], 1.3, 2) - .5) * 2; g2 = np.abs(noise3(np.c_[x_ * 15, t_ * 2.2, k_ * 2], 1.3, 2) - .5) * 2; pl = noise3(np.c_[x_ * 7, t_ * 6, k_], 1.2, 2); q = q * (.72 + .62 * pl)[:, None]; q = mix(q, X('#141012'), smooth(.20, .04, g1) * .88); q = mix(q, X('#2a2322'), smooth(.18, .04, g2) * .55); e2 = np.maximum(smooth(.93, 1., x_), smooth(.07, .0, x_)); q = mix(q, X('#cbd5e2'), e2 * .45); q = mix(q, X('#b9a88e'), smooth(.90, .99, t_) * .55); c[z] = q; hm[z] = -.0035 * smooth(.22, .04, g1) - .0014 * smooth(.2, .04, g2)
    z = i == K.pi['bark']
    if z.any():  # fissures run with the wood, from the rim out along every root
        P_ = P[z]; an = np.arctan2(P_[:, 0], P_[:, 2]); rr = np.hypot(P_[:, 0], P_[:, 2]); X_ = np.c_[np.sin(an), np.cos(an)]; w1 = noise3(np.c_[X_ * 2.5, P_[:, 1] * 9], 1.3, 2) * .35; g1 = np.abs(noise3(np.c_[X_ * 7.5, w1 * 2 + P_[:, 1] * 1.6], 1.5, 2) - .5) * 2; g2 = np.abs(noise3(np.c_[X_ * 19, w1 * 5 + P_[:, 1] * 5], 1.5, 2) - .5) * 2; pl = noise3(np.c_[X_ * 9, P_[:, 1] * 22], 1.2, 2)
        q = ramp(['#4a423e', '#7d7268', '#9a8f83'], np.clip(.15 + 1.1 * pl, 0, 1)); q = mix(q, X('#1a1516'), smooth(.24, .05, g1) * .92); q = mix(q, X('#2a2322'), smooth(.20, .04, g2) * .60); q = mix(q, X('#241e1d'), smooth(.05, .0, P_[:, 1]) * .5); q = mix(q, X('#8f9a80'), LICH(P_) * .5); c[z] = q; hm[z] = -.0045 * smooth(.26, .05, g1) - .0018 * smooth(.22, .04, g2) + .0016 * pl
    z = i == K.pi['cut']
    if z.any(): R_ = np.hypot(P[z][:, 0], P[z][:, 2]) + .008 * noise3(P[z], 12., 2); c[z] = c[z] * (.62 + .38 * (.5 + .5 * np.cos(R_ * 300)))[:, None]
    z = i == K.pi['lid']
    if z.any(): a, a2, bl = barkmap(P[z]); L2 = .5 + .5 * np.sin(t[z] * 46 + 2.5 * bl + 2 * np.sin(x[z] * 9)); q = mix(X('#3a3431'), X('#6d655d'), bl) * (.74 + .34 * L2)[:, None]; q = mix(q, X('#171315'), a * .8); q = mix(q, X('#241f20'), a2 * .4); q = mix(q, X('#0c090a'), smooth(.80, .97, t[z]) * .9); c[z] = q; hm[z] += .0010 * L2 - .0025 * a
    return c, hm, r, e_
K._hard = hard
lipline = lambda A_, N, q, P: (smooth(.0100, .0055, np.abs(P[:, 1] - K.my(P) - .003 * H * np.sin(P[:, 0] * 31 + .8) * smooth(.10, .30, np.abs(q[:, 0]))) / H) * smooth(-.10, -.04, q[:, 2]) * smooth(-.4, .0, N[:, 2] + .5 * np.abs(N[:, 0])), '#0c090a', 0.)
def coatbark(A_, N, q, P): a, a2, bl = barkmap(P); return np.maximum(a * .8, a2 * .4), '#171315', 0.
socket = lambda A_, N, q, P: (smooth(ER * 1.42, ER * 1.05, np.linalg.norm(A_ - EC, axis=1)) * .9, '#171315', 0.)
legsk = lambda A_, N, q, P: (smooth(.32, .28, P[:, 1]) * smooth(.3, .2, A_[:, 0]), '#6a625b', 0.)
K.coat('#57504c', '#7d766e', '#9a9186', 'fur', .030, .8, tone=.25, gap=.45, mouthc='#1a1214', rough=.8, marks=[coatbark, legsk, socket, lipline], sizef=lambda q: np.where(np.linalg.norm((q - K.hc) / H, axis=1) < .40, .012, .028))
# ============================================================ pose: stretched, very still, head a little turned
K.pose = dict(hips=[-.02, 0, .03], spine=[0, .02, .03], chest=[-.02, .05, -.03], neck=[0, .10, -.02], head=[.04, .26, -.01], tail0=[0, 0, -.03])
if __name__ == '__main__': K.save(tris=42000)
