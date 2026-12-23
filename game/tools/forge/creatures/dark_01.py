"""DARK 1. NOCTHAEL, the wolf that carries the moon.
Power: the black moon that hangs free between his horns; its eclipse burns with a thin silver rim, mane and tail burn on as shadow with a few stars in it, Black Moon Howl.
The world answers: his shadow is awake. It has risen from the floor behind him, larger than he is, joined to his paws, with two pale eyes.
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
import hero
from eyes import alive
_ep0 = hero.eye_paint
def eye_paint(x, y, shape, **k):
    """moonlit ice: the light lies deep in the lower half, threads run to the rim, the pupil is a tall soft hole"""
    c, e = _ep0(x, y, shape, **{**k, 'spark': 0.}); return alive(c, e, x, y, iris=k['iris'], pupil=(k['slit'], k['tall']), glow=.42, fibre=.85, edge=k.get('edge', .13), aspect=1.)
hero.eye_paint = eye_paint
EYES['wolf'] = [(-1.18, -.32), (-.64, .04), (.0, .25), (.62, .37), (1.20, .47), (.94, .09), (.42, -.19), (-.20, -.32), (-.76, -.37)]
K.look('wolf', at=(.106, .034, .232), look=(.46, .04, .88), size=.082, top='#12a6cc', low='#b4fff8', tilt=6, slit=.46, tall=.48, iris=(.25, .06, .47), glow=.85, white='#0a4470', lid=.013, lash='#070816', pupil='#04060f')
h = K.h; K.freeze()
# ============================================================ colours of the added parts (painted in `hard` below)
for q in [f'm{i}' for i in range(8)] + [f't{i}' for i in range(12)] + ['ruff', 'silver', 'crest', 'cape', 'rump', 'back', 'side', 'belly', 'leg', 'horn', 'earin', 'earout', 'claw', 'earfur', 'pelt']: K.pal(q, ['#2a3270', '#8f86e0'])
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
from fairykit import pelt
NOSE_ = K.h(0, -.010, .46)
def _face(P, N):
    q = K.hp(P); ok = (q[:, 2] > .015) & (q[:, 1] < .205) & (q[:, 1] > -.26); ok &= np.abs(P[:, 1] - K.my(P) + .022 * H * smooth(.285, .225, q[:, 2])) > .0075 * smooth(.20, .26, q[:, 2])
    ok &= np.linalg.norm((q - V(0, -.008, Z + .004)) * V(1, 1.5, 1.1), axis=1) > .052
    for e in K.dec: d = P - e['o']; ok &= ~((poly(d @ e['u'] / e['z'], d @ e['v'] / e['z'], e['shape']) < .16) & (np.abs(d @ e['d']) < .09))
    return ok
_far = lambda P: smooth(.03, .26, np.linalg.norm(P - NOSE_, axis=1)); _n0 = len(K.parts)
pelt(K, K.h(0, -.27, .0), K.h(.34, .22, .56), _face, lambda P, N: unit3(P - NOSE_ + V(0, .03, .03)) + V(0, -.10, -.35) * (P[:, 1] < K.hc[1])[:, None] + V(0, .12, -.45) * (P[:, 1] >= K.hc[1])[:, None], lambda P, N: lerp(.013, .040, _far(P)), lambda P, N: lerp(.0072, .0136, _far(P)), lambda P, N: np.where((P[:, 1] < K.my(P)) & (P[:, 2] > K.h(0, 0, .10)[2]), 'jaw', 'head'), lambda P, N: np.full(len(P), 'pelt'), lift=.10, width=.26, sag=.02, m=3, sway=.10, name='face pelt')
BV, BR = [], []       # every texel of a blade takes the colour of the skin at the root of that blade, so that the marks end in fur and not in a line
for (v_, f_, _s), _k, _b, _m in K.parts[_n0:]: q_ = v_.reshape(-1, 3, 3, 3); g_ = np.concatenate([lerp(q_[:, a], q_[:, a + 1], k) for a in (0, 1) for k in (.0, .35, .7)] + [q_[:, 2]], 1); BV.append(g_.reshape(-1, 3)); BR.append(np.repeat(q_[:, 0].mean(1), g_.shape[1], 0))
BV, BR = cKDTree(np.vstack(BV)), np.vstack(BR)
SR = np.random.default_rng(11); SP = []; SZ = []  # star dust on the ridge of the back only: dense on the middle line, gone a hand's width away
for i in range(64):
    C = NL if i % 2 else BL; t = SR.uniform(.15, .75) if i % 2 else SR.uniform(.05, .97); p, T, n = K.aim(C, t, min(abs(SR.normal(0, .42)), 1.1), .6); SP.append(p + n * .03); SZ.append(SR.uniform(.0035, .0080))
for i in range(46):   # and a little of it has run down over shoulder and thigh
    J_ = (K.fr, K.bk)[i % 2]; u = SR.uniform(.0, .75) ** 1.3; o_ = lerp(J_[0], J_[1], u) + V(0, .05, SR.uniform(-.09, .09)); p, n = K.hit(o_ * V(.6, 1, 1), V(1, .15, 0), .5); SP.append(p); SZ.append(SR.uniform(.0026, .0052))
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
            if nm in ('back', 'crest', 'cape', 'rump', 'side'):   # the shimmer of the night along the edge of the back
                rd = smooth(.35, .85, N[z][:, 1]) * smooth(.30, .95, T); wv = .55 + .45 * np.sin(P[z][:, 2] * 21 + 3 * P[z][:, 0]); c[z] = mix(c[z], X('#8f7ef6'), np.clip(rd * wv * .55, 0, 1)); em[z] += X('#6f5cff') * (rd * wv * .34)[:, None] + X('#9fe4ff') * (rd * smooth(.80, 1., ax_) * smooth(.6, 1., T) * .16)[:, None]
            if nm[0] == 'm' or nm in ('back', 'side', 'leg'): so = star(P[z]); c[z] = mix(c[z], V(.86, .95, 1.), so); em[z] += V(.7, .9, 1.) * (so * .8)[:, None]
        elif nm == 'pelt':
            Pz = P[z]; Rt = BR[BV.query(np.c_[np.abs(Pz[:, 0]), Pz[:, 1:]])[1]] * np.c_[np.where(Pz[:, 0] < 0, -1., 1.), np.ones((len(Pz), 2))]; Nr = grads(K.base, Rt); cs, _, _, es = K._skin(Pz, Nr); id_ = (np.sin(np.round(np.abs(Rt), 5) @ V(1291., 783., 377.)) * 43758.5453) % 1; st_ = .5 + .5 * np.cos(x1 * 11. + id_ * 6); near_ = smooth(.24, .03, np.linalg.norm(Rt - NOSE_, axis=1)); c[z] = cs * ((.62 + .50 * smooth(.0, .85, T)) * (.86 + .26 * id_) * (1 - .14 * (1 - st_)) * (1 - .30 * near_))[:, None]; em[z] = es; hm[z] = .0012 * st_; r[z] = .82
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
    o, hl = np.zeros(len(A)), np.zeros(len(A))
    for (p, n, v_, R, cc, sg), kk in zip(MO, (.25, .55, .85, 1.1, .75, .45)): u = unit(np.cross(V(0, 1, 0), v_)); w = np.cross(v_, u); d = A - p; a, b_ = d @ u * -sg, d @ w; r = np.hypot(a, b_); lit = 0. * r if cc > 5 else smooth(-.0018, .0018, a - cc * np.sqrt(np.maximum(R * R - b_ * b_, 0))) * smooth(.0010, -.0010, r - R); o = np.maximum(o, np.maximum(lit, smooth(.0052, .0022, np.abs(r - R)) * .9) * (np.abs(d @ n) < .075)); hl = np.maximum(hl, kk * np.exp(-np.maximum(r - R, 0) / .016) * (np.abs(d @ n) < .075))
    return np.maximum(o, np.clip(hl, 0, 1) * .34), X('#c9f4ff'), .95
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
def skin1(P, N):
    c, hm, ro, em = skin0(P, N); q = K.hp(P); a = nose(None, None, q, P)[0]; gr_ = noise3(P, 260., 2) - .5; gr2 = noise3(P + 7, 90., 2) - .5; hm = hm * (1 - a) + a * (.0016 * gr_ + .0012 * gr2); ro = lerp(ro, .74, a); c = c * (1 + a * (.9 * gr_ + .5 * gr2))[:, None]
    near_ = smooth(.24, .03, np.linalg.norm(P - NOSE_, axis=1)) * (1 - a); c = c * (1 - .30 * near_)[:, None]; hd_ = smooth(.60, .45, np.linalg.norm(q, axis=1)); ne = noise3(P * V(1, 1.4, 1) + 5, 5.5, 4) - .5; ne = np.clip(2.6 * ne, 0, 1) * (1 - hd_) * smooth(.10, .30, P[:, 1]); c = mix(c, X('#4a3fc0'), ne * .42); em = em + X('#4a3ce0') * (ne * .05)[:, None]; so = star(P) * (1 - hd_); c = mix(c, V(.86, .95, 1.), so); em = em + V(.7, .9, 1.) * (so * .8)[:, None]; return c, hm, ro, em
K._skin = skin1
# ============================================================ the power: the black moon, its eclipse, the smoke, the pack
img_ = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); rgba_ = lambda c, a: Image.fromarray(np.dstack([np.asarray(img_(c)), (a.clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA')
MC = K.hc + V(0, .615, -.262) * H; MR = .262; AX = unit(V(0, .16, 1)); UP = unit(V(0, 1, 0) - AX * AX[1]); b.bone('orb', 'head', MC)
def blackmoon(bn, bi, one, S):
    n_, m = 32, 56; a, q = np.linspace(-np.pi / 2, np.pi / 2, n_), np.linspace(0, 2 * np.pi, m + 1); d = np.stack([np.outer(np.cos(a), np.sin(q)), np.outer(np.sin(a), np.ones(m + 1)), np.outer(np.cos(a), np.cos(q))], 2).reshape(-1, 3); uv = np.stack([np.tile(np.linspace(0, 1, m + 1), n_), np.repeat(np.linspace(0, 1, n_), m + 1)], 1); f = np.array([z for i in range(n_ - 1) for j in range(m) for z in ([i * (m + 1) + j, i * (m + 1) + j + 1, (i + 1) * (m + 1) + j], [i * (m + 1) + j + 1, (i + 1) * (m + 1) + j + 1, (i + 1) * (m + 1) + j])]); f = f[np.linalg.norm(np.cross(d[f[:, 1]] - d[f[:, 0]], d[f[:, 2]] - d[f[:, 0]]), axis=1) > 1e-8]; a0 = d[f[800]]; f = f if np.cross(a0[1] - a0[0], a0[2] - a0[0]) @ a0.mean(0) > 0 else f[:, ::-1]
    Z = 512; gy, gx = np.mgrid[0:Z, 0:Z]; A, Q = ((gy + .5) / Z - .5) * np.pi, (gx + .5) / Z * 2 * np.pi; D = np.stack([np.cos(A) * np.sin(Q), np.sin(A), np.cos(A) * np.cos(Q)], -1).reshape(-1, 3); mar = noise3(D * 1.1 + 5.3, 1.35, 4); fine = noise3(D + 9, 7., 3) - .5; c = ramp(['#030309', '#070718', '#100e30'], np.clip(.15 + 1.5 * (mar - .38), 0, 1)); r_ = np.random.default_rng(4); dent = np.zeros(len(D))
    for z in unit3(r_.normal(size=(30, 3))): x = np.linalg.norm(D - z, axis=1) / r_.uniform(.08, .26); dent = np.maximum(dent, np.exp(-(x * 1.3) ** 2) * r_.uniform(.3, .8))
    c = mix(c, X('#020208'), dent * .55) * (1 + .5 * fine)[:, None]; k = D @ AX; rim = smooth(.42, .06, k) * smooth(-.35, .0, k); c = mix(c, X('#7f8cf0'), rim * .5); e = c * .35 + X('#6a78ff') * (rim ** 2 * .55)[:, None] + X('#e8f8ff') * (smooth(.16, .03, np.abs(k - .02)) * .95)[:, None]; g = lambda z: img_(z.reshape(Z, Z, 3)); return dict(name='blackmoon', v=d * MR + MC, n=d, uv=uv, f=f, w=one(len(d), 'orb'), color=g(c), emit=g(e), rough=1.)
def corona(bn, bi, one, S):
    """the burning edge of the eclipse: fine silver rays and slow streamers, brightest at one point, all behind the black moon"""
    q = np.linspace(-1, 1, 9); W_ = .475; rx = np.cross(UP, AX); v = np.array([MC - AX * .035 * (x * x + y * y) + rx * x * W_ + UP * y * W_ for y in q for x in q]); uv = np.array([((x + 1) / 2, (y + 1) / 2) for y in q for x in q]); f = np.array([z for i in range(8) for k in range(8) for z in ([i * 9 + k, i * 9 + k + 1, (i + 1) * 9 + k], [i * 9 + k + 1, (i + 1) * 9 + k + 1, (i + 1) * 9 + k])]); a0 = v[f[0]]; f = f if np.cross(a0[1] - a0[0], a0[2] - a0[0]) @ AX > 0 else f[:, ::-1]
    Z = 768; gy, gx = np.mgrid[0:Z, 0:Z]; x, y = (gx + .5) / Z * 2 - 1, (gy + .5) / Z * 2 - 1; r, A = np.hypot(x, y) * W_ / MR, np.arctan2(y, x); ns = lambda k, rs, o, h=0.: noise3(np.stack([np.cos(A) * k, np.sin(A) * k, r * rs + h], -1).reshape(-1, 3), 1., o).reshape(Z, Z) - .5; lo, hi = ns(1.7, .55, 3), ns(9., .8, 3, 4.); st = np.clip(1. + 1.5 * lo + 1.1 * hi, .1, 2.2); g = np.exp(-np.maximum(r - .98, 0) / (.17 * st)) ; thin = np.exp(-np.maximum(r - .99, 0) / .035); edge = smooth(1.80, 1.45, r); a = np.clip((g * .95 + thin) * edge, 0, 1) * (r > .90); c = ramp(['#2a2396', '#5a5ae8', '#8fc8ff', '#f4fdff'], np.clip(g * .85 + thin * .6, 0, 1).ravel()).reshape(Z, Z, 3); return dict(name='corona', v=v, n=np.tile(AX, (len(v), 1)), uv=uv, f=f, w=one(len(v), 'orb'), color=rgba_(c, a), emit=img_(c * np.clip(.35 + .75 * g, 0, 1)[..., None]), rough=1., double=True, blend=True, groups=[(0, len(f))])
SM = []; NC = 4
def flame(p, d, n, L_, w, bone, turn=.6, seed=0., mirror=True, tilt=0., m=18):
    """one tongue of living shadow, like ink or a cold flame: dark in the middle, violet along the edge, thin at the end. Two sheets cross in it, so that it has a body"""
    d = unit(V(*d)); n = unit(V(*n) - d * (V(*n) @ d)); s_ = np.cross(n, d); t = np.linspace(0, 1, m); an = turn * t ** 1.6 + .30 * np.sin(t * 5.2 + seed) * t; T = d * np.cos(an)[:, None] + s_ * np.sin(an)[:, None]; C = V(*p) + np.r_[np.zeros((1, 3)), np.cumsum(T[:-1], 0)] * L_ / (m - 1) + n * (.07 * L_ * np.sin(4. * t + seed * 1.7) * t)[:, None]; w_ = w * np.interp(t, [0, .22, .55, .82, 1], [.62, 1., .84, .46, .10])
    for q, k in ((tilt, 1.), (tilt + 1.25, .62)):
        S_ = np.cross(n, T) * np.cos(q) + n * np.sin(q); M_ = np.cross(T, S_); W_ = w_ * k; v = np.stack([C - S_ * W_[:, None], C + M_ * (W_ * .22)[:, None], C + S_ * W_[:, None]], 1).reshape(-1, 3); nn = unit3(np.stack([M_ - S_ * .5, M_, M_ + S_ * .5], 1).reshape(-1, 3)); j = len(SM) % NC; uv = np.stack([np.tile((j + np.array([.02, .5, .98])) / NC, m), np.repeat(t * .996 + .002, 3)], 1); f = np.array([z for r in range(m - 1) for i in range(2) for a in [r * 3 + i] for z in ([a, a + 1, a + 3], [a + 1, a + 4, a + 3])]); SM.append((v, nn, uv, f, bone, mirror))
R1 = np.random.default_rng(23)
for i, (t, a_) in enumerate(((.02, .0), (.12, .45), (.22, .0), (.30, .50), (.40, .30), (.50, .0), (.58, .40), (.68, .25), (.78, .0), (.88, .45), (.96, .10))):  # the back: it rises like a low fire and streams away over the croup, all one way
    bn = 'chest' if t < .30 else 'spine' if t < .62 else 'hips'; p, T, n = K.aim(BL, t, a_, .5); flame(p + n * .012, T * 1. + n * (.50 + .12 * np.sin(i * 1.7)) + V(0, .12, 0), np.cross(T, n) + n * .35 * np.sin(i * 2.3), .78 + .16 * np.sin(i * 2.1), .100 + .018 * np.sin(i * 1.3), bn, (-.55 if a_ < .5 else -.40) + .20 * np.sin(i * 1.9), i * .8 + a_, a_ > .05, .25 * np.sin(i * 2.7))
for i, (y, z, a_, L_) in enumerate(((1.24, .30, .30, .62), (1.22, .27, .60, .70), (1.18, .24, .90, .70), (1.24, .20, .15, .58))):  # the mane: from behind the ruff over the shoulder, never over the face
    p, n = K.hit(V(0, y - .10, z), V(np.sin(a_), np.cos(a_), -.10), .6); flame(p + n * .02, V(np.sin(a_) * .55, .30 * np.cos(a_), -1.), n + V(0, .3, 0), L_, .085, 'chest', .35 * (-1) ** i, 2. + i * 1.9, True, .3 * np.sin(i * 2.))
for i, u in enumerate((34, 46, 58, 70, 80, 88, 94)):  # the tail burns on beyond its own end
    bn = f'tail{min(4, int(u / 99 * (len(K.tail) - 1)))}'; T = unit(TL[min(u + 4, 99)] - TL[u - 4]); a_ = i * 2.4; o = unit(np.cross(T, V(1, 0, 0))); q = V(1, 0, 0) * np.sin(a_) + o * np.cos(a_); flame(TL[u] + q * .035, T + q * .38 + V(0, .12, 0), np.cross(T, q), .46 + .10 * np.sin(i * 2.) + .12 * (u > 85), .074, bn, .45 * (-1) ** i, i * 1.6, False, .2)
for J, bn in ((K.fr, 'fcR'), (K.bk, 'bcR')):  # the paws: every step leaves a little night behind, low over the ground, close to the foot
    for i, (dx, dy, L_, w_) in enumerate(((.052, .115, .34, .040), (-.030, .060, .40, .044), (.050, .040, .36, .046), (.0, .185, .27, .032))): flame(J[2] + V(dx, dy - J[2][1] + .02, -.035), V(.24 * np.sign(dx + 1e-3), .10 + .22 * (i % 2), -1), V(.4, .9, 0) if i % 2 else V(1, .3, 0), L_, w_, bn, (.45, -.35, .30, -.5)[i], i * 2.3 + J[2][2], True, .3 * (-1) ** i)
def night(bn, bi, one, S):
    pr = lambda q: q[:-1] + 'L' if q[-1] == 'R' and q[:-1] + 'L' in bi else q; v, n, uv, f, w, gr, o = [], [], [], [], [], [], 0
    for a, b_, c_, d, q, m in SM:
        for k in range(2 if m else 1): e_ = V(-1, 1, 1) if k else 1.; gr.append((sum(len(z) for z in f), sum(len(z) for z in f) + len(d))); v.append(a * e_); n.append(b_ * e_); uv.append(c_); f.append((d[:, ::-1] if k else d) + o); w.append(one(len(a), pr(q) if k else q) if isinstance(q, str) else (lambda g: one(len(a), q[0]) * (1 - g) + one(len(a), q[1]) * g)(smooth(q[2], q[3], c_[:, 1])[:, None].astype(np.float32))); o += len(a)
    cw = S // 4; Wd = cw * NC; y, x = np.mgrid[0:S, 0:Wd]; j = x // cw; u = (x % cw + .5) / cw * 2 - 1; t = (y + .5) / S; N3 = lambda a, b_, h_, o_=3: noise3(np.stack([a, b_, h_], -1).reshape(-1, 3), 1., o_).reshape(S, Wd) - .5; n1 = N3(u * 1.2 + j * 7.1, t * 2.6, j * 3.3 + 0 * t); n2 = N3(u * 4.2 + j * 5.3 + 1.2 * n1, t * 1.7, j * 1.7 + 0 * t); q = np.abs(u + .55 * n1 * smooth(.05, .6, t)); lick = q + 1.4 * n2 * smooth(.12, .8, t); a = smooth(1.0, .78, lick) * smooth(.0, .12, t) * smooth(1.0, .64, t + .30 * n2) * (np.abs(u) < .97) * .92; rim = smooth(.38, .84, lick) * smooth(.04, .30, t)
    c = mix(ramp(['#03030c', '#070818', '#10123c', '#2c2a86'], np.clip(t * .8 + .7 * n2, 0, 1).ravel()).reshape(S, Wd, 3), X('#5a48d8'), rim * .72); c = mix(c, X('#b4a8ff'), smooth(.72, .95, lick) * .45 * smooth(.1, .4, t)); em = c * (.05 + .55 * rim)[..., None]; rs_ = np.random.default_rng(3)  # stars in the night
    for jj in range(NC):
        for z in range(3): x0, y0, s0 = (jj + .5 + rs_.uniform(-.26, .26)) * cw, S * rs_.uniform(.24, .84), S / 512 * rs_.uniform(1.6, 3.0); d = np.exp(-((x - x0) ** 2 + (y - y0) ** 2) / (2 * s0 ** 2)); c = mix(c, X('#eaf2ff'), d); em = mix(em, X('#d4e4ff'), d); a = np.maximum(a, d * .95)
    im = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); return dict(name='night', v=np.vstack(v), n=np.vstack(n), uv=np.vstack(uv), f=np.vstack(f), w=np.vstack(w), color=Image.fromarray(np.dstack([np.asarray(im(c)), (a * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=im(em), rough=.95, double=True, blend=True, groups=gr)
HAZ = np.radians(42.)  # the picture's side: the shadow stands so that it is seen from there
SHP = dict(root=[0, .10, 0], chest=[-.08, .02, 0], neck=[-.10, .0, 0], head=[.24, -.12, .04], jaw=[.36, 0, 0], tail0=[.12, -.16, 0], tail1=[.10, -.18, 0], tail2=[.06, -.10, 0], tail3=[.0, -.05, 0])
def shadewolf(bn, bi, one, S):
    """His Shadow Is Awake, for the picture (bone perch): it has risen from the floor behind him, larger than he is, out of dark violet night, with two pale eyes. Drawn from his own body, without horns; on the ground it is joined to his paws"""
    vw, rt = V(np.sin(HAZ), 0, np.cos(HAZ)), V(np.cos(HAZ), 0, -np.sin(HAZ)); keep = dict(K.pose); body = K.BODY; Z = 800; LO, HI = -1.65, 1.65; sc_ = 1.40; ctr = rt * 1.20 - vw * 1.0
    toes_ = [(bn_, J[3] * V(m_, 0, 1)) for J, a_ in ((K.fr, 'fc'), (K.bk, 'bc')) for bn_, m_ in ((a_ + 'R', 1), (a_ + 'L', -1))]; tw = lambda: [(lambda W, q: W[1] + W[0] @ (q - at[b_]))(world(b_), q_) for b_, q_ in toes_]; real = tw()
    K.pose = dict(SHP); shad = [ctr + rt * (q @ rt) * sc_ for q in tw()]; WD = {q: world(q) for q in bn if q in par}; P_, N_, F_, o = [], [], [], 0; RP, RN = np.vstack([d['v'] for d in body]), np.vstack([d['n'] for d in body])
    for d in body:
        R9 = np.stack([WD.get(q, (np.eye(3), np.zeros(3)))[0] for q in bn]); p9 = np.stack([WD[q][1] - WD[q][0] @ at[q] if q in WD else np.zeros(3) for q in bn]); w = d['w'] / d['w'].sum(1, keepdims=True); M9 = np.einsum('ij,jkl->ikl', w, R9); v0 = d['v'].copy(); qh = K.hp(v0); wh = w[:, [bn.index('head'), bn.index('jaw')]].sum(1) > .5; mz = smooth(.12, .22, qh[:, 2]) * (qh[:, 1] < .13) * wh; er = smooth(.17, .24, qh[:, 1]) * (qh[:, 2] < .10) * (np.abs(qh[:, 0]) < .34) * wh; qh = qh + np.c_[-.26 * mz * qh[:, 0], .42 * er * (qh[:, 1] - .19) - .10 * mz * np.clip(qh[:, 2] - .12, 0, 1), .98 * mz * np.clip(qh[:, 2] - .12, 0, 1)]; v0 = np.where(wh[:, None], K.hc + qh * H, v0); v = np.einsum('ikl,il->ik', M9, v0) + w @ p9; n = unit3(np.einsum('ikl,il->ik', M9, d['n'])); hn = cKDTree(np.vstack([E1[5:], E1[5:] * V(-1, 1, 1)])).query(d['v'])[0] < .080; f = d['f']; f = f[~hn[f].any(1)]; P_.append(v); N_.append(n); F_.append(f + o); o += len(v)
    P, N, F = np.vstack(P_), np.vstack(N_), np.vstack(F_); r_ = np.random.default_rng(1); ar = np.linalg.norm(np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]), axis=1); j = r_.choice(len(F), 2200000, p=ar / ar.sum()); u1, u2 = r_.random(len(j)), r_.random(len(j)); fl = u1 + u2 > 1; u1[fl], u2[fl] = 1 - u1[fl], 1 - u2[fl]; pick = lambda A: A[F[j, 0]] * (1 - u1 - u2)[:, None] + A[F[j, 1]] * u1[:, None] + A[F[j, 2]] * u2[:, None]; q, m = pick(P), pick(N); gx = ((q @ rt - LO) / (HI - LO) * Z).astype(int); gy = (q[:, 1] / (HI - LO) * Z).astype(int); ok = (gx >= 0) & (gx < Z) & (gy >= 0) & (gy < Z); dp = q @ vw; o_ = np.argsort(dp[ok]); im = np.zeros((Z, Z, 11)); im[gy[ok][o_], gx[ok][o_]] = np.c_[unit3(m[ok][o_]), np.ones(len(o_)), dp[ok][o_], pick(RP)[ok][o_], pick(RN)[ok][o_]]; on = im[..., 3] > 0; dz = np.where(on, im[..., 4], -9.); step = np.max([np.roll(dz, q, ax) - dz for q, ax in ((2, 0), (-2, 0), (2, 1), (-2, 1))], 0); cont = gaussian_filter(smooth(.05, .13, step) * on, 1.1); hd = on & (np.linalg.norm(im[..., 5:8] - K.hc - V(0, 0, .10), axis=-1) < .42); mk = np.zeros((Z, Z)); mk[hd] = K._skin(im[hd][:, 5:8].copy(), unit3(im[hd][:, 8:11]))[0].mean(1); mk = gaussian_filter(smooth(.10, .55, mk), 1.0)
    cov = gaussian_filter(im[..., 3], 1.6); nr = np.stack([gaussian_filter(im[..., i], 2.2) for i in range(3)], -1) / np.maximum(gaussian_filter(im[..., 3], 2.2), .02)[..., None]; fac = np.clip(np.abs(nr @ vw), 0, 1); yy, xx = np.mgrid[0:Z, 0:Z]; Y, X_ = (yy + .5) / Z * (HI - LO), (xx + .5) / Z * (HI - LO) + LO; N3 = lambda a, b_, c_, o=3: noise3(np.stack([a, b_, c_ + 0 * a], -1).reshape(-1, 3), 1., o).reshape(Z, Z); n1 = N3(X_ * 8. - Y * 3.6, Y * 2.2 + X_, 1.); n2 = N3(X_ * 17. - Y * 7., Y * 4., 5., 2); lk_ = .65 * n1 + .35 * n2; smear = cov.copy(); Rh, ph = world('head'); hc_ = ph + Rh @ (K.hc + V(0, .10, .05) * H - at['head']); calm_ = smooth(.34, .56, np.hypot(X_ - hc_ @ rt, (Y - hc_[1]) * .85))
    for k in range(1, 27): e_ = k / 27.; smear = np.maximum(smear, np.roll(np.roll(cov, int(k * 3.4), 0), int(k * 1.7), 1) * (1 - e_) ** 1.1 * smooth(.36 + .22 * e_, .50 + .22 * e_, lk_) * (.06 + .94 * calm_))  # the edge burns upwards like cold flame
    smear = gaussian_filter(smear, 1.3); body_ = smear; key_ = np.clip(nr @ unit(vw * .35 - rt * .75 + V(0, .70, 0)), 0, 1); rim = (1 - fac) ** 1.5 * cov; edge = np.exp(-((body_ - .42) / .20) ** 2); val = .12 + .42 * rim + .46 * key_ ** 2.2 * cov + .10 * (n1 - .5); c = ramp(['#04030e', '#0e0a2c', '#2a1f74', '#5443c0', '#9d8ff6'], np.clip(val, 0, 1).ravel()).reshape(Z, Z, 3); c = mix(c, X('#5b48d6'), np.clip(edge * .60 + cont * .45, 0, .85)); c = mix(c, X('#7a68e0'), mk * .62); em = c * (.18 + .55 * edge + .45 * rim + .40 * cont)[..., None]; a = smooth(.10, .70, body_) * (.97 - .08 * n2) * smooth(.16, .62, Y + .22 * (n1 - .5))  # the legs are gone before they reach the floor
    rs_ = np.random.default_rng(8); iy_, ix_ = np.nonzero((cov > .97) & (Y > .5)); st = np.zeros((Z, Z))
    for i in rs_.choice(len(iy_), 34, replace=False): s0 = rs_.uniform(.7, 1.7); y0, x0 = iy_[i], ix_[i]; w_ = slice(max(0, y0 - 9), y0 + 10), slice(max(0, x0 - 9), x0 + 10); st[w_] = np.maximum(st[w_], np.exp(-((yy[w_] - y0) ** 2 + (xx[w_] - x0) ** 2) / (2 * s0 ** 2)) * rs_.uniform(.5, 1.))
    c = mix(c, X('#dfe8ff'), st); em = mix(em, X('#c8d8ff'), st); Rh, ph = world('head')
    for sx in (1, -1):  # two pale eyes, calm and awake
        e_ = ph + Rh @ (K.h(.106 * sx, .034, .245) - at['head']); ex, ey = e_ @ rt, e_[1]
        if (Rh @ unit(V(.55 * sx, .04, .84))) @ vw > .10: up_ = Rh @ V(0, 1, 0); si = Rh @ V(sx, 0, 0); ax_ = V(si @ rt, si[1], 0)[:2]; ax_ = ax_ + V(up_ @ rt, up_[1], 0)[:2] * .16; ln = np.linalg.norm(ax_); ax_ = ax_ / ln; dx, dy = (X_ - ex) * ax_[0] + (Y - ey) * ax_[1], -(X_ - ex) * ax_[1] + (Y - ey) * ax_[0]; L_ = .046 * min(1., ln + .25); d = np.hypot(dx / L_, dy / (.0190 * np.sqrt(np.clip(1.15 - (dx / L_) ** 2, .02, 2)))); k = smooth(1.15, .75, d); h_ = np.exp(-(np.hypot(dx / 1.4, dy) / .040) ** 1.6); c = mix(c, X('#7fb4ff'), h_ * .55); em = mix(em, X('#6ea8ff') * .7, h_ * .6); ir_ = np.clip(.5 + .5 * dy / .018, 0, 1); c = mix(c, mix(X('#eef6ff'), X('#9fc4ff'), ir_), k); em = mix(em, mix(X('#dcebff'), X('#7fa8f0'), ir_) * .80, k); a = np.maximum(a, k)
    on = a > .02; xr, yr = np.nonzero(on.any(0))[0], np.nonzero(on.any(1))[0]; x0, x1, y0, y1 = [q / Z for q in (xr[0], xr[-1] + 1, yr[0], yr[-1] + 1)]; gp = [(lerp(x0, x1, p), lerp(y0, y1, q_)) for q_ in (0, .5, 1) for p in (0, .5, 1)]; vv = np.array([ctr + rt * (LO + (HI - LO) * p) * sc_ + V(0, (HI - LO) * q_ * sc_, 0) for p, q_ in gp]); f = np.array([z for i in range(2) for k in range(2) for z in ([i * 3 + k, i * 3 + k + 1, (i + 1) * 3 + k], [i * 3 + k + 1, (i + 1) * 3 + k + 1, (i + 1) * 3 + k])]); f = f if np.cross(vv[f[0, 1]] - vv[f[0, 0]], vv[f[0, 2]] - vv[f[0, 0]]) @ vw > 0 else f[:, ::-1]; print('shadow box', vv.min(0).round(2), vv.max(0).round(2)); out = [dict(name='shadewolf', v=vv, n=np.tile(vw, (9, 1)), uv=np.array(gp), f=f, w=one(9, 'perch'), color=rgba_(c, a), emit=img_(em), rough=1., double=True, blend=True, groups=[(0, len(f))])]
    # on the floor: from every paw solid wisps of shadow run back towards the paw of the shadow and taper to a point
    pr_ = [(np.array([q @ rt, -(q @ vw)]), np.array([s_ @ rt, -(s_ @ vw)])) for q, s_ in zip(real, shad)]; rw = np.random.default_rng(6); vv, nn_, uv, ff, o = [], [], [], [], 0; m_ = 22; t = np.linspace(0, 1, m_)
    for i, (p0, p1) in enumerate(pr_):
        for k, (ln_, w0, sd, st0) in enumerate(((.92, .078, .10, 0.), (.62, .050, -.26, .05), (.46, .036, .42, .10), (.34, .026, -.55, .16))):
            d_ = p1 - p0; L0 = np.linalg.norm(d_); d_ = d_ / L0; q_ = np.array([-d_[1], d_[0]]); L1 = min(L0, 1.5) * ln_ * rw.uniform(.88, 1.12); bd = sd * L1 * rw.uniform(.7, 1.2); C = p0 + np.outer(st0 * L1 + t * L1, d_) + np.outer(bd * t ** 1.6 + .035 * np.sin(t * 6.5 + i * 1.7 + k * 2.1) * t, q_); T_ = np.gradient(C, axis=0); T_ = T_ / np.linalg.norm(T_, axis=1, keepdims=True); Q_ = np.c_[-T_[:, 1], T_[:, 0]]; wd = w0 * np.interp(t, [0, .10, .32, .70, 1], [.35, .85, 1., .50, .0]) * (1 + .14 * np.sin(t * 13 + i + k))
            for a_, h_ in ((-1., .0015), (-.5, .010), (0., .014), (.5, .010), (1., .0015)): X2 = C + Q_ * (wd * a_)[:, None]; vv.append(np.outer(X2[:, 0], rt) - np.outer(X2[:, 1], vw) + np.outer(np.where(np.abs(a_) < 1, h_ * (1 - t ** 3), h_) + .0016 * k, V(0, 1, 0))); uv.append(np.c_[np.full(m_, .5 + .48 * a_), .01 + .98 * t]); nn_.append(np.tile(V(0, 1., 0), (m_, 1)))
            ff.append(np.array([z for a_ in range(4) for r in range(m_ - 1) for z in ([a_ * m_ + r, a_ * m_ + r + 1, (a_ + 1) * m_ + r], [a_ * m_ + r + 1, (a_ + 1) * m_ + r + 1, (a_ + 1) * m_ + r])]) + o); o += 5 * m_
    vv, f = np.vstack(vv), np.vstack(ff); a0 = vv[f[40]]; f = f if np.cross(a0[1] - a0[0], a0[2] - a0[0])[1] > 0 else f[:, ::-1]; Z = 256; yy, xx = np.mgrid[0:Z, 0:Z] / (Z - 1.); e_ = np.abs(xx * 2 - 1); n3_ = noise3(np.stack([xx * 5, yy * 3, 0 * xx], -1).reshape(-1, 3), 1., 3).reshape(Z, Z); rm = smooth(.62, .96, e_ + .25 * (n3_ - .5)) * smooth(1., .5, yy); c = mix(ramp(['#04030d', '#0a0722', '#150f3e'], n3_.ravel()).reshape(Z, Z, 3), X('#4a39c0'), rm * .70); out.append(dict(name='shadewisps', v=vv, n=np.vstack(nn_), uv=np.vstack(uv), f=f, w=one(len(vv), 'perch'), color=img_(c), emit=img_(c * (.08 + .50 * rm)[..., None]), rough=1., double=True, groups=[(0, len(f))]))
    K.pose = keep; return out[::-1]
b.bone('perch', 'root', V(0, 0, 0))
import struct, json
K.extra = [lambda *a: [d for d in shadewolf(*a) if d['name'] != 'shadewisps'], blackmoon, corona, night]; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); K.BODY = list(parts); ex = sum([q if isinstance(q, list) else [q] for q in (g(bn, bi, one, 512) for g in K.extra)], []); _wg(path, bones, parts + ex, quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] in ('night', 'corona', 'shadewolf'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
        if m['name'].startswith('eye'): m['pbrMetallicRoughness']['roughnessFactor'] = .85
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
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
# ============================================================ magic for the game: smoke leaves the back and the paws, the mantle ripples, his steps leave shadow
from wonder import wonder
_sm = cKDTree(np.abs(np.vstack([q[0] for q in SM])) * V(1, 0, 0) + np.vstack([q[0] for q in SM]) * V(0, 1, 1)); _st = np.concatenate([q[2][:, 1] for q in SM])
def nw_(a, b_, k=1.):
    def f(A_, N, q, P): d, i = _sm.query(A_); return k * (d < .003) * smooth(a, b_, _st[i]), '#000000', 0.
    return f
wonder(K, shed=[nw_(.4, .8)], into='smoke', flow=[nw_(.1, .9, .8)], trace='shadow', heart=(0, .96, .30), pulse=1.4, power='orb', reach=.42)
if __name__ == '__main__': K.save(tris=28500)
