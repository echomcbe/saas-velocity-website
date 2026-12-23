"""FAIRY 3. VELVALIER, the Knight of the Clover Field (velvet + chevalier).
ONE IDEA: the bands of a bumblebee are the rows of a clover field. The green rows are living clover leaves, each with its pale chevron, the gold rows are blossom, and dew lies between them.
CANNOT BE: the pollen of his breast climbs in two arcs, every grain longer than the one before, until it is a lance that floats; his great lance keeps its place at his side without a hand on it.
Power: the blossom of pollen shining in his breast, golden grains climb over his shoulders and harden into lances in neat rows, Pollen Lances and For the Field.
BUMBLEBEE: round thorax and heavier round abdomen in bands, pale tail and sting, two pairs of clear wings with the true vein net, pollen baskets on the hind legs, and the first warm shiver before he flies.
WHY FAIRY: he lives from flower to flower, and where his lance points, clover opens in two rows.
HIS RING: the crown of clover, two woven stems with blossoms and leaves, sits in the fur of his head.
SHAPE MOTIF: round lobes (body, leaves, blossoms, wing tips) against straight lines (the lances). FLOW: from the breast out along the arcs and forward with the points.
COLOUR: moss green and gold, cream to rest the eye, spring green for the light in the leaves."""
import sys, os, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit as kit_, hero as hero_
from PIL import Image
from scipy.ndimage import gaussian_filter
from eyes import alive
TAU = 2 * np.pi; D = np.radians
def bump(d, w): return np.exp(-(d / w) ** 2)
WL, WH = 1.30, .86
FORE = dict(L=WL, lead=PchipInterpolator([0, .15, .40, .65, .85, .95, 1], [0, -.022, -.040, -.030, .012, .080, .205]), trail=PchipInterpolator([0, .12, .35, .58, .76, .90, .97, 1], [.055, .130, .290, .440, .480, .420, .310, .215]))
HIND = dict(L=WH, lead=PchipInterpolator([0, .15, .40, .65, .85, .95, 1], [0, -.012, -.020, -.008, .028, .080, .150]), trail=PchipInterpolator([0, .12, .35, .58, .76, .90, .97, 1], [.045, .140, .275, .335, .318, .262, .205, .158]))
FORE['veins'] = [[(0, .05), (.3, .06), (.56, .05)], [(.56, .05), (.66, .20), (.80, .24), (.90, .08)], [(0, .45), (.2, .45), (.38, .42), (.50, .42), (.66, .44), (.80, .46), (.89, .45)], [(.38, .42), (.42, .22), (.56, .05)], [(.555, .42), (.575, .28), (.60, .12)], [(.68, .44), (.695, .33), (.70, .22)], [(0, .74), (.2, .77), (.40, .77), (.56, .77), (.72, .72), (.83, .74)], [(.30, .77), (.32, .60), (.34, .43)], [(.55, .77), (.585, .60), (.59, .43)], [(.72, .72), (.745, .60), (.75, .45)]]
HIND['veins'] = [[(0, .06), (.35, .08), (.62, .06)], [(0, .45), (.25, .42), (.50, .40), (.72, .44), (.88, .46)], [(.36, .41), (.42, .24), (.50, .07)], [(0, .75), (.25, .76), (.50, .72), (.72, .76)], [(.36, .74), (.40, .58), (.42, .41)]]
def flat2(W, t, x): return np.stack([t * W['L'], W['lead'](t) + (W['trail'](t) - W['lead'](t)) * x], -1)
for W in (FORE, HIND): W['tree'] = cKDTree(np.vstack([flat2(W, *catmull([(*q, 0) for q in l], 500)[:, :2].T) for l in W['veins']]))
class Knight(Beast):
    def _pal(s, p, t, x, P, N, wob=0.):
        c, hm, ro, em = super()._pal(p, t, x, P, N, wob)
        if p.get('chev'):  # the pale chevron every clover leaf carries: his coat of arms
            y = t + .20 * x; m = bump(y - .60, .060) * smooth(1., .82, x) + .30 * bump(y - .74, .035); c = mix(c, hexc('#e9f7b4'), np.clip(m, 0, 1) * .90); em = em + (c * (.22 * np.clip(m, 0, 1))[:, None] if np.ndim(em) else 0); fr = np.abs(((t * 11 - x * 2.6) % 1) - .5) * 2; c = c * (1 - .13 * smooth(.70, .95, fr) * smooth(.05, .2, x))[:, None]
        return c, hm, ro, em
    def _eyes(s, iris, one, S=512): q = super()._eyes(iris, one, S); q['rough'] = .85; q['v'] = q['v'] + q['n'] * .0014; return q
K = Knight('fairy_03'); b = K.b; B = b.bone
K.pal('leaf', ['#22381a', '#3f6424', '#6d9434', '#8fb545'], rim='#ffe08a', rib='#d5ec94', rimw=.07); K.pals['leaf']['chev'] = 1; K.pal('stem', ['#4a5a20', '#9aa83c', '#4a5a20']); K.pal('feel', ['#4a4a1c', '#a8862a', '#ffd76a'], glow=(.0, .20))
K.pal('lance', ['#e09a24', '#ffc94a', '#ffe99a', '#fffbe0'], rough=.35, glow=(.30, .75)); K.pal('great', ['#b9771c', '#f2ad2e', '#ffd76a', '#fff4c4'], rough=.35, glow=(.05, .60)); K.pal('claw', ['#3a3414', '#c9922a'])
# ================================================================ the body: two heavy velvet balls, the front one held high
K.S, K.L, K.H = 1.15, .5, 1.22; H = K.H; h = K.h; K.alive = .05; K.shade = (.86, .84, .66); HC = K.hc = V(0, 1.285, .400); TC = V(0, .930, .060); K.nb = V(0, 1.10, .24); K.nk = [K.nb]
B('root', None, [0, 0, 0]); B('chest', 'root', TC); B('head', 'chest', h(0, -.06, -.10)); B('jaw', 'head', h(0, -.12, .04))
b.ell('chest', TC, [.300, .315, .300], .06, rot(-20)); b.ell('chest', TC + V(0, .050, .150), [.225, .235, .170], .09); b.cap('chest', TC + V(0, .05, .05), h(0, -.03, -.06), .185, .160, .09)
AB = catmull([V(0, .830, -.120), V(0, .770, -.290), V(0, .665, -.520), V(0, .520, -.740), V(0, .420, -.900), V(0, .375, -.990)], 41); AR = PchipInterpolator([0, .12, .36, .62, .84, .95, 1], [.190, .275, .365, .335, .200, .096, .046])(np.linspace(0, 1, 41)); par = 'chest'; NA = 4
for i in range(NA): B(f'tail{i}', par, AB[int(i * 40 / NA)]); par = f'tail{i}'
tb = lambda t: f'tail{min(NA - 1, int(t * NA))}'
for i in range(40): b.cap(f'tail{min(NA - 1, int(i * NA / 40))}', AB[i], AB[i + 1], AR[i], AR[i + 1], .012 if i else .07)
LG = [[V(.175, .900, .230), V(.355, .800, .400), V(.330, .690, .590), V(.290, .720, .740)], [V(.200, .720, .080), V(.450, .640, .160), V(.475, .300, .215), V(.500, .024, .270)], [V(.200, .660, -.200), V(.500, .660, -.360), V(.560, .310, -.510), V(.610, .024, -.490)]]
for i, l in enumerate(LG):
    pr = 'chest'
    for q, p in zip('abc', l): K.pair(f'l{i}{q}', pr, p); pr = f'l{i}{q}'
    a, k_, w_, t_ = l; z = .82 if i == 0 else 1.; b.cap(f'l{i}aR', a, k_, .072 * z, .054 * z, .05); b.cap(f'l{i}bR', k_, lerp(k_, w_, .6), .052 * z, .060 * z, .02); b.cap(f'l{i}bR', lerp(k_, w_, .6), w_, .060 * z, .046 * z, .02); f1 = lerp(w_, t_, .80); b.cap(f'l{i}cR', w_, f1, .046 * z, .036 * z, .015); d_ = unit((t_ - w_) * V(1, .0, 1) + V(0, 0, .06)); b.ell(f'l{i}cR', t_ + d_ * .020 + V(0, .006, 0), V(.040, .029, .056) * z, .020, None if i == 0 else align(V(0, 1, 0)))
K.claws = []; K.nos = []; K.nz = .30
# ================================================================ the head: round and earnest, wide kind eyes, a short soft muzzle
c_, e_ = K._c, K._e
e_('head', (0, .022, -.020), (.200, .188, .168), .06); e_('head', (.074, -.040, .044), (.108, .106, .104), .07); e_('head', (0, .080, .058), (.118, .088, .090), .07)
e_('head', (0, -.078, .092), (.090, .078, .080), .07); e_('head', (0, -.082, .152), (.048, .038, .042), .045); e_('jaw', (0, -.140, .104), (.050, .032, .056), .045)
EYES['knight'] = [(-.97, -.28), (-.90, .16), (-.48, .50), (.14, .66), (.76, .58), (1.04, .12), (.84, -.46), (.30, -.82), (-.38, -.78)]
EA, EL = (.122, .006, .112), (.68, .03, .73); ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); t6 = D(5); eu, ev = eu * np.cos(t6) + ev * np.sin(t6), ev * np.cos(t6) - eu * np.sin(t6); ER_ = np.stack([eu, ev, ed], 1); ep = K.drop(b.arrays(), [h(*EA)], ed)[0]
b.ell('head', ep + ed * .036 * H, V(.090, .092, .034) * H, .050 * H, ER_, -1); b.ell('head', ep - ed * .070 * H, V(.088, .092, .066) * H, .009 * H, ER_)
K.my = lambda P: K.hc[1] + (-.112 + .010 * np.clip((K.hc[2] + .20 * K.H - P[:, 2]) / (.06 * K.H), 0, 2) ** 2) * K.H
K.look('knight', at=EA, look=EL, size=.080, top='#3f5a1c', low='#ffd45e', tilt=5, lid=0, iris=(.03, -.04, .74), lash='#1e2a10')
def clover_eye(x, y, shape, **k):
    """Brave, honest eyes: sunlight round the pupil, moss toward the rim, and the white of the eye in warm shade."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); dx, dy = x - .03, y + .04; r = np.hypot(dx, dy) / .74
    c = ramp(['#fff3cf', '#ecd9a0', '#a89a5a', '#4a4a24'], np.clip((dy + .75) / 1.3, 0, 1).ravel()).reshape(*n, 3); g = ramp(['#ffe07a', '#f7bd38', '#b9a02c', '#6f8c2c', '#38581c', '#1e3310'], np.clip((r - .30) / .70, 0, 1).ravel()).reshape(*n, 3); m = smooth(1.03, .97, r); c = mix(c, g, m); e = g * (m * .16)[..., None]
    p = smooth(1.08, .92, np.hypot(dx / .40, dy / .47) / .74); c = mix(c, hexc('#141a08'), p); e = e * (1 - p)[..., None]
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(hexc('#1e2a10'), c.shape), c, inn); e = e * inn[..., None]; up = .030 + .030 * smooth(.0, .5, y) + .030 * smooth(.45, 1.0, x) * smooth(-.15, .2, y); c, e = alive(c, e, x, y, iris=(.03, -.04, .74), pupil=(.40, .47), edge=.07); return np.dstack([c, smooth(.012, -.012, d - up)]), e
hero_.eye_paint = clover_eye
def lid(ks, off, r, d_, k):
    q = K.dec[0]; p = catmull([(*EYES['knight'][i], 0) for i in ks], 12)[:, :2]; o = ep + (q['u'] * (p[:, :1] * 1.05) + q['v'] * (p[:, 1:] + off)) * q['z'] + q['d'] * d_ * H; w = np.sin(np.pi * np.linspace(.12, .92, 12)) ** .8
    for i in range(11): b.cap('head', o[i], o[i + 1], r * H * w[i], r * H * w[i + 1], k * H)
lid((0, 1, 2, 3, 4, 5), .13, .0105, -.003, .016); K.freeze()
# ================================================================ helpers
def skin_rays(O, U, far=.32, m=110):
    """First exit from the body along many rays at once: points and normals."""
    t = np.linspace(0, far, m); f = field(K.base, (O[:, None] + U[:, None] * t[None, :, None]).reshape(-1, 3)).reshape(len(O), m); i = np.where((f > 0).any(1), np.argmax(f > 0, 1), m - 1); i = np.maximum(i, 1); r = np.arange(len(O)); a, c = f[r, i - 1], f[r, i]; tt = t[i - 1] + (t[1]) * np.clip(-a / (c - a + 1e-9), 0, 1); P = O + U * tt[:, None]; return P, grads(K.base, P)
def snug(q):
    for _ in range(2): g = grads(K.base, q); q = q - g * field(K.base, q)[:, None]
    return q, grads(K.base, q)
def ring_rows(C, rows, step, far=.45):
    """Points around a line, angle a from the top (0) to below (pi)."""
    O, U, TT, tt, aa = [], [], [], [], []
    for i, t in enumerate(rows):
        j = int(t * (len(C) - 1)); T = unit(C[min(len(C) - 1, j + 1)] - C[max(0, j - 1)]); u = unit(np.cross(T, V(1, 0, 0))); u = u if u[1] > 0 else -u; n_ = int(round(np.pi / step)); A = np.arange(n_ + 1) / n_ * np.pi if i % 2 == 0 else (np.arange(n_) + .5) / n_ * np.pi
        for a in A: O.append(C[j]); U.append(u * np.cos(a) + V(np.sin(a), 0, 0)); TT.append(T); tt.append(t); aa.append(a)
    O, U, TT, tt, aa = map(np.array, (O, U, TT, tt, aa)); P, N = skin_rays(O, U, far); return P, TT, N, tt, aa
# ================================================================ thin things: leaves are cut out sharp, wings and light are see-through
SHEETS = []; SZ = dict(leafm=1024, wingm=1024, glow=1024); BL = ('wingm', 'glow'); CAM = V(.60, .10, .79)
RECT = dict(leafa=('leafm', 0, 0, 384, 384), leafb=('leafm', 384, 0, 768, 384), leafc=('leafm', 0, 384, 384, 768), floret=('leafm', 768, 0, 896, 256), floretc=('leafm', 896, 0, 1024, 256), plume=('leafm', 384, 384, 640, 1024),
            fore=('wingm', 0, 0, 1024, 640), hind=('wingm', 0, 640, 1024, 1024), gold=('glow', 0, 0, 128, 384), goldc=('glow', 128, 0, 256, 384), cream=('glow', 256, 0, 384, 384), light=('glow', 384, 0, 640, 256), spark=('glow', 640, 0, 896, 256), dew=('glow', 896, 0, 1024, 128), field=('glow', 0, 384, 640, 1024))
def sheet(name, P, N, t, x, wt, mirror=False):
    """P, N: (m, n, 3); t, x: texture place 0..1 down and across; wt: [(bone, weight array)]."""
    mat, x0, y0, x1, y1 = RECT[name]; m, n = t.shape; i, j = [q.ravel() for q in np.meshgrid(np.arange(m - 1), np.arange(n - 1), indexing='ij')]; a = i * n + j; f = np.concatenate([np.c_[a, a + n, a + 1], np.c_[a + 1, a + n, a + n + 1]]); v = P.reshape(-1, 3); nn = unit3(N.reshape(-1, 3)); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * nn[f[:, 0]]).sum() > 0 else f[:, ::-1]; Z = SZ[mat]; pad = 1.5 / Z
    uv = np.c_[lerp(x0 / Z + pad, x1 / Z - pad, x.ravel()), lerp(y0 / Z + pad, y1 / Z - pad, t.ravel())]; W = [(q, np.broadcast_to(w, t.shape).ravel()) for q, w in wt]; SHEETS.append((mat, v, nn, uv, f, W))
    if mirror: SHEETS.append((mat, v * V(-1, 1, 1), nn * V(-1, 1, 1), uv, f[:, ::-1], [(q[:-1] + 'L' if q[-1] == 'R' else q, w) for q, w in W]))
def disc(name, c, nrm, r, wt, k=3, seg=28):
    R = align(unit(V(*nrm))); a = np.linspace(0, TAU, seg + 1); q = np.linspace(0, 1, k)[:, None]; P = c + (R[:, 0] * np.cos(a)[None, :, None] + R[:, 2] * np.sin(a)[None, :, None]) * (q * r)[..., None]; sheet(name, P, np.tile(R[:, 1], (k, seg + 1, 1)), .5 + .5 * q * np.sin(a)[None], .5 + .5 * q * np.cos(a)[None], wt)

def sprite(p, r, wt, name='spark'):
    for d in (unit(CAM), unit(np.cross(CAM, V(0, 1, 0)))): e1 = unit(np.cross(V(0, 1, 0), d)); e2 = np.cross(d, e1); t, x = np.mgrid[0:3, 0:3] / 2.; sheet(name, p + (e1 * (x[..., None] * 2 - 1) + e2 * (1 - 2 * t[..., None])) * r, np.tile(d, (3, 3, 1)), t, x, [(wt, np.ones_like(t))])
def grid(P, N, t, x, pal, bone, th=.0035, mirror=False):
    """Closed two-sided sheet from a grid of points [along, across]."""
    m, n = t.shape; P = P * 1.; P[..., 1] = np.maximum(P[..., 1], .024); o = N * (th * (1.08 - np.abs(x)))[..., None]; v = np.concatenate([(P + o).reshape(-1, 3), (P - o).reshape(-1, 3)]); i, j = [q.ravel() for q in np.meshgrid(np.arange(m - 1), np.arange(n - 1), indexing='ij')]; a = i * n + j; f = np.concatenate([np.c_[a, a + n, a + 1], np.c_[a + 1, a + n, a + n + 1]]); k = len(f) // 4; c = np.cross(v[f[k, 1]] - v[f[k, 0]], v[f[k, 2]] - v[f[k, 0]]); f = f if c @ N[i[k], j[k]] > 0 else f[:, ::-1]; f = np.concatenate([f, f[:, ::-1] + m * n])
    K.parts.append(((v, f, np.c_[np.tile(t.ravel(), 2) + 2 * K.T(pal), np.tile(np.abs(x).ravel(), 2)]), 8, bone, mirror))
PW = dict(fur=([0, .18, .42, .70, .88, 1], [.55, .95, 1., .60, .26, .02]), leaf=([0, .15, .45, .70, .88, .96, 1], [.30, .56, .95, .94, .56, .26, 0]), veil=([0, .14, .42, .70, .87, .955, 1], [.26, .50, .86, 1., .80, .46, .0]), long=([0, .12, .40, .68, .88, .96, 1], [.34, .56, .92, 1., .58, .24, .0]), round=([0, .20, .55, .80, .92, .98, 1], [.30, .62, 1., .95, .70, .36, .06]))
def petal(C, n, w, pal, bone, shape='long', cup=.28, twist=0., wave=0., ph=0., m=14, q=7, mirror=False, th=.003):
    """Curved petal along the points C (or a ready line with m points), facing n (one normal or one per point). wave: silk ripples toward the tip."""
    C = catmull([V(*p) for p in C], m) if len(C) != m else np.asarray(C); T = unit3(np.gradient(C, axis=0)); t = np.linspace(0, 1, m); n = np.asarray(n, float); n = np.tile(n, (m, 1)) if n.ndim == 1 else n; nn = unit3(n - T * (T * n).sum(1)[:, None]); sd = np.cross(T, nn); a = (twist * t)[:, None]; nn, sd = nn * np.cos(a) + sd * np.sin(a), sd * np.cos(a) - nn * np.sin(a)
    W = PchipInterpolator(*PW[shape])(t) * w; X = np.linspace(-1, 1, q); rp = wave * w * (smooth(.15, 1., t) * smooth(1.02, .85, t))[:, None] * np.sin(ph + 9 * t[:, None] + 1.3 * X[None]) * np.abs(X)[None] ** 1.5
    P = C[:, None] + sd[:, None] * (W[:, None] * X[None])[..., None] + nn[:, None] * ((cup * W)[:, None] * (X ** 2 - .35)[None] - .07 * W[:, None] * np.exp(-(X / .16) ** 2)[None] + rp)[..., None]; N = nn[:, None] - sd[:, None] * (2 * cup * X)[None, :, None]; grid(P, unit3(N), np.tile(t[:, None], (1, q)), np.tile(X, (m, 1)), pal, bone, th, mirror)

# where the window falls on the grass, flowers of glass open in the colour of their pane
for i, (a, r, s_, pal) in enumerate(((18, .92, 1., 'fa'), (52, 1.02, .72, 'fb'), (84, .95, .9, 'fc'), (128, 1.0, .7, 'fa'), (165, .96, .8, 'fb'), (212, 1.0, .75, 'fc'), (250, .98, .85, 'fa'), (296, 1.0, .95, 'fb'), (322, .92, .66, 'fc'), (345, 1.04, .78, 'fa'))):
    p = V(.06 + np.sin(D(a)) * r, 0, .34 + np.cos(D(a)) * r); o = unit(p - V(.06, 0, .34)); hh = .105 * s_ * (1 + .3 * np.sin(i * 2.1)); q = p + V(0, hh, 0) + o * .015; rope(catmull([p + V(0, .004, 0), lerp(p, q, .5) - o * .012, q], 6), np.linspace(.0050, .0036, 6), np.linspace(0, 1, 6), 'stem', 'perch', V(1, 0, 0), 5); up = unit(V(0, 1, 0) + o * .25 + CAM * .25); R = align(up)
    for j in range(6): a_ = j / 6 * TAU + i; d = R[:, 0] * np.cos(a_) + R[:, 2] * np.sin(a_); L_ = .072 * s_; petal([q - up * L_ * .1, q + d * L_ * .42 + up * L_ * .42, q + d * L_ * 1.0 + up * L_ * .62], up - d * .7, L_ * .30, pal, 'perch', 'leaf', cup=.40, m=9, q=5, th=.0014)
    K.hard2([q, q + up * .012 * s_, q + up * .024 * s_], [.006 * s_, .011 * s_, .002], 'heartl', 'perch', mirror=False, n=8, seg=8)

def rope(C, r, t, pal, bone, fw, seg=7):
    n = len(C); T = unit3(np.gradient(C, axis=0)); O = unit3(np.cross(T, np.tile(fw, (n, 1)))); X = np.cross(T, O); a = np.arange(seg) / seg * TAU; v = (C[:, None] + (O[:, None] * np.cos(a)[None, :, None] + X[:, None] * np.sin(a)[None, :, None]) * np.asarray(r).reshape(-1, 1, 1)).reshape(-1, 3); i, j = [q.ravel() for q in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; p, q, s, w = i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg; f = np.concatenate([np.c_[p, q, s], np.c_[q, w, s]]); c = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if c @ (v[f[0]].mean(0) - C[0]) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(np.asarray(t), seg) + 2 * K.T(pal), np.zeros(n * seg)]), 8, bone, bone[-1] == 'R'))
def down(q, T, L, w, bone, lift_, mirror, m=13, n=5, name='down'):
    x, C, G = q, [], []; g = grads(K.base, q[None])[0]
    for i in range(m): u = i / (m - 1); C.append(x + g * (.007 + lift_ * L * u ** 1.7)); G.append(g); x = x + unit(T - g * (T @ g)) * L / (m - 1); g = grads(K.base, x[None])[0]; x = x - g * field(K.base, x[None])[0]
    C, G = np.array(C), np.array(G); u = np.linspace(0, 1, m); sd = unit3(np.cross(np.gradient(C, axis=0), G)); wd = PchipInterpolator([0, .2, .5, .8, 1], [.55, .92, 1., .66, .10])(u) * w; X_ = np.tile(np.linspace(-1, 1, n)[None], (m, 1)); P = C[:, None] + sd[:, None] * (wd[:, None] * X_)[..., None] - G[:, None] * (.25 * wd[:, None] * X_ ** 2 * (1 - u[:, None]))[..., None]; sheet(name, P, unit3(G[:, None] + sd[:, None] * (.35 * X_)[..., None]), np.tile(u[:, None], (1, n)), X_ * .5 + .5, [(bone, np.ones_like(X_))], mirror)

rg = np.random.default_rng(5)
# ================================================================ four clear wings, long and swept, veins like threads of gold
def wing(W, name, R0, S, Cd, bone, cam):
    S = unit(S); Cd = unit(Cd - S * (Cd @ S)); Nn = np.cross(S, Cd); Nn = Nn * np.sign(Nn @ V(-1, .3, 0)); m, n = 26, 11; t = np.linspace(0, 1, m)[:, None] * np.ones(n); x = np.linspace(0, 1, n)[None] * np.ones((m, 1))
    def at(t, x): q = flat2(W, t, x); return R0 + S * q[..., :1] + Cd * q[..., 1:] + Nn * ((cam * np.sin(np.pi * np.clip(x, 0, 1)) * W['trail'](t) - .10 * t ** 2 * W['L'] + .014 * np.sin(9 * x + 5 * t) * t))[..., None]
    P = at(t, x); N = unit3(np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))); N = N * np.sign((N @ Nn).mean()); sheet(name, P, N, t, x, [(bone, np.ones_like(t))], True); u = np.linspace(0, 1, 22); rope(at(u, 0 * u + .004), .0125 - .0088 * u, u, 'feel', bone, Nn, 6)
WR = V(.165, 1.150, -.010); K.pair('wa', 'chest', WR); K.pair('wb', 'chest', WR + V(.010, -.045, -.100))
wing(FORE, 'fore', WR, V(.72, .50, -.52), V(.10, -.55, -.80), 'waR', .10); wing(HIND, 'hind', WR + V(.010, -.045, -.100), V(.80, .10, -.62), V(.0, -.75, -.55), 'wbR', .10)
# ================================================================ the field: rows of clover leaves, rows of blossom, dew between them
def leaf(p, n, d, r, bone, mir, k=0, lift=.30, m=5):
    d = unit(d - n * (d @ n)); s = np.cross(n, d); t, x = np.mgrid[0:m, 0:m] / (m - 1.); a, c = (t * 1.94 - .92) * r, (x * 2 - 1) * 1.08 * r; z = .010 + lift * (a + .92 * r) - .55 * np.hypot(a, c) ** 2 / r * .35 + .10 * np.abs(c) * (np.abs(c) / r); P = p + d * a[..., None] + s * c[..., None] + n * z[..., None]; N = unit3(np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))); N = N * np.sign((N @ n).mean() + 1e-9); sheet(('leafa', 'leafb', 'leafc')[k % 3], P, N, t, x, [(bone, np.ones_like(t))], mir)
def bloom(c, d, r, bone, mir, name='floret', rows=((16, 5), (44, 9), (74, 12), (102, 9))):
    # a clover head: rows of slender florets, each one a small lit tongue
    d = unit(d); Q_ = align(d)
    for k, (a, n_) in enumerate(rows):
        for j in range(n_):
            g = (j + .5 * (k % 2)) / n_ * TAU + rg.normal(0, .05); e = Q_[:, 0] * np.cos(g) + Q_[:, 2] * np.sin(g); f = d * np.cos(D(a)) + e * np.sin(D(a)); nn = unit(d * np.sin(D(a)) * 1.0 - e * np.cos(D(a)) + f * .15); s = np.cross(f, nn); l = r * rg.uniform(.93, 1.07); t, x = np.mgrid[0:3, 0:2] / V(2., 1.)[:, None, None]; w = r * (.20, .19, .17, .17)[k]
            P = c + f * (l * (.22 + .78 * t))[..., None] + s * (w * (x * 2 - 1))[..., None] + d * (r * .16 * t ** 2 * (a > 60))[..., None]; sheet(name, P, np.tile(unit(nn * .7 + f * .7), (3, 2, 1)), t, x, [(bone, np.ones_like(t))], mir)
TL = catmull([V(0, 1.12, .18), V(0, 1.06, .06), TC, V(0, .84, -.12), V(0, .79, -.24)], 60)
P, T, N, tt, aa = ring_rows(TL, [.34, .47, .60, .73], .27)                                    # the green saddle between the wings
for p, t_, n, t, a in zip(P, T, N, tt, aa):
    if a < 2.0: leaf(p, n, t_ + np.cross(n, t_) * rg.uniform(-.35, .35), .078 * rg.uniform(.88, 1.12), 'chest', .05 < a, int(rg.integers(3)))
rows = [.205, .270, .335, .400, .465, .640, .695, .750, .800]
P, T, N, tt, aa = ring_rows(AB, rows, .235, .55)                                              # two green rows on the abdomen
for p, t_, n, t, a in zip(P, T, N, tt, aa):
    if a < 2.75: leaf(p, n, t_ + np.cross(n, t_) * rg.uniform(-.35, .35), .088 * (1 - .30 * smooth(.6, .85, t)) * rg.uniform(.88, 1.12), tb(t), .05 < a < 3.09, int(rg.integers(3)))
for r_, L, nm, li in (([.085, .125, .165], .120, 'gold', .30), ([.525, .555, .590], .105, 'gold', .34), ([.855, .885, .915, .945], .120, 'cream', .30)):      # gold rows of blossom fur, the pale end
    P, T, N, tt, aa = ring_rows(AB, r_, .20 if nm == 'gold' else .34, .55)
    for p, t_, n, t, a in zip(P, T, N, tt, aa): down(p, t_, L, .030, tb(t), li, .05 < a < 3.09, m=7, n=3, name=nm)
P, T, N, tt, aa = ring_rows(AB, [.125, .565], .42, .55)
for p, t_, n, t, a in zip(P, T, N, tt, aa):
    if a < 2.3: bloom(p + n * .022, n - t_ * .25, .062 if t < .3 else .056, tb(t), .05 < a, 'floret' if int(a * 7) % 2 else 'floretc')
P, T, N, tt, aa = ring_rows(AB, [.30, .43, .72], .62, .55)                                    # dew
for p, t_, n, t, a in zip(P, T, N, tt, aa):
    if .1 < a < 1.7: q = p + n * .062 + t_ * .02; e1 = unit(np.cross(V(0, 1, 0), CAM)); e2 = np.cross(CAM, e1); t2, x2 = np.mgrid[0:2, 0:2] / 1.; sheet('dew', q + (e1 * (x2[..., None] * 2 - 1) + e2 * (1 - 2 * t2[..., None])) * .017, np.tile(unit(CAM), (2, 2, 1)), t2, x2, [(tb(t), np.ones_like(t2))], True)
# ================================================================ the ruff of pollen gold frames the face, the blossom of pollen shines in his breast
NL = [V(0, 1.02, .165), V(0, 1.10, .235), V(0, 1.18, .300)]
for row, (k, L, w, n_, li, nm) in enumerate(((.0, .165, .046, 11, .34, 'gold'), (.36, .165, .045, 11, .46, 'gold'), (.70, .150, .042, 11, .58, 'goldc'), (1.02, .125, .036, 10, .66, 'goldc'))):
    c = lerp(NL[0], NL[2], k); T = unit(NL[2] - NL[0])
    for i in range(n_): a = np.pi * (i + (.5 if row % 2 else 0.)) / (n_ - (0 if row % 2 else 1)) * .98; u_ = V(0, -T[2], T[1]) * np.cos(a) + V(1, 0, 0) * np.sin(a); q, n0 = K.hit(c, u_, .5); down(q, -T + V(.12 * np.sin(i * 2.3 + row), 0, 0), L * (.80 + .28 * (.5 + .5 * np.cos(a))), w, 'chest', li, bool(np.sin(a) > .06), m=9, n=4, name=nm)
SP, SN = K.hit(V(0, .945, .10), V(0, .02, 1.), .5); SP = SP + SN * .050; bloom(SP, SN + V(0, .10, 0), .118, 'chest', False, 'floret', ((10, 5), (32, 10), (56, 15), (80, 18), (104, 14))); sprite(SP + SN * .075, .30, 'chest', 'light')
# ================================================================ shoulders: great clover leaves, laid like armour
def snug(q):
    for _ in range(2): g = grads(K.base, q); q = q - g * field(K.base, q)[:, None]
    return q, grads(K.base, q)
def trefoil(p, n, d, L, bone, up=.05, sp=66):
    n = unit(n); d = unit(d - n * (d @ n)); sd = np.cross(n, d)
    for a in (-sp, sp, 0):
        f = d * np.cos(D(a)) + sd * np.sin(D(a)); l = L * (1. if a == 0 else .90); C, Q_ = [p + n * .012], [n]; q, m_ = p, n
        for u in range(4): q, m_ = [z[0] for z in snug((q + unit(f - m_ * (f @ m_)) * l * .25)[None])]; C.append(q + m_ * (.022 + .016 * (a == 0) + up * (u + 1) / 5.)); Q_.append(m_)
        petal(catmull(C, 14), catmull(Q_, 14), l * .47, 'leaf', bone, 'lobe', cup=-.16, m=14, q=9, mirror=True, th=.005)
PW['lobe'] = ([0, .12, .34, .60, .80, .93, 1], [.12, .34, .72, .98, 1., .78, .40])
P, N = skin_rays(np.array([TC + V(.02, .03, .03)]), unit3(np.array([V(1, .52, .16)])), .5); trefoil(P[0], N[0], V(.45, -1., .16), .270, 'chest'); P, N = skin_rays(np.array([TC + V(.02, .05, .05)]), unit3(np.array([V(1, 1.0, .26)])), .5); trefoil(P[0] + N[0] * .020, N[0], V(.75, -.9, .22), .175, 'chest', .10)
# ================================================================ the crown of clover: his ring
CR = h(0, .152, -.030); CA = unit(V(0, 1, -.30)); CX, CZ = V(1, 0, 0), unit(np.cross(V(1, 0, 0), CA)); CZ = CZ * np.sign(CZ[2]); RC = .160 * H; circ = lambda a, r=RC, y=0.: CR + (CX * np.sin(D(a)) + CZ * np.cos(D(a))) * r + CA * y; a = np.linspace(0, 360, 73)
for ph in (0, np.pi): rope(np.stack([circ(q, RC + .0125 * np.cos(D(q) * 9 + ph), .0125 * np.sin(D(q) * 9 + ph)) for q in a]), .0085 + 0 * a, a / 360., 'stem', 'head', CA, 6)
for a_, r, pl in ((0, .066, 'floretc'), (46, .050, 'floret'), (88, .056, 'floretc'), (132, .046, 'floret')): d = unit(circ(a_, 1.) - CR + CA * 1.10); bloom(circ(a_, RC + .006, .020), d, r, 'head', a_ > 0, pl)
for i, (a_, r) in enumerate(((22, .056), (66, .062), (110, .058), (156, .058))): d = unit(circ(a_, 1.) - CR); leaf(circ(a_, RC + .012, .006), unit(CA * .55 + d * .8 + CAM * .3), CA * .7 + d * .5, r, 'head', True, i, .1)
# ================================================================ feelers like the plume of a helmet
AN = catmull([h(.046, .150, .105), h(.088, .285, .135), h(.150, .395, .060), h(.225, .440, -.090), h(.300, .410, -.250), h(.350, .330, -.370)], 30); K.pair('ana', 'head', AN[0]); K.pair('anb', 'ana', AN[13]); u = np.linspace(0, 1, 30); rope(AN[:15], np.interp(u, [0, 1], [.0130, .0048])[:15], u[:15], 'feel', 'anaR', V(1, 0, 0), 6); rope(AN[13:], np.interp(u, [0, 1], [.0130, .0048])[13:], u[13:], 'feel', 'anbR', V(1, 0, 0), 6)
Ta = unit3(np.gradient(AN, axis=0)); up_ = V(.25, .9, .30); Sa = unit3(up_ - Ta * (Ta @ up_)[:, None]); s_ = slice(8, 30); m = 22; U_ = np.tile(np.linspace(0, 1, m)[:, None], (1, 5)); X_ = np.tile(np.linspace(-1, 1, 5)[None], (m, 1)); wd = PchipInterpolator([0, .2, .55, .85, 1], [.25, .80, 1., .75, .30])(U_[:, 0]) * .088; Na = np.cross(Ta, Sa)[s_]; P = AN[s_][:, None] + Sa[s_][:, None] * (wd[:, None] * X_)[..., None] - Ta[s_][:, None] * 0 + Na[:, None] * (.25 * wd[:, None] * np.abs(X_))[..., None]; sheet('plume', P, np.tile(Na[:, None], (1, 5, 1)), U_, X_ * .5 + .5, [('anaR', smooth(.40, .15, U_)), ('anbR', 1 - smooth(.40, .15, U_))], True)
# ================================================================ pollen baskets, sting, small claws
k_, w_ = LG[2][1], LG[2][2]; ax = unit(w_ - k_); o_ = unit(V(1, .1, -.15) - ax * (V(1, .1, -.15) @ ax)); bloom(lerp(k_, w_, .50) + o_ * .045, o_, .092, 'l2bR', True, 'floret', ((14, 5), (40, 10), (68, 13), (96, 13), (124, 9)))
LT = unit(V(0, -.16, -1.)); L0 = AB[-1] - LT * .03; K.hard2([L0, L0 + LT * .06, L0 + LT * .12, L0 + LT * .42], [.030, .040, .032, .0015], 'great', f'tail{NA - 1}', mirror=False, n=22, seg=10)
# ================================================================ his power: grains of pollen climb over his shoulders and become lances
FD = unit(V(.0, -.10, 1.)); B('lancR', 'chest', V(.55, 1.45, .0)); B('lancL', 'chest', V(-.55, 1.45, .0)); NL_ = 9
for s in (1, -1):
    for i in range(NL_):
        u = i / (NL_ - 1.); ph = D(lerp(24, 163, u ** .92)); R_ = lerp(.44, .86, smooth(0, .75, u)); p = V(s * R_ * np.sin(ph) * .98, 1.245 - R_ * np.cos(ph) * 1.0, lerp(.62, -.02, u ** .8)); L = .030 + .62 * smooth(.12, 1., u) ** 1.35; r = lerp(.017, .031, u); d = unit(lerp(unit(V(s * np.cos(ph), np.sin(ph), 0)), FD, smooth(.05, .55, u)))
        K.hard2([p - d * L * .42, p - d * L * .36, p - d * L * .16, p + d * L * .58], [r * .25, r * .80, r, .0012] if i > 1 else [r * .2, r * .8, r, r * .15], 'lance', 'lancR' if s > 0 else 'lancL', mirror=False, n=12, seg=8); sprite(p + d * L * .05, .052 + .055 * u, 'lancR' if s > 0 else 'lancL', 'light')
    for i in range(22): u = (i + .5) / 22 * .80; ph = D(lerp(24, 163, u ** .92)); R_ = lerp(.44, .86, smooth(0, .75, u)) + rg.uniform(-.09, .09); sprite(V(s * R_ * np.sin(ph), 1.245 - R_ * np.cos(ph), lerp(.62, -.02, u ** .8) + rg.uniform(-.07, .07)), (.013, .020, .015, .034)[i % 4], 'lancR' if s > 0 else 'lancL')
# the great lance keeps its place at his side
GF = unit(V(.07, .115, 1.)); G0 = V(-.585, .800, -.560); B('joust', 'chest', G0 + GF * .60); K.hard2([G0, G0 + GF * .05, G0 + GF * .12, G0 + GF * .50, G0 + GF * .60, G0 + GF * .70, G0 + GF * 1.4, G0 + GF * 2.12], [.004, .034, .022, .022, .034, .060, .034, .0015], 'great', 'joust', mirror=False, n=40, seg=12)
for k in range(5): g = (k + .5) / 5 * TAU; Qg = align(GF); e = Qg[:, 0] * np.cos(g) + Qg[:, 2] * np.sin(g); q = G0 + GF * .64; petal([q + e * .045, q + e * .10 - GF * .010, q + e * .155 - GF * .055, q + e * .185 - GF * .125], GF + e * .3, .082, 'leaf', 'joust', 'lobe', cup=.22, m=11, q=7, th=.004)
sprite(G0 + GF * 2.10, .15, 'joust', 'light')
# ================================================================ where the lance points, the field opens (picture only; in the game his steps leave blossoms)
GC = V(.02, 0, -.02); B('perch', 'root', GC); disc('field', GC + V(0, .005, 0), V(0, 1, 0), 1.08, [('perch', np.ones(1))], k=4, seg=44); RG = np.random.default_rng(11); gx = unit(GF * V(1, 0, 1)); gs = V(gx[2], 0, -gx[0])
def sprout(p, H_, r, k, kind):
    q = p + V(RG.uniform(-.02, .02), H_, RG.uniform(-.02, .02)); C = catmull([p + V(0, .002, 0), lerp(p, q, .55) + V(.012, 0, .008), q], 6); rope(C, np.linspace(.0062, .0042, 6), np.linspace(0, 1, 6), 'stem', 'perch', V(1, 0, 0), 5)
    if kind: bloom(q, V(0, 1, 0) + CAM * .25, r, 'perch', False, ('floretc', 'floret')[k % 2]); sprite(q + CAM * .05, r * 2.4, 'perch', 'light')
    else: leaf(q, unit(V(0, 1, 0) + CAM * .45), V(RG.uniform(-1, 1), 0, RG.uniform(-1, 1)), r, 'perch', False, k, .0)
for j in range(6):
    for s in (-1, 1): z = .46 + .165 * j; sprout(V(-.46, 0, 0) + gx * z + gs * s * .115 + V(0, .003, 0), .085 + .085 * smooth(5, 0, j) * .6, .062 - .0055 * j, j + (s > 0), True)
for i in range(26):
    a = i * 2.39996; r = .55 + .42 * ((i * .618) % 1); p = GC + V(r * np.sin(a), .003, r * np.cos(a)); q = p - V(-.46, 0, 0); on = abs(q @ gs) < .22 and .3 < q @ gx < 1.5
    if not on: sprout(p, RG.uniform(.05, .11), RG.uniform(.055, .080), i, i % 6 == 0)
# ================================================================ painting
def put(M, name, c, a, e): mat, x0, y0, x1, y1 = RECT[name]; M[mat][0][y0:y1, x0:x1, :3] = c; M[mat][0][y0:y1, x0:x1, 3] = a; M[mat][1][y0:y1, x0:x1] = e
def axes(name): _, x0, y0, x1, y1 = RECT[name]; t, x = np.mgrid[0:y1 - y0, 0:x1 - x0]; return (t + .5) / (y1 - y0), (x + .5) / (x1 - x0) * 2 - 1
def nz(t, x, ft, fx, seed=0., o=4): return noise3(np.c_[(x * fx).ravel(), (t * ft).ravel(), np.full(t.size, seed * 7.31)], 1., o).reshape(t.shape)
R3 = lambda cs, t: ramp(cs, np.clip(t, 0, 1).ravel()).reshape(*t.shape, 3)
def clover(X, Y, cs, seed):
    # one clover leaf: three round lobes with a notch, a fine light rim and the pale chevron
    D_ = np.full(X.shape, -1.); c = np.zeros((*X.shape, 3)); g = np.zeros(X.shape)
    for k, a in enumerate((0, 118, -118)):
        A_ = D(a); u = (Y * np.cos(A_) + X * np.sin(A_)); v = -Y * np.sin(A_) + X * np.cos(A_); L_ = .96 if k == 0 else .92; q = np.clip(u / L_, 0, 1); w = PchipInterpolator([0, .12, .35, .62, .82, .94, 1], [.03, .16, .36, .485, .47, .33, .10])(q); top = L_ * (1 - .085 * np.exp(-(v / .13) ** 2)); d = np.minimum(w - np.abs(v), np.minimum(top - u, u + .02)); on = d > D_
        y = q + .30 * np.abs(v); ch = bump(y - .66, .050) * smooth(.46, .34, np.abs(v)) + .28 * bump(y - .79, .03); vein = np.abs(((q * 10 - np.abs(v) * 3.2) % 1) - .5) * 2; z = R3(cs, .12 + .75 * q + .30 * (nz(X * .5 + .5, Y, 4, 4, seed + k) - .5)); z = z * (1 - .16 * smooth(.75, .97, vein) * smooth(.02, .10, np.abs(v)))[..., None]; z = mix(z, hexc('#eefab8'), np.clip(ch, 0, 1) * .88); z = mix(z, hexc('#dff09a'), .55 * smooth(.016, .005, np.abs(v)) * smooth(1., .7, q)); z = mix(z, hexc('#ffe9a0'), .75 * smooth(.040, .012, d)); z = z * (.62 + .38 * smooth(0, .35, q))[..., None]
        c = np.where(on[..., None], z, c); g = np.where(on, np.clip(ch, 0, 1) * .26 + .05 + .10 * smooth(.040, .012, d), g); D_ = np.maximum(D_, d)
    return c, smooth(-.004, .008, D_), c * g[..., None]
def paint():
    M = {m: (np.zeros((z, z, 4)), np.zeros((z, z, 3))) for m, z in SZ.items()}
    for name, cs, sd in (('leafa', ['#24401a', '#4a7a28', '#7fae3a'], 3), ('leafb', ['#2e4a1a', '#648c30', '#a4c650'], 9), ('leafc', ['#1e3a1e', '#3c6c30', '#6c9e44'], 17)):
        t, x = axes(name); c, a, e = clover(x * 1.08, t * 1.94 - .92, cs, sd); put(M, name, c, a, e)
    for name, cs in (('floret', ['#b9701c', '#f2ad2e', '#ffd45e', '#fff0b4']), ('floretc', ['#d9a24a', '#ffe0a0', '#fff4d8', '#fffdf2'])):
        t, x = axes(name); w = PchipInterpolator([0, .3, .65, .88, 1], [.40, .62, .95, .78, .10])(t); d = w - np.abs(x); c = R3(cs, t) * (1 - .22 * smooth(.35, .0, d))[..., None]; c = mix(c, hexc(cs[-1]), .5 * smooth(.18, .04, np.abs(x)) * t); put(M, name, c, smooth(-.02, .06, d), c * (.10 + .34 * t ** 1.5)[..., None])
    t, x = axes('plume'); ax = np.abs(x); br = np.abs(((t * 30 - ax * 5.5) % 1) - .5) * 2; al = np.maximum(smooth(.06, .03, ax), smooth(1., .92, ax) * smooth(.98, .86, br * smooth(.12, .5, ax) + .0) * 1.); al = np.where((br > .80) & (ax > .45 + .25 * nz(t, x, 20, 2, 5)), 0, al); c = R3(['#7a5a1c', '#c9922a', '#f7c84a', '#ffeeb0'], .15 + .55 * ax + .35 * t); put(M, 'plume', c, al, c * (.10 + .20 * ax)[..., None])
    for name, W in (('fore', FORE), ('hind', HIND)):
        t, x = axes(name); x = x * .5 + .5; q = flat2(W, t.ravel(), x.ravel()); d, _ = W['tree'].query(q, workers=-1); d = d.reshape(t.shape); wd = (W['trail'](t.ravel()) - W['lead'](t.ravel())).reshape(t.shape); ed_ = np.minimum(np.minimum(x, 1 - x) * wd, (1 - t) * W['L'] * .8); irr = nz(t, x * .5, 3., 2.4, 7, 2) + .45 * t; c = R3(['#ffe9a8', '#eaf5c4', '#cdeed4', '#bfe8e4', '#dff0c0', '#fff0b8'], np.clip((irr - .25) * .95, 0, 1)); c = mix(c, hexc('#ffcf5a'), .70 * smooth(.32, .0, t)); v = smooth(.0085, .0040, d / (1.30 - .55 * t)); r = smooth(.016, .007, ed_); cell = smooth(0, .05, d)
        k = np.maximum(v, r); cc = mix(c * (.80 + .25 * cell)[..., None], hexc('#c9922a'), k); put(M, name, cc, np.clip(.30 + .16 * (1 - cell) + .22 * smooth(.35, .0, t) + .75 * k, 0, 1), cc * (.20 + .28 * k)[..., None])
    t, x = axes('gold'); ax = np.abs(x); sl = nz(t, x, 2.2, 6.5, 41, 3); al = np.clip(smooth(1., .35, ax) * smooth(.0, .25, t) * smooth(1., .70, t) * (.86 + .6 * (sl - .5) * smooth(.3, .8, t) * 2), 0, 1)
    for name, cs, g in (('gold', ['#a8641a', '#e09a24', '#f7bd38', '#ffdf86'], .14), ('goldc', ['#d98c22', '#f7bd38', '#ffdc80', '#fff3cc'], .18), ('cream', ['#e2b870', '#f9e2b0', '#fff4d8', '#fffcf0'], .12)): c = R3(cs, t) * (.90 + .20 * sl)[..., None]; put(M, name, c, al, c * g)
    t, x = axes('light'); r = np.hypot(x, t * 2 - 1); g = np.clip(np.exp(-(r / .30) ** 2) * .55 + np.exp(-(r / .55) ** 2) * .22, 0, 1) * smooth(1., .75, r); c = mix(np.broadcast_to(hexc('#ffc94a'), (*r.shape, 3)), hexc('#fff6d0'), smooth(.4, .0, r)); put(M, 'light', c, g, c * g[..., None] * 1.3)
    t, x = axes('spark'); y = t * 2 - 1; r = np.hypot(x, y); ray = np.exp(-(np.minimum(np.abs(x), np.abs(y)) / .035) ** 2) * smooth(1., .1, r) ** 2; x2, y2 = (x + y) * .7071, (x - y) * .7071; ray = np.maximum(ray, .6 * np.exp(-(np.minimum(np.abs(x2), np.abs(y2)) / .03) ** 2) * smooth(.6, .05, r) ** 2); g = np.clip(ray + np.exp(-(r / .16) ** 2), 0, 1); c = mix(np.broadcast_to(hexc('#ffd05a'), (*r.shape, 3)), hexc('#fffbe6'), smooth(.35, .05, r)); put(M, 'spark', c, g, c * g[..., None] * 1.4)
    t, x = axes('dew'); y = 1 - t * 2; r = np.hypot(x, y); c = R3(['#6fae5a', '#bfe89a', '#f4fff0'], .5 - .5 * y); hl = smooth(.24, .10, np.hypot(x + .30, y - .34)); c = mix(c, V(1, 1, 1), hl); a = smooth(.92, .80, r) * np.clip(.45 + .45 * smooth(.4, .9, r) + hl, 0, 1); put(M, 'dew', c, a, c * (.15 + .6 * hl)[..., None])
    # the field below him: clover seen from above, brightest at his feet, gone at the edge
    t, x = axes('field'); y = 1 - t * 2; r = np.hypot(x, y); c = R3(['#2a4a1a', '#4c7a2a', '#86b040'], nz(t, x * .5, 7, 7, 3) * 1.2 - .1); g = np.zeros(r.shape); RN = np.random.default_rng(4)
    for i in range(120):
        px, py = RN.uniform(-.95, .95, 2); s_ = RN.uniform(.115, .175); m_ = (np.abs(x - px) < s_) & (np.abs(y - py) < s_); a_ = RN.uniform(0, TAU); dx, dy = (x[m_] - px) / s_, (y[m_] - py) / s_; X, Y = dx * np.cos(a_) + dy * np.sin(a_), -dx * np.sin(a_) + dy * np.cos(a_)
        if len(X): cc, aa_, ee = clover(X[None] * 1.05, Y[None] * 1.05, (['#24401a', '#4a7a28', '#7fae3a'], ['#2e4a1a', '#648c30', '#a4c650'], ['#1e3a1e', '#3c6c30', '#6c9e44'])[i % 3], i); c[m_] = mix(c[m_], cc[0] * RN.uniform(.75, 1.1), aa_[0])
    c = mix(c, hexc('#ffd45e'), .42 * np.exp(-(r / .55) ** 2)); ha = smooth(1., .52, r + .16 * (nz(t, x * .5, 5, 5, 21) - .5)); put(M, 'field', c, ha * .92, c * (.10 + .55 * np.exp(-(r / .50) ** 2))[..., None])
    U8 = lambda a: (srgb(np.clip(a, 0, 1)) * 255 + .5).astype(np.uint8); return {m: (Image.fromarray(np.dstack([U8(q[0][..., :3]), (np.clip(q[0][..., 3], 0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'), Image.fromarray(U8(q[1]))) for m, q in M.items()}
def extra(bn, bi, one, S=512):
    im = paint(); out = []
    for mat in ('leafm', 'wingm', 'glow'):
        z = [q for q in SHEETS if q[0] == mat]; z = z if mat != 'veil' else z; o, f = 0, []; W = []
        for _, v, nn, uv, g, wt in z:
            f.append(g + o); o += len(v); w = np.zeros((len(v), len(bn)), np.float32)
            for q, k in wt: w[:, bi[q]] += k
            W.append(w / np.maximum(w.sum(1, keepdims=True), 1e-6))
        out.append(dict(name=mat, v=np.vstack([q[1] for q in z]), n=np.vstack([q[2] for q in z]), uv=np.vstack([q[3] for q in z]), f=np.vstack(f), w=np.vstack(W), color=im[mat][0], emit=im[mat][1], rough=.25 if mat == 'wingm' else .7, double=True, blend=mat in BL))
    return out
K.extra = [extra]; _wg = kit_.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; ex = extra(bn, bi, None); print('sheets', sum(len(q['f']) for q in ex), 'tris'); _wg(path, bones, parts + ex, quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] in BL: m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit_.write_glb = write_glb
# ================================================================ the coat
al_ = cKDTree(AB)
def tee(A, P): d, j = al_.query(A, workers=-1); return d, j / 40. + .030 * (noise3(P * V(1, 1, .35), 34., 2) - .5)
def m_gold(A, N, q, P): d, t = tee(A, P); on = smooth(.0, -.04, A[:, 2] + .06) * (d < .42); return np.maximum(smooth(.03, .06, t) * smooth(.185, .165, t), smooth(.495, .515, t) * smooth(.625, .605, t)) * on, '#d9972a', .02
def m_tail(A, N, q, P): d, t = tee(A, P); return smooth(.82, .845, t) * (A[:, 2] < -.3) * (d < .30), '#fbe6b8', .02
def m_collar(A, N, q, P): y = (A - V(0, 1.02, .165)) @ unit(V(0, .16, .135)); return smooth(-.05, .02, y + .02 * (noise3(P, 24., 2) - .5)) * (np.linalg.norm(q, axis=1) > .19) * (A[:, 2] > -.02) * smooth(.42, .38, np.abs(A[:, 0])), '#e9a82e', .04
def m_belly(A, N, q, P): d, t = tee(A, P); return smooth(-.62, -.88, N[:, 1]) * (A[:, 1] < .75) * (d < .42) * (A[:, 2] < -.05), '#c9a04a', 0.
def m_sun(A, N, q, P): d = SP + SN * .10 - P; r = np.linalg.norm(d, axis=1); return smooth(.42, .05, r) * np.clip((N * d).sum(1) / r + .30, 0, 1) * .85, '#ffd45e', .40      # the light of the source on breast, chin and arms
LS = [cKDTree(np.vstack([lerp(l[k], l[k + 1], np.linspace(0, 1, 40)[:, None]) for k in range(3)])) for l in LG]
def m_legs(A, N, q, P):
    m = np.zeros(len(A))
    for k, T_ in enumerate(LS): d, j = T_.query(A, workers=-1); m = np.maximum(m, smooth(.100, .085, d) * smooth(14, 26, j + 10 * (noise3(P, 30., 2) - .5)))
    return m, '#4a4a1e', 0.
def m_boots(A, N, q, P):
    m = np.zeros(len(A))
    for k, T_ in enumerate(LS): d, j = T_.query(A, workers=-1); m = np.maximum(m, smooth(.100, .085, d) * smooth(70, 88, j + 8 * (noise3(P, 30., 2) - .5)))
    return m, '#e9a82e', .04
def m_hood(A, N, q, P): return smooth(.36, .32, np.linalg.norm(q, axis=1)) * smooth(-.24, -.20, q[:, 1]), '#5d7f2a', 0.
FACE = PchipInterpolator([-.24, -.18, -.13, -.09, -.04, .01, .05, .09, .13], [.02, .070, .098, .100, .076, .046, .034, .022, .0])
def m_face(A, N, q, P): x, y = np.abs(q[:, 0]), q[:, 1]; w = .010 * (noise3(P * V(1, .5, 1), 80., 2) - .5); ok = (y > -.24) * (y < .13) * (np.linalg.norm(q, axis=1) < .36); return smooth(-.020, .018, FACE(np.clip(y, -.24, .13)) - x + w) * smooth(.03, .07, q[:, 2]) * ok, '#fff0cc', .08
def m_cheek(A, N, q, P): d = np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.128, -.078, .085)) / V(.060, .046, .070), axis=1); return smooth(1.1, .3, d) * .75, '#f7bd38', .06
LIP = [tuple((K.hit(h(0, np.interp(a, [0, 25, 50, 75], [-.113, -.112, -.102, -.086]), .10), V(np.sin(D(a)), 0, np.cos(D(a))), .4)[0] - K.hc) / H) for a in range(1, 58, 6)]; LTr = cKDTree(catmull(LIP, 200))
def m_lip(A, N, q, P): d, j = LTr.query(np.c_[np.abs(q[:, 0]), q[:, 1:]], workers=-1); return .75 * np.exp(-(d / .0046) ** 2) * (1 - .4 * j / 199.) * smooth(199, 150, j), '#7a4a1c', 0.
eq = lambda x, y: tuple((ep + (K.dec[0]['u'] * x + K.dec[0]['v'] * y) * K.dec[0]['z'] - K.hc) / H)
K.coat('#4d7026', '#45681f', '#7f9a3a', 'fur', .026, .6, tone=.10, gap=.10, nose=None, mouthc='#a8642a', marks=[m_belly, m_gold, m_tail, m_legs, m_boots, m_collar, m_hood, m_face, m_cheek, m_lip, K.m_line('#d5ec94', [eq(-.80, .52), eq(-.30, .92), eq(.3, 1.06), eq(.9, .96), eq(1.4, .66)], .011, .15, head=True), m_sun])
# ================================================================ pose: he stands square before his field, one hand calls the great lance, the other gives the sign
def euler(R): return [float(np.arctan2(R[2, 1], R[2, 2])), float(-np.arcsin(np.clip(R[2, 0], -1, 1))), float(np.arctan2(R[1, 0], R[0, 0]))]
def turn(a, c): a, c = unit(a), unit(c); v = np.cross(a, c); s_, k = np.linalg.norm(v), a @ c; X = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + X + X @ X * ((1 - k) / (s_ * s_ + 1e-12))
def aimleg(n, J, dirs, side='R'):
    G = np.eye(3); J = [j * (V(1, 1, 1) if side == 'R' else V(-1, 1, 1)) for j in J]
    for k, d in enumerate(dirs): R = turn(G @ (J[k + 1] - J[k]), V(*d)); K.pose[f'{n}{"abc"[k]}{side}'] = euler(R); G = R @ G
K.pose = dict(head=[D(-5), .16, .05], anaR=[0, .05, -.03], anaL=[.04, 0, .05], anbR=[-.08, .08, 0], anbL=[.06, .05, 0], waL=[0, 0, D(-3)], tail1=[D(2), -.03, 0], tail2=[D(1), -.03, 0], l1aL=[0, D(5), 0])
aimleg('l0', LG[0], [(.62, -.50, .60), (.10, -.10, 1.), (.0, .30, .95)]); aimleg('l0', LG[0], [(-.78, -.30, .55), (-.45, .60, .66), (-.10, .80, .55)], 'L')
from wonder import wonder
wonder(K, trace='blossoms', power=tuple(SP + SN * .06), reach=.24)
K.save(tris=40000)
