"""EARTH 5. CAMELAYA, the Hourglass. It does not carry two mountains, it carries time. The front summit is running out: a river of gold sand pours from its top,
down the flank and into the body. The body is open in the middle. Between chest and hips there is only a glass neck, and through it the sand falls backwards.
Behind it the second summit grows, grain by grain, a dune with an edge like a knife. At noon the stream stops in the air, and everybody has time to drink.
Power: the first summit, a spring of gold sand that never runs dry. While it pours, everything heavy forgets to fall: whole tables of layered rock rise out of the
desert and stand still in the air round it, the sand running off their edges; the wind carries the sand over to the other summit. When it kneels, time starts again and they all come down (attack: Twin Summits).
Outline: a proud bend of neck, two sharp peaks, daylight through the waist. Eye: half closed, the pupil is an hourglass.
Ring: on either side of the gap the bed rock has risen into a closed ring of little mountains, snow on their tips. Motif: the triangle (peaks, bands, pupil, hourglass).
55 terracotta and rose / 25 plum / 12 gold, only where the sand is / 8 snow: summit, crown, beard."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import hero, earthkit as ek
from eyes import alive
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
def hour_eye(x, y, shape, lash='#2a1022', edge=.055, **_):
    """The iris is a desert at dusk with the sand lying in its lower half, the pupil an hourglass with one gold thread running through."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, R_ = .05, -.10, .72; u, v = (x - ix) / R_, (y - iy) / R_; r = np.hypot(u, v); dune = -.05 + .16 * np.sin(u * 3.0 + .8) - .10 * np.abs(u)
    c = mix(X('#6a2258'), X('#e06a80'), smooth(.75, -.05, v)); c = mix(c, mix(X('#ffc24a'), X('#c8571e'), smooth(-.05, -.95, v)), smooth(-.02, .02, dune - v)); c = mix(c, X('#fff0b4'), np.exp(-((v - dune) / .030) ** 2) * .9); rp = np.sin((v - dune) * 46 + 3 * np.sin(u * 4)) * smooth(0, -.10, v - dune); c = c * (1 + .10 * rp)[..., None]; c = c * (1 - .55 * smooth(.84, 1.0, r))[..., None]; e = c * (.40 * smooth(.06, -.10, v - dune) * smooth(1., .85, r))[..., None]
    hw = .070 + .46 * np.clip(np.abs(v) / .66, 0, 1) ** 1.25; pu = np.maximum(np.abs(u) - hw, r - .66); p = smooth(.030, -.030, pu); c = mix(c, X('#160613'), p); e = e * (1 - p)[..., None]; th = np.exp(-(u / .020) ** 2) * smooth(-.56, -.46, v) * smooth(.34, .10, v); hp = smooth(.05, -.05, v + .46 + .9 * u * u + .20 * np.abs(u)) * p; g = np.maximum(th * p, hp); c = mix(c, mix(X('#ffd878'), X('#e07a24'), smooth(-.36, -.62, v)), g); e = np.maximum(e, X('#ffb83c') * (g * .9)[..., None])
    c = mix(X('#f2d2c4'), c, smooth(1.03, .97, r)); e = e * smooth(1.03, .97, r)[..., None]; sh = smooth(-.30, .0, d) * smooth(-.10, .25, y); c = c * (1 - .12 * sh)[..., None];
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(X(lash), c.shape), c, inn); e = e * inn[..., None]; up = edge * (.6 + .9 * smooth(-.2, .2, y)); return np.dstack([c, smooth(.012, -.012, d - up)]), e
hero.eye_paint = lambda x, y, shape, **k: alive(*hour_eye(x, y, shape, **k), x, y, iris=(0.05, -0.1, 0.72), pupil=None, calm=0.8, edge=0.06)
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
        if k != 7:
            c, h, r, e = super()._hard(k, P, sv, N, ed); lo = c.min(1); wo = smooth(.16, .30, lo) * smooth(.62, .85, lo / (c.max(1) + 1e-6)) * (e.max(1) < .05)      # the snow wool: fine hairs that run along the lock, lilac in the depth between them
            st = noise3(P * V(95., 9., 95.), 1., 3) - .5; s2 = noise3(P * V(34., 5., 34.), 1., 2) - .5; c = mix(c, c * V(.62, .52, .74), wo * smooth(.02, -.22, st + .6 * s2) * .8); c = mix(c, V(1., .985, 1.), wo * smooth(.05, .22, st + .4 * s2) * .7); return c, h + wo * .0016 * st, np.maximum(r, wo * .94), e
        n = len(P); c, h, r, e = np.zeros((n, 3)), np.zeros(n), np.full(n, .7), np.zeros((n, 3)); i = np.round(sv).astype(int)
        for j in np.unique(i): z = i == j; c[z], h[z], r[z], e[z] = STONE[j](P[z], N[z])
        return c, h, r, e
    def _skin(s, P, N):
        """Terracotta that the wind has combed like a dune, plum in the shade, columns of layered stone from the knees down, gold where the sand runs."""
        c, h, r, e = super()._skin(P, N); A = abx(P); q = hq(P); n1 = noise3(A, 45., 2) - .5; n2 = noise3(A, 3.2, 3) - .5; hd = K.keep(q); y = A[:, 1]; v = np.clip(.10 + .62 * smooth(.45, 1.42, y) + .10 * smooth(1.3, 1.8, y) + .22 * N[:, 1] + .30 * n2, 0, 1); t = ramp(['#4a2044', '#7d3152', '#b54a3e', '#dc7548', '#f6b07c'], v); sd = noise3(A, 2.4, 3); wv = np.sin((A[:, 1] * 1.0 + A[:, 2] * .34) * 6.283 / .050 + 9. * sd); ln = smooth(.35, 1., wv) * (1 - hd); t = t * (1 + .10 * n1)[:, None]; t = mix(t, X('#ffc996'), ln * .30 * smooth(.45, .9, y)); t = mix(t, X('#5a2648'), smooth(-.5, -1., wv) * .22 * (1 - hd)); c = mix(t, c, hd); h = h * hd + .0016 * wv * (1 - hd)
        cs, hs, m = strata(A); c = mix(c, cs, m); h = h * (1 - m) + hs * m; g, w = river(A); g = g * (np.abs(N[:, 0]) > .15) * (A[:, 2] < .62); gc, ge = sand(A, N); c = mix(c, gc, g); e = mix(e, ge, g); h = h - .004 * g
        # the dunes run on over the face, and out of the eye a thread of gold sand runs down the cheek and the neck: its own time
        w3 = np.sin((q[:, 1] * 1.0 + q[:, 2] * .42) * 6.283 / .052 + 8. * noise3(A, 3.4, 3)); fa = hd * smooth(.50, .30, q[:, 2]) * smooth(.95, 1.5, np.linalg.norm((q - V(*EO)) / V(.12, .098, .12), axis=1)); c = mix(c, X('#ffd2a0'), smooth(.45, 1., w3) * fa * .42); c = mix(c, X('#a8443f'), smooth(-.45, -1., w3) * fa * .38); h = h + .0014 * w3 * fa
        TP = catmull(np.array([(0, -.030, .250), (0, -.105, .222), (0, -.150, .130), (0, -.215, .060), (0, -.330, .010), (0, -.520, -.045), (0, -.760, -.050)]), 60); dt_, it_ = cKDTree(TP[:, 1:]).query(q[:, 1:]); wt = .0135 * (1 - .55 * it_ / 59) + .005 * (noise3(A, 24., 2) - .5); th_ = smooth(1.15, .75, dt_ / wt) * (A[:, 0] > .03) * (np.abs(N[:, 0]) > .25); gc2, ge2 = sand(A, N); c = mix(c, gc2, th_); e = mix(e, ge2 * 1.3, th_); h = h - .003 * th_; c = mix(c, X('#5a2648'), smooth(1.9, 1.3, dt_ / wt) * (1 - th_) * (A[:, 0] > .03) * (np.abs(N[:, 0]) > .25) * .35)
        # muzzle: short sandy velvet with whisker pits, closed slits for nostrils, one dark crease where the mouth is
        dy = (P[:, 1] - s.my(P)) / s.H; on = smooth(MZ[0], MZ[0] + .05, q[:, 2]) * smooth(MZ[1] + .02, MZ[1] - .01, q[:, 2]); ln = np.exp(-(dy / .0075) ** 2) * on; lp = np.exp(-((dy + .024) / .014) ** 2) * on; up = np.exp(-((dy - .022) / .012) ** 2) * on; mz = smooth(.40, .52, q[:, 2]) * smooth(.09, .02, q[:, 1]) * (A[:, 1] > 1.3); nv = noise3(A * V(1., 1.6, .6), 120., 2) - .5; c = c * (1 + mz * (.34 * nv + .22 * (noise3(A, 26., 3) - .5)))[:, None]; h = h + .0010 * nv * mz; pg = np.stack([q[:, 2] * 46, (q[:, 1] + .10 * q[:, 2]) * 52], 1); pg[:, 0] += .5 * (np.floor(pg[:, 1]) % 2); pd = np.hypot(*((pg % 1) - .5).T); pt = smooth(.20, .10, pd) * mz * smooth(.014, .030, dy) * smooth(.095, .070, dy); c = mix(c, X('#5a2f22'), pt * .75); h = h - .0014 * pt; c = mix(c, X('#3a1a1c'), ln * .85); c = c * (1 - .16 * np.maximum(lp, up))[:, None]; h = h - .0034 * ln + .0012 * lp + .0008 * up
        ph = np.exp(-(q[:, 0] / .0075) ** 2) * smooth(.60, .64, q[:, 2]) * smooth(-.045, -.070, q[:, 1]) * (dy > 0); c = mix(c, X('#4a2420'), ph * .80); h = h - .003 * ph      # the split upper lip
        nq = (q - V(*NOS)) @ NR; w_ = np.abs(nq[:, 0] + .10 * nq[:, 1] ** 2 / .03) ; nl = smooth(1.15, .75, np.linalg.norm(nq / V(.0105, .036, .05), axis=1)); c = mix(c, X('#2e0e26'), nl * .95); h = h * 1.
        wr = smooth(.72, .98, np.abs(np.sin((q[:, 2] - .35 * q[:, 1]) * 46 + 2 * noise3(A, 7., 2)))) * smooth(.36, .46, q[:, 2]) * (A[:, 1] > 1.3) * smooth(.02, -.04, q[:, 1]); c = c * (1 - .16 * wr)[:, None]; h = h - .0012 * wr
        c, h, r = ek.eyeskin(c, h, r, A, N, q, EO, ED, smooth(-.02, .06, q[:, 2]) * (A[:, 1] > 1.3), .017, ('#7a3a2a', '#b05c3a'), ('#c4744a', '#f0b284'), '#3a1a18', size=(.120, .098, .120), folds=(1.10, 1.36, 1.62), deep=.0034, reach=(1.50, 1.05), rough=.90, u0=(.104, .085))      # lids like clay that the sun has cracked
        return c, h, np.maximum(r, .78), e
K = Camel('earth_05'); b = K.b; B = b.bone; K.shade = (.52, .40, .40)
def stonecol(A, N, pal, seed, d=None):
    f1 = facet(A, 4., seed); w = noise3(A, 4., 4) - .5; g = noise3(A, 26., 3) - .5; v = .50 + .30 * f1 + .55 * w + .30 * g + .12 * N[:, 1]; P0, P1, P2, P3 = [np.asarray(q) for q in pal]; c = mix(P0, P1, smooth(.0, .42, v)[:, None] if P0.ndim > 1 else smooth(.0, .42, v)); c = mix(c, P2, smooth(.40, .85, v)); pit = smooth(.70, .78, noise3(A + 3, 30., 2)); sp = noise3(A, 70., 2) - .5
    return c * (1 + .34 * sp - .26 * pit)[:, None], .0030 * sp + .004 * g - .003 * pit
# ================================================================ the plan: two peaks and the sun between them
BY = 1.215; PEAK = [(.390, .755, .310, .270), (-.450, .600, .310, .270)]; WY, WZ = 1.015, -.045      # the two peaks, and the waist between them
LAY = np.array([0, .035, .055, .105, .130, .150, .205, .240, .258, .310, .345, .400, .425, .445, .500, .540, .562, .62, .66, .70]); LC = [X(q) for q in ('#5a2748', '#b5503c', '#7a3452', '#d98a58', '#8a3a50', '#c4663e', '#6a2c4c', '#e2a06a', '#a04446', '#d07a4a', '#70304e', '#c86a42', '#e8b07c', '#94404a', '#d4804e', '#80364e', '#c0603e', '#a84a44', '#d98a58', '#b5503c')]
RY = PchipInterpolator([BY - .30, BY - .22, BY - .12, BY + .02, BY + .16, BY + .32, BY + .48, BY + .60, BY + .75], [.110, .170, .280, .345, .420, .355, .415, .385, .390]); RW = PchipInterpolator([BY - .30, BY - .10, BY + .15, BY + .45, BY + .62, BY + .75], [.085, .060, .046, .034, .022, .016])
RY2 = PchipInterpolator([BY - .30, BY - .22, BY - .12, BY + .0, BY + .12, BY + .30], [-.190, -.245, -.330, -.420, -.450, -.450]); RW2 = PchipInterpolator([BY - .30, BY - .12, BY + .02, BY + .12, BY + .30], [.075, .070, .100, .150, .160])
def river(A, wide=1.):
    """The sand on the outside: down from the first summit into the glass, and up again into the second one. Returns 1 inside, and the way across."""
    y = np.clip(A[:, 1], BY - .30, BY + .75); on = smooth(BY - .30, BY - .285, A[:, 1]); wb = .10 * (noise3(A, 14., 2) - .5); u = (A[:, 2] - RY(y)) / (RW(y) * wide) + wb; y2 = np.clip(A[:, 1], BY - .30, BY + .30); u2 = (A[:, 2] - RY2(y2)) / (RW2(y2) * wide) + wb; m = smooth(1.06, .94, np.abs(u)); m2 = smooth(1.06, .94, np.abs(u2)) * smooth(BY + .30, BY + .28, A[:, 1]); return np.maximum(m, m2) * on, np.where(m >= m2, u, u2)
SANDC = ['#7a2f2e', '#c8641e', '#f6a22a', '#ffd062', '#fff3bc']
def sand(A, N, k=1.):
    st = noise3(A * V(70., 9., 70.), 1., 3) - .5; f = noise3(A, 150., 1) - .5; v = np.clip(.58 + .55 * st + .16 * f + .14 * N[:, 1], 0, 1); c = ramp(SANDC, v); return c, c * (.10 + .30 * smooth(.55, .95, v) * k)[:, None]
def layers(y):
    """Sandstone: beds of different thickness and hardness. Returns colour, how far the bed stands out, dark joint."""
    i = np.clip(np.searchsorted(LAY, y) - 1, 0, len(LAY) - 2); t = (y - LAY[i]) / (LAY[i + 1] - LAY[i]); w = LAY[i + 1] - LAY[i]; j = np.minimum(t, 1 - t) * w; return np.array(LC)[i], (hash1(i, i * 0 + 4, i * 0) - .4), smooth(.0045, .0010, j)
def strata(A):
    w = noise3(A, 5., 3) - .5; y = A[:, 1] + .070 * w + .10 * (A[:, 2] * .35 + A[:, 0] * .2) * .4; c, o, l = layers(y); f = noise3(A * V(1, 5, 1), 16., 3) - .5; g = noise3(A, 60., 2) - .5; c = c * (1 + .22 * f + .16 * g)[:, None] * (1 - .45 * l)[:, None]; m = smooth(.740, .500, A[:, 1] + .16 * (noise3(A, 9., 3) - .5)) * (A[:, 2] > -.86); return c, .0060 * o + .0022 * f + .0012 * g - .0030 * l, m
def woolm(A):
    """Where the long wool grows: throat, chest, forearms. The coat under it is dark, so gaps read as depth."""
    d, j = cKDTree(NC).query(A); T_ = unit3(np.gradient(NC, axis=0))[j]; u = np.c_[np.zeros(len(A)), T_[:, 2], -T_[:, 1]]; u = u * np.where(u[:, 2] - .5 * u[:, 1] > 0, 1., -1.)[:, None]; v = A - NC[j]; m = smooth(.30, .52, (v * u).sum(1) / (np.linalg.norm(v, axis=1) + 1e-6)) * smooth(3, 5, j) * smooth(24.5, 23, j) * (A[:, 2] > .50)
    q = A - lerp(F_[0], F_[1], .62); return np.maximum(m, smooth(1.1, .9, np.linalg.norm(q / V(.12, .10, .14), axis=1)) * (A[:, 1] < .90))
# ================================================================ body: deep chest, high narrow loins, long legs
H = K.H = .80; K.S, K.L, K.G, K.leg = 1.15, .6, .3, .9; K.hc = V(0, 1.850, 1.215); h = K.h; hq = lambda P: (abx(P) - K.hc) / H; N = [V(0, .985, .66), V(0, .955, .86), V(0, 1.115, 1.030), V(0, 1.400, 1.085), V(0, 1.665, 1.070)]; K.nk = N; K.nb = N[0]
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
b.ell('chest', [0, .995, .400], [.255, .305, .330], .10); b.ell('spine', [0, 1.015, -.02], [.262, .268, .44], .12); b.ell('hips', [0, 1.045, -.460], [.225, .235, .300], .10); b.ell('chest', [0, .800, .450], [.120, .130, .180], .08)
for (z, hh, l, w), bn in zip(PEAK, ('chest', 'hips')): b.ell(bn, [0, BY - .010, z], [w * .80, .115, l * .86], .09)      # the humps begin in the back itself
NR_ = [.215, .172, .150, .124, .112]; bn = ['chest', 'neck', 'neck1', 'neck2', 'neck3']; NC = catmull([V(0, 1.02, .46)] + N + [h(0, -.02, -.10)], 25); nr = np.interp(np.linspace(0, 1, 25), np.linspace(0, 1, 7), [.250, .215, .172, .148, .124, .112, .110])
for i in range(24): t = i / 24 * 6; b.slab(['chest', 'chest', 'neck', 'neck1', 'neck2', 'neck3'][min(5, int(t))], NC[i], NC[i + 1], nr[i] * .80, nr[i + 1] * .80, unit(np.cross(NC[i + 1] - NC[i], V(1, 0, 0))), 1.24, .05)
b.cap('hips', V(0, 1.09, -.66), T[0], .090, .046, .07); b.cut('spine', V(0, WY, WZ), V(.62, .62, .170), .012)      # the open middle
for i in range(5): b.cap(f'tail{i}', T[i], T[i + 1], (.044, .034, .028, .024, .022)[i], (.034, .028, .024, .022, .012)[i], .03)
# ================================================================ head: long and level, high brow, soft lips that hang a little
c_, e_ = K._c, K._e; MZ = (.300, .655)
e_('head', (0, .015, -.05), (.158, .172, .220), .06); e_('head', (0, .100, .02), (.110, .080, .160), .06); c_('head', (0, .040, .08), (0, .005, .32), .138, .100, .06); c_('head', (0, .005, .32), (0, -.035, .53), .100, .080, .05); c_('head', (0, .110, .12), (0, .050, .50), .046, .036, .05); e_('head', (.082, -.070, .06), (.070, .110, .130), .05); c_('head', (.075, .125, .110), (.140, .105, .040), .032, .036, .04)
e_('head', (0, -.022, .580), (.068, .048, .060), .04); e_('head', (.030, -.074, .560), (.050, .054, .078), .045); e_('head', (.050, -.018, .565), (.032, .030, .056), .025)
b.chain('jaw', [h(0, -.105, -.02), h(0, -.130, .28)], [.110 * H, .062 * H], .06 * H); c_('jaw', (0, -.128, .28), (0, -.146, .500), .058, .042, .008); e_('jaw', (0, -.158, .550), (.045, .030, .058), .020)
K.my = lambda P: K.hc[1] + H * np.interp((P[:, 2] - K.hc[2]) / H, [.0, .30, .42, .54, .66], [-.080, -.088, -.106, -.122, -.126]); K.nz = .66;  K.freeze(); p, n = K.hit(h(0, -.020, .575), V(.80, .10, .60), .5); NOS = tuple((p - K.hc) / H); NR = np.stack([unit(np.cross(V(0, 1, .55), n)), unit(np.cross(n, np.cross(V(0, 1, .55), n))), n], 1); print('nostril', np.round(NOS, 3), n.round(2)); b.cut('head', p, V(.0075, .034, .016) * H, .008 * H, np.stack([unit(np.cross(V(0, 1, .55), n)), unit(np.cross(n, np.cross(V(0, 1, .55), n))), n], 1)); K.freeze()
ED = unit(V(.86, .06, .50)); p, n = K.hit(h(0, .070, .165), ED, .5); EO = (p - K.hc) / H; print('eye', EO.round(3), n.round(2)); b.cut('head', h(*(EO + ED * .014)), V(.100, .026, .086) * H, .034 * H, align(ED)); b.ell('head', h(*(EO - ED * .043)), V(.102, .044, .088) * H, .009 * H, align(ED)); K.freeze()
EYES['proud'] = [(-1.00, -.22), (-.64, .22), (-.06, .40), (.50, .36), (1.00, .06), (.78, -.34), (.30, -.66), (-.22, -.72), (-.74, -.54)]
K.look('proud', at=tuple(EO - ED * .001), look=tuple(ED), size=.100, top='#1a0c06', low='#8a4f22', tilt=-3, lid=.024, slit=.56, tall=.60, iris=(.0, -.10, .80), glow=.12, lash='#2a1022', pupil='#070303'); D0 = K.dec[-1]; D0['paint'] = dict(lash='#2a1022', edge=.06)
def lid(pts, k, r):
    c = catmull(np.c_[np.array(pts) * k, np.zeros(len(pts))], 12)[:, :2]; q = K.drop(b.arrays(), D0['o'] + (D0['u'] * c[:, :1] + D0['v'] * c[:, 1:]) * D0['z'], D0['d']); R_l = r * H * np.sin(np.linspace(.35, np.pi - .35, len(q))) ** .6
    for i in range(len(q) - 1): b.cap('head', q[i] - D0['d'] * R_l[i] * .45, q[i + 1] - D0['d'] * R_l[i + 1] * .45, R_l[i], R_l[i + 1], .010 * H)
lid([(-1.04, -.28), (-.70, -.56), (-.16, -.74), (.38, -.76), (.94, -.34)], 1.20, .010); lid([(-1.06, .10), (-.62, .52), (-.02, .74), (.56, .66), (1.04, .28)], 1.10, .013)
b.slab('head', h(.115, .130, -.090), h(.172, .205, -.125), .034 * H, .040 * H, unit(V(.35, -.10, .93)), .42, .02 * H); b.slab('head', h(.172, .205, -.125), h(.205, .262, -.140), .040 * H, .016 * H, unit(V(.35, -.10, .93)), .42, .008 * H); b.cut('head', h(.178, .212, -.098), V(.018, .042, .012) * H, .010 * H, align(V(.045, .070, -.025)))
# ================================================================ legs: long columns; hard beds stand out as ledges, the knees are the thickest
def leg(n, P, r, ks):
    b.cap(n + 'aR', P[0], P[1], r[0], r[1], .08); b.cap(n + 'bR', P[1], P[2], r[1], r[2], .05); b.cap(n + 'cR', P[2], P[3], r[2] * .92, r[3], .03); b.cap(n + 'dR', P[3], P[4], r[3], r[3] * 1.05, .03); b.ell(n + 'bR', P[2] + V(0, .01, .008), [r[2] * 1.18, .062, r[2] * 1.22], .03)
    f = P[4]; b.ell(n + 'dR', f + V(0, .006, -.008), [.092, .050, .092], .035)
    for sx in (-1, 1): b.ell(n + 'dR', f + V(sx * .042, -.004, .040), [.062, .040, .070], .020, rot(0, sx * 14))
    b.cut(n + 'dR', f + V(0, .006, .112), [.006, .06, .040], .012); return [f + V(sx * .055, .004, .102) for sx in (-1, 1)]
b.ell('chest', [.170, .900, .420], [.105, .210, .165], .08, rot(8)); FT = leg('f', F_, [.108, .084, .062, .050], [(.560, 1.05), (.330, 1.10), (.215, 1.12)]); b.ell('hips', [.150, .930, -.480], [.105, .210, .185], .08, rot(-10)); BT = leg('b', R_, [.115, .086, .062, .050], [(.610, 1.05), (.385, 1.10), (.250, 1.12)])
K.pal('nail', ['#5a2748', '#b5503c', '#f0a24a', '#ffe0a0'], rough=.42)
for bn, Q in (('fdR', FT), ('bdR', BT)):
    for q in Q: K.hard2([q - V(0, -.004, .034), q + V(0, .008, -.012), q + V(0, -.002, .006), q + V(0, -.016, .014)], [.024, .031, .026, .006], 'nail', bn, flat=.62, n=10, seg=10, up=(0, 1, 0))
# ================================================================ wool: crown, beard, chest and forearms, the long hair a Bactrian keeps in winter
K.freeze(); r_g = np.random.default_rng(4); K.pal('wool', ['#a8789c', '#dcc6de', '#f6f0fa', '#ffffff'], rough=.72); NW = [0]
def wool(p, n, d, L_, w, bone, lift=.012, side=0., mirror=True, out=0.):
    """One pointed strand of the winter coat; many of them in rows that overlap make one hanging mass."""
    d = unit(V(*d)); n = unit(np.asarray(n, float)); d = unit(d - n * min(0, np.dot(d, n))); sd = np.cross(d, n); 
    for o_ in (-.62, .02, .60):      # three fine strands instead of one broad leaf, each with its own bend
        L2, w2, b_ = L_ * r_g.uniform(.80, 1.12), w * r_g.uniform(.30, .42), side + r_g.uniform(-1.1, 1.1); q0 = p + sd * o_ * w * 1.15; m_ = mirror; K.hard2([q0 - n * w2 * .4 - d * w * .5, q0 + d * L2 * .28 + n * lift - sd * b_ * L2 * .07, q0 + d * L2 * .66 + n * lift * r_g.uniform(.9, 1.5) + sd * b_ * L2 * .05, q0 + d * L2 + n * (lift * 1.4 + out * L2) + sd * b_ * L2 * .24], [w2 * .7, w2, w2 * .74, w2 * .03], 'wool', bone, m_, flat=.70, n=9, seg=4, up=sd); NW[0] += 64 * (1 + mirror)
from fairykit import pelt      # the crown and the shaggy edge of the beard: fine hair that lies over itself, no strand thicker than a straw
for i, c_ in enumerate((['#b79ab2', '#d9c8dc', '#f3edf7'], ['#c9b2c6', '#ebe0ee', '#fdfbff'], ['#c8a48e', '#e8d2c4', '#f8eee6'])): K.pal(f'hr{i}', c_, glow=(.0, .06), rough=.92)
_tn = lambda P, N: np.array(['hr0', 'hr1', 'hr2'])[np.clip(np.searchsorted([.44, .72], .5 + 1.3 * (noise3(P, 13., 2) - .5) + .8 * (noise3(P, 90., 1) - .5)), 0, 2)]; _bn = lambda P, N: ek.bone_at(K, P); U3 = lambda v: v / (np.linalg.norm(v, axis=1, keepdims=True) + 1e-9)
def _eyefree(P):
    A = abx(P); ok = np.ones(len(P), bool)
    for e in K.dec: d = A - e['o']; ok &= ~((np.hypot(d @ e['u'], d @ e['v']) < e['z'] * 1.30) & (np.abs(d @ e['d']) < .12))
    return ok
def _top(P, N): q = hq(P); return (np.hypot(q[:, 0] * 1.15, (q[:, 2] + .06) * .80) < .185) & (N[:, 1] > .10) & (q[:, 1] > .05) & _eyefree(P)
def _whirl(P, N): q = hq(P); x = np.sign(P[:, 0]) * q[:, 0]; z = q[:, 2] + .10; f = U3(np.c_[x * 1.1, np.full(len(P), -.02), z]); return f + V(.0, 0, .10) + np.c_[-z, 0 * z, x] * .45      # out of one whirl on the back of the head, over the brow and the nape
pelt(K, h(0, -.05, -.40), h(.32, .36, .30), _top, _whirl, lambda P, N: lerp(.130, .080, smooth(-.05, .16, hq(P)[:, 2])), .0125, _bn, _tn, lift=.17, width=.085, sag=.30, m=5, sway=.30, n0=90000, name='crown')
_wm = lambda P: woolm(abx(P))
pelt(K, (0, .55, .25), (.34, 1.95, 1.60), lambda P, N: (_wm(P) > .10) & (_wm(P) < .97) | (_wm(P) > .10) & (P[:, 1] > 1.44) | (_wm(P) > .10) & (noise3(P, 31., 1) > .60), lambda P, N: np.c_[np.sign(P[:, 0]) * .05, -np.ones(len(P)), np.full(len(P), .02)], lambda P, N: lerp(.075, .150, smooth(.15, .95, _wm(P))), .0165, _bn, _tn, lift=.09, width=.085, sag=.10, m=4, sway=.16, n0=160000, name='beard edge')
nb_ = lambda t: ['chest', 'chest', 'neck', 'neck1', 'neck2', 'neck3'][min(5, int(t * 6))]
for r_, t in enumerate(np.linspace(.16, .92, 13)):      # the beard hangs from the throat down to the chest
    j = int(t * 24); d = unit(NC[min(24, j + 1)] - NC[max(0, j - 1)]); u = unit(np.cross(d, V(1, 0, 0))); u = u if u[2] - .5 * u[1] > 0 else -u; L_ = np.interp(t, [.16, .35, .55, .8, .95], [.20, .31, .33, .27, .17])
    for a in (np.arange(5) + .5 * (r_ % 2)) * .27: p, n = K.hit(NC[j], u * np.cos(a) + V(np.sin(a), 0, 0), .5); m_ = a > .01; p = p if m_ else p * V(0, 1, 1); wool(p, n, V(.06 * np.sin(a), -1, .02) - d * .22, L_ * (1 - .34 * a) * r_g.uniform(.86, 1.15), .034, nb_(t), .012, r_g.uniform(-1, 1) * m_, m_)
for r_, t in enumerate((.46, .70)):
    for a in np.linspace(-1.5, 2.7, 10) + .16 * (r_ % 2):
        q = lerp(F_[0], F_[1], t); p, n = K.hit(q, V(np.sin(a), 0, np.cos(a)), .4)
        if np.linalg.norm(p - q) < .16: wool(p, n, V(.03 * n[0], -1, -.05), (.20 - .02 * r_) * r_g.uniform(.82, 1.15), .031, 'faR', .010, r_g.uniform(-1, 1))
for r_, t in enumerate((3.55, 3.85, 4.2, 4.6, 4.9)):
    q = lerp(T[int(t)], T[int(t) + 1], t % 1)
    for a in np.linspace(0, 3.1416, 5): d_ = V(np.sin(a), 0, np.cos(a)); m_ = .02 < a < 3.1; wool(q + d_ * .016, d_, V(d_[0] * .10, -1, d_[2] * .10), .22 * r_g.uniform(.85, 1.15), .024, 'tail4', .010, r_g.uniform(-1, 1) * m_, m_)
print('wool tris', NW[0])
# ================================================================ whiskers, stiff and few, as every camel has them
K.pal('whisk', ['#6a3a2a', '#c99a70', '#f6e2c4'], rough=.7); A_ = b.arrays(); wk = np.random.default_rng(12)
for i in range(11):
    p, n = K.hit(h(0, -.050 - .012 * (i % 3), .470 + .013 * i), V(1, -.05, .12 * (i % 2)), .5); l = wk.uniform(.045, .085) * H; d = unit(n + V(0, -.35, .25)); K.hard2([p - n * .004, p + d * l * .5, p + d * l + V(0, -l * .22, 0)], [.0024, .0018, .0003], 'whisk', 'head', n=6, seg=4)
# ================================================================ the peaks: one of rock that empties, one of sand that grows out of a broken rim
SUB = [[(0, 0, 1., 1.30), (0, .46, .46, 1.0), (.44, .30, .44, 1.0), (.42, -.44, .40, 1.0), (0, -.48, .34, 1.2), (.20, .24, .62, 1.40)], [(.52, .30, .30, .9), (.50, -.36, .34, .9), (0, .74, .26, .9), (0, -.74, .36, .9), (.30, .62, .30, 1.), (.30, -.66, .28, 1.)]]      # side, along, height, steepness of every summit
def peak(P, k):
    """One massif: a main summit with shoulders and lower tops, every one a rough pyramid, so there are faces and ridges and no cone."""
    zc, hh, l, w = PEAK[k]; A = abx(P); Q = np.c_[A[:, 0], P[:, 1] * 0 + k * 3.1, A[:, 2]]; wx, wz = noise3(Q, 9., 3) - .5, noise3(Q + 5.3, 9., 3) - .5; x, z = A[:, 0] / w + .20 * wx, (A[:, 2] - zc) / l + .20 * wz; top = np.full(len(A), -9.)
    for j_, (cx, cz, hj, st) in enumerate(SUB[k]):
        d = np.full(len(A), -9.); a0 = j_ * 1.7 + k
        for i_ in range(5): a = a0 + i_ * 1.2566 + .35 * np.sin(j_ * 5.1 + i_ * 2.3); d = np.maximum(d, (x - cx) * np.sin(a) + (z - cz) * np.cos(a))
        d = np.maximum(d, .86 * np.hypot(x - cx, z - cz)); top = smax(top, hj - st * d * .98, .030)
    r_ = np.hypot(A[:, 0] / w, (A[:, 2] - zc) / l); rg = 1 - np.abs(noise3(Q, 13., 3) * 2 - 1); rg = np.clip((rg - .45) / .5, 0, 1); f = 1 - np.clip(top, 0, 1); top = top * hh + (.050 * (rg - .5) + .022 * (noise3(Q, 34., 3) - .5)) * (.42 + f); drop = .22 * (1 - np.sqrt(np.clip(1 - (A[:, 0] / .275) ** 2, 0, 1))) + 1.5 * np.clip(A[:, 0] - .25, 0, None); return np.maximum(top, .035 * rg * (r_ < 1.2)) - .30 * np.clip(r_ - .72 - .30 * rg, 0, None), r_, rg, A[:, 1] - BY + drop + .02
def snowline(P, k): top, r_, rg, y = peak(P, k); hh = PEAK[k][1]; return y - hh * ((9., .68)[k == 0] + .20 * (rg - .5) + .22 * (noise3(abx(P), 11., 3) - .5))
def peaksdf(k):
    def fn(P): top, r_, rg, y = peak(P, k); sn = smooth(-.004, .012, snowline(P, k)); A = abx(P); fc = facet(A, 13., 5 + k); beds = .012 * (np.abs(((y / .052 + .6 * noise3(A, 5., 2)) % 1) - .5) * 2 - .5); g, u = river(A, 1.); bank = np.exp(-((np.abs(u) - 1.12) / .16) ** 2) * (A[:, 0] > .02); cut_ = .016 * g - .008 * bank; return smax((y - top - (1 - sn * .7) * (1 - g) * (.030 * fc + beds) - .012 * sn * (1 - g)) * .46 + cut_, field(K.base, P) - np.interp(np.hypot((A[:, 0] + 1.1 * np.clip(BY - .035 - A[:, 1], 0, None)) / PEAK[k][3], (A[:, 2] - PEAK[k][0]) / PEAK[k][2]) - .22 * (rg - .5), [.50, .74, .92, 1.04], [.60, .13, .035, -.012]), .012)
    return fn
ROCK = [X(q) for q in ('#5a2748', '#a3443e', '#d9774a', '#f6b480')]
def peakpaint(k):
    def fn(P, N):
        A = abx(P); _, r_, rg, y = peak(P, k); c, h_ = stonecol(A, N, ROCK, 5 + k); q = (y / .72 * .70 + .06 * (noise3(A, 5., 2) - .5)) % .69; cl, o, l = layers(q); c = mix(c, cl * (.80 + .5 * (noise3(A, 20., 3) - .2))[:, None], .50); c = c * (1 - .30 * l)[:, None] * lerp(.72, 1.08, smooth(.1, .8, rg))[:, None]; sl_ = snowline(P, k); g, u = river(A)
        sn = smooth(-.004, .004, sl_ + .30 * (np.clip(N[:, 1], 0, 1) - .45) * smooth(.12, .0, np.abs(sl_)) * .10); s_ = mix(X('#b7a6d2'), X('#fbfcff'), smooth(-.1, .55, N[:, 1] + .3 * (noise3(A, 18., 2) - .5))); c = mix(c, s_, sn); wl = smooth(.05, .0, y - .02 * noise3(A, 14., 2)) * .5; c = mix(c, X('#b8503e'), wl); gc, ge = sand(A, N); g = g * (np.abs(N[:, 0]) > .05); c = mix(c, gc, g); return c, h_ * (1 - sn) * (1 - g) + .002 * sn * (noise3(A, 40., 2) - .5), lerp(.88, .62, sn), ge * g[:, None]
    return fn
for k, (bn, tr, up_) in enumerate((('chest', 11000, 1.10), ('hips', 6000, .60))): zc, hh, l, w = PEAK[k]; K.solid(peaksdf(k), (0, .96, zc - l * 1.16), (w * 1.16, BY + hh * up_, zc + l * 1.12), bn, peakpaint(k), tr, 24.)
def dune(A):
    """A star dune: knife edges run up to one point, smooth hollows between them. Returns height above the back, and on which side of an edge you stand."""
    zc, hh, l, w = PEAK[1]; x, z = A[:, 0] / (w * .98), (A[:, 2] - zc) / (l * .98); r_ = np.hypot(x, z); a = np.degrees(np.arctan2(x, z)) + 26 * r_ * np.sin(np.arctan2(x, z)); E_ = np.array([-62., 0., 62., 124., 180., 236.]); i = np.clip(np.searchsorted(E_, a) - 1, 0, 4); t = (a - E_[i]) / (E_[i + 1] - E_[i]); tr = np.minimum(t, 1 - t) * 2; b_ = np.sin(tr * np.pi / 2); return hh * (1 - np.clip(r_ * (.86 + .62 * b_), 0, 1.6) ** .86), np.where(t < .5, 1., -1.) * smooth(.0, .10, tr), r_
def dunesdf(P): A = abx(P); tp, sd, r_ = dune(A); y = A[:, 1] - BY; rp = .0022 * np.sin(y * 6.283 / .021 + 7 * noise3(A, 6., 2)); return np.maximum((y - tp + .10 * np.clip(r_ - 1., 0, 1)) * .50 - rp, BY - .13 - A[:, 1])
def dunepaint(P, N):
    A = abx(P); tp, sd, r_ = dune(A); y = (A[:, 1] - BY) / PEAK[1][1]; rp = np.sin((A[:, 1] - BY) * 6.283 / .021 + 7 * noise3(A, 6., 2)); f = noise3(A, 150., 1) - .5; v = np.clip(.46 + .22 * sd + .10 * rp + .26 * y + .14 * f + .20 * (noise3(A, 5., 2) - .5), 0, 1); c = ramp(['#8a3550', '#cf5f2e', '#f59f2c', '#ffcb58', '#fff0b4'], v); ed = np.exp(-(np.abs(sd) / .5) ** 2) * smooth(.02, .12, r_); c = mix(c, X('#fff0b4'), ed * .6); return c, .0008 * rp, np.full(len(P), .74), c * (.06 + .30 * smooth(.35, 1.05, y) + .12 * ed)[:, None]
zc, hh, l, w = PEAK[1]; K.solid(dunesdf, (0, BY - .16, zc - l * 1.02), (w * 1.02, BY + hh * 1.04, zc + l * 1.02), 'hips', dunepaint, 9000, 20.)
# ================================================================ the gap: two rings of little mountains that reach for each other, and the sand that falls sideways between them
NA = 72; AN = np.arange(NA) / NA * 6.283; AD = np.c_[np.sin(AN), np.cos(AN), 0 * AN]; ZF, ZB = WZ + .186, WZ - .186
def contour(z): q = np.array([np.linalg.norm(K.hit(V(0, WY, z), V(*d), .6)[0] - V(0, WY, z)) for d in AD]); q = (q + q[(-np.arange(NA)) % NA]) / 2; return gaussian_filter1d(q, 1.5, mode='wrap')
CF, CB = contour(ZF + .012), contour(ZB - .012); print('waist radius', CF.min().round(3), CF.max().round(3), CB.min().round(3), CB.max().round(3)); rad_ = lambda C, a: np.interp(a % 6.283, np.r_[AN, 6.283], np.r_[C, C[0]])
def lathe(v, bone, paint, closed, ang=40.):
    n, m = v.shape[:2]; g = np.arange(n * m).reshape(n, m); I = np.arange(n if closed else n - 1); a, b_ = g[I], g[(I + 1) % n]; a1, b1 = np.roll(a, -1, 1), np.roll(b_, -1, 1); f = np.concatenate([np.stack([a, a1, b_], -1).reshape(-1, 3), np.stack([a1, b1, b_], -1).reshape(-1, 3)]); P = v.reshape(-1, 3); return P, f
def outward(P, f, ref): nn = np.cross(P[f[:, 1]] - P[f[:, 0]], P[f[:, 2]] - P[f[:, 0]]); return f if (nn * (P[f].mean(1) - ref(P[f].mean(1)))).sum() > 0 else f[:, ::-1]
def band(C, z0, bone, sgn):
    """Beds of sandstone that come out of the flank and break off as a mountain range: no two peaks alike, all of them lean into the gap."""
    n = 150; a = np.arange(n) / n * 6.283; rg = np.random.default_rng(40 + (sgn > 0)); w = rg.uniform(.6, 1.6, 17); e_ = np.r_[0, np.cumsum(w)] / w.sum() * 6.283; hp = rg.uniform(.022, .078, 17); i = np.clip(np.searchsorted(e_, a, side='right') - 1, 0, 16); f_ = (a - e_[i]) / (e_[i + 1] - e_[i]); sk = rg.uniform(.34, .66, 17)[i]; rdg = np.where(f_ < sk, f_ / sk, (1 - f_) / (1 - sk)); cr = .010 + hp[i] * rdg ** 1.15; D = np.c_[np.sin(a), np.cos(a), 0 * a]; C2 = np.array([float(rad_(C, q)) for q in a]); nz = lambda k: (noise3(np.c_[D[:, :2] * 3.1, np.full(n, k * 1.7 + 9 * (sgn > 0))], 1., 3) - .5)
    pr = ((-.036, -.052, 0, 0), (.004, -.052, 0, .010), (.017, -.034, 0, .016), (.011, -.020, 0, .010), (.024, -.010, 0, .018), (.017, .006, 0, .010), (.021, .014, .10, .012), (.008, .014, .55, .006), (-.004, .014, 1., .004), (-.022, .010, .55, .006), (-.036, .0, 0, 0))      # out from the flank, towards the gap, share of the peak, unevenness
    v = np.stack([V(0, WY, z0) + D * (C2 + dr + un * 2.2 * nz(k))[:, None] + np.c_[0 * a, 0 * a, sgn * (dz + pk * cr + un * .8 * nz(k + 20))] for k, (dr, dz, pk, un) in enumerate(pr)]); P, f = lathe(v, bone, None, True); f = outward(P, f, lambda c: V(0, WY, z0) + unit3((c - V(0, WY, z0)) * V(1, 1, 0)) * C.mean())
    def fn(P, N):
        t = (P[:, 2] - z0) * sgn; g = noise3(P, 40., 3) - .5; w_ = noise3(P, 9., 3) - .5; g3 = noise3(P, 110., 2) - .5; l = np.sin(t * 6.283 / .0145 + 5 * w_); c = ramp(['#5a2448', '#8f3d42', '#c86a42', '#e2a066', '#d98a58'], np.clip((t + .050) / .095 + .20 * w_, 0, 1)); c = c * (1 + .34 * g + .20 * g3 + .16 * l)[:, None]; c = mix(c, X('#4a1c3c'), smooth(-.72, -.96, l) * .6); sn = smooth(.044, .056, t + .012 * g + .010 * w_ + .006 * N[:, 1]); c = mix(c, X('#f6f3fb') * (1 + .10 * g[:, None]), sn); return c, (.0022 * l + .003 * g) * (1 - sn), np.full(len(P), .86) - .14 * sn, 0 * P
    K.stone(P, f, bone, fn, 5200, ang=26., keep=True)
band(CF, ZF, 'chest', -1); band(CB, ZB, 'hips', 1)
ss = np.linspace(-1, 1, 30 if QK else 44); prf = lambda s_: .024 + .976 * np.abs(s_) ** 1.75      # the shape of the glass
def hourr(s_, a, gap=0.): e_ = np.where(np.asarray(s_) > 0, rad_(CF, a), rad_(CB, a)); return (e_ * .90) * (.21 * (1 - np.abs(s_) ** 1.75) + np.abs(s_) ** 1.75) + gap
aa = np.arange(40) / 40 * 6.283; vv = np.stack([np.c_[np.sin(aa), np.cos(aa), 0 * aa] * (hourr(q, aa) * (1 + .07 * np.sin(5 * aa + q * 7)) * (1 - .10 * (1 - q * q)))[:, None] + V(0, WY, WZ + .176 * q) for q in ss]); P_, f_ = lathe(vv, 'spine', None, False); f_ = outward(P_, f_, lambda c: c * V(0, 0, 1) + V(0, WY, 0))
def streampaint(P, N):
    a = np.arctan2(P[:, 0], P[:, 1] - WY); s_ = (P[:, 2] - WZ) / .176; Q = np.c_[np.sin(a + s_ * 1.4) * 5, np.cos(a + s_ * 1.4) * 5, s_ * 1.6]; st = noise3(Q, 2.2, 3) - .5; f = noise3(P, 150., 1) - .5; v = np.clip(.50 + .75 * st + .14 * f + .22 * (1 - np.abs(s_)), 0, 1); c = ramp(SANDC, v); return c, .003 * st, np.full(len(P), .62), c * (.16 + .55 * smooth(.6, .0, np.abs(s_)) + .20 * smooth(.6, .95, v))[:, None]
K.stone(P_, f_, 'spine', streampaint, 5200, ang=70., keep=True)
K.pal('thread', ['#e8901e', '#ffc648', '#fff0b4', '#ffc648', '#c8681e'], glow=(.24, .50), rough=.7); rh_ = np.random.default_rng(5)      # threads of sand wind round the stream, some have run dry on the way
for i in range(7):
    a0 = i * 2.4 + .3; q0, q1 = rh_.uniform(.70, .90), rh_.uniform(-.88, -.10); q = np.linspace(q0, q1, 13); a = a0 + 2.1 * (q0 - q) + .25 * np.sin(5 * q + i); rr = np.array([float(hourr(q_, a_ % 6.283)) for q_, a_ in zip(q, a)]) * (1.02 + .05 * np.sin(4 * q + i)) + .011; K.hard2(list(np.c_[np.sin(a) * rr, WY + np.cos(a) * rr, WZ + .176 * q]), list(rh_.uniform(.0040, .0072) * np.interp(np.linspace(0, 1, 13), [0, .2, .7, 1], [.8, 1., .7, .06])), 'thread', 'spine', mirror=False, n=26, seg=5)
# ---- noon: grains that have stopped in the air, round the glass and over the growing summit
K.pal('grain', ['#f08a1e', '#ffc648', '#fff2b8'], glow=(.35, .75), rough=.35); rg_ = np.random.default_rng(8)
def grain(p, k, bone): p = V(*p); K.hard2([p - V(0, .85, 0) * k, p - V(0, .30, 0) * k, p + V(0, .30, 0) * k, p + V(0, 1.25, 0) * k], [.001, .50 * k, .40 * k, .001], 'grain', bone, mirror=False, n=5, seg=5)
for i in range(6):
    a = i / 6 * 6.283 + .3; d = V(np.sin(a), np.cos(a), 0); c = V(0, WY, WZ) + d * .335; B(f'orb{i}', 'spine', c)
    for j in range(3): grain(c + d * rg_.uniform(-.06, .05) + V(rg_.uniform(-.03, .03), rg_.uniform(-.05, .05), (j - 1) * .055), rg_.uniform(.010, .018), f'orb{i}')
tp = V(0, BY + PEAK[1][1], PEAK[1][0]); B('veil0', 'hips', tp + V(0, .02, 0))
for i in range(9): f = i / 8; grain(tp + V(.030 * np.sin(i * 2.4) * (.4 + f), .030 + .30 * f ** 1.2, .030 * np.cos(i * 2.4) * (.4 + f)), lerp(.015, .007, f), 'veil0')
# ================================================================ coat
K.keep = lambda q: smooth(-.24, -.02, q[:, 2]) * smooth(-.46, -.30, q[:, 1])
K.coat('#d9744a', '#f2a878', '#a8443f', 'plain', .040, .8, tone=.12, rough=.70, marks=[
    K.m_head('#ffdcbc', (0, -.06, .54), (.15, .14, .22), .85), K.m_head('#e58a58', (0, .125, .22), (.06, .10, .32), .7), K.m_head('#a8553a', tuple(EO), (.120, .100, .120), .6), K.m_head('#5a2648', (.185, .215, -.095), (.030, .055, .040), .6), K.m_head('#d9a070', (0, -.125, .610), (.10, .050, .10), .6), K.m_head('#f7a05a', (.10, -.055, .200), (.07, .05, .10), .55),
    (lambda A, N, q, P: (woolm(A) * .92, '#7d3f62', 0.))])
# ================================================================ Twin Summits: the spring on the first summit, and the desert that hangs in the air
q_ = np.array([(0, y, PEAK[0][0] + z) for y in np.linspace(BY + .40, BY + .86, 93) for z in np.linspace(-.06, .06, 13)]); q_ = q_[peaksdf(0)(q_) < 0]; SPR = q_[q_[:, 1].argmax()] * V(0, 1, 1); print('spring', SPR.round(3)); K.pal('fall', ['#f59f2c', '#ffcb58', '#fff0b4', '#ffcb58', '#e07a28'], glow=(.26, .48), rough=.7); K.pal('heap', ['#a8481e', '#e08a2a', '#ffc24e', '#ffe9a0'], glow=(.06, .22), rough=.75); K.pal('spring', ['#ffb03a', '#ffe28a', '#fffbe0'], glow=(1.0, 1.3), rough=.6); B('veil1', 'chest', SPR)
K.ball(SPR + V(0, -.004, 0), .026, 'spring', 'chest', mirror=False, sq=(1, 1.3, 1))
tp2 = V(0, BY + PEAK[1][1] + .16, PEAK[1][0]); gp = np.random.default_rng(23); arc = lambda t: SPR * ((1 - t) ** 2)[:, None] + (lerp(SPR, tp2, .34) + V(0, .40, 0)) * (2 * t * (1 - t))[:, None] + tp2 * (t ** 2)[:, None]      # the sand does not run down only: the wind carries it over to the other summit
for i in range(8):
    t1 = (.86, .52, .70, .40, .62, .78, .46, .58)[i]; t = np.linspace(0, t1, 26); f = t / t1; sx = (i - 3.5) / 3.5; q = arc(t) + np.c_[sx * (.012 + .085 * t ** .8) + .010 * np.sin(t * 9 + i), .030 * np.cos(i * 2.4) * t ** .6 + .014 * np.sin(t * 11 + i * 1.7), 0 * t]; K.hard2(list(q), list((.017 - .0035 * (i % 3)) * np.interp(f, [0, .12, .55, 1], [.75, 1., .70, .04])), 'spring' if i % 3 == 0 else 'fall', 'veil1', mirror=False, flat=1.5, n=30, seg=6)
for i in range(34): t = np.array([gp.uniform(.30, 1.) ** .8]); grain(arc(t)[0] + V(gp.normal(0, .045), gp.normal(0, .030), gp.normal(0, .020)), gp.uniform(.005, .012) * (1.2 - .4 * t[0]), 'veil1')
add = ek.adder(K, STONE); rt_ = np.random.default_rng(31)
def hash3(M): i = np.round(M * 6).astype(int); return ((i[:, 0] * 7349 + i[:, 1] * 1931 + i[:, 2] * 8317) % 97) / 97.
def table(c, R_, hh, bone, seed, tilt=(0, 0), snow=0.):
    """A piece of desert torn out of the ground: flat top, layered sides, a broken point below. Snow > 0 gives it a small summit of its own."""
    n = 11; a = np.arange(n) / n * 6.283 + rt_.uniform(-.17, .17, n); rr = R_ * rt_.uniform(.82, 1.12, n); lv = [(0, 1.), (-.13, 1.03), (-.16, .90), (-.36, .86), (-.40, .70), (-.62, .58), (-.67, .42), (-.86, .24)]; M_ = rot(tilt[0], seed * 50 % 360, tilt[1]); e_ = seed * 1.7; DE = V(np.sin(e_), 0, np.cos(e_)); v = np.vstack([np.c_[np.sin(a) * rr * k_ * rt_.uniform(.95, 1.05, n), np.full(n, y_ * hh) + rt_.uniform(-.012, .012, n) * hh, np.cos(a) * rr * k_ * rt_.uniform(.95, 1.05, n)] for y_, k_ in lv] + [[[rt_.uniform(-.1, .1) * R_, -hh, rt_.uniform(-.1, .1) * R_]], [[0, .015, 0]]]); f = []; L = len(lv)
    for l in range(L - 1):
        for j_ in range(n): m = (j_ + 1) % n; f += [[l * n + j_, l * n + m, l * n + n + j_], [l * n + m, l * n + n + m, l * n + n + j_]]
    f = np.array(f + [[(L - 1) * n + j_, (L - 1) * n + (j_ + 1) % n, L * n] for j_ in range(n)] + [[j_, L * n + 1, (j_ + 1) % n] for j_ in range(n)]); P0 = V(*c); v2, f2 = harden(P0 + v @ M_.T, ek.outer(P0 + v @ M_.T, f, P0 - M_[:, 1] * hh * .35), 24.)
    def fn(P, N):
        q = (P - P0) @ M_; up = (N @ M_)[:, 1]; y = -q[:, 1] / hh; w = y * 9 + .5 * noise3(P + seed, 7., 2); i_ = np.floor(w).astype(int); cc = np.array(LC)[i_ % len(LC)] * (.86 + .28 * noise3(P, 40., 3))[:, None]; g, ge = sand(P, N, .6); tp_ = smooth(.55, .85, up) * smooth(.10, .02, y) * smooth(-.05, .12, (q @ DE) / R_ + .9 * (noise3(P + seed, 14., 3) - .5) + .05); rim = np.exp(-((y - .02) / .030) ** 2) * (1 - tp_) * .5; c_ = mix(cc, X('#3a1230'), smooth(.30, .0, np.abs((w % 1) - .5)) * 0 + np.exp(-(((w % 1) - .02) / .06) ** 2) * .5); c_ = mix(c_, g, np.maximum(tp_, rim * .8)); hot = smooth(.55, 1.05, y); c_ = mix(c_, X('#ffb84a'), hot * .55); return c_, .002 * np.sin(w * 6.283), np.full(len(P), .86), ge * np.maximum(tp_, rim * .8)[:, None] * .8 + X('#ff9a2e') * (hot * .55)[:, None]
    add(v2, f2, fn, bone); T_ = lambda x, y, z: P0 + M_ @ V(x, y, z)
    if snow:
        n2 = 7; a2 = np.arange(n2) / n2 * 6.283; pv = np.vstack([np.c_[np.sin(a2) * R_ * .62 * k_, np.full(n2, y_ * snow), np.cos(a2) * R_ * .62 * k_] * rt_.uniform(.9, 1.1, (n2, 1)) for y_, k_ in ((-.05, 1.), (.38, .60), (.72, .28))] + [[[0, snow, 0]]]); pf = np.array([q for l in (0, 1) for j_ in range(n2) for q in ([l * n2 + j_, l * n2 + (j_ + 1) % n2, l * n2 + n2 + j_], [l * n2 + (j_ + 1) % n2, l * n2 + n2 + (j_ + 1) % n2, l * n2 + n2 + j_])] + [[2 * n2 + j_, 2 * n2 + (j_ + 1) % n2, 3 * n2] for j_ in range(n2)]); pw = P0 + pv @ M_.T; v3, f3 = harden(pw, ek.outer(pw, pf, P0 + M_[:, 1] * snow * .2), 12.)
        def fp(P, N): y = ((P - P0) @ M_)[:, 1] / snow; fc = hash3(N); sn_ = smooth(.40, .50, y + .20 * (fc - .5)); c_ = mix(mix(X('#7a3452'), X('#d9774a'), np.clip(.3 + .5 * fc + .3 * N[:, 1], 0, 1)), X('#fbfcff'), sn_); return c_, 0 * y, np.full(len(P), .7), np.zeros((len(P), 3))
        add(v3, f3, fp, bone)
    S0 = T_(np.sin(e_) * R_ * .96, .004, np.cos(e_) * R_ * .96); od = unit((S0 - P0) * V(1, 0, 1)); G0 = S0 + od * .034; low = S0[1] < .50; y1 = .0 if low else S0[1] - .34; w_ = R_ * .070      # the sand runs off its edge
    K.hard2([S0 - od * .05 + V(0, .008, 0), S0 + od * .012 + V(0, -.004, 0), G0 * V(1, 0, 1) + V(0, lerp(S0[1], y1, .35), 0), G0 * V(1, 0, 1) + V(0, lerp(S0[1], y1, .7), 0), G0 * V(1, 0, 1) + V(0, y1, 0)], [w_ * .9, w_ * 1.3, w_ * .85, w_ * .70, w_ * (.9 if low else .30)], 'fall', bone, mirror=False, n=16, seg=6)
    if low: K.hard2([G0 * V(1, 0, 1) + V(0, y_, 0) for y_ in (-.012, .010, .032, .066)], [.125, .100, .052, .004], 'heap', 'perch', mirror=False, n=8, seg=9)      # a new little dune where it lands
    else: [grain(G0 * V(1, 0, 1) + V(rt_.uniform(-.008, .008), y1 - .030 - .042 * q - .010 * q * q, rt_.uniform(-.008, .008)), .013 - .0018 * q, bone) for q in range(5)]      # or it stops half way, with the hour
for i, (x, y, z, Rt, hh, tl, sw) in enumerate(((-.92, 1.36, .16, .170, .220, (-6, 8), .22), (.42, 1.42, -1.16, .150, .195, (-7, -8), .20), (-.62, 1.02, -1.02, .100, .132, (9, -7), .0), (.12, 1.86, -.98, .080, .108, (-10, 6), .0))):
    bn = 'perch' if y < .5 else f'veil{i + 2}'; y < .5 or B(bn, 'root', V(x, y, z)); table((x, y, z), Rt, hh, bn, i + 3, tl, sw)
# ================================================================ pose: pacing, both right legs swing forward together, the head stays level and high
K.pose = dict(hips=[0, .02, .025], spine=[0, .02, -.01], chest=[0, .02, -.015], neck=[-.04, .08, 0], neck1=[-.02, .08, 0], neck2=[.02, .08, 0], neck3=[.02, .06, 0], head=[-.10, .06, .03], jaw=[.0, 0, .05], faR=[-.30, 0, 0], fbR=[-.02, 0, 0], fcR=[.18, 0, 0], fdR=[.10, 0, 0], baR=[-.26, 0, 0], bbR=[.02, 0, 0], bcR=[.06, 0, 0], bdR=[.16, 0, 0], faL=[.12, 0, 0], fbL=[.06, 0, 0], fcL=[-.02, 0, 0], fdL=[-.16, 0, 0], baL=[.12, 0, 0], bbL=[.02, 0, 0], bcL=[.04, 0, 0], bdL=[-.18, 0, 0], tail0=[.05, .10, 0], tail1=[.05, .10, 0], tail2=[-.10, 0, 0])
from wonder import wonder
wonder(K, flow=['fall', 'spring', lambda A, N, q, P: (smooth(.150, .095, np.hypot(P[:, 0], P[:, 1] - WY)) * smooth(.15, .10, np.abs(P[:, 2] - WZ)), 0)], shed=[lambda A, N, q, P: (smooth(BY + .30, BY + .52, P[:, 1]) * (P[:, 2] < -.20), 0)], into='sparks', trace='light', power=tuple(SPR + V(0, .14, -.02)), reach=.42)
print('hard tris', sum(len(q[0][1]) * (1 + bool(q[3])) for q in K.parts), 'parts', len(K.parts))
K.save(res=.0085, tris=30000)
