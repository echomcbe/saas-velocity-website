"""EARTH 1. GRANICEROS, the Standing Stone. It split the storm down the middle like a loaf, and the storm never left: it still burns inside it, golden, and is its body now.
Mossy stones hover a hand above that light. They are cut from one hill, so every edge fits its neighbour, and when it charges they slam shut and the light goes out.
Power: the clear horn, full of the storm it swallowed. It hooks under the foe and comes up shining; glowing grit winds up round it and never comes down (attacks:
Amber Hook, Rolling Dust). Where it stops, standing stones shoot up out of the ground all round it, leaning away from it, and none of them is ever taken back.
On its shoulders a circle of standing stones floats, higher than any man could lift them. Small trees have been growing on its back for a hundred years, all of them bent backwards by its charges.
Outline: a hill that leans forward, a crown of stones, one giant clear horn. Eye: honey, and the pupil is a standing stone inside its circle.
Ring: the horn stands in a hoop of fitted stones, amber in the joints. Motif: the leaning standing stone (crown, ears, slabs, toes).
60 indigo granite / 25 lime moss / 15 honey amber, the only light."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import hero, earthkit as ek
from eyes import alive
from plans import *
from scipy.optimize import least_squares
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from skimage.measure import marching_cubes
GLOW = '#ffa52e'; DR = bool(os.environ.get('DRAFT')); QK = float(os.environ.get('QK', 0)); X = hexc
def abx(P): return np.c_[np.abs(P[:, 0]), P[:, 1:]]
def storm_eye(x, y, shape, lash='#0d0c20', edge=.07, **_):
    """Honey light, a circle of small stones, and one tall stone in the middle of it."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, R_ = .04, -.06, .70; u, v = (x - ix) / R_, (y - iy) / R_; r = np.hypot(u, v); a = np.arctan2(u, v)
    I = mix(mix(X('#b23a06'), X('#ff9d1c'), smooth(.8, -.1, v)), X('#ffee9e'), smooth(.1, -.9, v)); I = I * (1 - .55 * smooth(.80, 1.04, r))[..., None]; st = smooth(.140, .050, np.maximum(np.abs(((a / 6.283 * 9 + .5) % 1) - .5) * 6.283 / 9 * r * 1.35, np.abs(r - .70) * .72)); I = I * (1 - .40 * st * (.5 + .5 * np.sin(a * 4.3 + 1.)) )[..., None]; c = mix(X('#4b2a36'), I, smooth(1.03, .97, r)); g = smooth(1.05, .9, r) * (1 - .8 * st)
    w = np.interp(v, [-.62, -.5, .1, .46, .62], [.02, .20, .19, .13, .01]) + .02 * np.sin(v * 9); pu = smooth(.02, -.02, np.abs(u + .05 * v) - w) * (np.abs(v) < .62); c = mix(c, X('#120c24'), pu); g = g * (1 - pu); e = c * (g * .62)[..., None]
    sh = smooth(-.34, .0, d) * smooth(-.15, .30, y); c = c * (1 - .12 * sh)[..., None]; e = e * (1 - .7 * sh)[..., None];
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(X(lash), c.shape), c, inn); e = e * inn[..., None]; up = edge * (.55 + .95 * smooth(-.25, .25, y)); return np.dstack([c, smooth(.012, -.012, d - up)]), e
hero.eye_paint = lambda x, y, shape, **k: alive(*storm_eye(x, y, shape, **k), x, y, iris=(0.04, -0.06, 0.7), pupil=(0.22, 0.62), calm=0.45, edge=0.07)
# ================================================================ stone tools
def facet(P, f, seed):
    """Random heights joined by flat triangles: a chiselled surface. Continuous, -.5 .. .5"""
    Q = (P @ rot(31, 47, 13).T) * f + 100; b = np.floor(Q).astype(np.int64); u = Q - b; o = np.argsort(-u, 1); q = np.arange(len(P)); val = lambda c: (((c[:, 0] * 73856093) ^ (c[:, 1] * 19349663) ^ (c[:, 2] * 83492791) ^ (seed * 7919)) * 1103 % 100003) / 100003. - .5
    s = [u[q, o[:, i]] for i in range(3)]; c = b.copy(); h = val(c) * (1 - s[0]); w = [s[0] - s[1], s[1] - s[2], s[2]]
    for i in range(3): c = c.copy(); c[q, o[:, i]] += 1; h = h + val(c) * w[i]
    return h
def harden(v, f, ang=24.):
    """Splits the mesh along sharp edges, so flat faces stay flat and edges stay crisp."""
    n = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12; F = len(f); e = np.concatenate([np.c_[f[:, i], f[:, (i + 1) % 3]] for i in range(3)]); c0 = np.concatenate([np.arange(F) * 3 + i for i in range(3)]); c1 = np.concatenate([np.arange(F) * 3 + (i + 1) % 3 for i in range(3)]); fl = e[:, 0] > e[:, 1]; a, b = np.where(fl, e[:, 1], e[:, 0]), np.where(fl, e[:, 0], e[:, 1]); ca, cb = np.where(fl, c1, c0), np.where(fl, c0, c1)
    k = a.astype(np.int64) * len(v) + b; o = np.argsort(k, kind='stable'); k = k[o]; m = np.nonzero(k[1:] == k[:-1])[0]; i, j = o[m], o[m + 1]; sm = (n[i % F] * n[j % F]).sum(1) > np.cos(np.radians(ang)); i, j = i[sm], j[sm]; r = np.r_[ca[i], cb[i]]; c = np.r_[ca[j], cb[j]]
    N, lb = connected_components(coo_matrix((np.ones(len(r)), (r, c)), (F * 3, F * 3)), False); w = np.zeros((N, 3)); w[lb] = v[f.reshape(-1)]; return w, lb.reshape(-1, 3)
def smax(a, b, k): h = np.clip(k - np.abs(a - b), 0, None) / k; return np.maximum(a, b) + h * h * k * .25
def swirl(P, f, seed=0):
    """Clouds that roll: noise bent by noise. About 0 .. 1"""
    w = np.stack([noise3(P * V(1, 1.5, 1) + seed + k * 7.3, f * .6, 2) - .5 for k in range(3)], 1); q = P * V(1, 1.7, 1) + w * (.62 / f * 1.6); return np.clip((noise3(q + seed, f, 4) - .5) * 1.9 + .5, 0, 1)
STONE = []; rng = np.random.default_rng(5)
class Hill(Beast):
    def drop(s, A, q, d):
        t = np.linspace(.16, -.16, 220) * s.H; q = np.asarray(q, float); f = field(A, (q[:, None] + d * t[None, :, None]).reshape(-1, 3)).reshape(len(q), -1) < 0; i = np.argmax(f, 1); return q + d * np.where(f.any(1), t[i], 0.)[:, None]
    def slabon(s, reg, gap, thick, bone, box, paint, tris=700, mirror=True, round_=.018, ang=27., out=None):
        """A stone that hovers over the skin: between gap and gap + thick(P), inside reg(P) < 0."""
        r = QK or (.0130 if DR else .0085); A = CORE; lo, hi = V(*box[0]), V(*box[1]); lo[0] = max(lo[0], 0.); n = np.ceil((hi - lo) / r).astype(int) + 1; ix = np.stack(np.meshgrid(*[np.arange(q) for q in n], indexing='ij'), -1).reshape(-1, 3); P = lo + ix * r; q = reg(P); k = q < r * 4; ix, P, q = ix[k], P[k], q[k]; fb = field(A, P); d = np.full(n, .05, np.float32); d[tuple(ix.T)] = smax(smax(fb - gap - thick(P), q, round_), gap - fb, round_ * .7); full = d if mirror else np.concatenate([d[:0:-1], d], 0)
        if full.min() >= 0: print('EMPTY STONE', bone, box); return
        full = np.pad(full, 1, constant_values=.05); v, f, _, _ = marching_cubes(full, 0.); v = (v - 1) * r + V(lo[0] if mirror else -(n[0] - 1) * r, lo[1], lo[2]); s.stone(v, f, bone, paint, tris, mirror, ang, out)
    def stone(s, v, f, bone, paint, tris=700, mirror=True, ang=27., out=None):
        t = int(tris * (.6 if DR else 1.)); v, f = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=t, agg=3) if len(f) > t else (v, f); v = np.asarray(v, float); f = np.asarray(f); lab = connected_components(coo_matrix((np.ones(len(f) * 2), (np.r_[f[:, 0], f[:, 1]], np.r_[f[:, 1], f[:, 2]])), (len(v), len(v))), False)[1]; big = np.bincount(lab[f[:, 0]]).argmax(); f = f[lab[f[:, 0]] == big]; vol = (v[f[:, 0]] * np.cross(v[f[:, 1]], v[f[:, 2]])).sum(); f = f if vol > 0 else f[:, ::-1]; u, iv = np.unique(f, return_inverse=True); v, f = v[u], iv.reshape(f.shape); v = v + (out if out is not None else 0.); v, f = harden(v, f, ang); STONE.append((paint, mirror)); s.parts.append(((v, f, np.full(len(v), len(STONE) - 1.)), 7, bone, mirror))
    def rock(s, c, R, h, bone, paint, mirror=False, tris=260, seed=0, tilt=11., lean=0., ang=27., point=0.):
        """A hewn standing stone: box planes set a little askew, and a few corners struck off."""
        g = np.random.default_rng(seed); h = V(*h); N_ = [q * s_ for q in np.eye(3) for s_ in (1, -1)]; N_ = [unit(q + g.normal(0, np.radians(tilt), 3) * (1 - np.abs(q))) for q in N_]; O = [np.abs(q) @ h * g.uniform(.86, 1.) for q in N_]
        for _ in range(7): q = unit(g.normal(0, 1, 3) * V(1, .8, 1)); N_.append(q); O.append(np.abs(q) @ h * g.uniform(.72, .84))
        if point: N_ += [unit(V(q, h[0] / h[1] * point, 0)) for q in (1, -1)]; O += [h[0] * .86] * 2
        r = max(h) / (15 if QK or DR else 24); n = np.ceil(h * 2.3 / r).astype(int) + 1; P = np.stack(np.meshgrid(*[-h[i] * 1.15 + np.arange(n[i]) * r for i in range(3)], indexing='ij'), -1).reshape(-1, 3); d = P @ N_[0] - O[0]
        for q, o_ in zip(N_[1:], O[1:]): d = smax(d, P @ q - o_, min(h) * .22)
        d = d + min(h) * .16 * facet(P + seed, .55 / min(h), 7); v, f, _, _ = marching_cubes(np.pad(d.reshape(n), 1, constant_values=.05), 0.); v = (v - 1) * r - h * 1.15; v[:, 0] += lean * (v[:, 1] + h[1]); s.stone(V(*c) + v @ R.T, f, bone, paint, tris, mirror, ang)
    def _hard(s, k, P, sv, N, ed):
        if k != 7: return super()._hard(k, P, sv, N, ed)
        n = len(P); c, h, r, e = np.zeros((n, 3)), np.zeros(n), np.full(n, .7), np.zeros((n, 3)); i = np.round(sv).astype(int); o = np.argsort(i, kind='stable'); cut = np.r_[0, np.nonzero(np.diff(i[o]))[0] + 1, n]
        for a, z in zip(cut[:-1], cut[1:]):
            if z > a: q = o[a:z]; fn, mir = STONE[i[q[0]]]; c[q], h[q], r[q], e[q] = fn(P[q], N[q])
        return c, h, r, e
    def _skin(s, P, N):
        """The storm: rolling golden cloud, lit from behind. Only the head is stone, hewn in planes, with the light in its cracks."""
        c, h, r, e = super()._skin(P, N); A = abx(P); q = hq(P); hd = smooth(-.36, -.18, q[:, 2] + .25 * (noise3(A, 6., 2) - .5)); w = swirl(P, 2.6); w2 = swirl(P + 5, 6.5); v = np.clip(.72 * w + .28 * w2 + .10 * N[:, 1], 0, 1); cs = ramp(['#4d1a2c', '#b8430f', '#ff9417', '#ffc84a', '#fff3bf'], v); rim = np.exp(-((v - .40) / .035) ** 2); cs = mix(cs, X('#ffe9a0'), rim * .6); es = cs * (.16 + .85 * smooth(.30, .85, v) + .4 * rim)[:, None]
        g, gh = granite(P, N, 3); f1 = facet(A, 9., 21); f2 = facet(A, 22., 23); g = g * (1 + .30 * f1 + .16 * f2)[:, None]; c0 = mix(g, c, np.clip(s.keep(A, N, q, P), 0, 1)); c = mix(cs, c0, hd); e = es * (1 - hd)[:, None] + e * hd[:, None]
        no = np.linalg.norm((q - NO_) / V(.036, .024, .036), axis=1); gn = smooth(1.05, .80, no); c = mix(c, X('#0b0920'), gn); gi = smooth(.62, .15, no); c = mix(c, X('#ff9a24'), gi); e = e + X('#ff8a1c') * (gi * .8)[:, None]; dy = (P[:, 1] - s.my(P)) / s.H; on = smooth(MZ[0] - .030, MZ[0] + .02, q[:, 2]) * hd; ln = np.exp(-(dy / .0075) ** 2) * on; c = mix(c, X('#0c0a20'), ln * .8)
        h = h * hd * .3 + (.010 * f1 + .004 * f2 + gh) * hd + .010 * (v - .5) * (1 - hd) - .006 * ln; r = lerp(.45, .80, hd); c, h, r = ek.eyeskin(c, h, r, A, N, q, EO, ED, hd, .021, ('#141637', '#2c3270'), ('#3d468c', '#7480c0'), '#0b0a22', size=(.122, .094, .122), u0=(.103, .090), folds=(1.10, 1.36), reach=(1.45, 1.05))
        c, h, r, e2 = ek.lichen(c, h, r, e, A, LICH, ['#3c5a3a', '#7f9a58', '#cfd79a']); e = mix(e2, e, 1 - hd); c, h, r, e = ek.seat(c, h, r, e, A, N, SEAT, .030, cols=MOS); c, h, e = ek.hair_paint(c, h, e, A, N, HAIR); return c, h, r, e
GRN = ['#15173a', '#2b3068', '#4f5a9c', '#8f9cd2']; MOS = ['#33561a', '#6f9e24', '#b4d83e', '#ecff96']
def granite(P, N, seed, tone=0.):
    A = abx(P); f1 = facet(A, 4.2, seed); w = noise3(P, 3.5, 3) - .5; sp = noise3(P, 62., 2) - .5; mc = smooth(.80, .86, noise3(P + 9, 46., 2)); v = np.clip(.47 + .42 * f1 + .50 * w + .16 * N[:, 1] + tone, 0, 1); c = ramp(GRN, v); return mix(c * (1 + .34 * sp)[:, None], X('#c3cdf2'), mc * .30), .0026 * sp
def hewnpaint(seed, gap=None, base=None, moss=1., seat=False):
    """Indigo granite with a lit underside; moss where rain would lie."""
    def fn(P, N):
        c, h = granite(P, N, 3 + seed % 5, .07 * ((seed * 37 % 11) / 11 - .5)); w = noise3(P, 7., 3) - .5; g = noise3(P, 40., 2) - .5; m = smooth(.36, .66, N[:, 1] + .95 * w + .10 * (moss - 1)) * min(moss, 1.); cm = ramp(MOS, np.clip(.42 + .9 * g + .35 * N[:, 1] * .6 + .5 * w - .22 * (1 - m), 0, 1)); c = mix(c, cm, m); h = h + m * (.007 + .009 * g); r = np.full(len(P), .62) + .3 * m
        if gap is not None: t = (field(CORE, abx(P)) - gap[0]) / gap[1]; k = smooth(.42, -.02, t + .22 * w)
        else: k = smooth(base[1], base[0], P[:, 1] + .10 * w) * smooth(.2, -.7, N[:, 1]) + .55 * smooth(base[1] * .5 + base[0] * .5, base[0], P[:, 1] + .06 * w)
        k = np.clip(k, 0, 1); c = mix(c, X('#ffb23c'), k * .9)
        if seat: d = field(CORE, abx(P)); t = smooth(.075, .005, d + .11 * w); c = mix(c, ramp(MOS, np.clip(.36 + .9 * g + .5 * w, 0, 1)), t * .9); c = c * (1 - .72 * smooth(.022, -.004, d))[:, None]; h = h + t * (.005 + .008 * g); r = np.maximum(r, .9 * t)      # it stands in the skin: a dark joint and moss that climbs out of it
        return c, h, r, X('#ff9a22') * (k * .95)[:, None]
    return fn
K = Hill('earth_01'); b = K.b; B = b.bone; K.shade = (.46, .44, .66); K.alive = .5
EYES['storm'] = [(-1.04, -.26), (-.62, .14), (.0, .36), (.62, .42), (1.06, .26), (.80, -.26), (.26, -.56), (-.34, -.60), (-.82, -.46)]
# ================================================================ body: a hill that leans forward. Everything in front of the ribs is bigger than it should be
H = K.H = 1.02; K.S, K.L, K.G, K.leg = 1.5, .8, .4, .9; N = [V(0, 1.08, .74), V(0, 1.00, .98)]; K.nk = N; K.nb = N[0]; K.hc = V(0, .96, 1.32); h = K.h; hq = lambda P: (abx(P) - K.hc) / H
T = K.tail = [V(0, 1.12, -1.02), V(0, 1.02, -1.16), V(0, .86, -1.24), V(0, .70, -1.27)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .98, -.62]); B('spine', 'hips', [0, 1.00, -.14]); B('chest', 'spine', [0, 1.02, .30]); B('neck', 'chest', N[0]); B('head', 'neck', h(0, -.02, -.24)); B('jaw', 'head', h(0, -.16, .02)); p = 'hips'
for i in range(3): p = B(f'tail{i}', p, T[i])
F_ = [V(.36, 1.00, .44), V(.435, .665, .34), V(.425, .325, .42), V(.425, .09, .44)]; R_ = [V(.32, .98, -.62), V(.420, .66, -.46), V(.395, .345, -.70), V(.395, .09, -.66)]; K.fr, K.bk = F_, R_
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1)
    for i, z in enumerate('abc'): B('f' + z + c, 'chest' if i == 0 else 'f' + 'abc'[i - 1] + c, F_[i] * m)
    for i, z in enumerate('abc'): B('b' + z + c, 'hips' if i == 0 else 'b' + 'abc'[i - 1] + c, R_[i] * m)
b.ell('chest', [0, 1.02, .32], [.455, .470, .50], .14); b.ell('chest', [0, 1.30, .26], [.310, .300, .42], .16); b.ell('spine', [0, .97, -.20], [.440, .400, .58], .14); b.ell('hips', [0, .98, -.62], [.395, .385, .40], .14)
b.chain(['neck', 'neck', 'neck'], [V(0, 1.10, .60), N[0], N[1], h(0, -.02, -.10)], [.37, .345, .290, .220], .12); b.cap('neck', V(0, 1.30, .56), h(0, .09, -.18), .20, .14, .12); b.chain([f'tail{i}' for i in range(3)], T, [.080, .056, .044, .030], .05)
b.ell('chest', [.31, .98, .42], [.175, .320, .270], .09, rot(-10, 0, 5)); b.cap('faR', F_[0], F_[1], .185, .145, .08); b.cap('fbR', F_[1], F_[2], .145, .112, .06); b.cap('fcR', F_[2], F_[3], .112, .125, .04)
b.ell('baR', lerp(R_[0], R_[1], .45), [.175, .330, .270], .10, rot(-24, 0, 6)); b.cap('baR', R_[0], R_[1], .20, .155, .08); b.cap('bbR', R_[1], R_[2], .150, .110, .06); b.cap('bcR', R_[2], R_[3], .110, .122, .04)
for bone, j in (('fcR', F_[3]), ('bcR', R_[3])): b.ell(bone, V(j[0], .060, j[2] + .015), [.128, .070, .132], .04)
# ================================================================ head: a wedge of rock. Deep cheeks, heavy brow, square lip
c_, e_ = K._c, K._e
e_('head', (0, .035, -.05), (.215, .185, .245), .07); b.slab('head', h(0, .000, .05), h(0, -.080, .445), .180 * H, .134 * H, V(0, 1, .12), 1.0, .08 * H); e_('head', (0, -.112, .515), (.134, .100, .096), .05); e_('head', (.128, -.100, .010), (.098, .150, .175), .07); e_('head', (0, .035, .360), (.110, .070, .140), .06); e_('head', (.078, -.102, .542), (.060, .058, .064), .03)
c_('head', (.085, .092, .320), (.190, .090, .120), .036, .036, .045); e_('head', (.165, -.070, .190), (.050, .036, .100), .04); c_('jaw', (0, -.205, -.02), (0, -.232, .38), .118, .088, .07); b.slab('jaw', h(0, -.236, .35), h(0, -.222, .505), .098 * H, .086 * H, V(0, 1, 0), .56, .05 * H)
MZ = (.30, .75); K.nz = .70; K.freeze(); NO, NN = K.hit(h(0, -.068, .500), V(1, .12, 1.2), .4); NO_ = (NO - K.hc) / H; b.cut('head', NO, V(.030, .016, .028) * H, .010 * H, align(NN)[:, [0, 2, 1]] @ rot(0, 0, -28)); K.mouth(-.178, .30, .75, .0060, .18, -9., .0); K.freeze(); MC = [K.hit(h(0, (K.my(h(0, 0, z_)[None])[0] - K.hc[1]) / H, z_), V(1, 0, .05), .5)[0] for z_ in (.292, .318)]; b.ell('head', MC[0] - V(.020, -.004, 0) * H, V(.034, .030, .034) * H, .016 * H); b.ell('head', MC[1] - V(.022, -.016, 0) * H, V(.030, .018, .030) * H, .014 * H)
ED = unit(V(.82, .06, .57)); p, n = K.hit(h(0, .018, .150), ED, .6); EO = (p - K.hc) / H; print('eye', EO.round(3), n.round(2)); b.cut('head', h(*(EO + ED * .012)), V(.100, .028, .073) * H, .030 * H, align(ED)); b.ell('head', h(*(EO - ED * .048)), V(.103, .050, .077) * H, .012 * H, align(ED)); K.freeze()
K.look('storm', at=tuple(EO - ED * .002), look=tuple(ED), size=.090, tilt=7, lid=.023, lash='#0d0c20'); D0 = K.dec[-1]; D0['paint'] = dict(lash='#0d0c20', edge=.07); K.freeze(); CORE = K.base
# ================================================================ the stones: the whole hill is cut by the walls between these seeds, so every stone fits its neighbours
SD = [  # x, y, z, bone, reach, thickness
    (0, 1.66, .46, 'chest', .52, .150), (0, 1.62, .02, 'chest', .52, .165), (0, 1.36, -.40, 'spine', .50, .130), (0, 1.26, -.82, 'hips', .48, .120), (0, 1.36, .84, 'neck', .40, .100),
    (.40, 1.42, .28, 'chest', .42, .135), (.50, 1.02, .52, 'chest', .40, .140), (.56, 1.02, .10, 'chest', .36, .120), (.40, 1.30, -.14, 'spine', .38, .120), (.54, .90, -.24, 'spine', .34, .105), (.42, 1.18, -.60, 'hips', .38, .125), (.50, .86, -.62, 'hips', .36, .115), (.34, 1.14, -.98, 'hips', .30, .085), (.40, 1.12, .84, 'neck', .32, .095), (.30, .76, .82, 'chest', .28, .080),
    (.56, .66, .36, 'faR', .29, .085), (.54, .42, .46, 'fbR', .27, .075), (.55, .56, -.46, 'baR', .27, .080), (.52, .38, -.66, 'bbR', .26, .070)]
SP = np.array([q[:3] for q in SD])
def cell(P, i):
    """Distance to the wall of stone i, negative inside, and how deep."""
    A = abx(P); D = np.linalg.norm(A[:, None] - SP[None], axis=2) - np.array([q[4] for q in SD]) * .55; k = D[:, i].copy(); D[:, i] = 9.; j = D.argmin(1); o = D[np.arange(len(P)), j]; w = np.linalg.norm(SP[j] - SP[i], axis=1); e = (o - k) * .5 * np.clip((o + k + 1.) / (w + 1.), .7, 1.3); lim = SD[i][4] - np.linalg.norm(A - SP[i], axis=1); return np.minimum(e, lim) + .030 * facet(A, 3.4, 3)
GAP = .092
for i, (x, y, z, bone, R0, th) in enumerate(SD):
    if os.environ.get('HEAD') and z < -.1: continue
    leg = i > 14; gp_ = GAP * (.62 if leg else 1.); thick = lambda P, i=i, th=th: th * (.62 + .38 * smooth(.0, .13, cell(P, i))) + .30 * th * 2 * facet(abx(P), 3.0, 11 + i) + .035 * facet(abx(P), 7.5, 31); ex = R0 + .12; g_ = grads(CORE, V(max(x, 1e-3), y, z)[None])[0]; g_ = g_ / np.linalg.norm(g_); g_ = g_ * V(x > 0, 1, 1)
    K.slabon(lambda P, i=i: .029 - cell(P, i), gp_, thick, bone, ((x - ex, y - ex, z - ex), (x + ex, y + ex, z + ex)), hewnpaint(i, gap=(gp_ + .03, th)), 1100 if x == 0 else 460 if leg else 760, x > 0, out=g_ * rng.uniform(0, .050))
# ---- between the great stones hang middle ones, and between those little ones: a whole field of rock that has come loose
gq = np.random.default_rng(6); CA = []
for _ in range(420):
    a_, y_, z_ = gq.uniform(.05, 1.25), gq.uniform(.55, 1.45), gq.uniform(-1.0, .85); o = V(0, 1.02, z_); p, n = K.hit(o, V(np.sin(a_), np.cos(a_), 0), 1.3); m_ = .029 - max(cell(p[None], i)[0] for i in range(len(SD))); CA.append((m_, p, n))
CA = [q for q in CA if q[0] > .010 and q[2][1] > -.45]; print('gaps', len(CA)); PK = []
for sz_, m_n in ((.074, 10), (.044, 16), (.025, 24)):
    for _ in range(m_n):
        if os.environ.get('HEAD') or not CA: break
        best = max(range(len(CA)), key=lambda i: min([np.linalg.norm(CA[i][1] - q[0]) / (q[1] + sz_) for q in PK] + [9.]) + .6 * smooth(.0, .05, CA[i][0])); _, p, n = CA.pop(best); PK.append((p, sz_)); up = unit(V(0, 1, 0) - n * n[1] * .8); u = unit(np.cross(up, n)); K.rock(p + n * (GAP * gq.uniform(.55, 1.15) + sz_ * .5), np.stack([u, np.cross(n, u), n], 1) @ rot(*gq.uniform(-22, 22, 3)), np.array([1., gq.uniform(.75, 1.15), .72]) * sz_, 'chest' if p[2] > .15 else 'spine' if p[2] > -.55 else 'hips', hewnpaint(len(PK) + 230, base=(p[1] - sz_, p[1] + .2 * sz_), moss=.9), p[0] > .02, 90 if sz_ > .06 else 50, seed=400 + len(PK), tilt=12.)
# ---- small trees have been growing on it for a long time, all bent back by its charges, and grass that never lies still
class _P: pass
tadd = lambda v, f, fn, bone, mirror=False: (STONE.append((fn, mirror)), K.parts.append(((v, f, np.full(len(v), len(STONE) - 1.)), 7, bone, mirror)))
if not os.environ.get('HEAD'):
    for i, (x, z, s_) in enumerate(((.13, -.44, .64), (-.24, -.70, .44), (.34, -.80, .27), (-.42, -.20, .30), (.44, .02, .22), (-.10, -1.00, .24))):
        q, bn = ek.top_of(K, x, z, ('chest', 'spine', 'hips')); bn and ek.tree(K, tadd, q - V(0, .02, 0), s_, bn, seed=i + 3, lean=(.03, -.42), cols=MOS, lumps=5 if s_ > .3 else 3)
    for i in range(34):
        x, z = gq.uniform(-.62, .62), gq.uniform(-1.10, .95); q, bn = ek.top_of(K, x, z, ('chest', 'spine', 'hips', 'neck')); bn and q[1] > 1.15 and ek.tuft(K, q - V(0, .006, 0), gq.uniform(.07, .125), bn, seed=i, n=4, wind=(0, -1.))
print('slabs', sum(len(q[0][1]) * (1 + bool(q[3])) for q in K.parts))
# ================================================================ the circle: nine standing stones that float over the shoulders
B('ring0', 'chest', V(0, 1.78, .16)); CH = [.29, .23, .32, .21, .27, .21, .30, .22, .28]
for i in range(9): a = np.radians(20 + i * 40); d = V(np.sin(a), 0, np.cos(a)); hh = CH[i]; c = V(0, 1.71 + .10 * abs(np.cos(a)) + hh * .92 + .02 * np.sin(i * 2.6), .16) + d * V(.60, 0, .64); up = unit(V(0, 1, 0) + d * .20); u = unit(np.cross(up, d)); K.rock(c, np.stack([u, up, np.cross(u, up)], 1), (.132 - .014 * (i % 3), hh, .078), 'ring0', hewnpaint(i + 20, base=(1.72, 1.80 + hh * .75)), False, 260, seed=40 + i, tilt=7., lean=.10 * np.sin(i * 1.7))
# ================================================================ the horn: one tall clear crystal of amber, the storm frozen in it, standing in a hoop of stone
HB = h(0, .056, .385); HD = unit(V(0, .80, .60)); HC = [HB - HD * .05, HB + HD * .22, HB + HD * .50 + V(0, .015, -.03), HB + HD * .82 + V(0, .06, -.13), HB + HD * 1.12 + V(0, .13, -.32)]
def horn(C, r0, bone, n=30, seg=9, seed=0):
    q = catmull(np.array(C), n); t = np.linspace(0, 1, n); Tn = np.gradient(q, axis=0); Tn /= np.linalg.norm(Tn, axis=1, keepdims=True); rad = r0 * np.interp(t, [0, .12, .4, .75, .93, 1], [.94, 1., .74, .36, .13, .004]); s1 = V(1, 0, 0); s2 = np.cross(Tn, s1); s2 /= np.linalg.norm(s2, axis=1, keepdims=True); a = (np.arange(seg) + .5) / seg * 6.283; tw = .0
    v = (q[:, None] + (s1 * np.sin(a[None] + tw * t[:, None])[..., None] + s2[:, None] * np.cos(a[None] + tw * t[:, None])[..., None]) * (rad[:, None] * (1 + .07 * np.sin(np.arange(seg) * 2.4 + 1)[None]))[..., None]).reshape(-1, 3); f = np.array([z for i in range(n - 1) for j in range(seg) for z in ([i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j], [i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j])]); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (nn * (v[f].mean(1) - np.repeat(q[:-1], seg * 2, 0))).sum() > 0 else f[:, ::-1]; v, f = harden(v, f, 22.); kt = cKDTree(q)
    def fn(P, N):
        i = kt.query(P)[1]; tt = np.clip(t[i] + ((P - q[i]) * Tn[i]).sum(1) / (np.linalg.norm(q[-1] - q[0]) * 1.05), 0, 1); w = swirl(P * V(1.6, .8, 1.6) + seed, 5.); fl = np.clip(tt + .16 * (w - .5), 0, 1); c = ramp(['#3a1230', '#a83a10', '#f07a12', '#ffad2a', '#ffd766', '#fff6cc'], fl); cl = np.exp(-((w - .52) / .045) ** 2) * smooth(.95, .6, tt); c = mix(c, X('#fff0b0'), cl * .55); bub = smooth(.80, .86, noise3(P + 4, 34., 2)) * smooth(.8, .3, tt); c = mix(c, X('#fff6d8'), bub * .7); return c, 0 * tt, np.full(len(P), .10), c * (.10 + .80 * smooth(.15, .95, fl) + .45 * cl)[:, None]
    STONE.append((fn, False)); K.parts.append(((v, f, np.full(len(v), len(STONE) - 1.)), 7, bone, False))
horn(HC, .118 * H, 'head'); HB2 = h(0, .168, .130); horn([HB2 - V(0, .05, .0), HB2 + V(0, .10, .035), HB2 + V(0, .21, .045), HB2 + V(0, .32, .010)], .058 * H, 'head', n=14, seed=9)
ho = np.stack([V(1, 0, 0), np.cross(HD, V(1, 0, 0)), HD], 1); SEAT = []
for i in range(9): a = (i + .5) / 9 * 6.283; d = ho[:, 0] * np.sin(a) + ho[:, 1] * np.cos(a); u = np.cross(HD, d); K.rock(HB + HD * (.060 + .012 * np.sin(i * 2.2)) + d * .146 * H, np.stack([u, HD, d], 1), (.045 * H, .040 * H, .026 * H), 'head', hewnpaint(i + 40, base=(-9, -8), moss=.35, seat=True), False, 110, seed=70 + i, tilt=5.); d[0] > -.02 and SEAT.append((HB + HD * .060 + d * .146 * H, np.stack([u, HD, d], 1), np.array([.045, .040, .026]) * H))
# ================================================================ face stones: a brow like a lintel over each eye, a cheek stone, ears cut from slate
def on(q, d, up, sz, bone, seed, moss=1., tris=240, off=.012, tilt=6.):
    p, n = K.hit(h(*q), V(*d), .7); u = unit(V(*up) - n * np.dot(V(*up), n)); R_o = np.stack([np.cross(u, n), u, n], 1); c_o = ek.sink(K, p, n, R_o, V(*sz) * H); SEAT.append((c_o, R_o, V(*sz) * H)); K.rock(c_o, R_o, V(*sz) * H, bone, hewnpaint(seed, base=(-9, -8), moss=moss, seat=True), True, tris, seed=seed, tilt=tilt)
on((.05, .108, .165), (.86, .50, .10), (-.35, .9, .10), (.158, .036, .050), 'head', 91, 1., off=-.004, tilt=4.); on((0, -.085, -.02), (1, -.10, .05), (0, 1, -.25), (.085, .110, .030), 'head', 93, .8); on((.06, .10, -.13), (.4, 1, -.1), (0, 0, 1), (.085, .080, .034), 'head', 95, 1.3)
for bn, q, L_, w in (('head', (.140, .160, -.150), .420, .078),):
    p = h(*q); d = unit(V(.60, .80, -.10)); f_ = unit(V(.25, .0, 1.) - d * np.dot(V(.25, 0, 1.), d)); K.rock(p + d * L_ * .42 * H, np.stack([np.cross(d, f_), d, f_], 1), (w * H, L_ * .52 * H, .026 * H), bn, hewnpaint(97, base=(-9, -8), moss=.5, seat=True), True, 220, seed=98, tilt=5., point=1.5)
    SEAT.append((p + d * L_ * .42 * H, np.stack([np.cross(d, f_), d, f_], 1), V(w, L_ * .52, .026) * H))
HAIR = ek.hairlines(K, [[(-.035, .070), (-.070, .125), (-.066, .190), (-.104, .245), (-.118, .320)], [(-.068, .150), (-.112, .176), (-.158, .168), (-.196, .205)], [(-.150, .055), (-.172, .105), (-.212, .128)]])      # the light shows in the cheek too, thin as a hair
LICH = [(K.hit(h(0, y, z), V(1, .10, -.05), .7)[0], r_) for y, z, r_ in ((.052, -.030, .042), (.020, -.085, .030), (-.225, .030, .036), (-.130, .400, .024))]
# ================================================================ feet: three toe stones, a cuff above
for bone, j in (('fcR', F_[3]), ('bcR', R_[3])):
    for a in (-.80, 0, .80): d = V(np.sin(a), 0, np.cos(a)); K.rock(V(j[0], .076, j[2] + .010) + d * V(.128, 0, .140), np.stack([V(d[2], 0, -d[0]), V(0, 1, 0), d], 1), (.070, .080, .058), bone, hewnpaint(int(110 + a * 5), base=(-9, -8), moss=.35), True, 130, seed=int(120 + a * 5), tilt=9.)
for i in range(3): c = lerp(T[i], T[i + 1], .55); d = unit(T[i + 1] - T[i]); K.rock(c + V(0, 0, 0), np.stack([V(1, 0, 0), d, np.cross(V(1, 0, 0), d)], 1), (.070 - .008 * i, .060, .066 - .008 * i), f'tail{i}', hewnpaint(150 + i, base=(-9, -8), moss=.6), False, 120, seed=160 + i, tilt=7.)
# ================================================================ the parted storm: two banks of dust that still hang where it broke through
B('veilR', 'root', V(.9, .5, -.9)); B('veilL', 'root', V(-.9, .5, -.9)); g = np.random.default_rng(8)
GR_ = ['#1b1f42', '#343c72', '#5f6aa4', '#a4add2']; K.pal('dust', ['#8f6aa8', '#eaa05a', '#ffc566', '#ffe2a0', '#fffbe6'], glow=(.05, .55), rough=.9); K.pal('dust2', ['#7a5ca6', '#d9885a', '#ffb04c', '#ffd388', '#fff3cf'], glow=(.05, .45), rough=.9)
for i in range(11): t = g.random(); q = V(1.15 + .45 * g.random(), .35 + 1.1 * g.random(), -.3 - 1.9 * t); K.rock(q, rot(*g.uniform(-90, 90, 3)), np.array([1, .8, .7]) * (.022 + .034 * g.random() ** 2), 'veilR', hewnpaint(170 + i, base=(-9, -8), moss=.4), True, 40, seed=180 + i)
# ---- the storm in the horn pulls the ground up: glowing grit and little stones wind round it, from the hoop to the tip, and never stop
HQ = catmull(np.array(HC), 60); TQ_ = unit3(np.gradient(HQ, axis=0)); B('ring1', 'head', HQ[26]); gd = np.random.default_rng(14); hadd = lambda v, f, fn, bone, mirror=False: (STONE.append((fn, mirror)), K.parts.append(((v, f, np.full(len(v), len(STONE) - 1.)), 7, bone, mirror)))
for arm in range(2):
    for i in range(30):
        t = (i + gd.uniform(-.3, .3) + .5) / 30; k = int(np.clip(4 + t * 50, 0, 59)); ax = TQ_[k]; s1 = unit(V(1, 0, 0) - ax * ax[0]); s2 = np.cross(ax, s1); an = arm * 3.1416 + t * 6.283 * 1.35; rr = lerp(.215, .105, t) * (1 + .14 * np.sin(i * 1.9)) * H; c = HQ[k] + (s1 * np.cos(an) + s2 * np.sin(an)) * rr; z = .007 + .021 * gd.random() ** 2.2 * (1.2 - .6 * t)
        ek.rock(hadd, c, z, 'ring1', seed=600 + arm * 40 + i, cols=GR_ if i % 4 == 0 else ['#c8560e', '#ff9a22', '#ffc85a', '#fff0b8'], green=.4 if i % 4 == 0 else 0., light=1., crack=0. if i % 4 == 0 else .9, n=7, bevel=0)
# ================================================================ the floor bursts under it
B('perch', 'root', [0, 0, 0]); add = lambda v, f, fn, bone, mirror=False: (STONE.append((fn, mirror)), K.parts.append(((v, f, np.full(len(v), len(STONE) - 1.)), 7, bone, mirror))); GR = ['#1b1f42', '#343c72', '#5f6aa4', '#a4add2']
ek.ground(add, [(.425, .56), (-.425, .42), (.395, -.78), (-.395, -.58)], R=1.02, centre=(0, -.05), n=70, lift=.075, ring=.66, cols=GR, green=.35, seed=8, foot=.20, width=.036)
for i, (a, hh, w_, k_) in enumerate(((96, .30, .13, 1.0), (124, .47, .17, 1.05), (150, .34, .13, 1.12), (176, .56, .19, 1.04), (203, .38, .14, 1.12), (229, .60, .19, 1.02), (256, .33, .13, 1.06), (281, .50, .17, 1.10), (306, .27, .12, 1.0), (334, .17, .10, 1.02), (2, .12, .09, 1.06), (30, .10, .085, 1.08), (58, .13, .10, 1.10), (78, .19, .10, 1.16))):      # each one is a slab from below, still hot where it left the ground
    a = np.radians(a); d = V(np.sin(a), 0, np.cos(a)); c = d * V(1.16, 0, 1.42) * k_ + V(0, 0, -.08); lean = .22 + .16 * np.sin(i * 2.3); up = unit(V(0, 1, 0) + d * lean); tg = unit(np.cross(up, d)); K.rock(c + up * hh * .72, np.stack([tg, up, np.cross(tg, up)], 1), (w_, hh, w_ * .58), 'perch', hewnpaint(200 + i, base=(-.02, .10 + .10 * hh), moss=.8), False, 230, seed=300 + i, tilt=8.)
    for q in (-1, 1): b_ = c + tg * q * w_ * 1.25 + d * .05; ek.rock(add, b_ + V(0, .035, 0), w_ * .42, 'perch', seed=500 + i * 2 + q, cols=GR, green=.4, light=1.)
ek.pebbles(add, 26, R=(.62, 1.25), y=(.04, .75), size=(.016, .052), seed=12, cols=GR, green=.5)
# ================================================================ colour that stays on the head, pose
MK = [K.m_head('#7f8cc8', (0, -.10, .505), (.16, .12, .14), .5), K.m_head('#0f1030', tuple(EO), (.140, .105, .140), .8)]
class _: pass
K.keep = lambda A, N, q, P: smooth(1.1, .8, np.linalg.norm((q - V(*EO)) / V(.140, .100, .140), axis=1)) * .35 + smooth(1.12, .88, np.linalg.norm((q - V(0, -.11, .515)) / V(.16, .11, .12), axis=1)) * .40
K.coat('#262a5c', '#2f356e', '#4a5494', 'plain', .050, 1., tone=.14, rough=.7, mouthc='#5a1c10', marks=MK)
def step(J, dz, dy=0., toe=0.):
    R = lambda p, d: V(0, d[1] * np.cos(p) - d[2] * np.sin(p), d[1] * np.sin(p) + d[2] * np.cos(p)); D = [J[i + 1] - J[i] for i in range(3)]; goal = J[3] - J[0] + V(0, dy, dz); fn = lambda q: np.r_[(R(q[0], D[0]) + R(q[0] + q[1], D[1]) + R(toe, D[2]) - goal)[1:] * 20, q * .02]; a, c = least_squares(fn, [0., .05]).x; return [a, 0, 0], [c, 0, 0], [toe - a - c, 0, 0]
P_ = dict(chest=[.03, .02, 0], neck=[.10, .02, 0], head=[.02, .02, -.04], tail0=[.35, 0, 0], tail1=[.10, .15, 0], tail2=[-.15, .2, 0])
for n, J, dz, dy, toe in (('fR', F_, .12, 0., 0.), ('fL', F_, -.02, .13, .35), ('bR', R_, -.12, 0., 0.), ('bL', R_, .08, 0., 0.)):
    for q, r in zip('abc', step(J, dz, dy, toe)): P_[n[0] + q + n[1]] = r
K.pose = P_; print('hard tris', sum(len(q[0][1]) * (1 + bool(q[3])) for q in K.parts), 'parts', len(K.parts))
from wonder import wonder
def amberlight(A, N, q, P):      # the light body between the stones: only the skin itself, never the stones that hang over it, and not the head
    m = np.zeros(len(P)); i = np.nonzero(q[:, 2] < -.10)[0]
    for a in range(0, len(i), 200000): j = i[a:a + 200000]; m[j] = smooth(.020, .008, np.abs(field(CORE, P[j]))) * smooth(-.12, -.34, q[j, 2])
    return m, 0
wonder(K, sky='amber', window=[amberlight], colors=['#6a2212', '#ee8a1e', '#ffe6a4'], zoom=1.0, ends=[('dust', .45), ('dust2', .45)], into='light', flow=['dust', 'dust2'], trace='dust', power=tuple(lerp(HC[2], HC[3], .5)), reach=.42)
K.save(res=.0085, tris=34000)
