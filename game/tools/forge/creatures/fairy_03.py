"""FAIRY 3. VELVALIER, the Knight of the Clover Field (velvet + chevalier).
ONE IDEA: velvet bands of a bumblebee worn like a tabard: moss green, gold and cream, each green band hemmed with a garland of living clover, each leaf with its pale chevron; clover leaves are his shoulder plates and his visor.
CANNOT BE: the pollen of his breast climbs in two arcs, every grain longer than the one before, until it is a lance that floats, a whole row of them waiting for his sign.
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
from fairykit import pelt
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
K.pal('lance', ['#e09a24', '#ffc94a', '#ffe99a', '#fffbe0'], rough=.35, glow=(.30, .75)); K.pal('great', ['#b9771c', '#f2ad2e', '#ffd76a', '#fff4c4'], rough=.35, glow=(.05, .60)); K.pal('claw', ['#3a3414', '#c9922a']); [K.pal(q_, c_p, glow=(.02, .07)) for q_, c_p in (('fd', ['#2a4216', '#3f6420', '#6f9236']), ('fg', ['#3f6420', '#6f9234', '#b4c85e']), ('fa', ['#a8641a', '#df9826', '#ffd062']), ('fb', ['#d08a26', '#f4ba3c', '#ffe8a0']), ('fc', ['#d6b06c', '#f5deaa', '#fffaf0']))]
# ================================================================ the body: two heavy velvet balls, the front one held high
K.S, K.L, K.H = 1.15, .5, 1.22; H = K.H; h = K.h; K.alive = .05; K.shade = (.86, .84, .66); HC = K.hc = V(0, 1.262, .372); TC = V(0, .930, .060); K.nb = V(0, 1.10, .24); K.nk = [K.nb]
B('root', None, [0, 0, 0]); B('chest', 'root', TC); B('head', 'chest', h(0, -.06, -.10)); B('jaw', 'head', h(0, -.12, .04))
b.ell('chest', TC, [.300, .315, .300], .06, rot(-20)); b.ell('chest', TC + V(0, .050, .150), [.225, .235, .170], .09); b.cap('chest', TC + V(0, .05, .05), h(0, -.03, -.06), .185, .160, .09)
AB = catmull([V(0, .850, -.130), V(0, .815, -.290), V(0, .720, -.490), V(0, .590, -.670), V(0, .490, -.790), V(0, .440, -.860)], 41); AR = PchipInterpolator([0, .12, .36, .62, .84, .95, 1], [.170, .285, .405, .390, .262, .130, .048])(np.linspace(0, 1, 41)); par = 'chest'; NA = 4
for i in range(NA): B(f'tail{i}', par, AB[int(i * 40 / NA)]); par = f'tail{i}'
tb = lambda t: f'tail{min(NA - 1, int(t * NA))}'
for i in range(40): b.cap(f'tail{min(NA - 1, int(i * NA / 40))}', AB[i], AB[i + 1], AR[i], AR[i + 1], .012 if i else .07)
LG = [[V(.170, .965, .215), V(.325, .855, .380), V(.290, .835, .580), V(.275, .850, .660)], [V(.200, .735, .080), V(.455, .765, .170), V(.505, .262, .262), V(.545, .022, .335)], [V(.190, .705, -.110), V(.515, .775, -.345), V(.605, .270, -.500), V(.660, .022, -.535)]]; LN = ('b', 'l1', 'l2')      # one pair of arms, two pairs of legs
for i, l in enumerate(LG):
    pr = 'chest'
    for q, p in zip('abc', l): K.pair(f'{LN[i]}{q}', pr, p); pr = f'{LN[i]}{q}'
    a, k_, w_, t_ = l; z = .80 if i == 0 else 1.; n_ = LN[i]; b.cap(n_ + 'aR', a, lerp(a, k_, .5), .066 * z, .058 * z, .05); b.cap(n_ + 'aR', lerp(a, k_, .5), k_, .058 * z, .0290 * z, .02); b.ell(n_ + 'bR', k_, V(1, 1, 1) * .0310 * z, .010); md = lerp(k_, w_, .55); b.cap(n_ + 'bR', k_, md, .0270 * z, .0390 * z, .012); b.cap(n_ + 'bR', md, w_, .0390 * z, .0190 * z, .012); b.ell(n_ + 'cR', w_, V(1, 1, 1) * .0225 * z, .008)
    for j in range(3): b.cap(n_ + 'cR', lerp(w_, t_, .10 + .28 * j), lerp(w_, t_, .30 + .28 * j), .0150 * z, .0195 * z, .006)      # the foot of an insect: three small bells
    d_ = unit((t_ - w_) * V(1, .0, 1) + V(0, 0, .04)); b.ell(n_ + 'cR', t_ + V(0, .004, 0), V(.024, .019, .028) * z, .010)
    if i:
        for s_ in (-1, 1): sd_ = np.cross(d_, V(0, 1, 0)) * s_; K.hard2([t_ + d_ * .012 + sd_ * .010, t_ + d_ * .038 + sd_ * .024 + V(0, .012, 0), t_ + d_ * .066 + sd_ * .030 - V(0, .014, 0)], [.0105, .0080, .0012], 'claw', n_ + 'cR', n=8, seg=6)
K.claws = []; K.nos = []; K.nz = .30
# ================================================================ the head: round and earnest, wide kind eyes, a short soft muzzle
c_, e_ = K._c, K._e
e_('head', (0, .020, -.020), (.188, .176, .160), .06); e_('head', (.072, -.050, .040), (.100, .092, .094), .07); e_('head', (0, .070, .060), (.112, .086, .088), .07)
c_('head', (0, -.030, .095), (0, -.066, .172), .078, .048, .06); e_('jaw', (0, -.108, .118), (.044, .028, .054), .045); c_('head', (0, .060, .140), (0, -.040, .196), .016, .020, .04)
EYES['knight'] = [(-.80, -.28), (-.84, .22), (-.54, .68), (-.02, .90), (.50, .76), (.80, .28), (.78, -.28), (.46, -.74), (-.04, -.90), (-.54, -.72)]
EA, EL = (.158, .004, .066), (.85, .05, .52); ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); t6 = D(-8); eu, ev = eu * np.cos(t6) + ev * np.sin(t6), ev * np.cos(t6) - eu * np.sin(t6); ER_ = np.stack([eu, ev, ed], 1); ep = K.drop(b.arrays(), [h(*EA)], ed)[0]
b.ell('head', ep + ed * .032 * H, V(.092, .102, .026) * H, .040 * H, ER_, -1); b.ell('head', ep - ed * .0500 * H, V(.0860, .0960, .0545) * H, .009 * H, ER_)
K.my = lambda P: K.hc[1] + (-.098 + .010 * np.clip((K.hc[2] + .20 * K.H - P[:, 2]) / (.06 * K.H), 0, 2) ** 2) * K.H
K.look('knight', at=EA, look=EL, size=.0980, top='#22300f', low='#ffd45e', tilt=-8, lid=0, iris=(.0, .0, 1.02), lash='#141c0a')
def cells(x, y, s):
    """Honeycomb: distance to the wall of the cell (0..1) and a chance number for every cell."""
    r3 = 3 ** .5; X, Y = x / s, y / s; a = np.stack([X % 1 - .5, Y % r3 - r3 / 2]); b_ = np.stack([(X - .5) % 1 - .5, (Y - r3 / 2) % r3 - r3 / 2]); z = (a ** 2).sum(0) < (b_ ** 2).sum(0); g = np.where(z[None], a, b_); q = np.abs(g); f = np.modf(np.abs(np.sin(np.round((X - g[0]) * 2) * 12.9898 + np.round((Y - g[1]) * 2 / r3) * 78.233) * 43758.5453))[0]; return 1 - 2 * np.maximum(q[0] * .5 + q[1] * r3 / 2, q[0]), f
def clover_eye(x, y, shape, **k):
    """The eye of a bee: dark as wet earth, sunlight gathered at its foot, and a honeycomb that shimmers where the light falls."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); r = np.hypot(x / .84, y / .92); cw, cf = cells(x * (1 + .10 * r * r), y * (1 + .10 * r * r), .118)
    low = np.clip(.50 - .62 * y + .10 * x, 0, 1); c = ramp(['#0c140a', '#18240e', '#33401a', '#7a6a1e', '#d09a2c', '#ffdc7a'], low.ravel()).reshape(*n, 3); sh = np.exp(-(np.hypot(x + .30, y - .40) / .42) ** 2); c = mix(c, hexc('#8fae3e'), .55 * sh * (.45 + .8 * cf)); c = c * (.72 + .60 * cf)[..., None]; c = c * (1 - .62 * smooth(.17, .03, cw))[..., None]; c = mix(c, hexc('#ffe9a0'), .30 * smooth(.55, .95, cw) * low ** 1.5)
    e = c * (.05 + .30 * low ** 2)[..., None]; p = smooth(1.25, .70, np.hypot(x / .36, (y - .02) / .46)); c = mix(c, hexc('#070b05'), .86 * p); e = e * (1 - .9 * p)[..., None]
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(hexc('#141c0a'), c.shape), c, inn); e = e * inn[..., None]; c, e = alive(c, e, x, y, iris=(.0, .0, .98), pupil=(.36, .46), calm=1, edge=.05); return np.dstack([c, smooth(.012, -.012, d - .035)]), e
hero_.eye_paint = clover_eye
K.freeze()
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
            g = (j + .5 * (k % 2)) / n_ * TAU + rg.normal(0, .05); e = Q_[:, 0] * np.cos(g) + Q_[:, 2] * np.sin(g); f = d * np.cos(D(a)) + e * np.sin(D(a)); nn = unit(d * np.sin(D(a)) * 1.0 - e * np.cos(D(a)) + f * .15); s = np.cross(f, nn); l = r * rg.uniform(.93, 1.07); t, x = np.mgrid[0:3, 0:2] / V(2., 1.)[:, None, None]; w = r * (.20, .19, .17, .17, .15)[min(k, 4)]
            P = c + f * (l * (.22 + .78 * t))[..., None] + s * (w * (x * 2 - 1))[..., None] + d * (r * .16 * t ** 2 * (a > 60))[..., None]; sheet(name, P, np.tile(unit(nn * .7 + f * .7), (3, 2, 1)), t, x, [(bone, np.ones_like(t))], mir)
al_ = cKDTree(AB); LP = [np.vstack([lerp(l[k], l[k + 1], np.linspace(0, 1, 20)[:, None]) for k in range(3)]) for l in LG]; LQ = [cKDTree(q) for q in LP]; BC = dict(fd='#3f6420', fg='#64882c', fa='#cf8a22', fb='#eeb236', fc='#f5deaa')
def zone(P):
    """0 abdomen, 1 breast, 2 head, 3 limb; place t along the abdomen; which limb and how far down it (0..59)."""
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = (P - K.hc) / H; ld = np.array([z.query(A)[0] for z in LQ]); lj = np.array([z.query(A)[1] for z in LQ]); wh = ld.argmin(0); d = ld.min(0); j = np.choose(wh, list(lj)); da, i = al_.query(P); z = np.where((P[:, 2] < -.135) & (da < .46), 0, 1); z = np.where(np.linalg.norm(q, axis=1) < .285, 2, z); return np.where((d < .078) & (j > 6), 3, z), i / 40., wh, j
def bands(P):
    """Which velvet he wears at this place."""
    z, t, wh, j = zone(P); q = (P - K.hc) / H; x = np.abs(q[:, 0]); w = .020 * (noise3(P, 22., 2) - .5); t = t + w; o = np.full(len(P), 'fd'); names = np.array(['fc', 'fb', 'fd', 'fg', 'fc', 'fb', 'fd', 'fg', 'fc']); ab = names[np.searchsorted([.075, .215, .375, .445, .515, .625, .725, .790], t)]
    y = (P - V(0, .93, .06)) @ unit(V(0, .55, .85)); th = np.where(y > .155 + w, 'fb', np.where(y > .115 + w, 'fc', np.where(y > -.06 + w, 'fd', np.where(y > -.13 + w, 'fg', 'fb'))))
    v = 6.2 * np.maximum(x - .014, 0) + 3.4 * np.clip(q[:, 1] - .02, 0, 1) + 3.0 * np.clip(.10 - q[:, 2], 0, 1) + 10 * w; hd = np.array(['fc', 'fb', 'fg', 'fd'])[np.searchsorted([.33, .58, .98], v)]; lm = np.where(j < 13, 'fd', 'fg'); return np.where(z == 0, ab, np.where(z == 1, th, np.where(z == 2, hd, lm)))
KQ = K.dec[0]
def fur():
    HT = h(0, -.066, .200)
    def keep(P, N):
        z, t, wh, j = zone(P); q = (P - ep); x, y = q @ KQ['u'] / KQ['z'], q @ KQ['v'] / KQ['z']; eye_ = (np.hypot(x / .92, y / 1.02) < 1.) & (P[:, 0] > .05 * H); mouth = (np.abs(P[:, 1] - K.my(P)) < .010) & ((P[:, 2] - K.hc[2]) > .13 * H)
        return ~((z == 2) & (eye_ | mouth)) & ~((z == 3) & (j > 18)) & ~((z == 1) & (N[:, 1] < -.80))
    def flow(P, N):
        z, t, wh, j = zone(P); o = np.tile(V(0, -.30, -1.), (len(P), 1)); q = (P - K.hc) / H; fh = unit3(q - V(0, -.05, .22)) + V(0, -.22, 0) * smooth(.02, -.10, q[:, 1])[:, None] + V(0, .15, -.2) * smooth(.04, .12, q[:, 1])[:, None]; o = np.where((z == 2)[:, None], fh, o); lg = np.array([unit(l[1] - l[0]) for l in LG])[wh] + V(0, -.45, 0); return np.where((z == 3)[:, None], lg, o)
    ht = lambda P: np.linalg.norm(P - HT, axis=1) / H; z_ = lambda P: zone(P)[0]
    pelt(K, (0, .28, -1.0), (.62, 1.56, .72), keep, flow, lambda P, N: np.where(z_(P) == 2, lerp(.022, .056, smooth(.05, .24, ht(P))), np.where(z_(P) == 3, .050, .078)), lambda P, N: np.where(z_(P) == 2, lerp(.0125, .0235, smooth(.05, .22, ht(P))), np.where(z_(P) == 3, .025, .0370)),
         lambda P, N: [('head' if z == 2 else 'chest' if z == 1 else LN[w] + 'aR' if z == 3 else tb(t)) for z, t, w in zip(*zone(P)[:3])], lambda P, N: bands(P), lift=lambda P, N: np.where(z_(P) == 2, .15, .20), width=.205, n0=90000)
fur()
# the green bands are hemmed with a garland of living clover, now and then a blossom, dew on it
for r0, st_ in ((.222, .128), (.632, .122)):
    P, T, N, tt, aa = ring_rows(AB, [r0], st_, .6)
    for k, (p, t_, n, t, a) in enumerate(zip(P, T, N, tt, aa)):
        if a > 2.5: continue
        if k % 3 == 1: bloom(p + n * .042, n - t_ * .35, .058, tb(t), .05 < a, 'floretc' if k % 2 else 'floret')
        else: leaf(p + n * .022, n, t_ * (1 if k % 2 else .6) + np.cross(n, t_) * rg.uniform(-.7, .7), .074 * rg.uniform(.9, 1.12), tb(t), .05 < a, int(rg.integers(3)), .34)
for r_, L, nm, li in (([.860, .905, .945], .125, 'cream', .34),):      # gold rows of blossom fur, the pale end
    P, T, N, tt, aa = ring_rows(AB, r_, .20 if nm == 'gold' else .34, .55)
    for p, t_, n, t, a in zip(P, T, N, tt, aa): down(p, t_, L, .030, tb(t), li, .05 < a < 3.09, m=7, n=3, name=nm)
P, T, N, tt, aa = ring_rows(AB, [.245, .655], .40, .6)                                    # dew
for p, t_, n, t, a in zip(P, T, N, tt, aa):
    if .1 < a < 1.7: q = p + n * .075 + t_ * .02; e1 = unit(np.cross(V(0, 1, 0), CAM)); e2 = np.cross(CAM, e1); t2, x2 = np.mgrid[0:2, 0:2] / 1.; sheet('dew', q + (e1 * (x2[..., None] * 2 - 1) + e2 * (1 - 2 * t2[..., None])) * .017, np.tile(unit(CAM), (2, 2, 1)), t2, x2, [(tb(t), np.ones_like(t2))], True)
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
for a, L, w, el in ((72, .150, .066, .62), (38, .150, .064, .50), (0, .150, .062, .46)):      # three small leaves are the visor over his brow
    o = V(np.sin(D(a)), 0, np.cos(D(a))); p0, n0 = K.hit(h(0, .02, -.01), o * .62 + V(0, 1, 0), .5); p1, n1 = K.hit(h(0, .02, -.01), o + V(0, el, 0), .5); p0 = p0 + n0 * .010; p1 = p1 + n1 * .052 + o * .020; m_ = lerp(p0, p1, .5) + unit(n0 + n1) * .034; petal([p0, m_, p1], unit(n0 + n1), w * H, 'leaf', 'head', 'lobe', cup=-.22, m=12, q=9, mirror=a > 0, th=.0045)
PW['lobe'] = ([0, .12, .34, .60, .80, .93, 1], [.12, .34, .72, .98, 1., .78, .40])
P, N = skin_rays(np.array([TC + V(.02, .03, .03)]), unit3(np.array([V(1, .52, .16)])), .5); trefoil(P[0], N[0], V(.45, -1., .16), .270, 'chest'); P, N = skin_rays(np.array([TC + V(.02, .05, .05)]), unit3(np.array([V(1, 1.0, .26)])), .5); trefoil(P[0] + N[0] * .020, N[0], V(.75, -.9, .22), .175, 'chest', .10)
# ================================================================ the crown of clover: his ring
CR = h(0, .152, -.030); CA = unit(V(0, 1, -.30)); CX, CZ = V(1, 0, 0), unit(np.cross(V(1, 0, 0), CA)); CZ = CZ * np.sign(CZ[2]); RC = .160 * H; circ = lambda a, r=RC, y=0.: CR + (CX * np.sin(D(a)) + CZ * np.cos(D(a))) * r + CA * y; a = np.linspace(0, 360, 73)
for ph in (0, np.pi): rope(np.stack([circ(q, RC + .0125 * np.cos(D(q) * 9 + ph), .0125 * np.sin(D(q) * 9 + ph)) for q in a]), .0085 + 0 * a, a / 360., 'stem', 'head', CA, 6)
for a_, r, pl in ((0, .066, 'floretc'), (46, .050, 'floret'), (88, .056, 'floretc'), (132, .046, 'floret')): d = unit(circ(a_, 1.) - CR + CA * 1.10); bloom(circ(a_, RC + .006, .020), d, r, 'head', a_ > 0, pl)
for i, (a_, r) in enumerate(((22, .056), (66, .062), (110, .058), (156, .058))): d = unit(circ(a_, 1.) - CR); leaf(circ(a_, RC + .012, .006), unit(CA * .55 + d * .8 + CAM * .3), CA * .7 + d * .5, r, 'head', True, i, .1)
# ================================================================ feelers like the plume of a helmet
AN = catmull([h(.050, .150, .085), h(.092, .262, .150), h(.142, .335, .140), h(.192, .372, .062), h(.236, .372, -.045), h(.262, .340, -.140)], 30); K.pair('ana', 'head', AN[0]); K.pair('anb', 'ana', AN[13]); u = np.linspace(0, 1, 30); rope(AN[:15], np.interp(u, [0, 1], [.0130, .0048])[:15], u[:15], 'feel', 'anaR', V(1, 0, 0), 6); rope(AN[13:], np.interp(u, [0, 1], [.0130, .0048])[13:], u[13:], 'feel', 'anbR', V(1, 0, 0), 6)
Ta = unit3(np.gradient(AN, axis=0)); up_ = V(.25, .9, .30); Sa = unit3(up_ - Ta * (Ta @ up_)[:, None]); s_ = slice(8, 30); m = 22; U_ = np.tile(np.linspace(0, 1, m)[:, None], (1, 5)); X_ = np.tile(np.linspace(-1, 1, 5)[None], (m, 1)); wd = PchipInterpolator([0, .2, .55, .85, 1], [.25, .80, 1., .72, .20])(U_[:, 0]) * .046; Na = np.cross(Ta, Sa)[s_]; P = AN[s_][:, None] + Sa[s_][:, None] * (wd[:, None] * X_)[..., None] - Ta[s_][:, None] * 0 + Na[:, None] * (.25 * wd[:, None] * np.abs(X_))[..., None]; sheet('plume', P, np.tile(Na[:, None], (1, 5, 1)), U_, X_ * .5 + .5, [('anaR', smooth(.40, .15, U_)), ('anbR', 1 - smooth(.40, .15, U_))], True)
# ================================================================ pollen baskets, sting, small claws
k_, w_ = LG[2][1], LG[2][2]; ax = unit(w_ - k_); o_ = unit(V(1, .1, -.15) - ax * (V(1, .1, -.15) @ ax)); bloom(lerp(k_, w_, .50) + o_ * .034, o_, .074, 'l2bR', True, 'floret', ((14, 5), (40, 10), (68, 13), (96, 13), (124, 9)))
for i, (l, n_) in enumerate(zip(LG, LN)):
    c, T = lerp(l[1], l[2], .80), unit(l[2] - l[1]); e = unit(np.cross(T, V(0, 0, 1))); g_ = np.cross(T, e)
    for j in range(7): a = j / 7 * TAU; q, _ = K.hit(c, e * np.cos(a) + g_ * np.sin(a), .12); down(q, T, .070 if i else .058, .021, n_ + 'bR', .42, True, m=6, n=3, name='goldc' if j % 2 else 'gold')
LT = unit(V(0, -.16, -1.)); L0 = AB[-1] - LT * .03; K.hard2([L0, L0 + LT * .06, L0 + LT * .12, L0 + LT * .42], [.030, .040, .032, .0015], 'great', f'tail{NA - 1}', mirror=False, n=22, seg=10)
# ================================================================ his power: grains of pollen climb over his shoulders and become lances
FD = unit(V(.0, -.10, 1.)); B('lancR', 'chest', V(.55, 1.45, .0)); B('lancL', 'chest', V(-.55, 1.45, .0)); NL_ = 9
for s in (1, -1):
    for i in range(NL_):
        u = i / (NL_ - 1.); ph = D(lerp(24, 163, u ** .92)); R_ = lerp(.44, .86, smooth(0, .75, u)); p = V(s * R_ * np.sin(ph) * .98, 1.245 - R_ * np.cos(ph) * 1.0, lerp(.62, -.02, u ** .8)); L = .030 + .62 * smooth(.12, 1., u) ** 1.35; r = lerp(.017, .031, u); d = unit(lerp(unit(V(s * np.cos(ph), np.sin(ph), 0)), FD, smooth(.05, .55, u)))
        K.hard2([p - d * L * .42, p - d * L * .36, p - d * L * .16, p + d * L * .58], [r * .25, r * .80, r, .0012] if i > 1 else [r * .2, r * .8, r, r * .15], 'lance', 'lancR' if s > 0 else 'lancL', mirror=False, n=12, seg=8); sprite(p + d * L * .05, .052 + .055 * u, 'lancR' if s > 0 else 'lancL', 'light')
    for i in range(22): u = (i + .5) / 22 * .80; ph = D(lerp(24, 163, u ** .92)); R_ = lerp(.44, .86, smooth(0, .75, u)) + rg.uniform(-.09, .09); sprite(V(s * R_ * np.sin(ph), 1.245 - R_ * np.cos(ph), lerp(.62, -.02, u ** .8) + rg.uniform(-.07, .07)), (.013, .020, .015, .034)[i % 4], 'lancR' if s > 0 else 'lancL')
# the great lance keeps its place at his side
def turn(a, c): a, c = unit(a), unit(c); v = np.cross(a, c); s_, k = np.linalg.norm(v), a @ c; X = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + X + X @ X * ((1 - k) / (s_ * s_ + 1e-12))
AL, AR_ = [(-.74, -.44, .52), (-.24, .20, .95), (-.42, .12, .90)], [(.60, -.62, .50), (-.42, .62, .66), (-.62, .74, .26)]      # where upper arm, forearm and hand point: left holds the lance, right salutes
JL = [q * V(-1, 1, 1) for q in LG[0]]; G = np.eye(3); JF = JL[0]
for k in range(3): G = turn(G @ (JL[k + 1] - JL[k]), V(*AL[k])) @ G; JF = JF + G @ (JL[k + 1] - JL[k])
GF = unit(V(.05, .135, 1.)); GP = JF + V(-.034, -.012, .004); G0 = GP - GF * .46; B('joust', 'bcL', JL[3] + G.T @ (GP - JF)); n0_, s0_ = len(K.parts), len(SHEETS)
K.hard2([G0, G0 + GF * .04, G0 + GF * .09, G0 + GF * .16, G0 + GF * .56, G0 + GF * .62, G0 + GF * 1.15, G0 + GF * 1.78], [.004, .034, .024, .021, .022, .054, .032, .0015], 'great', 'joust', mirror=False, n=40, seg=12)
Qg = align(GF); sp_ = np.linspace(.64, 1.70, 110); rs_ = np.interp(sp_, [.62, 1.15, 1.78], [.054, .032, .0015]) + .002; gs_ = (sp_ - .64) * 26; rope(G0 + GF * sp_[:, None] + (Qg[:, 0] * np.cos(gs_)[:, None] + Qg[:, 2] * np.sin(gs_)[:, None]) * rs_[:, None], np.interp(sp_, [.64, 1.7], [.0095, .0030]), np.linspace(.2, 1, 110), 'lance', 'joust', GF, 5)
for k in range(5): g = (k + .5) / 5 * TAU; e = Qg[:, 0] * np.cos(g) + Qg[:, 2] * np.sin(g); q = G0 + GF * .59; petal([q + e * .030, q + e * .080 - GF * .004, q + e * .128 - GF * .040, q + e * .150 - GF * .095], GF + e * .3, .066, 'leaf', 'joust', 'lobe', cup=.22, m=11, q=7, th=.004)
sprite(G0 + GF * 1.76, .13, 'joust', 'light'); e0 = unit((JF - GP) - GF * ((JF - GP) @ GF)); f0 = np.cross(GF, e0)
for z_, sg in ((-.026, 1), (.0, -1), (.026, 1)): K.hard2([JF - GF * 0 + GF * z_ * .6] + [GP + GF * z_ + (e0 * np.cos(a) + f0 * np.sin(a) * sg) * r for a, r in ((.45, .036), (1.25, .036), (2.05, .034), (2.85, .031))], [.0130, .0115, .0100, .0080, .0014], 'claw', 'joust', mirror=False, n=14, seg=7)
for i in range(n0_, len(K.parts)): (v, *r_), *w_ = K.parts[i]; K.parts[i] = ((JL[3] + (np.asarray(v) - JF) @ G, *r_), *w_)
for i in range(s0_, len(SHEETS)): m_, v, nn, *r_ = SHEETS[i]; SHEETS[i] = (m_, JL[3] + (v - JF) @ G, nn @ G, *r_)
t_, dh = LG[0][3], unit(LG[0][3] - LG[0][2]); sd_ = unit(np.cross(dh, V(0, 1, 0)))      # the free hand: three small claws, a little open
for g in (-1, 0, 1): dd = unit(dh + sd_ * g * .55 + V(0, .10 * (g == 0), 0)); K.hard2([t_ + dd * .006, t_ + dd * .034 + V(0, .006, 0), t_ + dd * .062 - V(0, .008, 0)], [.0105, .0085, .0012], 'claw', 'bcR', mirror=False, n=8, seg=7)
# ================================================================ where the lance points, the field opens (picture only; in the game his steps leave blossoms)
GC = V(.02, 0, -.02); B('perch', 'root', GC); disc('field', GC + V(0, .005, 0), V(0, 1, 0), 1.08, [('perch', np.ones(1))], k=4, seg=44); RG = np.random.default_rng(11); gx = unit(GF * V(1, 0, 1)); gs = V(gx[2], 0, -gx[0])
def sprout(p, H_, r, k, kind):
    q = p + V(RG.uniform(-.02, .02), H_, RG.uniform(-.02, .02)); C = catmull([p + V(0, .002, 0), lerp(p, q, .55) + V(.012, 0, .008), q], 6); rope(C, np.linspace(.0062, .0042, 6), np.linspace(0, 1, 6), 'stem', 'perch', V(1, 0, 0), 5)
    if kind: bloom(q, V(0, 1, 0) + CAM * .25, r, 'perch', False, ('floretc', 'floret')[k % 2]); sprite(q + CAM * .05, r * 2.4, 'perch', 'light')
    else: leaf(q, unit(V(0, 1, 0) + CAM * .45), V(RG.uniform(-1, 1), 0, RG.uniform(-1, 1)), r, 'perch', False, k, .0)
for j in range(6):
    for s in (-1, 1): z = .62 + .150 * j; sprout(V(-.46, 0, 0) + gx * z + gs * s * .115 + V(0, .003, 0), .085 + .085 * smooth(5, 0, j) * .6, .062 - .0055 * j, j + (s > 0), True)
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
def m_bands(A, N, q, P):
    z = bands(P); c = np.array([hexc(BC[k]) for k in ('fd', 'fg', 'fa', 'fb', 'fc')]); return np.ones(len(A)), c[np.array([('fd', 'fg', 'fa', 'fb', 'fc').index(k) for k in z])], .03
def m_sun(A, N, q, P): d = SP + SN * .10 - P; r = np.linalg.norm(d, axis=1); return smooth(.42, .05, r) * np.clip((N * d).sum(1) / r + .30, 0, 1) * .85, '#ffd45e', .40      # the light of the source on breast, chin and arms
LS = [cKDTree(np.vstack([lerp(l[k], l[k + 1], np.linspace(0, 1, 40)[:, None]) for k in range(3)])) for l in LG]
def m_legs(A, N, q, P):
    m = np.zeros(len(A))
    for k, T_ in enumerate(LS): d, j = T_.query(A, workers=-1); m = np.maximum(m, smooth(.070, .055, d) * smooth(32, 40, j))
    return m, '#35401a', .02
def m_boots(A, N, q, P):
    m = np.zeros(len(A))
    for k, T_ in enumerate(LS): d, j = T_.query(A, workers=-1); m = np.maximum(m, smooth(.070, .055, d) * smooth(78, 100, j))
    return m, '#7a6420', .04
def m_cheek(A, N, q, P): d = np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.098, -.082, .120)) / V(.040, .030, .050), axis=1); return smooth(1.1, .3, d) * .75, '#f7bd38', .06
LIP = [tuple((K.hit(h(0, np.interp(a, [0, 25, 50, 75], [-.098, -.100, -.096, -.088]), .10), V(np.sin(D(a)), 0, np.cos(D(a))), .4)[0] - K.hc) / H) for a in range(1, 40, 5)]; LTr = cKDTree(catmull(LIP, 200))
def m_lip(A, N, q, P): d, j = LTr.query(np.c_[np.abs(q[:, 0]), q[:, 1:]], workers=-1); return .75 * np.exp(-(d / .0046) ** 2) * (1 - .4 * j / 199.) * smooth(199, 150, j), '#7a4a1c', 0.
eq = lambda x, y: tuple((ep + (K.dec[0]['u'] * x + K.dec[0]['v'] * y) * K.dec[0]['z'] - K.hc) / H)
K.coat('#4d7026', '#45681f', '#7f9a3a', 'fur', .026, .6, tone=.10, gap=.10, nose=None, mouthc='#a8642a', marks=[m_bands, m_legs, m_boots, m_cheek, m_lip, m_sun])
# ================================================================ pose: he stands square before his field, one hand calls the great lance, the other gives the sign
def euler(R): return [float(np.arctan2(R[2, 1], R[2, 2])), float(-np.arcsin(np.clip(R[2, 0], -1, 1))), float(np.arctan2(R[1, 0], R[0, 0]))]
def aimleg(n, J, dirs, side='R'):
    G = np.eye(3); J = [j * (V(1, 1, 1) if side == 'R' else V(-1, 1, 1)) for j in J]
    for k, d in enumerate(dirs): R = turn(G @ (J[k + 1] - J[k]), V(*d)); K.pose[f'{n}{"abc"[k]}{side}'] = euler(R); G = R @ G
K.pose = dict(head=[D(-5), .16, .05], anaR=[0, .05, -.03], anaL=[.04, 0, .05], anbR=[-.08, .08, 0], anbL=[.06, .05, 0], waL=[0, 0, D(-3)], tail1=[D(2), -.03, 0], tail2=[D(1), -.03, 0])
aimleg('b', LG[0], AR_); aimleg('b', LG[0], AL, 'L')
from wonder import wonder
wonder(K, trace='blossoms', power=tuple(SP + SN * .06), reach=.24)
K.save(tris=32000)
