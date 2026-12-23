"""EARTH 5. CAMELAYA, the Two Mountains. Bactrian camel: the desert range that walks. It is proud and slow, so it is seen from below: head carried high on a
long swan-like bend, half closed eyes behind double lashes, looking down its nose while it chews.
Two humps are two peaks of layered rock. They grow out of the back like real humps, spurs running down into the wool, snow on the summits, goat paths in
switchbacks so thin that you understand how big the mountains are. Habitat: sand desert. The legs are columns of banded sandstone, worn by the wind into ledges,
and stand on soft two-toed pads as wide as plates. Famous feature: the humps, twice life size.
Ring: the sun stands exactly between the peaks as at noon, a gold ring held by both slopes; its light runs down the flanks as rings of weaving, a saddle that grows in the wool.
Motif: the peak (humps, woven rows of little snow mountains, fringe). 60 sand wool / 30 rock and sandstone bands / 10 brick, plum and gold round the sun."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.optimize import least_squares
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.ndimage import gaussian_filter1d
from skimage.measure import marching_cubes
GLOW = '#ffc24a'; DR = bool(os.environ.get('DRAFT')); QK = float(os.environ.get('QK', 0)); X = hexc
# ================================================================ tools: stone that grows on the skin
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
def abx(P): return np.c_[np.abs(P[:, 0]), P[:, 1:]]
def hash1(*k): h = 0; h = sum((np.asarray(q).astype(np.int64) + 57) * m for q, m in zip(k, (73856093, 19349663, 83492791))); return ((h ^ (h >> 13)) * 1103 % 100003) / 100003.
STONE = []
class Camel(Beast):
    def drop(s, A, q, d):
        """Same as the library one, but all rays in one go."""
        t = np.linspace(.16, -.16, 220) * s.H; q = np.asarray(q, float); f = field(A, (q[:, None] + d * t[None, :, None]).reshape(-1, 3)).reshape(len(q), -1) < 0; i = np.argmax(f, 1); return q + d * np.where(f.any(1), t[i], 0.)[:, None]
    def slabon(s, reg, thick, bone, box, paint, tris=5000, mirror=False, round_=.022, sink=.012, ang=24.):
        """Stone grown on the skin. reg(P) < 0 inside its outline (metres), thick(P) its height above the skin. mirror=False: reaches over the middle line."""
        r = QK or (.0115 if DR else .0070); A = s.base; lo, hi = V(*box[0]), V(*box[1]); lo[0] = lo[0] if mirror else 0.; n = np.ceil((hi - lo) / r).astype(int) + 1; m = 4; nc = n // m + 2; g = np.stack(np.meshgrid(*[lo[i] + (np.arange(nc[i]) + .4) * r * m for i in range(3)], indexing='ij'), -1).reshape(-1, 3); fc = field(A, g).reshape(nc)
        near = np.kron(np.abs(fc - .04) < .09 + r * m * 1.8, np.ones((m, m, m), bool))[:n[0], :n[1], :n[2]]; ix = np.argwhere(near); P = lo + ix * r; q = reg(P); k = q < r * 4; ix, P, q = ix[k], P[k], q[k]; d = np.full(n, .05, np.float32); fb = field(A, P); d[tuple(ix.T)] = smax(fb - thick(P), q, round_)
        full = d if mirror else np.concatenate([d[:0:-1], d], 0); v, f, _, _ = marching_cubes(full, 0.); v = v * r + V(lo[0] if mirror else -(n[0] - 1) * r, lo[1], lo[2]); f = f[(field(A, v)[f] > -sink).any(1)]; u, iv = np.unique(f, return_inverse=True); s.stone(v[u], iv.reshape(f.shape), bone, paint, tris, mirror, ang, s.base)
    def stone(s, v, f, bone, paint, tris=5000, mirror=False, ang=24., body=None, keep=False):
        t = int(tris * (.5 if DR else .62)); v, f = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=t, agg=3) if len(f) > t else (v, f); v = np.asarray(v, float); f = np.asarray(f); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); c = v[f].mean(1); g = grads(body, c) if body is not None else c - v.mean(0); f = f if keep or (nn * g).sum() > 0 else f[:, ::-1]
        v, f = harden(v, f, ang); STONE.append(paint); s.parts.append(((v, f, np.full(len(v), len(STONE) - 1.)), 7, bone, mirror))
    def solid(s, fn, lo, hi, bone, paint, tris, ang=26.):
        """Any distance function as a stone, over the middle line."""
        r = QK or (.0105 if DR else .0062); lo, hi = V(*lo), V(*hi); lo[0] = 0; n = np.ceil((hi - lo) / r).astype(int) + 1; g = np.stack(np.meshgrid(*[lo[i] + np.arange(n[i]) * r for i in range(3)], indexing='ij'), -1).reshape(-1, 3); d = fn(g).reshape(n); v, f, _, _ = marching_cubes(np.concatenate([d[:0:-1], d], 0), 0.); v = v * r + V(-(n[0] - 1) * r, lo[1], lo[2])
        c = v[f].mean(1); e = 1e-3; g = np.stack([fn(abx(c + np.eye(3)[i] * e)) - fn(abx(c - np.eye(3)[i] * e)) for i in range(3)], 1); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (nn * g).sum() > 0 else f[:, ::-1]; s.stone(v, f, bone, paint, tris, ang=ang, keep=True)
    def _hard(s, k, P, sv, N, ed):
        if k != 7: return super()._hard(k, P, sv, N, ed)
        n = len(P); c, h, r, e = np.zeros((n, 3)), np.zeros(n), np.full(n, .7), np.zeros((n, 3)); i = np.round(sv).astype(int)
        for j in np.unique(i): z = i == j; c[z], h[z], r[z], e[z] = STONE[j](P[z], N[z])
        return c, h, r, e
    def _skin(s, P, N):
        """Wool, sandstone from the knees down, and round the sun the weaving."""
        c, h, r, e = super()._skin(P, N); A = abx(P); q = hq(P); n1 = noise3(A, 45., 2) - .5; n2 = noise3(A, 5., 3) - .5; c = c * (1 + .14 * n1 + .20 * n2)[:, None]
        cs, hs, m = strata(A); c = mix(c, cs, m); h = h * (1 - m) + hs * m; cb, hb, mb = weave(A, N); c = mix(c, cb, mb * .95); h = h * (1 - .8 * mb) + hb * mb
        # face: short hair, bare lips, closed slits for nostrils, one lip line
        dy = (P[:, 1] - s.my(P)) / s.H; on = smooth(MZ[0], MZ[0] + .05, q[:, 2]) * smooth(MZ[1] + .02, MZ[1] - .01, q[:, 2]); ln = np.exp(-(dy / .0075) ** 2) * on; lp = np.exp(-((dy + .024) / .014) ** 2) * on; up = np.exp(-((dy - .022) / .012) ** 2) * on; c = mix(c, X('#8a5848'), .5 * np.maximum(lp, up * .7)); c = mix(c, X('#24120e'), ln * .92); h = h - .0034 * ln + .0016 * lp + .0010 * up
        ph = np.exp(-(q[:, 0] / .0075) ** 2) * smooth(.60, .64, q[:, 2]) * smooth(-.045, -.070, q[:, 1]) * (dy > 0); c = mix(c, X('#3a1d16'), ph * .85); h = h - .003 * ph      # the split upper lip
        nq = (q - V(*NOS)) @ NR; w_ = np.abs(nq[:, 0] + .10 * nq[:, 1] ** 2 / .03) ; nl = smooth(1.15, .75, np.linalg.norm(nq / V(.0105, .036, .05), axis=1)); c = mix(c, X('#1c0d0a'), nl * .95); h = h * 1.
        wr = smooth(.72, .98, np.abs(np.sin((q[:, 2] - .35 * q[:, 1]) * 46 + 2 * noise3(A, 7., 2)))) * smooth(.36, .46, q[:, 2]) * (A[:, 1] > 1.3) * smooth(.02, -.04, q[:, 1]); c = c * (1 - .16 * wr)[:, None]; h = h - .0012 * wr
        return c, h, r, e
K = Camel('earth_05'); b = K.b; B = b.bone; K.shade = (.52, .40, .40)
def stonecol(A, N, pal, seed, d=None):
    f1 = facet(A, 4., seed); w = noise3(A, 4., 4) - .5; g = noise3(A, 26., 3) - .5; v = .50 + .30 * f1 + .55 * w + .30 * g + .12 * N[:, 1]; P0, P1, P2, P3 = [np.asarray(q) for q in pal]; c = mix(P0, P1, smooth(.0, .42, v)[:, None] if P0.ndim > 1 else smooth(.0, .42, v)); c = mix(c, P2, smooth(.40, .85, v)); pit = smooth(.70, .78, noise3(A + 3, 30., 2)); sp = noise3(A, 70., 2) - .5
    return c * (1 + .34 * sp - .26 * pit)[:, None], .0030 * sp + .004 * g - .003 * pit
# ================================================================ the plan: two peaks and the sun between them
BY = 1.215; CS = V(0, 1.455, -.085); PEAK = [(.255, .600, .350, .275), (-.435, .525, .340, .265)]      # middle z, height above the back, half length, half width
LAY = np.array([0, .035, .055, .105, .130, .150, .205, .240, .258, .310, .345, .400, .425, .445, .500, .540, .562, .62, .66, .70]); LC = [X(q) for q in ('#8e6040', '#d8a870', '#b9774a', '#e2bd86', '#94564a', '#cf9a62', '#a9583a', '#deb880', '#c08452', '#d9b27a', '#9a5a50', '#cb9460', '#e4c492', '#b06c46', '#d6aa72', '#bb7b4e', '#deba84', '#c99660', '#d8b078', '#dcb377')]
def layers(y):
    """Sandstone: beds of different thickness and hardness. Returns colour, how far the bed stands out, dark joint."""
    i = np.clip(np.searchsorted(LAY, y) - 1, 0, len(LAY) - 2); t = (y - LAY[i]) / (LAY[i + 1] - LAY[i]); w = LAY[i + 1] - LAY[i]; j = np.minimum(t, 1 - t) * w; return np.array(LC)[i], (hash1(i, i * 0 + 4, i * 0) - .4), smooth(.0045, .0010, j)
def strata(A):
    w = noise3(A, 5., 3) - .5; y = A[:, 1] + .070 * w + .10 * (A[:, 2] * .35 + A[:, 0] * .2) * .4; c, o, l = layers(y); f = noise3(A * V(1, 5, 1), 16., 3) - .5; g = noise3(A, 60., 2) - .5; c = c * (1 + .22 * f + .16 * g)[:, None] * (1 - .45 * l)[:, None]; m = smooth(.740, .500, A[:, 1] + .16 * (noise3(A, 9., 3) - .5)) * (A[:, 2] > -.86); return c, .0060 * o + .0022 * f + .0012 * g - .0030 * l, m
def woolm(A):
    """Where the long wool grows: throat, chest, forearms. The coat under it is dark, so gaps read as depth."""
    d, j = cKDTree(NC).query(A); T_ = unit3(np.gradient(NC, axis=0))[j]; u = np.c_[np.zeros(len(A)), T_[:, 2], -T_[:, 1]]; u = u * np.where(u[:, 2] - .5 * u[:, 1] > 0, 1., -1.)[:, None]; v = A - NC[j]; m = smooth(.30, .52, (v * u).sum(1) / (np.linalg.norm(v, axis=1) + 1e-6)) * smooth(3, 5, j) * smooth(24.5, 23, j) * (A[:, 2] > .50)
    q = A - lerp(F_[0], F_[1], .62); return np.maximum(m, smooth(1.1, .9, np.linalg.norm(q / V(.12, .10, .14), axis=1)) * (A[:, 1] < .90))
CR, BR, PL, GO, WH = [X(q) for q in ('#f0dcb4', '#a8432a', '#6e3a58', '#e0a030', '#f7fafc')]
def weave(A, N):
    """Rings of weaving round the sun: gold, little snow mountains, diamonds, a zigzag, and a fringe of points."""
    y, z = A[:, 1] - CS[1], A[:, 2] - CS[2]; rho = np.hypot(y, z) + .010 * (noise3(A, 4., 2) - .5); ph = np.arctan2(z, -y); tri = lambda n: 1 - np.abs(((ph / np.pi * n) % 1) * 2 - 1); v = lambda a, b_: np.clip((rho - a) / (b_ - a), 0, 1); c = np.broadcast_to(GO, (len(A), 3)).copy(); bg = lambda a, col: np.where((rho > a)[:, None], col, c)
    sl = lambda x, k=.10: smooth(-k, k, x); ray = tri(30) > .5; c = np.where((ray & (rho < .215))[:, None], BR, c); c = bg(.215, CR); q = 1 - v(.225, .300); t = tri(16); mt = sl(t - q, .05) * (rho > .222); c = mix(c, BR, mt); c = mix(c, WH, mt * (q > .58)); c = bg(.300, PL); c = bg(.314, BR); q = v(.314, .392); d = np.abs(tri(14) - .5) * 2 * 0 + (1 - tri(14)) + np.abs(q * 2 - 1); dm = sl(.86 - d, .05) * (rho > .314); c = mix(c, CR, dm); c = mix(c, PL, sl(.62 - d, .05) * (rho > .314)); c = mix(c, GO, sl(.28 - d, .05) * (rho > .314)); c = bg(.392, CR); c = bg(.404, PL); q = v(.404, .462); zz = np.abs(q - .22 - .56 * tri(20)); c = mix(c, GO, sl(.17 - zz, .05) * (rho > .404)); c = bg(.462, CR); c = bg(.474, BR)
    th = np.sin(rho * 6.283 / .0105) * np.sin(ph * rho * 6.283 / .0125); c = c * (1 + .13 * th + .20 * (noise3(A, 30., 2) - .5))[:, None]; end = .492 + .040 * tri(20); m = smooth(.004, -.004, rho - end) * (np.abs(ph) < 1.42) * (A[:, 1] > .70); return c, .0017 * th + .0030 * m, m
# ================================================================ body: deep chest, high narrow loins, long legs
H = K.H = .73; K.S, K.L, K.G, K.leg = 1.15, .6, .3, .9; K.hc = V(0, 1.800, 1.250); h = K.h; hq = lambda P: (abx(P) - K.hc) / H; N = [V(0, .985, .66), V(0, .955, .86), V(0, 1.115, 1.045), V(0, 1.390, 1.110), V(0, 1.640, 1.110)]; K.nk = N; K.nb = N[0]
T = K.tail = [V(0, 1.085, -.780), V(0, 1.000, -.860), V(0, .890, -.895), V(0, .770, -.905), V(0, .660, -.905), V(0, .560, -.900)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.02, -.42]); B('spine', 'hips', [0, 1.03, -.08]); B('chest', 'spine', [0, 1.02, .25]); p = 'chest'
for i in range(4): p = B(('neck', 'neck1', 'neck2', 'neck3')[i], p, N[i])
B('head', p, h(0, -.02, -.12)); B('jaw', 'head', h(0, -.12, .02)); p = 'hips'
for i in range(5): p = B(f'tail{i}', p, T[i])
F_ = [V(.160, .960, .440), V(.195, .745, .400), V(.180, .430, .440), V(.180, .120, .425), V(.180, .045, .470)]; R_ = [V(.135, 1.040, -.500), V(.195, .770, -.430), V(.180, .500, -.660), V(.180, .125, -.600), V(.180, .045, -.555)]; K.fr, K.bk = F_, R_
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1)
    for n_, L_, par in (('f', F_, 'chest'), ('b', R_, 'hips')):
        for i, z in enumerate('abcd'): B(n_ + z + c, par if i == 0 else n_ + 'abcd'[i - 1] + c, L_[i] * m)
b.ell('chest', [0, .985, .410], [.245, .310, .340], .10); b.ell('spine', [0, 1.015, .02], [.262, .268, .44], .12); b.ell('hips', [0, 1.050, -.470], [.205, .215, .310], .10); b.ell('chest', [0, .800, .450], [.120, .130, .180], .08)
for (z, hh, l, w), bn in zip(PEAK, ('chest', 'hips')): b.ell(bn, [0, BY - .010, z], [w * .80, .115, l * .86], .09)      # the humps begin in the back itself
NR_ = [.215, .172, .150, .124, .112]; bn = ['chest', 'neck', 'neck1', 'neck2', 'neck3']; NC = catmull([V(0, 1.02, .46)] + N + [h(0, -.02, -.10)], 25); nr = np.interp(np.linspace(0, 1, 25), np.linspace(0, 1, 7), [.250, .215, .172, .148, .124, .112, .110])
for i in range(24): t = i / 24 * 6; b.slab(['chest', 'chest', 'neck', 'neck1', 'neck2', 'neck3'][min(5, int(t))], NC[i], NC[i + 1], nr[i] * .80, nr[i + 1] * .80, unit(np.cross(NC[i + 1] - NC[i], V(1, 0, 0))), 1.24, .05)
b.cap('hips', V(0, 1.09, -.66), T[0], .090, .046, .07)
for i in range(5): b.cap(f'tail{i}', T[i], T[i + 1], (.044, .034, .028, .024, .022)[i], (.034, .028, .024, .022, .012)[i], .03)
# ================================================================ head: long and level, high brow, soft lips that hang a little
c_, e_ = K._c, K._e; MZ = (.300, .655)
e_('head', (0, .015, -.05), (.158, .172, .220), .06); e_('head', (0, .100, .02), (.110, .080, .160), .06); c_('head', (0, .040, .08), (0, .005, .32), .138, .100, .06); c_('head', (0, .005, .32), (0, -.035, .53), .100, .080, .05); c_('head', (0, .110, .12), (0, .050, .50), .046, .036, .05); e_('head', (.082, -.070, .06), (.070, .110, .130), .05); c_('head', (.075, .125, .110), (.140, .105, .040), .032, .036, .04)
e_('head', (0, -.022, .580), (.068, .048, .060), .04); e_('head', (.030, -.074, .560), (.050, .054, .078), .045); e_('head', (.050, -.018, .565), (.032, .030, .056), .025)
b.chain('jaw', [h(0, -.105, -.02), h(0, -.130, .28)], [.110 * H, .062 * H], .06 * H); c_('jaw', (0, -.128, .28), (0, -.146, .500), .058, .042, .008); e_('jaw', (0, -.158, .550), (.045, .030, .058), .020)
K.my = lambda P: K.hc[1] + H * np.interp((P[:, 2] - K.hc[2]) / H, [.0, .30, .42, .54, .66], [-.080, -.088, -.106, -.122, -.126]); K.nz = .66;  K.freeze(); p, n = K.hit(h(0, -.020, .575), V(.80, .10, .60), .5); NOS = tuple((p - K.hc) / H); NR = np.stack([unit(np.cross(V(0, 1, .55), n)), unit(np.cross(n, np.cross(V(0, 1, .55), n))), n], 1); print('nostril', np.round(NOS, 3), n.round(2)); b.cut('head', p, V(.0075, .034, .016) * H, .008 * H, np.stack([unit(np.cross(V(0, 1, .55), n)), unit(np.cross(n, np.cross(V(0, 1, .55), n))), n], 1)); K.freeze()
ED = unit(V(.86, .06, .50)); p, n = K.hit(h(0, .070, .165), ED, .5); EO = (p - K.hc) / H; print('eye', EO.round(3), n.round(2)); b.cut('head', h(*(EO + ED * .014)), V(.080, .024, .066) * H, .034 * H, align(ED)); b.ell('head', h(*(EO - ED * .040)), V(.082, .038, .070) * H, .014 * H, align(ED)); K.freeze()
EYES['proud'] = [(-1.00, -.20), (-.62, .10), (-.05, .20), (.50, .16), (1.00, -.04), (.74, -.34), (.28, -.58), (-.22, -.62), (-.72, -.48)]
K.look('proud', at=tuple(EO - ED * .004), look=tuple(ED), size=.074, top='#1a0c06', low='#8a4f22', tilt=-4, lid=.022, slit=.56, tall=.60, iris=(.0, -.10, .80), glow=.12, lash='#2a160e', pupil='#070303'); D0 = K.dec[-1]; D0['paint'].update(edge=.055)
def lid(pts, k, r):
    c = catmull(np.c_[np.array(pts) * k, np.zeros(len(pts))], 12)[:, :2]; q = K.drop(b.arrays(), D0['o'] + (D0['u'] * c[:, :1] + D0['v'] * c[:, 1:]) * D0['z'], D0['d']); R_l = r * H * np.sin(np.linspace(.35, np.pi - .35, len(q))) ** .6
    for i in range(len(q) - 1): b.cap('head', q[i] - D0['d'] * R_l[i] * .45, q[i + 1] - D0['d'] * R_l[i + 1] * .45, R_l[i], R_l[i + 1], .010 * H)
lid([(-1.04, -.28), (-.70, -.56), (-.16, -.74), (.38, -.68), (.94, -.30)], 1.26, .010); lid([(-1.06, .10), (-.62, .52), (-.02, .68), (.56, .60), (1.04, .26)], 1.22, .012)
b.slab('head', h(.115, .130, -.090), h(.172, .205, -.125), .034 * H, .040 * H, unit(V(.35, -.10, .93)), .42, .02 * H); b.slab('head', h(.172, .205, -.125), h(.205, .262, -.140), .040 * H, .016 * H, unit(V(.35, -.10, .93)), .42, .008 * H); b.cut('head', h(.178, .212, -.098), V(.018, .042, .012) * H, .010 * H, align(V(.045, .070, -.025)))
# ================================================================ legs: long columns; hard beds stand out as ledges, the knees are the thickest
def leg(n, P, r, ks):
    b.cap(n + 'aR', P[0], P[1], r[0], r[1], .08); b.cap(n + 'bR', P[1], P[2], r[1], r[2], .05); b.cap(n + 'cR', P[2], P[3], r[2] * .92, r[3], .03); b.cap(n + 'dR', P[3], P[4], r[3], r[3] * 1.05, .03); b.ell(n + 'bR', P[2] + V(0, .01, .008), [r[2] * 1.18, .062, r[2] * 1.22], .03)
    f = P[4]; b.ell(n + 'dR', f + V(0, .006, -.008), [.092, .050, .092], .035)
    for sx in (-1, 1): b.ell(n + 'dR', f + V(sx * .042, -.004, .040), [.062, .040, .070], .020, rot(0, sx * 14))
    b.cut(n + 'dR', f + V(0, .006, .112), [.006, .06, .040], .012); return [f + V(sx * .055, .004, .102) for sx in (-1, 1)]
b.ell('chest', [.170, .900, .420], [.105, .210, .165], .08, rot(8)); FT = leg('f', F_, [.108, .084, .062, .050], [(.560, 1.05), (.330, 1.10), (.215, 1.12)]); b.ell('hips', [.150, .930, -.480], [.105, .210, .185], .08, rot(-10)); BT = leg('b', R_, [.115, .086, .062, .050], [(.610, 1.05), (.385, 1.10), (.250, 1.12)])
K.pal('nail', ['#4a2a20', '#8a5a40', '#d0a070', '#f0d6a6'], rough=.5)
for bn, Q in (('fdR', FT), ('bdR', BT)):
    for q in Q: K.hard2([q - V(0, -.004, .034), q + V(0, .008, -.012), q + V(0, -.002, .006), q + V(0, -.016, .014)], [.024, .031, .026, .006], 'nail', bn, flat=.62, n=10, seg=10, up=(0, 1, 0))
# ================================================================ wool: crown, beard, chest and forearms, the long hair a Bactrian keeps in winter
K.freeze(); K.pal('frb', ['#5a1f14', '#8e3622', '#bd5a38', '#e8a070']); K.pal('frp', ['#3a1c2e', '#5e304a', '#8a4a6a', '#c890ac'])
K.freeze(); r_g = np.random.default_rng(4); K.pal('wool', ['#3c2114', '#6a4128', '#9a6a40', '#cf9f64'], rough=.80); NW = [0]
def wool(p, n, d, L_, w, bone, lift=.012, side=0., mirror=True, out=0.):
    """One pointed strand of the winter coat; many of them in rows that overlap make one hanging mass."""
    d = unit(V(*d)); n = unit(np.asarray(n, float)); d = unit(d - n * min(0, np.dot(d, n))); sd = np.cross(d, n); K.hard2([p - n * w * .4 - d * w * .5, p + d * L_ * .30 + n * lift, p + d * L_ * .66 + n * lift * 1.1 + sd * side * L_ * .10, p + d * L_ + n * (lift * .5 + out * L_) + sd * side * L_ * .28], [w * .70, w, w * .74, w * .05], 'wool', bone, mirror, flat=.50, n=8, seg=6, up=sd); NW[0] += 84 * (1 + mirror)
for a in np.linspace(0, 3.1416, 9):      # the crown: a mop that falls over the brow, the ears and the nape
    for k_ in range(3): p, n = K.hit(h(0, .02, -.02), V(np.sin(a) * (.16 + .20 * k_), 1, np.cos(a) * (.14 + .22 * k_)), .5); m_ = .02 < a < 3.1; p = p if m_ else p * V(0, 1, 1); wool(p, n, V(np.sin(a), -.10 - .25 * k_, np.cos(a) * 1.0), (.150 - .018 * k_) * r_g.uniform(.85, 1.15), .021, 'head', .022, r_g.uniform(-1, 1) * m_, m_)
nb_ = lambda t: ['chest', 'chest', 'neck', 'neck1', 'neck2', 'neck3'][min(5, int(t * 6))]
for r_, t in enumerate(np.linspace(.16, .95, 21)):      # the beard hangs from the throat down to the chest
    j = int(t * 24); d = unit(NC[min(24, j + 1)] - NC[max(0, j - 1)]); u = unit(np.cross(d, V(1, 0, 0))); u = u if u[2] - .5 * u[1] > 0 else -u; L_ = np.interp(t, [.16, .35, .55, .8, .95], [.17, .27, .29, .24, .15])
    for a in (np.arange(6) + .5 * (r_ % 2)) * .215: p, n = K.hit(NC[j], u * np.cos(a) + V(np.sin(a), 0, 0), .5); m_ = a > .01; p = p if m_ else p * V(0, 1, 1); wool(p, n, V(.06 * np.sin(a), -1, .02) - d * .22, L_ * (1 - .34 * a) * r_g.uniform(.82, 1.15), .023, nb_(t), .012, r_g.uniform(-1, 1) * m_, m_)
for r_, t in enumerate((.42, .60, .78)):
    for a in np.linspace(-1.5, 2.7, 13) + .16 * (r_ % 2):
        q = lerp(F_[0], F_[1], t); p, n = K.hit(q, V(np.sin(a), 0, np.cos(a)), .4)
        if np.linalg.norm(p - q) < .16: wool(p, n, V(.03 * n[0], -1, -.05), (.20 - .02 * r_) * r_g.uniform(.82, 1.15), .021, 'faR', .010, r_g.uniform(-1, 1))
for r_, t in enumerate((3.55, 3.85, 4.2, 4.6, 4.9)):
    q = lerp(T[int(t)], T[int(t) + 1], t % 1)
    for a in np.linspace(0, 3.1416, 5): d_ = V(np.sin(a), 0, np.cos(a)); m_ = .02 < a < 3.1; wool(q + d_ * .016, d_, V(d_[0] * .10, -1, d_[2] * .10), .17 * r_g.uniform(.85, 1.15), .017, 'tail4', .010, r_g.uniform(-1, 1) * m_, m_)
print('wool tris', NW[0])
K.pal('frc', ['#8a6a48', '#c0a078', '#e2c8a0', '#f6e6c6'], rough=.8)
for i, a in enumerate(np.linspace(-1.30, 1.30, 37)):      # fringe of the weaving: every point ends in a small tassel of wool
    q = CS + V(0, -np.cos(a), np.sin(a)) * (.500 + .014 * (i % 2)); p, n = K.hit(V(0, q[1], q[2]), V(1, 0, 0), .5); d = unit(V(.05, -np.cos(a) - .55, np.sin(a) * .7)); d = unit(d - n * np.dot(d, n)); sd = np.cross(d, n); L_ = (.105, .075)[i % 2] * (1 + .12 * np.sin(i * 5.3)); K.hard2([p - d * .014, p + d * L_ * .35 + n * .008, p + d * L_ + n * .003], [.0085, .0110, .0012], ('frb', 'frc', 'frp', 'frc')[i % 4], 'chest' if q[2] > .16 else 'spine' if q[2] > -.32 else 'hips', flat=.6, n=6, seg=6, up=sd)
K.freeze()
# ================================================================ lashes, two rows, the upper one long enough to keep out a sandstorm
K.pal('lash', ['#1c0d08', '#2a160e', '#4a2c1c'], rough=.6); up2 = catmull(np.c_[np.array([(-1.04, -.12), (-.62, .24), (-.05, .36), (.50, .32), (1.06, .04)]), np.zeros(5)], 60)[:, :2]; A_ = b.arrays()
for row, (n_, L_, o_) in enumerate(((10, .066, .0), (8, .046, .16))):
    for t in np.linspace(.10, .97, n_): c = up2[int(t * 59)] + V(0, o_, 0)[:2]; q = K.drop(A_, (D0['o'] + (D0['u'] * c[0] + D0['v'] * c[1]) * D0['z'])[None], D0['d'])[0]; k_ = (t - .45) * 1.3; d = unit(D0['d'] * .9 + D0['u'] * k_ + D0['v'] * (.10 + .25 * row)); l = L_ * H * (.75 + .5 * t); K.hard2([q - d * .004, q + d * l * .5 - D0['v'] * l * .10, q + d * l + D0['v'] * l * .12], [.0028, .0021, .0003], 'lash', 'head', n=7, seg=5)
# ================================================================ the peaks
SUB = [[(0, 0, 1., 1.36), (0, .42, .50, 1.0), (.44, .08, .52, 1.0), (.36, -.40, .40, 1.0), (.50, .48, .24, 1.0), (0, -.46, .36, 1.2), (.22, .20, .66, 1.40)], [(0, 0, 1., 1.40), (0, -.42, .52, 1.0), (.46, -.06, .48, 1.0), (.34, .40, .42, 1.0), (.50, -.46, .25, 1.0), (0, .46, .34, 1.2), (.20, -.20, .66, 1.45)]]      # side, along, height, steepness of every summit in the massif
def peak(P, k):
    """One massif: a main summit with shoulders and lower tops, every one a rough pyramid, so there are faces and ridges and no cone."""
    zc, hh, l, w = PEAK[k]; A = abx(P); Q = np.c_[A[:, 0], P[:, 1] * 0 + k * 3.1, A[:, 2]]; wx, wz = noise3(Q, 9., 3) - .5, noise3(Q + 5.3, 9., 3) - .5; x, z = A[:, 0] / w + .20 * wx, (A[:, 2] - zc) / l + .20 * wz; top = np.full(len(A), -9.)
    for j_, (cx, cz, hj, st) in enumerate(SUB[k]):
        d = np.full(len(A), -9.); a0 = j_ * 1.7 + k
        for i_ in range(5): a = a0 + i_ * 1.2566 + .35 * np.sin(j_ * 5.1 + i_ * 2.3); d = np.maximum(d, (x - cx) * np.sin(a) + (z - cz) * np.cos(a))
        d = np.maximum(d, .86 * np.hypot(x - cx, z - cz)); top = smax(top, hj - st * d * .98, .030)
    r_ = np.hypot(A[:, 0] / w, (A[:, 2] - zc) / l); rg = 1 - np.abs(noise3(Q, 13., 3) * 2 - 1); rg = np.clip((rg - .45) / .5, 0, 1); f = 1 - np.clip(top, 0, 1); top = top * hh + (.050 * (rg - .5) + .022 * (noise3(Q, 34., 3) - .5)) * (.42 + f); drop = .22 * (1 - np.sqrt(np.clip(1 - (A[:, 0] / .275) ** 2, 0, 1))) + 1.5 * np.clip(A[:, 0] - .25, 0, None); return np.maximum(top, .035 * rg * (r_ < 1.2)) - .30 * np.clip(r_ - .72 - .30 * rg, 0, None), r_, rg, A[:, 1] - BY + drop + .02
def snowline(P, k): top, r_, rg, y = peak(P, k); hh = PEAK[k][1]; return y - hh * (.60 + .20 * (rg - .5) + .22 * (noise3(abx(P), 11., 3) - .5))
def path(P, k):
    """Goat path: one thin ledge in switchbacks. Returns distance above it."""
    zc, hh, l, w = PEAK[k]; A = abx(P); t = np.arctan2(A[:, 0], (A[:, 2] - zc) * (1, -1)[k]) / np.pi; y = (A[:, 1] - BY) / hh + .060 * (noise3(A, 8., 2) - .5) * 2; d = np.full(len(A), 9.)
    for n_ in range(3): y_ = .06 + .165 * (n_ + (t if n_ % 2 else 1 - t)); q = (y - y_) * hh; d = np.where(np.abs(q) < np.abs(d), q, d)
    return d
def peaksdf(k):
    def fn(P): top, r_, rg, y = peak(P, k); sn = smooth(-.004, .012, snowline(P, k)); A = abx(P); fc = facet(A, 13., 5 + k); beds = .012 * (np.abs(((y / .052 + .6 * noise3(A, 5., 2)) % 1) - .5) * 2 - .5); d_ = path(P, k); lg = .008 * np.exp(-((d_ + .003) / .0065) ** 2) * (1 - sn); return smax((y - top - (1 - sn * .7) * (.030 * fc + beds) - .012 * sn) * .46 - lg, field(K.base, P) - np.interp(np.hypot((A[:, 0] + 1.1 * np.clip(BY - .035 - A[:, 1], 0, None)) / PEAK[k][3], (A[:, 2] - PEAK[k][0]) / PEAK[k][2]) - .22 * (rg - .5), [.50, .74, .92, 1.04], [.60, .13, .035, -.012]), .012)
    return fn
ROCK = [X(q) for q in ('#6b3f30', '#a86c48', '#d2a06c', '#f0d4a2')]
def peakpaint(k):
    def fn(P, N):
        A = abx(P); _, r_, rg, y = peak(P, k); c, h_ = stonecol(A, N, ROCK, 5 + k); q = (y / .72 * .70 + .06 * (noise3(A, 5., 2) - .5)) % .69; cl, o, l = layers(q); c = mix(c, cl * (.80 + .5 * (noise3(A, 20., 3) - .2))[:, None], .50); c = c * (1 - .30 * l)[:, None] * lerp(.72, 1.08, smooth(.1, .8, rg))[:, None]; sl_ = snowline(P, k); d_ = path(P, k); br = smooth(.35, .55, noise3(A + 2, 7., 2)); pt = np.exp(-(d_ / .0036) ** 2) * smooth(.0, -.02, sl_) * br; ed = np.exp(-((d_ - .010) / .005) ** 2) * smooth(.0, -.02, sl_); c = c * (1 - .28 * ed * br)[:, None]; c = mix(c, X('#f6e0b8'), pt * .75)
        sn = smooth(-.004, .004, sl_ + .30 * (np.clip(N[:, 1], 0, 1) - .45) * smooth(.12, .0, np.abs(sl_)) * .10); s_ = mix(X('#a9c0dc'), X('#f7fafc'), smooth(-.1, .55, N[:, 1] + .3 * (noise3(A, 18., 2) - .5))); c = mix(c, s_, sn); wl = smooth(.05, .0, y - .02 * noise3(A, 14., 2)) * .5; c = mix(c, X('#8a5c38'), wl); return c, h_ * (1 - sn) + .002 * sn * (noise3(A, 40., 2) - .5), lerp(.88, .62, sn), np.zeros((len(P), 3))
    return fn
for k, (bn, tr) in enumerate((('chest', 9000), ('hips', 8000))): zc, hh, l, w = PEAK[k]; K.solid(peaksdf(k), (0, .96, zc - l * 1.16), (w * 1.16, BY + hh * 1.10, zc + l * 1.12), bn, peakpaint(k), tr, 24.)
# ================================================================ the sun
def sunsdf(P):
    A = abx(P); y, z = A[:, 1] - CS[1], A[:, 2] - CS[2]; r_ = np.hypot(y, z); a = np.arctan2(z, y); t = 1 - np.abs(((a / 6.283 * 9) % 1) * 2 - 1); t2 = 1 - np.abs(((a / 6.283 * 9 + .5) % 1) * 2 - 1); out = .150 + .060 * np.clip((t - .30) / .70, 0, 1) ** 1.5 + .026 * np.clip((t2 - .55) / .45, 0, 1) ** 1.3; d = np.maximum(np.maximum(r_ - out, .108 - r_), A[:, 0] - (.032 - .020 * smooth(.142, .205, r_) - .010 * smooth(.122, .108, r_))); g = np.exp(-((r_ - .143) / .0035) ** 2) * .005; return d + g * (A[:, 0] > .012)
GOLD = [X(q) for q in ('#7a4412', '#d08a20', '#ffc84e', '#fff0b8')]
def sunpaint(P, N):
    A = abx(P); r_ = np.hypot(A[:, 1] - CS[1], A[:, 2] - CS[2]); n = noise3(A, 30., 3) - .5; v = .52 + .25 * N[:, 1] + .30 * n + .25 * N[:, 0]; c = mix(mix(GOLD[0], GOLD[1], smooth(0, .4, v)), GOLD[2], smooth(.4, .9, v)); gr = np.exp(-((r_ - .143) / .005) ** 2); c = c * (1 - .5 * gr)[:, None]; inn = smooth(.120, .108, r_); c = mix(c, GOLD[3], inn * .8); return c, .001 * n, np.full(len(P), .34), GOLD[2] * (inn * .85 + .05)[:, None]
K.solid(sunsdf, CS - V(0, .222, .222), CS + V(.040, .222, .222), 'spine', sunpaint, 3600, 30.)
# ================================================================ coat
K.coat('#c08a52', '#dcb377', '#a8713f', 'fur', .040, .8, tone=.16, gap=.30, rough=.84, bellyw=.35, marks=[
    K.m_head('#ecd0a0', (0, -.06, .52), (.13, .13, .20), .75), K.m_head('#a8743f', (0, .125, .22), (.05, .10, .30), .7), K.m_head('#8a5a34', (.150, .075, .165), (.085, .085, .110), .6), K.m_head('#6b4128', (.185, .215, -.095), (.030, .055, .040), .5), K.m_head('#a06a58', (0, -.125, .610), (.10, .050, .10), .6),
    (lambda A, N, q, P: (smooth(.10, .02, np.abs(A[:, 0])) * smooth(1.06, 1.16, A[:, 1]) * (A[:, 2] < .7) * .55, '#7e4e2c', 0.)), (lambda A, N, q, P: (woolm(A) * .92, '#5a3622', 0.)), (lambda A, N, q, P: (smooth(.96, .78, A[:, 1]) * (np.abs(A[:, 2]) < .8) * .45, '#8a5a34', 0.))])
# ================================================================ pose: pacing, both right legs swing forward together, the head stays level and high
K.pose = dict(hips=[0, .02, .025], spine=[0, .02, -.01], chest=[0, .02, -.015], neck=[-.04, .08, 0], neck1=[-.02, .08, 0], neck2=[.02, .08, 0], neck3=[.02, .06, 0], head=[-.10, .06, .03], jaw=[.0, 0, .05], faR=[-.30, 0, 0], fbR=[-.02, 0, 0], fcR=[.18, 0, 0], fdR=[.10, 0, 0], baR=[-.26, 0, 0], bbR=[.02, 0, 0], bcR=[.06, 0, 0], bdR=[.16, 0, 0], faL=[.12, 0, 0], fbL=[.06, 0, 0], fcL=[-.02, 0, 0], fdL=[-.16, 0, 0], baL=[.12, 0, 0], bbL=[.02, 0, 0], bcL=[.04, 0, 0], bdL=[-.18, 0, 0], tail0=[.05, .10, 0], tail1=[.05, .10, 0], tail2=[-.10, 0, 0])
K.save(tris=50000)
