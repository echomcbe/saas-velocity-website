"""EARTH 2. ANKYLADE, the Walking Rampart. Ankylosaur: the end of an old desert wall that turned out to be asleep. Built like the fortress it guarded:
very low, very broad, nothing on top but roof. Calm. It looks you over like a guard at a gate, and the tail is already up.
Every part serves that: the armour is a real ankylosaur's (keeled bone plates in cross rows, two half rings on the neck, a mosaic on the skull, bony
eyelids, spikes along the flank, a tail that is stiff like the handle of a hammer), but the builders of the wall have tiled it: round-cornered tiles,
ochre with brick chevrons that point to the tail, one turquoise stone where four tiles meet and nowhere else. The flank spikes stand like battlements.
Famous feature, twice life size: the tail club. Motif: the round-cornered square (back, tail, skull, club), big on the back, small toward face and tail.
Ring: the club. The tail bones close into a ring of fitted stone blocks and hold the wrecking ball inside it.
60 ochre and sand / 30 brick and brown hide / 10 turquoise, the only thing that glows."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.optimize import least_squares
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.ndimage import gaussian_filter1d
from skimage.measure import marching_cubes
GLOW = '#2fb0a5'; DR = bool(os.environ.get('DRAFT')); QK = float(os.environ.get('QK', 0)); X = hexc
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
def abx(P): return np.c_[np.abs(P[:, 0]), P[:, 1:]]
def hash1(*k): h = 0; h = sum((np.asarray(q).astype(np.int64) + 57) * m for q, m in zip(k, (73856093, 19349663, 83492791))); return ((h ^ (h >> 13)) * 1103 % 100003) / 100003.
STONE = []
class Fort(Beast):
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
        """Pebbled hide: round scales, bigger on the outside of the legs, folds at throat and elbows, dark seams under the tiles."""
        c, h, r, e = super()._skin(P, N); A = abx(P); q = hq(P); face = np.linalg.norm(q - V(0, -.02, .25), axis=1) < .75
        k = np.where(face, .026, .040); l, i, d_ = cracks(A, .040, 4, .30, .16); l2, i2, d2 = cracks(A, .024, 6, .3, .17); l, i, d_ = np.where(face, l2, l), np.where(face, i2, i), np.where(face, d2, d_); c = c * (1 - .34 * l + .26 * (i - .5))[:, None]; h = h + .0050 * smooth(0, .55, d_) * (k / .04) - .0014 * l
        D = s.dec[0]; v = A - D['o']; x, y = (v @ D['u']) / D['z'], (v @ D['v']) / D['z']; rr = np.hypot(x * .72, y * 1.15); k = sum(smooth(.12, .03, np.abs(rr - r0 - .04 * np.sin(x * 4 + j))) for j, r0 in enumerate((1.02, 1.36, 1.74))) * smooth(-.25, -.55, y) * (np.abs(v @ D['d']) < .10)
        m = np.hypot(q[:, 2] - .175, q[:, 1] + .125); k = k + sum(smooth(.0075, .002, np.abs(m - r0)) for r0 in (.036, .066, .102)) * smooth(.19, .165, q[:, 2]) * (np.abs(q[:, 1] + .13) < .09) * (q[:, 0] > .1)
        dn = np.linalg.norm(q - (NO - K.hc) / H, axis=1); k = k + sum(smooth(.006, .002, np.abs(dn - r0)) for r0 in (.044, .064)) * .7
        th_ = smooth(-.10, -.30, N[:, 1]) * (A[:, 2] > .70) * (q[:, 2] < .30); k = k + smooth(.70, .95, np.abs(np.sin(A[:, 2] * 34 + 1.2 * np.sin(A[:, 0] * 9) + 2 * noise3(A, 5., 2)))) * th_ * .8
        el = np.minimum(np.linalg.norm((A - F_[1] - V(0, .01, .11)) * V(.6, 1, 1), axis=1), np.linalg.norm((A - R_[1] - V(0, -.03, .13)) * V(.6, 1, 1), axis=1)); k = k + smooth(.55, .9, np.sin(A[:, 1] * 150 + 3 * noise3(A, 8., 2))) * smooth(.13, .05, el) * .8
        k = np.clip(k, 0, 1); c = c * (1 - .48 * k)[:, None]; h = h - .0055 * k
        a, u, w = shell(P)[:3]; under = smooth(.06, -.02, a - EDGE(P[:, 2])) * (P[:, 2] < 1.20) * (P[:, 1] > .42); c = mix(c, X('#2e1d16'), under * .80)
        return c, h, r, e
K = Fort('earth_02'); b = K.b; B = b.bone; K.shade = (.62, .50, .42)
EYES['guard'] = [(-1.04, -.16), (-.62, .10), (.0, .19), (.62, .17), (1.10, .02), (.76, -.28), (.22, -.47), (-.34, -.49), (-.82, -.36)]
# ================================================================ body: a shield on four short columns. Highest over the hips, head low, a tail like the handle of a hammer
H = K.H = 1.0; K.S, K.L, K.G, K.leg = 1.0, .9, .3, .55; K.hc = V(0, .56, 1.48); h = K.h; hq = lambda P: (abx(P) - K.hc) / H; N = [V(0, .60, .96), V(0, .58, 1.18)]; K.nk = N; K.nb = N[0]
T = K.tail = [V(0, .68, -1.12), V(0, .69, -1.42), V(0, .69, -1.72), V(0, .69, -2.02), V(0, .69, -2.30), V(0, .69, -2.52)]; CL = V(0, .69, -2.84)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .66, -.62]); B('spine', 'hips', [0, .68, -.05]); B('chest', 'spine', [0, .64, .50]); B('neck', 'chest', N[0]); B('head', 'neck', h(0, .02, -.26)); B('jaw', 'head', h(0, -.12, -.02)); p = 'hips'
for i in range(5): p = B(f'tail{i}', p, T[i])
F_ = [V(.52, .50, .60), V(.675, .345, .52), V(.650, .175, .61), V(.650, .07, .62)]; R_ = [V(.50, .56, -.66), V(.675, .385, -.52), V(.650, .195, -.70), V(.650, .07, -.67)]; K.fr, K.bk = F_, R_
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1)
    for i, z in enumerate('abc'): B('f' + z + c, 'chest' if i == 0 else 'f' + 'abc'[i - 1] + c, F_[i] * m)
    for i, z in enumerate('abc'): B('b' + z + c, 'hips' if i == 0 else 'b' + 'abc'[i - 1] + c, R_[i] * m)
b.ell('spine', [0, .62, -.04], [.850, .375, .88], .14); b.ell('hips', [0, .67, -.58], [.790, .415, .66], .14); b.ell('chest', [0, .60, .52], [.735, .350, .58], .14); b.ell('chest', [0, .55, .84], [.50, .29, .36], .14)
b.slab('neck', V(0, .59, 1.00), N[1], .410, .345, V(0, 1, 0), .74, .14); b.slab('neck', N[1], h(0, -.01, -.10), .345, .300, V(0, 1, 0), .74, .10)
TR = [.400, .295, .215, .165, .140, .135]
for i in range(5): b.slab(f'tail{i}', T[i], T[i + 1], TR[i], TR[i + 1], V(0, 1, 0), .80, .08)
b.slab('hips', V(0, .66, -.80), T[0], .58, TR[0], V(0, 1, 0), .68, .16)
b.ell('tail4', CL + V(0, 0, .365), [.165, .125, .135], .07); [b.cap('tail4', CL + V(.10, y * .06, .33), CL + V(.135, y * .150, .215), .062, .030, .03) for y in (-1, 1)]   # the last vertebra is a fist that grips the ring
# legs: shoulder and thigh carry the weight, the elbow stands out, the foot is a round pad. The mass above belongs to the trunk, so the tiles never sink in
b.ell('chest', [.47, .52, .56], [.235, .225, .280], .10, rot(-8, 0, 10)); b.ell('hips', [.45, .56, -.62], [.265, .275, .330], .10, rot(-14, 0, 10))
b.ell('faR', lerp(F_[0], F_[1], .72) + V(.005, -.01, .01), [.150, .150, .180], .06, rot(-10, 0, 18)); b.cap('faR', lerp(F_[0], F_[1], .4), F_[1], .150, .142, .07); b.ell('faR', F_[1] + V(.02, .0, -.090), [.100, .095, .090], .05)
b.cap('fbR', F_[1], F_[2], .142, .118, .05); b.ell('fbR', lerp(F_[1], F_[2], .30) + V(.022, 0, .034), [.145, .115, .150], .05); b.cap('fcR', F_[2], F_[3], .120, .148, .04)
b.ell('baR', lerp(R_[0], R_[1], .70) + V(.01, -.01, .02), [.175, .195, .235], .07, rot(-20, 0, 12)); b.cap('baR', lerp(R_[0], R_[1], .4), R_[1], .19, .155, .08); b.ell('baR', R_[1] + V(.015, -.02, .060), [.135, .110, .110], .05); b.cap('bbR', R_[1], R_[2], .150, .114, .06); b.ell('bbR', lerp(R_[1], R_[2], .32) + V(.015, 0, -.040), [.132, .135, .145], .05, rot(36)); b.ell('bcR', R_[2] + V(0, .005, -.055), [.098, .080, .090], .04); b.cap('bcR', R_[2], R_[3], .118, .148, .04)
NAILS = []
for bone, j, k, n_ in (('fcR', F_[3], 1.0, 5), ('bcR', R_[3], 1.0, 4)):
    c = V(j[0], .050, j[2] + .022); b.ell(bone, c, V(.170, .072, .172) * k, .04)
    for a in np.linspace(-1.05, 1.05, n_): w = 1 - .16 * abs(a); d = V(np.sin(a), 0, np.cos(a)); q = c + d * V(.138, 0, .138) * k; b.ell(bone, q, V(.050 * w, .050, .050) * k, .018, rot(0, np.degrees(a))); NAILS.append((bone, q + d * .034 * k + V(0, -.004, 0), a, w * k))
# ================================================================ head: a broad flat triangle, wide cheeks, a cropping beak
c_, e_ = K._c, K._e
b.slab('head', h(0, .015, -.18), h(0, -.015, .36), .350 * H, .215 * H, V(0, 1, .05), .46, .08 * H); e_('head', (.255, .010, -.160), (.125, .100, .120), .06); e_('head', (.235, -.080, .010), (.105, .085, .170), .06); b.slab('head', h(0, -.030, .28), h(0, -.080, .505), .185 * H, .092 * H, V(0, 1, .24), .50, .05 * H); e_('head', (0, -.112, .530), (.088, .034, .048), .03); c_('head', (0, -.018, .340), (0, -.066, .530), .052, .026, .035)
c_('head', (.120, .082, .330), (.300, .092, .070), .036, .054, .05); e_('head', (.066, -.030, .440), (.032, .030, .052), .030)   # brow ridge, nostril swelling
b.slab('jaw', h(0, -.170, -.06), h(0, -.172, .42), .260 * H, .110 * H, V(0, 1, 0), .30, .05 * H); e_('jaw', (0, -.172, .475), (.080, .032, .064), .04); e_('jaw', (.185, -.150, .0), (.090, .065, .140), .05)
b.cut('head', h(.300, .018, .205), V(.080, .062, .120) * H, .06 * H, rot(0, 66))   # the socket
K.nz = .60; K.freeze(); NO, NN = K.hit(h(.060, -.030, .42), V(.85, .10, .85), .4); b.cut('head', NO, V(.022, .016, .026) * H, .010 * H, align(NN)[:, [0, 2, 1]])
K.mouth(-.128, .16, .66, .0060, .32, 2., .02)
K.look('guard', at=(.262, .016, .190), look=(.82, .10, .56), size=.104, top='#0c6e72', low='#58e6d0', tilt=0, lid=.018, slit=.30, tall=.80, iris=(.02, -.10, .46), glow=.6, lash='#0f0b0a', pupil='#07100f')
K.freeze()
# ================================================================ the shell: rows run round the body, columns run from neck to tail and shrink with it
ZG = np.linspace(-2.6, 1.4, 161); YC = lambda z: np.interp(z, [-2.6, -1.4, -.9, 1.0, 1.4], [.69, .69, .60, .55, .54])
def _reach(d): t = np.linspace(0, 1.1, 260); return np.array([t[np.argmax(field(K.base, V(0, YC(z), z) + V(*d) * t[:, None]) > 0)] for z in ZG])
WG, HG = gaussian_filter1d(_reach((1, 0, 0)), 3), gaussian_filter1d(_reach((0, 1, 0)), 2); Wz, Hz = (lambda z: np.interp(z, ZG, WG)), (lambda z: np.interp(z, ZG, HG))
EDGE = lambda z: np.interp(z, [-2.5, -1.5, -1.15, -.7, 0., .6, .95, 1.25], [1.95, 1.75, 1.42, 1.58, 1.62, 1.55, 1.42, 1.30])
BOW = lambda z: np.interp(z, [-2.5, -1.4, -.9, .6, 1.2], [.05, .06, .17, .17, .08])
ROW = np.array([1.17, 1.03, .89, .67, .42, .14, -.17, -.47, -.76, -1.02, -1.22, -1.42, -1.57, -1.72, -1.87, -2.02, -2.16, -2.30, -2.44]); COLS = np.array([2.5, 2.5] + [3.5] * 8 + [2.5] + [1.5] * 7); NR = len(COLS)
def shell(P):
    """angle from the top, row number (float, grows to the tail), column (float, 0 on the middle line)"""
    A = abx(P); z = A[:, 2]; a = np.arctan2(A[:, 0] / Wz(z), (A[:, 1] - YC(z)) / Hz(z)); zz = z + BOW(z) * (a / 1.6) ** 2; u = np.interp(-zz, -ROW, np.arange(NR + 1.), left=-1., right=NR + 1.); i = np.clip(np.floor(u), 0, NR - 1).astype(int); v = a / EDGE(z) * COLS[i]; return a, u, v, i, z
def tile(P):
    """Distance to the edge of the round-cornered tile a point lies in, and where on it."""
    a, u, v, i, z = shell(P); j = np.round(v); L_ = (ROW[:-1] - ROW[1:])[i]; w = EDGE(z) / COLS[i] * np.sqrt((Wz(z) * np.cos(a)) ** 2 + (Hz(z) * np.sin(a)) ** 2); x, y = (v - j) * w, (u - i - .5) * L_; g = .009; hx, hy = w / 2 - g, L_ / 2 - g; r = .34 * np.minimum(hx, hy); qx, qy = np.abs(x) - hx + r, np.abs(y) - hy + r
    sd = np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - r; sd = np.where((u < 0) | (u >= NR) | (j > COLS[i] - .4), np.maximum(sd, .03), sd); return sd, x / np.maximum(hx, .01), y / hy, i, j, np.minimum(hx, hy)
def at_shell(zz, a):
    """The skin point at a row line and angle."""
    z = zz
    for _ in range(6): z = zz - BOW(z) * (a / 1.6) ** 2
    o = V(0, YC(z), z); return K.hit(o, V(Wz(z) * np.sin(a), Hz(z) * np.cos(a), 0), 1.1) + (z,)
OCH = [X(q) for q in ('#5a3d22', '#9b7440', '#c59d5f', '#ecd7a8')]; BRI = [X(q) for q in ('#42201a', '#7c3a2a', '#a35a42', '#dba98a')]; CRE = [X(q) for q in ('#6e5438', '#b89a68', '#dcc592', '#f3e6c0')]
def stonecol(A, N, pal, seed, d=None):
    f1 = facet(A, 4., seed); w = noise3(A, 4., 4) - .5; g = noise3(A, 26., 3) - .5; v = .50 + .30 * f1 + .55 * w + .30 * g + .12 * N[:, 1]; P0, P1, P2, P3 = [np.asarray(q) for q in pal]; c = mix(P0, P1, smooth(.0, .42, v)[:, None] if P0.ndim > 1 else smooth(.0, .42, v)); c = mix(c, P2, smooth(.40, .85, v)); pit = smooth(.70, .78, noise3(A + 3, 30., 2)); sp = noise3(A, 70., 2) - .5
    return c * (1 + .34 * sp - .26 * pit)[:, None], .0030 * sp + .004 * g - .003 * pit
def brick(i, j): return (i + j) % 3 == 1      # chevrons that point to the tail
def tilepaint(P, N):
    A = abx(P); sd, x, y, i, j, r = tile(P); m = brick(i, j); id_ = hash1(i, j, i * 0 + 3); c1, h1 = stonecol(A, N, OCH, 5); c2, h_ = stonecol(A, N, BRI, 7); c = np.where(m[:, None], c2, c1) * (.86 + .28 * id_)[:, None]; edge = np.where(m[:, None], BRI[3], OCH[3]); wear = smooth(-.030, -.010, sd) * smooth(.30, .65, noise3(A, 14., 2)); c = mix(c, edge, wear * .55)
    ins = np.abs(sd + .30 * r); line = smooth(.0050, .0018, ins) * (r > .045); c = c * (1 - .46 * line)[:, None]; c = c * (1 - .16 * smooth(-.30, -.36, sd / r) * (r > .045))[:, None]; l, _, e = cracks(A, .30, 21, .5, .010); l = l * (id_ > .45); c = c * (1 - .5 * l)[:, None]; c = c * lerp(.42, 1., smooth(.004, -.012, sd))[:, None]
    return c, h_ - .0055 * line - .004 * l, np.full(len(P), .72), c * 0
def tileheight(P):
    A = abx(P); sd, x, y, i, j, r = tile(P); id_ = hash1(i, j, i * 0 + 3); k = np.clip(r / .13, .42, 1.15); keel = np.clip(1 - np.abs(x) * 1.15, 0, 1) ** 1.15 * (.35 + .65 * smooth(-1., .8, y)); return k * (.040 + .014 * (id_ - .5) + .012 * y + .034 * keel) + .016 * k * facet(A, 9., 31) - .007 * smooth(.012, .004, np.abs(sd + .30 * r)) * (r > .06) + .006
BANDS = [('neck', 0, 1), ('chest', 1, 5), ('spine', 5, 7), ('hips', 7, 10), ('tail0', 10, 11), ('tail1', 11, 13), ('tail2', 13, 15), ('tail3', 15, 17), ('tail4', 17, 18)]; TB = dict(neck=2600, chest=15000, spine=9000, hips=12500, tail0=2600, tail1=2600, tail2=2200, tail3=1700, tail4=800)
def band(i): return next(q for q, a, c in BANDS if a <= i < c)
for bone, i0, i1 in BANDS[:2] if os.environ.get('HEAD') else BANDS:
    def reg(P, i0=i0, i1=i1): q = tile(P); return np.where((q[3] >= i0) & (q[3] < i1), q[0], .05)
    K.slabon(reg, tileheight, bone, ((0, .28, ROW[i1] - .26), (1.06, 1.24, ROW[i0] + .04)), tilepaint, TB[bone], round_=.026, ang=30.)
# ---- turquoise, only where four tiles meet
def gem(p, n, r, bone):
    m, k = 6, 11; a = np.arange(k) / k * 6.283; t = np.linspace(0, 1, m); R = align(n); q = np.concatenate([p + (R[:, :1] * np.cos(a) + R[:, 2:] * np.sin(a)).T * r * np.cos(u * 1.45) ** .72 + n * r * .82 * np.sin(u * 1.5) for u in t]); q = np.vstack([q, p + n * r * .86]); f = [[i * k + j, i * k + (j + 1) % k, (i + 1) * k + j] for i in range(m - 1) for j in range(k)] + [[i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j] for i in range(m - 1) for j in range(k)] + [[(m - 1) * k + j, (m - 1) * k + (j + 1) % k, m * k] for j in range(k)]; f = np.array(f); nn = np.cross(q[f[:, 1]] - q[f[:, 0]], q[f[:, 2]] - q[f[:, 0]]); f = f if (nn * (q[f].mean(1) - p)).sum() > 0 else f[:, ::-1]
    def paint(P, N): _, i, e = cracks(P, r * .9, 9, .5); v = smooth(.10, .02, e); w = noise3(P, 30., 3); c = mix(X('#0f7f78'), X('#45d0bd'), smooth(.25, .75, w)); c = mix(c, X('#a5f3e2'), smooth(.55, 1., N @ n) * .35); c = mix(c, X('#3a2415'), v * .75); return c, -.0015 * v, np.full(len(P), .42), X('#1fae9f') * (.16 * (1 - v))[:, None]
    STONE.append(paint); K.parts.append(((q, f, np.full(len(q), len(STONE) - 1.)), 7, bone, bool(p[0] > .01)))
for i in range(1, NR):
    if COLS[i] != COLS[i - 1] or band(i) != band(i - 1) and i > 10: continue
    for j in range(int(COLS[i] - .5)):
        L_ = min(ROW[i - 1] - ROW[i], ROW[i] - ROW[i + 1]); z0 = ROW[i] - .1; p, n, z = at_shell(ROW[i], (j + .5) / COLS[i] * EDGE(z0)); r = np.clip(L_ * (.150 - .014 * j), .014, .044); gem(p + n * (.012 + .10 * L_), n, r, band(i))
# ---- battlements: a row of stout spikes along the edge of the shield
def merlon(p, d, L_, w, t_, bone, back=(0, 0, -1), pal=CRE, root=BRI, bend=.22):
    d = unit(V(*d)); u = unit(np.cross(d, unit(V(*back) - d * np.dot(V(*back), d)))); s_ = np.cross(u, d); m, k = 8, 10; a = np.arange(k) / k * 6.283; t = np.linspace(0, 1, m); rad = np.interp(t, [0, .18, .5, .8, .94, 1], [1.14, 1., .74, .42, .20, .03]); C = p + d * ((t * 1.18 - .18) * L_)[:, None] - s_ * (bend * L_ * t ** 2)[:, None]; sg = lambda q, e: np.sign(q) * np.abs(q) ** e
    q = (C[:, None] + s_ * (sg(np.cos(a), .9)[None] * rad[:, None] * w)[..., None] + u * (sg(np.sin(a), .9)[None] * rad[:, None] * t_)[..., None]).reshape(-1, 3); q = q + (q - np.repeat(C, k, 0)) * (.34 * facet(abx(q), 11., 17))[:, None]; f = np.array([z for i in range(m - 1) for j in range(k) for z in ([i * k + j, i * k + (j + 1) % k, (i + 1) * k + j], [i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j])]); nn = np.cross(q[f[:, 1]] - q[f[:, 0]], q[f[:, 2]] - q[f[:, 0]]); f = f if (nn * (q[f].mean(1) - np.repeat(C[:-1], k * 2, 0))).sum() > 0 else f[:, ::-1]; q, f = harden(q, f, 34.)
    def paint(P, N): A = abx(P); t = np.clip((A - p) @ d / L_, 0, 1); c, h_ = stonecol(A, N, pal, 9); c1, _ = stonecol(A, N, root, 11); e = t + .16 * (noise3(A, 9., 3) - .5); c = mix(c1, c, smooth(.10, .42, e)); g = smooth(.75, 1., .5 + .5 * np.cos(e * 40)) * smooth(.7, .3, t); c = c * (1 - .22 * g)[:, None] * lerp(.45, 1., smooth(-.02, .16, t))[:, None]; return c, h_ - .003 * g, np.full(len(P), .68), c * 0
    STONE.append(paint); K.parts.append(((q, f, np.full(len(q), len(STONE) - 1.)), 7, bone, True))
SP = [.12, .16, .25, .30, .31, .30, .29, .29, .25, .19, .17, .15, .14, .125, .11, .10, 0, 0]
for i in range(NR):
    if not SP[i]: continue
    zc = (ROW[i] + ROW[i + 1]) / 2; L_ = ROW[i] - ROW[i + 1]; z1 = zc - .12; p, n, z = at_shell(zc, EDGE(z1) + .05); merlon(p + n * .012, unit(n * V(1, .3, 1)) + V(0, .16, -.26), SP[i], L_ * .44, L_ * .27, band(i))
# ================================================================ the club: a ring of fitted blocks with the wrecking ball held inside
RR, RB = .365, .285
def cpol(P): A = abx(P) - CL; r = np.hypot(A[:, 1], A[:, 2]); return A, r, np.arctan2(A[:, 1], A[:, 2])
def ringsdf(P):
    A, r, ph = cpol(P); s_ = ph * 11 / 6.283; j = np.abs(s_ - np.round(s_)) * 6.283 / 11 * RR; id_ = hash1(np.round(s_) % 11, 0 * r, 0 * r + 5); x, y = np.abs(A[:, 0]) - .100 - .014 * (id_ - .5), np.abs(r - RR) - .062 - .012 * (id_ - .5); q = np.hypot(np.maximum(x + .025, 0), np.maximum(y + .025, 0)) + np.minimum(np.maximum(x, y) + .025, 0) - .025
    jj = .5 * 6.283 / 11 * RR - j; return q + .020 * smooth(.020, .002, jj) + .016 * facet(abx(P), 11., 41)
def ballsdf(P): A = abx(P) - CL; r = np.linalg.norm(A, axis=1); d = A / (r[:, None] + 1e-9); _, i, e = cracks(d * .30, .165, 12, .10); return r - RB - .036 * smooth(.02, .38, e) - .055 * np.exp(-((1 - d[:, 0]) / .10) ** 2) + .012 * facet(abx(P), 10., 43)
def ringpaint(P, N):
    A = abx(P); _, r, ph = cpol(P); s_ = ph * 11 / 6.283; id_ = hash1(np.round(s_) % 11, 0 * r, 0 * r + 5); jj = (.5 - np.abs(s_ - np.round(s_))) * 6.283 / 11 * RR; c, h_ = stonecol(A, N, CRE, 13); c = c * V(.96, .87, .78) * (.80 + .30 * id_)[:, None] * lerp(.40, 1., smooth(.002, .016, jj))[:, None]; inn = smooth(RR - .050, RR - .068, r); c = c * (1 - .5 * inn)[:, None]; return c, h_, np.full(len(P), .72), X('#1fae9f') * (inn * .35)[:, None]
def ballpaint(P, N):
    A = abx(P); d = unit3(A - CL); _, i, e = cracks(d * .30, .165, 12, .10); c, h_ = stonecol(A, N, BRI, 15); c = c * (.82 + .32 * i)[:, None] * lerp(.34, 1., smooth(.03, .20, e))[:, None]; c = mix(c, BRI[3], smooth(.45, .9, e) * smooth(.4, .7, noise3(A, 14., 2)) * .35); return c, h_, np.full(len(P), .70), c * 0
K.solid(ringsdf, CL - V(0, .50, .50), CL + V(.24, .50, .50), 'tail4', ringpaint, 5200, 28.); K.solid(ballsdf, CL - V(0, .37, .37), CL + V(.44, .37, .37), 'tail4', ballpaint, 4200, 28.)
# ================================================================ skull roof, eyelids, beak, cheek horns
MS = [(0, .455, 0), (0, .325, 1), (0, .165, 0), (0, -.020, 1), (0, -.205, 0), (0, -.375, 1), (.095, .395, 0), (.125, .250, 0), (.150, .075, 0), (.160, -.110, 0), (.170, -.290, 0), (.285, .020, 0), (.300, -.120, 1), (.310, -.270, 0)]   # the mask: x, z, brick?
MQ = np.array([(q[0] * m, q[1]) for q in MS for m in ((1, -1) if q[0] else (1,))]); MB = np.array([q[2] for q in MS for m in ((1, -1) if q[0] else (1,))], bool)
def roof(P): q = hq(P); return smax(.128 - np.linalg.norm((q - V(.262, .020, .190)) * V(1, 1, .92), axis=1), np.maximum(poly(q[:, 2], q[:, 0], [(-.32, -.1), (-.32, .30), (-.12, .335), (.06, .290), (.20, .205), (.32, .150), (.43, .098), (.490, .050), (.500, -.1)]), (.030 - .27 * np.clip(q[:, 2] - .1, 0, 1) - q[:, 1])), .02) * H
def roofcell(P):
    """Nearest stone of the mask and the distance to its joint."""
    q = hq(P)[:, [0, 2]]; D = np.linalg.norm(q[:, None] - MQ[None], axis=2); o = np.argsort(D, 1)[:, :3]; a = np.take_along_axis(D, o, 1); i = o[:, 0]; e = [(a[:, k] ** 2 - a[:, 0] ** 2) / (2 * np.linalg.norm(MQ[o[:, k]] - MQ[i], axis=1)) for k in (1, 2)]; return i, -smax(-e[0], -e[1], .020)
OUT = [k for k, q in enumerate(MQ) if abs(abs(q[0]) - .285) < 1e-6]
def roofreg(P): i, e = roofcell(P); return np.where(np.isin(i, OUT), (e + .0055) * H, smax((.0055 - e) * H, roof(P), .022))     # the place of the brow stone stays free
def roofpaint(P, N): A = abx(P); i, e = roofcell(P); m = MB[i][:, None]; c1, h1 = stonecol(A, N, OCH, 5); c2, _ = stonecol(A, N, BRI, 7); v = hash1(i * 1.7 + 3.1) if 0 else ((i * 7919) % 13) / 13.; c = np.where(m, c2, c1) * (.88 + .22 * v)[:, None]; c = mix(c, np.where(m, BRI[3], OCH[3]), smooth(.020, .010, e) * .35) * lerp(.42, 1., smooth(.003, .010, e))[:, None]; return c, h1, np.full(len(P), .72), c * 0
K.slabon(roofreg, lambda P: lerp(1., .62, smooth(.22, .48, hq(P)[:, 2])) * (.017 + .015 * smooth(.0, .055, roofcell(P)[1])) + .009 * facet(abx(P), 13., 35), 'head', ((0, h(0, -.14, 0)[1], h(0, 0, -.32)[2]), (.34, h(0, .32, 0)[1], h(0, 0, .56)[2])), roofpaint, 6400, round_=.012, ang=30.)
def rbox(x, y, a, c, r): qx, qy = np.abs(x) - a + r, np.abs(y) - c + r; return np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - r
def lidreg(P): D = K.dec[0]; v = abx(P) - D['o']; x, y = (v @ D['u']) / D['z'], (v @ D['v']) / D['z']; return np.maximum(smax(rbox(x - .10 + .16 * y, y - .74, 1.34, .52, .34), .17 - .10 * x * x - y, .16), np.abs(v @ D['d']) / .14 - 1) * D['z']
def lidpaint(P, N): A = abx(P); c, h_ = stonecol(A, N, BRI, 7); d = lidreg(P); c = mix(c, BRI[3], smooth(-.012, -.003, d) * .35) * (1 - .40 * smooth(.0035, .0012, np.abs(d + .020)))[:, None]; return c, h_, np.full(len(P), .72), c * 0
K.slabon(lidreg, lambda P: .017 + .012 * facet(abx(P), 11., 37) - .004 * smooth(.006, .002, np.abs(lidreg(P) + .020)), 'head', (h(.08, -.04, .0), h(.42, .24, .42)), lidpaint, 1700, mirror=True, round_=.014, ang=30.)
def scutes(items, bone, tris, th=.016):
    """A few small tiles set in the skin. items: (origin, ray, flow, half width, half length, brick?)"""
    Q = []
    for o, d, fl, a, c, m in items: p, n = K.hit(V(*o), V(*d), .8); f_ = unit(V(*fl) - n * np.dot(V(*fl), n)); Q.append((p, n, f_, np.cross(n, f_), a, c, m))
    D_ = lambda P: np.stack([np.maximum(rbox((abx(P) - p) @ s_, (abx(P) - p) @ f_, a, c, .55 * min(a, c)), np.abs((abx(P) - p) @ n) - .09) for p, n, f_, s_, a, c, m in Q], 1)
    def paint(P, N): A = abx(P); d = D_(P); j = d.argmin(1); d = d.min(1); c1, h_ = stonecol(A, N, OCH, 5); c2, _ = stonecol(A, N, BRI, 7); m = np.array([q[6] for q in Q], bool)[j][:, None]; c = np.where(m, c2, c1); c = mix(c, np.where(m, BRI[3], OCH[3]), smooth(-.009, -.003, d) * .30) * lerp(.40, 1., smooth(.003, -.006, d))[:, None]; return c, h_, np.full(len(P), .72), c * 0
    P0 = np.array([q[0] for q in Q]); r = max(max(q[4], q[5]) for q in Q) * 1.5 + .05; K.slabon(lambda P: D_(P).min(1), lambda P: th + .010 * facet(abx(P), 12., 51), bone, (np.maximum(P0.min(0) - r, [0, 0, -9]), P0.max(0) + r), paint, tris, mirror=True, round_=.014, ang=30.)
scutes([(lerp(F_[1], F_[2], t) + V(-.05, 0, 0), (1, .1, .42), (0, -1, .1), a, a * .56, m) for t, a, m in ((-.12, .118, 0), (.60, .104, 1), (1.22, .090, 0))], 'fbR', 900)
scutes([(lerp(R_[0], R_[1], t) + V(-.05, 0, .02), (1, .1, .05), (0, -1, .5), a, a * .56, m) for t, a, m in ((.42, .135, 0), (1.04, .120, 1))], 'baR', 900)
scutes([(lerp(R_[1], R_[2], t) + V(-.05, 0, -.02), (1, .1, .05), (0, -1, -.4), a, a * .56, m) for t, a, m in ((.52, .100, 0), (1.12, .086, 1))], 'bbR', 700)
def bk(P): q = hq(P); return q[:, 2] - .430 - 1.6 * np.clip(q[:, 1] + .098 - .040 * np.exp(-(q[:, 0] / .035) ** 2), 0, 1) + .12 * q[:, 0]     # how far in front of the root of the sheath; a tongue of horn runs up the middle
def beakpaint(P, N): A = abx(P); q = hq(P); t = smooth(-.005, .150, bk(P)); f = noise3(np.c_[np.arctan2(A[:, 0], .3) * 1.4, A[:, 1] * .25, A[:, 1] * 0], 22., 3) - .5; c = ramp(['#4a3526', '#6a5038', '#94764e', '#bfa271', '#dccb9e', '#c9b081'], np.clip(t + .22 * f, 0, 1)); g = .5 + .5 * np.sin(bk(P) * 190 + 5 * f); return c * (1 - .16 * g + .3 * f)[:, None], .0022 * f - .0012 * g, np.full(len(P), .50), c * 0
K.slabon(lambda P: np.maximum(-bk(P), (K.my(P) - P[:, 1]) / H - .010 - .020 * np.exp(-(hq(P)[:, 0] / .040) ** 2) * smooth(.46, .53, hq(P)[:, 2])) * H, lambda P: .006 + .010 * smooth(.0, .06, bk(P)), 'head', ((0, h(0, -.22, 0)[1], h(0, 0, .40)[2]), (.24, h(0, .08, 0)[1], h(0, 0, .72)[2])), beakpaint, 1600, round_=.008, ang=34.)
K.slabon(lambda P: np.maximum(-bk(P) + .015, (P[:, 1] - K.my(P)) / H + .010) * H, lambda P: .004 + .008 * smooth(.0, .06, bk(P)), 'jaw', ((0, h(0, -.30, 0)[1], h(0, 0, .40)[2]), (.24, h(0, -.08, 0)[1], h(0, 0, .72)[2])), beakpaint, 1000, round_=.008, ang=34.)
for o, d, L_, w in (((.10, .020, -.19), (.86, .26, -.50), .230, .088), ((.10, -.085, -.02), (.90, -.34, -.30), .165, .070)): p, n = K.hit(h(*o), V(*d) * V(1, .3, .6), .6); merlon(p, d, L_ * H, w * H, w * .72 * H, 'head', bend=.20)
K.pal('nail', ['#241812', '#46352a', '#80684c'], rough=.55)
for bone, q, a, w in NAILS: K.ball(q + V(np.sin(a), 0, np.cos(a)) * .006 - V(0, .006, 0), .056 * w, 'nail', bone, sq=(1.08, .86, .66), R=rot(-20, np.degrees(a)))
# ================================================================ hide: warm sand-brown, pale underneath, dusty feet
K.coat('#6e4a33', '#80573a', '#bd9068', 'plain', .050, 1., tone=.30, rough=.78, mouthc='#2c1618', marks=[K.m_below('#9c744c', .30, .16, .0), K.m_below('#6a4c32', .07, .05, .0), K.m_head('#4a3024', (.25, .03, .20), (.13, .12, .17), .5)])
# ================================================================ pose: it has stopped, turned its head to look at you, and lifted the tail
def step(J, dz, dy=0., toe=0.):
    R = lambda p, d: V(0, d[1] * np.cos(p) - d[2] * np.sin(p), d[1] * np.sin(p) + d[2] * np.cos(p)); D = [J[i + 1] - J[i] for i in range(3)]; goal = J[3] - J[0] + V(0, dy, dz); fn = lambda q: np.r_[(R(q[0], D[0]) + R(q[0] + q[1], D[1]) + R(toe, D[2]) - goal)[1:] * 20, q * .02]; a, c = least_squares(fn, [0., .05]).x; return [a, 0, 0], [c, 0, 0], [toe - a - c, 0, 0]
P_ = dict(chest=[0, .04, 0], neck=[-.04, -.03, 0], head=[.04, -.02, -.03], tail0=[.30, -.10, 0], tail1=[.30, -.18, 0], tail2=[.20, -.24, 0], tail3=[.05, -.26, 0], tail4=[-.10, -.16, .30])
for n, J, dz, dy, toe in (('fR', F_, .10, 0., 0.), ('fL', F_, -.08, 0., 0.), ('bR', R_, -.09, 0., 0.), ('bL', R_, .09, 0., 0.)):
    for q, r in zip('abc', step(J, dz, dy, toe)): P_[n[0] + q + n[1]] = r
K.pose = P_
K.save(tris=44000)
