"""DARK 1. NOCTHAEL, the wolf that carries the moon.
One idea: a lone wolf walks through the night with a black moon held between his horns; silent, loyal, and he saw you long before you saw him.
Real wolf: stalking walk with the head below the withers, long legs, tucked waist, broad winter ruff, pale cheeks, slanted eyes that throw the light back.
Famous feature, exaggerated: the ruff, grown into a night-sky mantle that starts at the cheeks, runs over the shoulders and never stops until the tail.
Ring: two crescent horns that almost close into an eclipse over his neck. Motif: the crescent (horns, cheek marks, fur locks, moon phases, tail, claws).
Habitat: hunts by moonlight (moon phases along the flank), winter coat, one straight line of tracks (feet land under the body).
Colour: 60 night blue, 30 violet and silver, 10 cold cyan light (eyes, inner edge of the horns, moon phases)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
GLOW = '#6a70c8'
class Wolf(Beast):
    def paw(s, bone, j, k=1., toes=4):
        """Long wolf paw: narrow heel, four arched toes, the middle pair leading."""
        c = V(j[0], .047 * k, j[2] + .032 * k); s.b.cap(bone, j, c, .031 * k, .036 * k, .025); s.b.ell(bone, c + V(0, -.004, .006) * k, V(.043, .034, .054) * k, .025)
        for a in (-1, -.34, .34, 1): p = c + V(a * .030, .008, .032 - .012 * a * a) * k; q = c + V(a * .042, -.022, .080 - .024 * abs(a) ** 1.5) * k; s.b.cap(bone, p, lerp(p, q, .5) + V(0, .006, 0) * k, .0200 * k, .0205 * k, .007); s.b.cap(bone, lerp(p, q, .5) + V(0, .006, 0) * k, q, .0205 * k, .0175 * k, .004); s.claws.append((bone, q + V(a * .002, .002, .013) * k, V(a * .22, -.16, 1.), k))
import kit
def clean_unwrap(v, f, n, size, _lib=kit.unwrap):
    """The library atlas, plus an honest overlap check by position: a triangle whose own middle texel was painted from more than 2 cm away gets its own clean spot."""
    m, i, uv = _lib(v, f, n, size)
    if os.environ.get('DRAFT'): return m, i, uv
    P = v[m]; O, _ = kit.raster(uv[i].reshape(-1, 2), np.arange(len(i) * 3).reshape(-1, 3), P[i].reshape(-1, 3).astype(np.float32), size)
    c = np.clip((uv[i].mean(1) * size).astype(int), 0, size - 1); far = np.linalg.norm(O[c[:, 1], c[:, 0]] - P[i].mean(1), axis=1); ar = np.linalg.norm(np.cross(P[i[:, 1]] - P[i[:, 0]], P[i[:, 2]] - P[i[:, 0]]), axis=1) / 2; bad = (far > .02) & (ar > 1e-7)
    k = int(bad.sum()); print('overlap', k, 'tris', round(ar[bad].sum() / ar.sum() * 100, 4), '%, moved to clean texels'); CE, ST = 11, 77  # cell and strip in texels
    if not k or k > (ST // CE) * (size // CE): return m, i, uv
    uv = uv * (1 - ST / size); T = P[i[bad]]; X = unit3(T[:, 1] - T[:, 0]); Y = unit3(np.cross(np.cross(X, T[:, 2] - T[:, 0]), X)); q = np.stack([np.stack([((T[:, j] - T[:, 0]) * A).sum(1) for A in (X, Y)], 1) for j in range(3)], 1)
    q -= q.min(1, keepdims=True); den = np.sqrt((np.abs((uv[i[:, 1]] - uv[i[:, 0]]) @ V(1, 0) * ((uv[i[:, 2]] - uv[i[:, 0]]) @ V(0, 1)) - (uv[i[:, 2]] - uv[i[:, 0]]) @ V(1, 0) * ((uv[i[:, 1]] - uv[i[:, 0]]) @ V(0, 1))).sum() / 2) / ar.sum()) * size; q *= np.minimum(den, (CE - 5) / np.maximum(q.max((1, 2)), 1e-9))[:, None, None]
    o = np.stack([np.arange(k) % (size // CE) * CE + 2.5, size - ST + np.arange(k) // (size // CE) * CE + 2.5], 1); nu = ((q + o[:, None]) / size).reshape(-1, 2).astype(uv.dtype)
    i = i.copy(); mb = m[i[bad]].reshape(-1); i[bad] = (len(m) + np.arange(k * 3)).reshape(-1, 3).astype(i.dtype); return np.r_[m, mb], i, np.r_[uv, nu]
kit.unwrap = clean_unwrap
K = Wolf('dark_01'); b = K.b; K.alive = .08; K.shade = (.46, .46, .70)
S, L, H = 1.12, .50, .86
# ============================================================ body: long legs, deep narrow chest, tucked waist, neck carried forward and low
K.quad(S=S, L=L, H=H, limb=1.04, paw=1.34, wide=1.14, deep=1.14, waist=1.06, neck=[(0, 1.02, .54), (0, 1.13, .76), (0, 1.19, .90)], head=(0, 1.235, 1.03), nr=(.205, .180, .150),
       tail=[(0, 1.05, -.74), (0, .93, -1.00), (0, .87, -1.30), (0, .95, -1.60), (0, 1.19, -1.80), (0, 1.48, -1.84)], tr=(.088, .086, .086, .074, .046, .012))
b.ell('chest', [0, 1.075, .16], [.110, .100, .26], .10)  # withers
b.ell('hips', [.050, .985, -.30], [.098, .080, .150], .09)  # full flank, no crease in front of the thigh
# real leg muscles over thin bones: shoulder, triceps, elbow, forearm, wrist; thigh, knee, calf, Achilles tendon, heel
f0, f1, f2, f3 = K.fr; r0, r1, r2, r3 = K.bk; E_ = lambda bn, c, r, k, R=None: b.ell(bn, c, list(r), k, R)
E_('faR', lerp(f0, f1, .32) + V(.016, 0, .034), (.054, .135, .062), .05, rot(-30, 0, 4)); E_('faR', lerp(f0, f1, .58) + V(.010, .02, -.040), (.062, .135, .092), .05, rot(-30)); E_('fbR', f1 + V(0, .016, -.036), (.024, .038, .030), .022)
E_('fbR', lerp(f1, f2, .24) + V(.010, 0, .014), (.058, .122, .070), .04, rot(-13)); E_('fbR', lerp(f1, f2, .28) + V(-.004, 0, -.026), (.042, .115, .046), .03, rot(-13)); E_('fcR', f2 + V(0, -.002, .004), (.036, .036, .039), .018); E_('fcR', f2 + V(0, -.014, -.033), (.016, .022, .017), .014)
E_('baR', lerp(r0, r1, .44) + V(.014, 0, -.052), (.096, .245, .172), .05, rot(-20, 0, 5)); E_('baR', lerp(r0, r1, .58) + V(.010, 0, .030), (.070, .180, .092), .045, rot(-24)); E_('bbR', r1 + V(0, .004, .010), (.043, .050, .045), .03)
E_('bbR', lerp(r1, r2, .22) + V(.006, .004, -.022), (.054, .125, .072), .04, rot(47)); b.cap('bbR', lerp(r1, r2, .42) + V(0, .016, -.046), r2 + V(0, .046, -.030), .018, .013, .014); E_('bcR', r2 + V(0, .030, -.026), (.018, .034, .022), .014)
# ============================================================ head: a wolf skull in clear planes
Z = .545; K.nz = Z; c, e = K._c, K._e; sl = lambda bn, a, q, ra, rb, n, fl, k: b.slab(bn, K.h(*a), K.h(*q), ra * H, rb * H, unit(V(*n)), fl, k * H)
e('head', (0, .030, -.04), (.182, .165, .225), .06); e('head', (0, .088, .105), (.112, .066, .140), .07)
sl('head', (0, .012, .17), (0, -.036, Z - .055), .088, .047, (0, 1, .10), 1., .06); c('head', (0, .052, .18), (0, -.004, Z - .040), .042, .030, .035)
e('head', (.034, -.060, Z - .150), (.043, .044, .150), .035); e('head', (0, -.050, Z - .042), (.042, .038, .046), .03)
c('head', (.080, -.018, .235), (.168, -.012, .040), .026, .048, .05); e('head', (.128, -.066, .030), (.080, .105, .135), .07); c('head', (.030, .086, .262), (.142, .132, .120), .026, .015, .035)
e('jaw', (0, -.146, .130), (.078, .050, .150), .06); c('jaw', (0, -.148, .20), (0, -.117, Z - .110), .046, .024, .04)
sl('head', (-.0, .002, Z - .008), (0, -.018, Z + .010), .043, .034, (0, .35, 1), .62, .010); e('head', (.024, -.014, Z + .006), (.019, .017, .022), .010)
b.cut('head', K.h(.027, -.018, Z + .034), V(.0105, .0085, .020) * H, .005 * H, rot(0, 28, 30)); b.cut('head', K.h(.040, -.022, Z + .012), V(.012, .0038, .010) * H, .004 * H, rot(0, 0, 20)); b.cut('head', K.h(0, -.040, Z + .030), V(.0030, .026, .012) * H, .004 * H)
b.cut('head', K.h(.122, .036, .280), V(.056, .034, .050) * H, .026 * H)
b.cut('jaw', K.h(0, -.110, Z - .10), V(.20, .0044, .190) * H, .008 * H, rot(-15)); K.my = lambda P: K.hc[1] - .110 * H - np.tan(np.radians(-15)) * (P[:, 2] - K.hc[2] - (Z - .10) * H)
EYES['wolf'] = [(-1.18, -.32), (-.64, .04), (.0, .25), (.62, .37), (1.20, .47), (.94, .09), (.42, -.19), (-.20, -.32), (-.76, -.37)]
K.look('wolf', at=(.106, .034, .232), look=(.46, .04, .88), size=.082, top='#12a6cc', low='#b4fff8', tilt=6, slit=.46, tall=.48, iris=(.25, .06, .47), glow=.85, white='#0a4470', lid=.013, lash='#070816', pupil='#04060f')
h = K.h; K.freeze()
# ============================================================ colours of the added parts (painted in `hard` below)
for q in [f'm{i}' for i in range(8)] + [f't{i}' for i in range(12)] + ['ruff', 'silver', 'crest', 'cape', 'rump', 'back', 'side', 'belly', 'leg', 'horn', 'earin', 'earout', 'claw', 'earfur']: K.pal(q, ['#2a3270', '#8f86e0'])
# ============================================================ the eclipse: two crescent horns
CR, RR = V(0, .60, -.17), .565; TH = np.radians(np.linspace(-112, 84.5, 60)); q_ = np.linspace(0, 1, 60)
E1 = np.c_[RR * np.cos(TH), CR[1] + RR * np.sin(TH), CR[2] - .16 * (np.sin(TH) + 1) * RR + .05 * np.sin(q_ * np.pi)]; base = V(.085, .100, -.110); k_ = smooth(.16, .0, q_)[:, None]; E1 = E1 * (1 - k_) + (base + (E1 - E1[0]) * V(.8, .35, 1)) * k_; E1 = K.hc + E1 * H
HW = PchipInterpolator([0, .10, .30, .55, .80, .94, 1], [.046, .058, .086, .072, .040, .014, .001])(q_); T_ = unit3(np.gradient(E1, axis=0)); ax = unit(V(0, .16, 1)); O_ = unit3(np.cross(T_, ax)); a = np.arange(16) / 16 * 6.283; x_, y_ = np.cos(a), np.sin(a)
v = (E1[:, None] + O_[:, None] * (HW[:, None] * x_)[..., None] + ax * (HW[:, None] * y_ * (.44 - .16 * x_))[..., None]).reshape(-1, 3); f = np.array([t for i in range(59) for j in range(16) for t in ([i * 16 + j, (i + 1) * 16 + j, i * 16 + (j + 1) % 16], [i * 16 + (j + 1) % 16, (i + 1) * 16 + j, (i + 1) * 16 + (j + 1) % 16])]); g = v[f[600]]; f = f if np.dot(np.cross(g[1] - g[0], g[2] - g[0]), g.mean(0) - E1[600 // 32]) > 0 else f[:, ::-1]
K.parts.append(((v, f, np.c_[np.repeat(q_, 16) + 2 * K.T('horn'), np.tile(x_ * .5 + .5, 60)]), 8, 'head', True))
# ============================================================ fur: every lock is a curved blade that follows the skin, then lets go
PX, PY = [0, .12, .28, .50, .76, 1], [.60, .92, 1., .80, .40, .0]; prof = PchipInterpolator(PX, PY); spin = PchipInterpolator([0, .16, .40, .62, .82, 1], [.04, .52, 1., .78, .38, .0]); XF = np.array([-1, -.68, -.36, 0, .36, .68, 1.]); CF = np.array([0, .60, .52, 1., .52, .60, 0]); LK = []
def lk(p, n, d, L_, w, pal, bone, lift=.10, d2=None, free=.55, sink=.012, thick=.42, mid=None, bare=False):
    """p, n: root on the skin and its normal. d: where the lock starts to flow, d2: where its tip points. free: part of the length that hugs the skin."""
    p = np.asarray(p, float); mid = (abs(p[0]) < .004) if mid is None else mid
    if mid: p = p * V(0, 1, 1); n = unit(np.asarray(n) * V(0, 1, 1)); d = V(*d) * V(0, 1, 1); d2 = None if d2 is None else V(*d2) * V(0, 1, 1)
    LK.append((p, np.asarray(n, float), unit(V(*d)), unit(V(*(d if d2 is None else d2))), L_, w, pal, bone, lift, free, sink, thick, mid, bare))
def grow(m=10):
    """Trace all locks over the skin at once and turn them into clean two-sided blades."""
    n_ = len(LK); P = np.array([q[0] for q in LK]); N = np.array([q[1] for q in LK]); D1, D2 = np.array([q[2] for q in LK]), np.array([q[3] for q in LK]); Le, W, LF, FR, SI, TH = [np.array([q[i] for q in LK]) for i in (4, 5, 8, 9, 10, 11)]; md = np.array([q[12] for q in LK]); BA = np.array([q[13] for q in LK]); C = np.zeros((m, n_, 3)); Q = np.zeros((m, n_, 3)); pos = P.copy(); hist = N.copy()
    for k in range(m):
        t = k / (m - 1); C[k] = pos + hist * (-SI * max(0., 1 - t * 5) + LF * Le * t ** np.where(BA, 2.2, 1.15) + .004)[:, None]; Q[k] = hist; g = grads(K.base, pos); hug = smooth(FR + .25, FR, t); d = unit3(D1 + (D2 - D1) * smooth(0, 1, t)); dn = (d * g).sum(1); d = unit3(d - g * (dn * np.where(dn < 0, 1., hug))[:, None]); pos = pos + d * (Le / (m - 1))[:, None]; f = field(K.base, pos); g = grads(K.base, pos); pos = pos - g * (np.where(f < 0, f, f * hug))[:, None]; hist = unit3(hist + (g - hist) * (.55 * hug)[:, None]); hist[md] *= V(0, 1, 1); pos[md] *= V(0, 1, 1)
    for i, q in enumerate(LK):
        c_ = C[:, i]; c_ = np.array([gaussian_filter(np.r_[2 * c_[0, a] - c_[2:0:-1, a], c_[:, a], 2 * c_[-1, a] - c_[-2:-4:-1, a]], .8)[2:-2] for a in range(3)]).T if m > 4 else c_; T = unit3(np.gradient(c_, axis=0)); n = Q[:, i]; n = unit3(n - T * (n * T).sum(1, keepdims=True)); B = np.cross(T, n); t = np.linspace(0, 1, m); w = (spin if q[13] else prof)(t) * W[i]
        F = (c_[:, None] + B[:, None] * (w[:, None] * XF)[..., None] + n[:, None] * (w[:, None] * (TH[i] * CF - .22 * XF ** 2))[..., None]).reshape(-1, 3); X3 = np.array([-1, 1.]); G = (c_[:, None] + B[:, None] * (w[:, None] * X3)[..., None] + n[:, None] * (w[:, None] * (-.10 - .12 * X3 ** 2))[..., None]).reshape(-1, 3); fc = []
        for k, o, r in ((7, 0, 1), (2, len(F), 0)):
            for a in range(m - 1):
                for x in range(k - 1): j = o + a * k + x; z = [[j, j + 1, j + k], [j + 1, j + k + 1, j + k]]; fc += [y[::-1] for y in z] if r else z
        v = np.vstack([F, G]); fc = np.array(fc); a0 = v[fc[0]]; nn = np.cross(a0[1] - a0[0], a0[2] - a0[0]); fc = fc if np.dot(nn, n[0]) > 0 else fc[:, ::-1]; K.parts.append(((v, fc, np.c_[np.r_[np.repeat(t, 7), np.repeat(t, 2)] + 2 * K.T(q[6]), np.r_[np.tile(XF, m), np.tile(X3, m)] * .5 + .5]), 8, q[7] if not q[12] else q[7].replace('R', ''), not q[12]))
NL = catmull([V(0, .98, .36), V(0, 1.04, .56), V(0, 1.12, .74), V(0, 1.185, .90), V(0, 1.22, .99)], 80)
def ring_(t, angs, L_, w, bone, pal, lift, back, grav, out=.0, free=.6, curl=.0, sg=0.):
    """One row of the mantle. angs from the top (0) to the throat (pi)."""
    for a in angs:
        p, T, n = K.aim(NL, t, a, .6); f = lambda z: z(a) if callable(z) else z; d = -T * f(back) + V(0, -f(grav), 0) + V(np.sin(a) * out, 0, 0); d2 = d + V(0, f(curl), 0) + V(np.sin(a) * sg, 0, 0); lk(p, n, d, f(L_), f(w), pal, bone, f(lift), d2, free)
# ---- mantle: seven rows, longest at the shoulder and the breast. Laid from the back to the front, each row covers the roots of the one behind
sm = lambda a, u, v: float(smooth(u, v, a)); A_ = lambda n, o=0.: np.linspace(0, np.pi, n)[None][0] if not o else (np.linspace(0, np.pi, n)[:-1] + np.pi / (n - 1) / 2)
low = lambda a: sm(a, 1.7, 2.9)
for i, (t, L_, w, bn) in enumerate(((.03, .40, .058, 'chest'), (.16, .44, .060, 'chest'), (.29, .44, .058, 'chest'), (.42, .42, .055, 'chest'), (.55, .39, .051, 'neck'), (.68, .35, .047, 'neck'), (.81, .30, .043, 'neck'))):
    an = [a for a in A_(11, i % 2) if a < (1.7, 1.75, 1.8, 9, 9, 9, 9)[i] or (i == 2 and a > 2.75)]
    ring_(t, an, lambda a: L_ * (1 + .10 * low(a) - .22 * (1 - low(a)) * sm(a, .7, 1.5) * (i < 3)), lambda a: w * (1 + .10 * low(a)), bn, f'm{6 - i}', lambda a: .075 + .045 * low(a), lambda a: 1. - .50 * low(a), lambda a: .06 + .42 * sm(a, .4, 1.9) + .55 * low(a), .05, .60, lambda a: .30 * sm(a, 1.5, .4) - .10 * low(a))
# ---- the shoulder carries its own cape, so the mantle never opens when the leg swings
for i, (y, z) in enumerate(((.99, .62), (.97, .52), (.93, .68), (.91, .58), (.89, .48), (.84, .65), (.82, .55), (.80, .46), (.74, .60), (.72, .51))): p, n = K.hit(V(.10, y, z), V(1, .05, .25), .4); lk(p, n, V(.05, -1, -.42), .24 - .012 * i, .046, 'cape', 'faR', .06, V(0, -1, -.60), .8, .008, thick=.36, bare=True)
# ---- cheek ruff: the frame of the face, two fans of silver-tipped crescents
for r, (z0, k, pal) in enumerate(((-.135, 1.20, 'ruff'), (-.050, 1.0, 'silver'))):
    for i in range(8 - 2 * r):
        u = (i + .5 * r) / 7.4; y = lerp(.062, -.165, u); dx, dy, L_ = [np.interp(u, [0, .35, .7, 1], q) for q in ((.80, 1.0, .82, .34), (.52, .02, -.62, -1.0), (.24, .36, .34, .23))]; p, n = K.hit(h(.02, y, z0 - .04 * u), V(1, 0, -.05), .4); lk(p, unit(n + V(0, 0, .8)), V(dx, dy, -.66), L_ * k, .032 * k, pal, 'head', .08, V(dx * .42, dy * .8 + .08, -1.), -1., thick=.34)
# ---- a collar of fur where the horns grow out of the skull: it lies along the horn
for k, (a_, u, L_) in enumerate([(a_, (.02, .06, .03, .07, .02, .055, .03, .065, .025)[k], (.19, .11, .16, .095, .18, .12, .155, .10, .17)[k]) for k, a_ in enumerate(np.arange(9) / 9 * 6.283)]): j = int(u * 59); n = unit(O_[j] * np.cos(a_) + ax * np.sin(a_)); rr = HW[j] * np.hypot(np.cos(a_), .50 * np.sin(a_)); lk(E1[j] + n * (rr - .006), n, T_[j] + n * .10, L_, .026, 'crest', 'head', .05, T_[j + 7] + n * .06, -1., 0., thick=.26, bare=True)
# ---- crest: from the brow between the ears back into the mantle
for x, z, L_, w in ((0, -.055, .27, .034), (.045, -.050, .27, .032), (.080, -.075, .26, .032), (.024, -.110, .30, .036), (.068, -.135, .30, .036), (0, -.165, .32, .038), (.045, -.190, .32, .038)): p, n = K.hit(h(x, .05, z), V(x * 1.4, 1, 0), .4); lk(p, n, V(x * 1.0, .06, -1), L_, w, 'crest' if z > -.10 else 'm1', 'head', .09, V(x * 1.2, .10, -1), .7, .008, thick=.30, bare=True)
# ---- hackles: the mantle runs on along the spine and grows into the tail
BL = catmull([V(0, .98, .34), V(0, .97, .10), V(0, .96, -.20), V(0, .95, -.48), V(0, .98, -.70)], 80)
for i in range(10):
    t = .02 + i * .104; k = np.interp(i, [0, 5, 9], [1., .62, .84]); bn = 'chest' if t < .30 else 'spine' if t < .62 else 'hips'
    for a in ((0., .50) if i % 2 == 0 else (.25, .74)): p, T, n = K.aim(BL, t, a, .5); lk(p, n, T + V(0, -.05 - .18 * a, 0), .34 * k * (1 - .16 * a), .048 * k, 'back', bn, .09, T + V(0, .10 - .1 * a, 0), .5)
# ---- the same flow runs on down the sides in short combed rows and fades into the coat above the moons
for i in range(13):
    t = .10 + i * .070; bn = 'chest' if t < .30 else 'spine' if t < .62 else 'hips'
    for a, k in ((.70, .15),): q = a + .10 * (i % 2); p, T, n = K.aim(BL, t, q, .5); lk(p, n, T + V(0, -.22, 0), k, .034, 'side', bn, .045, T + V(0, -.30, 0), .8, .008, thick=.30, bare=True)
for i in range(9):
    t = .22 + i * .062; bn = 'chest' if t < .30 else 'spine' if t < .62 else 'hips'
    for a in ((np.pi, 2.72) if t < .58 else (np.pi,)): p, T, n = K.aim(BL, t, a, .5); lk(p, n, T + V(0, -.42, 0), .17 - .008 * i, .032, 'belly', bn, .06, T + V(0, -.25, 0), .5, .008, thick=.32, bare=True)
# ---- the rump: rows that widen round the tail root, so the tail grows out of the back
for t, L_, pal, n_ in ((.74, .26, 'back', 6), (.85, .29, 'back', 7), (.96, .31, 'rump', 7)):
    for a in ((0., .42, .84) if t < .8 else (.21, .63, 1.0) if t < .9 else np.linspace(0, 2.5, n_)): p, T, n = K.aim(BL, t, a, .5); lk(p, n, V(0, -.10 - .12 * np.sin(a), -1), L_ * (1 - .12 * np.sin(a)), .046, pal, 'hips', .07, V(-.10 * np.sin(a), -.42 + .20 * np.sin(a), -1), .5, .010, bare=True)
# ---- the comet tail
TL = catmull(K.tail, 100)
for i in range(12):
    t = .01 + i * .082; g = np.interp(i, [0, 3, 7, 11], [.28, .38, .46, .40]); w = np.interp(i, [0, 3, 7, 11], [.044, .052, .052, .034]); lf = np.interp(i, [0, 3, 7, 9, 11], [.11, .15, .13, .05, .0]); m = 7 if i < 9 else 5 if i < 11 else 4; j = min(94, int(t * 99) + 16)
    for a in (np.linspace(0, np.pi, m) if i % 2 == 0 else np.linspace(0, np.pi, m)[:-1] + np.pi / (m - 1) / 2):
        p, T, n = K.aim(TL, t, a, .3); T2 = unit(TL[j + 4] - TL[j - 4]); lk(p, n, T, g * (1 - .16 * np.sin(a) * (i % 3)), w, f't{i}', 'hips' if t < .03 else f'tail{min(4, int(t * 5))}', lf, T2 - n * np.interp(i, [0, 7, 11], [.0, .10, .20]), .30, .008)
# ---- breeches and leg feathers: short combed rows behind the thigh, the elbow and the hock
fr, bk = K.fr, K.bk
for i, y in enumerate((1.00, .93, .86, .79, .72, .66)):
    c_ = lerp(r0, r1, np.clip((r0[1] - y) / (r0[1] - r1[1]), 0, 1))
    for x, k in ((-.045, .85), (.0, 1.), (.045, .92)): p, n = K.hit(V(c_[0] + x + .015, y - .02 * (x != 0), c_[2]), V(x * 5, 0, -1), .4); lk(p, n, V(x * 1.5, -1, -.50), (.23 - .016 * i) * k, .044 - .002 * i, 'leg', 'hips' if y > .9 else 'baR', .10, V(0, -1, -.42), .5, .010, bare=True)
for i, (bn, o, L_, w) in enumerate((('faR', f1 + V(0, .10, -.02), .21, .042), ('faR', f1 + V(0, .045, -.03), .20, .040), ('fbR', f1 + V(0, -.02, -.02), .18, .037), ('fbR', lerp(f1, f2, .24), .16, .033), ('fbR', lerp(f1, f2, .44), .13, .028), ('bbR', lerp(r1, r2, .60), .16, .034), ('bbR', lerp(r1, r2, .80), .15, .032), ('bcR', r2 + V(0, .020, 0), .14, .029), ('bcR', r2 + V(0, -.030, 0), .11, .025))):
    for x in (0., .55): p, n = K.hit(o, V(x, 0, -1), .3); lk(p, n, V(.03 + .10 * x, -1, -.42), L_ * (1 - .22 * x), w, 'leg', bn, .13, V(.03, -1, -.50), .35, .010, bare=True)
# ============================================================ ears: two clean pricked shells
def ear(base, tip, w, face, cup=.42, th=.10, m=15):
    a, z = h(*base), h(*tip); d = unit(z - a); f = unit(V(*face) - d * np.dot(V(*face), d)); s_ = np.cross(d, f); Le = np.linalg.norm(z - a); t = np.linspace(0, 1, m); W = PchipInterpolator([0, .22, .55, .82, 1], [.78, 1., .80, .40, 0.])(t) * w * H; C = a + d * (t * Le - .03)[:, None] - f * (.10 * Le * t * (1 - t) * 2)[:, None] + s_ * 0; X = np.linspace(-1, 1, 9); v, tt, xx, fc = [], [], [], []
    for sd in (1, 0):
        for x in X: dep = -cup * W * (1 - np.abs(x) ** 2.2) if sd else -(cup + .30) * W * (1 - np.abs(x) ** 2.4) - .0; v.append(C + s_[None] * (W * x)[:, None] + f[None] * (dep + .20 * W)[:, None]); tt.append(t + 2 * K.T('earin' if sd else 'earout')); xx.append(np.full(m, x * .5 + .5))
    for sd in range(2):
        for i in range(8):
            for j in range(m - 1): q, r = (sd * 9 + i) * m + j, (sd * 9 + i + 1) * m + j; fc += [[q, r, q + 1], [r, r + 1, q + 1]] if sd == 0 else [[q, q + 1, r], [r, q + 1, r + 1]]
    v = np.concatenate(v); fc = np.array(fc); g = v[fc[8 * 4]]; g = np.cross(g[1] - g[0], g[2] - g[0]); fc = fc if np.dot(g, f) > 0 else fc[:, ::-1]; K.parts.append(((v, fc, np.c_[np.concatenate(tt), np.concatenate(xx)]), 8, 'head', True)); return C, W, f, s_
C_, W_, f_, s2 = EAR = ear((.118, .130, -.055), (.206, .392, -.120), .092, (.30, .06, 1.))
for x, L_, k in ((-.62, .50, .20), (-.22, .62, .06), (.20, .58, -.06), (.60, .44, -.20)): lk(C_[1] + s2 * W_[1] * x - f_ * W_[1] * .42 * (1 - abs(x) ** 2.2) + f_ * W_[1] * .20, f_, C_[-1] - C_[1] + s2 * k * .10, L_ * np.linalg.norm(C_[-1] - C_[0]), .017, 'earfur', 'head', .03, C_[-1] - C_[1] - s2 * k * .22, -1., 0.)
grow()
K.claw(.85)
# ============================================================ paint
X = hexc; NAVY, DEEP, INDI, VIO, LIL, SIL, CYAN, INK = X('#1f2658'), X('#10132e'), X('#33409a'), X('#6a3fc0'), X('#b7a2ff'), X('#e6eafc'), X('#8af4ff'), X('#080a18')
RAMP = dict(rump=['#1b2358', '#222b70', '#2f3490', '#4438a2'], cape=['#1d2559', '#242d72', '#2f348c', '#4a3fa6'], crest=['#262f6e', '#2b3680', '#36449c', '#5552b8'], ruff=['#161c48', '#2b3990', '#6a58c8', '#c9c0ff'], silver=['#232c70', '#5f6bc4', '#c4ccf5', '#f6f8ff'], back=['#141a42', '#1f2869', '#2f3288', '#5642ae'], leg=['#1c2456', '#1f2762', '#292f78', '#3f3f98'], side=['#222a62', '#262e6c', '#2b347e', '#3a4296'], belly=['#262c66', '#363c86', '#4a4fa4', '#6a6cc4'], earfur=['#4a3f9c', '#a99fe8', '#eef0ff'])
SKY = ['#141a42', '#1c2562', '#2a3587', '#4338a0', '#6a45c0', '#9068dc', '#b79cf2']; COMET = ['#161c48', '#232e78', '#3a3a9e', '#5f48bd', '#8f78dc', '#cbc6f8', '#ffffff']; hx = lambda c: '#' + ''.join(f'{int(round(q * 255)):02x}' for q in srgb(c))
for i in range(8): u = i / 7; RAMP[f'm{i}'] = [hx(ramp(SKY, np.array([q]))[0]) for q in (.02, .14 + .10 * u, .24 + .26 * u, .36 + .52 * u)]
for i in range(12): u = i / 11; RAMP[f't{i}'] = [hx(ramp(COMET, np.array([q]))[0]) for q in (.0 + .80 * u ** 1.6, .10 + .82 * u ** 1.3, min(1, .24 + .86 * u ** 1.2), min(1, .40 + .84 * u))]
SR = np.random.default_rng(11); SP = []; SZ = []  # star dust on the ridge of the back only: dense on the middle line, gone a hand's width away
for i in range(64):
    C = NL if i % 2 else BL; t = SR.uniform(.15, .75) if i % 2 else SR.uniform(.05, .97); p, T, n = K.aim(C, t, min(abs(SR.normal(0, .42)), 1.1), .6); SP.append(p + n * .03); SZ.append(SR.uniform(.0035, .0080))
SP, SZ = np.array(SP), np.array(SZ)
def star(P):  # four-pointed stars that lie on the outer side of the mantle
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; o = np.zeros(len(P))
    for c, k in zip(SP, SZ): d = np.abs(A - c); m = np.linalg.norm(A - c, axis=1) < max(k * 1.4, .045); q = d[m]; g = np.hypot(q[:, 0], q[:, 1] * .3); o[m] = np.maximum(o[m], smooth(1., .72, np.sqrt(q[:, 2] / k) + np.sqrt(g / (k * .8))) if k > .01 else smooth(1.1, .7, np.hypot(g, q[:, 2]) / k) * .85)
    return o
def hard(k, P, sv, N, ed):
    n = len(P); c = np.zeros((n, 3)); hm = np.zeros(n); r = np.full(n, .62); em = np.zeros((n, 3)); names = list(K.pi); i = np.clip(np.floor(sv / 2 + 1e-4), 0, len(names) - 1).astype(int); t = np.clip(sv - 2 * i, 0, 1); x = np.clip(K.sidev, 0, 1) * 2 - 1
    for j in np.unique(i):
        z = i == j; nm = names[j]; T, x1 = t[z], x[z]; ax_ = np.abs(x1)
        if nm in RAMP:
            st_ = .5 + .30 * np.cos(x1 * 15.7) + .20 * np.cos(x1 * 27. + T * 3.); q = ramp(RAMP[nm], np.clip(T + .06 * (st_ - .5) + .05 * (ax_ - .4), 0, 1)); q = q * (1. if nm in ('crest', 'cape', 'rump', 'side', 'belly', 'leg') else .52 + .48 * smooth(.02, .40, T)[:, None]) * (1 - .20 * (1 - st_) * smooth(1., .6, T))[:, None]; q = mix(q, ramp(RAMP[nm], np.clip(T + .30, 0, 1)), smooth(.84, .98, ax_) * .30 * smooth(.2, .5, T)); c[z] = q; hm[z] = .0020 * st_
            if nm in ('side', 'back', 'leg', 'belly'): Pz = P[z]; ma, mc, mg = moons(np.c_[np.abs(Pz[:, 0]), Pz[:, 1:]], None, None, Pz); c[z] = mix(c[z], mc, ma); em[z] = mc[None] * (ma * mg)[:, None]; hm[z] *= 1 - .6 * ma
            if nm[0] == 'm' or nm == 'back': so = star(P[z]); c[z] = mix(c[z], V(.86, .95, 1.), so); em[z] += V(.7, .9, 1.) * (so * .8)[:, None]
        elif nm == 'horn':
            q = mix(X('#c4cdf0'), SIL, smooth(-.5, .5, x1)); q = mix(q, X('#aab4e4'), smooth(.55, 1., x1) * .5); q = mix(q, VIO, smooth(-.38, -.52, x1) * .85); gl = smooth(-.62, -.76, x1) * smooth(.10, .26, T); q = mix(q, CYAN, gl); rt = smooth(.27, .07, T); q = mix(q, NAVY, rt); c[z] = q; em[z] = CYAN * (gl * .85)[:, None]; r[z] = .42; hm[z] = -.0010 * smooth(.6, .95, np.cos(T * 150)) * smooth(.42, .10, T)
        elif nm == 'earin': q = mix(X('#4a2f96'), X('#171a46'), smooth(.55, .05, 1 - ax_)); q = mix(q, X('#20164e'), smooth(.45, .0, T)); c[z] = mix(q, X('#8f7be6'), smooth(.80, .92, ax_) * .7)
        elif nm == 'earout': c[z] = mix(NAVY, X('#2a3478'), smooth(.1, .8, T)); c[z] = mix(c[z], DEEP, smooth(.72, .95, T))
        else: c[z] = mix(X('#8f98cc'), SIL, smooth(.1, .7, T)); r[z] = .4
    return c, hm, r, em
K._hard = hard
# ---- moon phases: six moons on one fine orbit line, projected half way between the skin's own direction and the three-quarter view so they read as circles from both
MO = []; AR = catmull([V(0, .928, .005), V(0, .964, -.16), V(0, .982, -.33), V(0, .970, -.50), V(0, .930, -.66)], 200); al = np.r_[0, np.cumsum(np.linalg.norm(np.diff(AR, axis=0), axis=1))]
for i, (cc, sg) in enumerate(((9., 1), (.55, 1), (.0, 1), (-1., 1), (.0, -1), (.55, -1))): o = AR[int(np.argmin(np.abs(al - (.010 + .104 * i))))]; p, n = K.hit(o, V(1, .0, 0), .4); n = unit(sum(K.hit(o + V(0, y_, z_), V(1, .0, 0), .4)[1] for y_ in (-.03, 0, .03) for z_ in (-.03, 0, .03))); MO.append((p, n, unit(n + .9 * unit(V(.669, .12, .743))), .047 if i == 3 else .039, cc, sg))
def moons(A, N, q, P):
    o = np.zeros(len(A))
    for p, n, v_, R, cc, sg in MO: u = unit(np.cross(V(0, 1, 0), v_)); w = np.cross(v_, u); d = A - p; a, b_ = d @ u * -sg, d @ w; r = np.hypot(a, b_); lit = 0. * r if cc > 5 else smooth(-.0018, .0018, a - cc * np.sqrt(np.maximum(R * R - b_ * b_, 0))) * smooth(.0010, -.0010, r - R); o = np.maximum(o, np.maximum(lit, smooth(.0052, .0022, np.abs(r - R)) * .9) * (np.abs(d @ n) < .075))
    return o, X('#c9f4ff'), .85
fz = lambda q: smooth(.0, .05, q[:, 2])
def poly_(pts, col, e=.006, zmin=.02, zmax=9., glow=0.):
    pts = catmull(np.c_[pts + pts[:1], np.zeros(len(pts) + 1)], 90)[:-1, :2]; return lambda A, N, q, P: (smooth(e, -e, poly(np.abs(q[:, 0]), q[:, 1], pts)) * (q[:, 2] > zmin) * (q[:, 2] < zmax) * (N[:, 2] > -.2), col, glow)
muz = lambda A, N, q, P: (smooth(-.010, .010, (-.062 + .030 * smooth(.30, .56, q[:, 2]) - .05 * smooth(.20, .02, q[:, 2])) - q[:, 1]) * smooth(-.02, .06, q[:, 2]), '#c3cbf0', 0.)
lips = lambda A, N, q, P: (smooth(.0075, .0030, np.abs(P[:, 1] - K.my(P) + .022 * H * smooth(.285, .225, q[:, 2])) / H) * smooth(.222, .262, q[:, 2]) * smooth(Z + .01, Z - .03, q[:, 2]) * .88, '#14173a', 0.)
nose = lambda A, N, q, P: (smooth(.0465, .0435, np.linalg.norm((np.c_[q[:, 0], q[:, 1], q[:, 2]] - V(0, -.008, Z + .004)) * V(1, 1.5, 1.1), axis=1)), INK, 0.)
bridge = lambda A, N, q, P: (smooth(.050, .012, np.abs(q[:, 0])) * smooth(.12, .24, q[:, 2]) * smooth(.0, .5, N[:, 1]) * .55, '#4450a8', 0.)
fmoon = lambda A, N, q, P: (smooth(.0035, -.0035, np.maximum(np.hypot(q[:, 0], q[:, 1] - .160) - .034, .0295 - np.hypot(q[:, 0], q[:, 1] - .176))) * (q[:, 2] > .05) * (N[:, 2] > 0), '#dff3ff', .25)
K.coat('#1b2152', '#262e6a', '#3b3f86', 'fur', .052, .95, tone=.16, gap=.30, legs='#12153a', nose=None, mouthc='#0b0c20', rough=.70, marks=[
    lambda A, N, q, P: (smooth(.105, .020, P[:, 1]) * .62, '#7f8ce0', 0.), bridge, muz, poly_([(.064, -.030), (.100, -.040), (.150, -.018), (.205, .070), (.182, -.030), (.140, -.078), (.096, -.078)], '#dfe5fb'), poly_([(.050, .098), (.084, .120), (.120, .138), (.170, .152), (.128, .154), (.084, .140)], '#dfe5fb'),
    K.m_line('#0a0c20', [(.052, .000, .300), (.040, -.016, .36), (.034, -.030, .42)], .010, head=True), fmoon, lips, nose, moons], sizef=lambda q: np.where(np.linalg.norm((q - K.hc) / H - V(0, 0, .14), axis=1) < .46, .016, np.interp(q[:, 1], [.10, .40, .80], [.022, .032, .046])))
skin0 = K._skin
def skin1(P, N): c, hm, ro, em = skin0(P, N); q = K.hp(P); a = nose(None, None, q, P)[0]; hm = hm * (1 - a); ro = lerp(ro, .30, a); return c, hm, ro, em
K._skin = skin1
# ============================================================ pose: mid-step, head low, eyes on you. Feet are planted by a small solver
def Rm(p, y, r): return rot(np.degrees(p)) * 0 + (lambda cx, sx, cy, sy, cz, sz: np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1.]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy.real]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]))(np.cos(p), np.sin(p), np.cos(y), np.sin(y), np.cos(r), np.sin(r))
def eul(R): y = np.arcsin(np.clip(-R[2, 0], -1, 1)); return [float(np.arctan2(R[2, 1], R[2, 2])), float(y), float(np.arctan2(R[1, 0], R[0, 0]))]
def turn(a, c): a, c = unit(a), unit(c); v = np.cross(a, c); s_ = np.linalg.norm(v); w = a @ c; k = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + k + k @ k * ((1 - w) / max(s_ * s_, 1e-12))
par = {q[0]: q[1] for q in b.bones}; at = {q[0]: q[2] for q in b.bones}
def world(n):  # rotation and position of a bone after the pose so far
    ch = []; 
    while n: ch.append(n); n = par[n]
    R, p = np.eye(3), None
    for m in ch[::-1]: p = at[m] if p is None else p + R @ (at[m] - at[pm]); R = Rm(*K.pose.get(m, [0, 0, 0])) @ R; pm = m
    return R, p
def plant(leg, sd, dz=0., dx=0., up=0., tip=0.):
    """Put a foot down dz ahead of its rest place; tip: heel up (radians) with the toes on the ground; up: lifted into the air."""
    m = V(1 if sd == 'R' else -1, 1, 1); J = (K.fr if leg == 'f' else K.bk); A0, B0, C0 = [q * m for q in J[:3]]; toe = V(J[3][0], .0, J[3][2] + .13) * m; F = Rm(tip, 0, 0); W = toe + F @ (C0 - toe) + V(dx, up, dz); Rp, _ = world('chest' if leg == 'f' else 'hips'); S0 = world(leg + 'a' + sd)[1]; la, lb = np.linalg.norm(B0 - A0), np.linalg.norm(C0 - B0); v = W - S0; d = min(np.linalg.norm(v), (la + lb) * .995); v = unit(v); ca = (la * la + d * d - lb * lb) / (2 * la * d); pole = Rp @ (B0 - A0); pole = unit(pole - v * (pole @ v)); E = S0 + v * la * ca + pole * la * np.sqrt(max(0, 1 - ca * ca)); Ra = turn(Rp @ (B0 - A0), E - S0); K.pose[leg + 'a' + sd] = eul(Ra); R1 = Ra @ Rp; Rb = turn(R1 @ (C0 - B0), S0 + v * d - E); K.pose[leg + 'b' + sd] = eul(Rb); K.pose[leg + 'c' + sd] = eul(F @ (Rb @ R1).T)
K.pose = dict(hips=[0, 0, 0], spine=[0, 0, 0], chest=[.04, .08, 0], neck=[.08, .20, 0], head=[.07, .40, .07])
plant('f', 'R', -.12, -.01); plant('f', 'L', .25, .03, .10, .45); plant('b', 'R', .0, .0); plant('b', 'L', .20, .03)
K.pose.update(tail0=[.05, -.16, 0], tail1=[0, -.18, 0], tail2=[0, -.16, 0], tail3=[0, -.05, 0])
if __name__ == '__main__': K.save(tris=50000)
