"""EARTH 1. GRANICEROS, the Standing Stone. Rhino: the hill that walks. An old bull wallowed on the dry plain for so long that the mud baked into stone on his back. Calm and
patient, until he lowers his head.
Every part serves that: the stone lies exactly where a rhino has its folded armour (neck, shoulder, ribs, rump), moss grows only in the joints that
hold rain, the wallow has dried on belly and legs, the hide carries the rows of knobs a real one-horned rhino has, and the only hair he owns (ears,
tail) looks like dry plain grass. The horn starts as rock and ends as clear amber; the same amber breaks out of the
cracks along the spine, most of it at the shoulder. The stone is one block of layered canyon rock, so its bands run on from plate to plate.
Famous feature, twice life size: the horn. Motif: the crescent (horn, slab rims, spine crystals, nails).
Ring: the swollen collar at the root of a real rhino horn, turned to stone: three worn bands that hug the horn, amber glowing in the joints.
60 sandstone and dark hide / 30 dried mud and moss / 10 amber, the only thing that glows."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.optimize import least_squares
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from skimage.measure import marching_cubes
GLOW = '#c98a4a'; DR = bool(os.environ.get('DRAFT')); X = hexc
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
STONE = []
class Rhino(Beast):
    def slabon(s, reg, thick, bone, box, paint, tris=5000, mirror=False, round_=.022, sink=.012, ang=24.):
        """A slab of stone grown on the skin. reg(P) < 0 inside its outline (metres), thick(P) its height above the skin. mirror=False: reaches over the middle line."""
        r = .0105 if DR else .0070; A = s.base; lo, hi = V(*box[0]), V(*box[1]); lo[0] = lo[0] if mirror else 0.; n = np.ceil((hi - lo) / r).astype(int) + 1; m = 4; nc = n // m + 2; g = np.stack(np.meshgrid(*[lo[i] + (np.arange(nc[i]) + .4) * r * m for i in range(3)], indexing='ij'), -1).reshape(-1, 3); fc = field(A, g).reshape(nc)
        near = np.kron(np.abs(fc - .04) < .09 + r * m * 1.8, np.ones((m, m, m), bool))[:n[0], :n[1], :n[2]]; ix = np.argwhere(near); P = lo + ix * r; q = reg(P); k = q < r * 4; ix, P, q = ix[k], P[k], q[k]; d = np.full(n, .05, np.float32); fb = field(A, P); d[tuple(ix.T)] = smax(fb - thick(P), q, round_)
        full = d if mirror else np.concatenate([d[:0:-1], d], 0); v, f, _, _ = marching_cubes(full, 0.); v = v * r + V(lo[0] if mirror else -(n[0] - 1) * r, lo[1], lo[2]); f = f[(field(A, v)[f] > -sink).any(1)]; u, iv = np.unique(f, return_inverse=True); s.stone(v[u], iv.reshape(f.shape), bone, paint, tris, mirror, ang, s.base)
    def stone(s, v, f, bone, paint, tris=5000, mirror=False, ang=24., body=None, keep=False):
        t = int(tris * (.5 if DR else .85)); v, f = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=t, agg=3) if len(f) > t else (v, f); v = np.asarray(v, float); f = np.asarray(f); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); c = v[f].mean(1); g = grads(body, c) if body is not None else c - v.mean(0); f = f if keep or (nn * g).sum() > 0 else f[:, ::-1]
        v, f = harden(v, f, ang); STONE.append(paint); s.parts.append(((v, f, np.full(len(v), len(STONE) - 1.)), 7, bone, mirror))
    def _hard(s, k, P, sv, N, ed):
        if k != 7: return super()._hard(k, P, sv, N, ed)
        n = len(P); c, h, r, e = np.zeros((n, 3)), np.zeros(n), np.full(n, .7), np.zeros((n, 3)); i = np.round(sv).astype(int)
        for j in np.unique(i): z = i == j; c[z], h[z], r[z], e[z] = STONE[j](P[z], N[z])
        return c, h, r, e
    def _skin(s, P, N):
        """Rhino hide: a mosaic of small plates, wrinkles round eye and mouth, and the rows of knobs of a one-horned rhino."""
        c, h, r, e = super()._skin(P, N); A = abx(P); q = hq(P); on = 1 - (s.furmap(P)['on'] if s.locks else 0); ins = np.abs((P[:, 1] - s.my(P)) / H) < .022; face = np.linalg.norm(q - V(0, -.05, .45), axis=1) < .75
        l, i, d_ = cracks(A * V(1, 1.45, 1), .058, 4, .45, .15); l2, i2, _ = cracks(A * V(1, 1.3, 1), .024, 6, .4, .17); w = np.where(face, .45, 1.) * smooth(.02, .10, P[:, 1]); c = c * (1 - .26 * l * w - .15 * l2 + .16 * (i - .5) * w)[:, None]; h = h + w * (.0035 * smooth(0, .45, d_) - .0022 * l) - .0010 * l2
        D = s.dec[0]; v = A - D['o']; x, y = (v @ D['u']) / D['z'], (v @ D['v']) / D['z']; z_ = np.abs(v @ D['d']) < .12; rr = np.hypot(x * .80, y * 1.25); an = np.arctan2(y, x); k = 0  # lines that hang under and behind the eye
        for j, r0 in enumerate((1.36, 1.72, 2.14)): k = k + smooth(.13, .03, np.abs(rr - r0 - .05 * np.sin(an * 5 + j))) * smooth(-.15, .25, np.cos(an + 1.05 - .18 * j) - .25 - .12 * j)
        m = np.hypot(q[:, 2] - .585, (q[:, 1] + .195) * 1.0); mk = 0  # folds round the corner of the mouth
        for j, r0 in enumerate((.042, .078, .120)): mk = mk + smooth(.0085, .002, np.abs(m - r0)) * smooth(.60, .575, q[:, 2]) * (np.abs(q[:, 1] + .195) < .10)
        no = (NO - K.hc) / H; dn = np.linalg.norm((q - no) * V(1, 1.15, 1), axis=1); wn = sum(smooth(.0075, .002, np.abs(dn - r0 - .006 * np.sin(q[:, 1] * 60))) * smooth(.02, -.03, q[:, 2] - no[2] - .01) for r0 in (.066, .092, .122))  # folds behind the nostril
        nz = 0  # rings of skin above the lip
        for j in range(4): nz = nz + smooth(.0065, .0015, np.abs(q[:, 2] - .735 + .042 * j + .10 * (q[:, 1] + .1) + .006 * np.sin(q[:, 1] * 50 + j))) * smooth(.02, -.03, q[:, 1]) * smooth(-.19, -.16, q[:, 1])
        k = np.clip(k * z_ * face + (mk * .8 + nz * .5 + wn * .9) * (q[:, 0] > .03) * face, 0, 1) * on; c = c * (1 - .50 * k)[:, None]; h = h - .0055 * k
        d, j = FT.query(A); c = mix(c, X('#94796a'), smooth(1.05, .25, d / FD[j, 3]) * .42 * on)   # light, worn skin on the folds round the eye
        d, j = KNOB[0].query(A); R = KNOB[1][j]; k = smooth(1.02, .55, d / R) * on; h = h + .55 * R * np.sqrt(np.clip(1 - (d / R) ** 2, 0, 1)) * on; ring = np.exp(-((d / R - 1.15) / .16) ** 2) * on; c = mix(c * (1 - .42 * ring)[:, None], X('#86705f'), k * .70)
        return c, h, r, e
K = Rhino('earth_01'); b = K.b; B = b.bone; K.shade = (.64, .52, .47)
EYES['wise'] = [(-1.02, -.20), (-.62, .20), (.0, .38), (.62, .34), (1.08, .14), (.74, -.22), (.20, -.44), (-.36, -.46), (-.82, -.34)]
# ================================================================ body: a barrel on four pillars, hump over the shoulder, head carried low
H = K.H = .86; K.S, K.L, K.G, K.leg = 1.6, .8, .4, 1.; N = [V(0, 1.22, .92), V(0, 1.20, 1.18)]; K.nk = N; K.nb = N[0]; K.hc = V(0, 1.22, 1.48); h = K.h; hq = lambda P: (abx(P) - K.hc) / H
T = K.tail = [V(0, 1.32, -1.10), V(0, 1.23, -1.22), V(0, 1.09, -1.29), V(0, .95, -1.31), V(0, .83, -1.30), V(0, .73, -1.27)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.11, -.68]); B('spine', 'hips', [0, 1.12, -.18]); B('chest', 'spine', [0, 1.12, .34]); B('neck', 'chest', N[0]); B('head', 'neck', h(0, .02, -.22)); B('jaw', 'head', h(0, -.16, .06)); p = 'hips'
for i in range(5): p = B(f'tail{i}', p, T[i])
F_ = [V(.27, 1.07, .52), V(.330, .72, .44), V(.318, .355, .52), V(.318, .10, .53)]; R_ = [V(.25, 1.09, -.72), V(.340, .75, -.55), V(.305, .405, -.85), V(.305, .10, -.80)]; K.fr, K.bk = F_, R_
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1)
    for i, z in enumerate('abc'): B('f' + z + c, 'chest' if i == 0 else 'f' + 'abc'[i - 1] + c, F_[i] * m)
    for i, z in enumerate('abc'): B('b' + z + c, 'hips' if i == 0 else 'b' + 'abc'[i - 1] + c, R_[i] * m)
b.ell('spine', [0, 1.05, -.12], [.455, .445, .62], .12); b.ell('chest', [0, 1.09, .46], [.405, .455, .44], .14); b.ell('hips', [0, 1.12, -.71], [.390, .425, .42], .14); b.ell('chest', [0, 1.42, .50], [.230, .275, .40], .16, rot(6)); b.ell('hips', [0, 1.38, -.66], [.21, .17, .28], .14); b.ell('chest', [0, .92, .78], [.25, .29, .21], .12)
b.chain(['neck', 'neck', 'neck'], [V(0, 1.22, .78), N[0], N[1], h(0, -.03, -.10)], [.37, .335, .270, .200], .12); b.cap('neck', V(0, 1.42, .74), h(0, .13, -.20), .20, .13, .12)
b.chain([f'tail{i}' for i in range(5)], T, [.080, .058, .044, .036, .032, .024], .05)
# forelegs and hind legs: shoulder and thigh swell, forearm and calf taper, the wrist and ankle are the narrow points
b.ell('chest', [.285, 1.09, .50], [.155, .34, .27], .09, rot(-10, 0, 5)); b.ell('faR', lerp(F_[0], F_[1], .55) + V(.012, 0, .01), [.150, .27, .210], .07, rot(-12)); b.cap('faR', F_[0], F_[1], .16, .130, .07); b.ell('faR', F_[1] + V(.0, .01, -.075), [.092, .115, .095], .05)
b.cap('fbR', F_[1], F_[2], .128, .086, .05); b.ell('fbR', lerp(F_[1], F_[2], .24) + V(.014, 0, .028), [.142, .180, .162], .05, rot(-6)); b.ell('fbR', lerp(F_[1], F_[2], .40) + V(.0, 0, -.045), [.090, .150, .085], .04, rot(-8)); b.ell('fbR', F_[2] + V(0, .020, .034), [.098, .082, .090], .04); b.cap('fcR', F_[2], F_[3], .081, .104, .04)
b.ell('baR', lerp(R_[0], R_[1], .45) + V(.012, .02, 0), [.170, .37, .290], .10, rot(-24, 0, 6)); b.cap('baR', R_[0], R_[1], .19, .145, .08); b.ell('baR', R_[1] + V(0, -.01, .035), [.128, .125, .120], .06); b.cap('bbR', R_[1], R_[2], .138, .086, .06); b.ell('bbR', lerp(R_[1], R_[2], .34) + V(0, 0, -.035), [.120, .195, .145], .06, rot(38)); b.ell('bcR', R_[2] + V(0, .015, -.040), [.088, .095, .095], .04); b.cap('bcR', R_[2], R_[3], .088, .108, .04)
b.cap('spine', V(.30, .84, -.18), V(.325, .80, -.44), .075, .085, .12)  # the fold of skin from belly to knee
NAILS = []
for bone, j, k in (('fcR', F_[3], 1.06), ('bcR', R_[3], 1.)):
    c = V(j[0], .055, j[2] + .035); b.ell(bone, c + V(0, .010, 0), V(.142, .085, .160) * k, .05)
    for a, w in ((-.82, .82), (0., 1.), (.82, .82)): d = V(np.sin(a), 0, np.cos(a)); q = c + d * V(.105, 0, .115) * k; b.ell(bone, q, V(.074 * w, .066, .074) * k, .012, rot(0, np.degrees(a))); NAILS.append((bone, q + d * .036 * k + V(0, -.012, 0), a, w * k))
# ================================================================ head: the long deep skull of a grazing rhino. High crown, dished brow, horn seat on the nose, square lip
c_, e_ = K._c, K._e
e_('head', (0, .05, -.08), (.182, .175, .225), .07); e_('head', (0, .180, -.20), (.145, .090, .100), .07); b.slab('head', h(0, .010, .02), h(0, -.035, .66), .128 * H, .104 * H, V(0, 1, .05), 1.16, .08 * H); e_('head', (0, .040, .67), (.116, .092, .150), .06); e_('head', (.108, -.115, .02), (.076, .185, .195), .07)
b.slab('head', h(0, -.095, .72), h(0, -.105, .865), .122 * H, .122 * H, V(0, 1, .1), .86, .06 * H); e_('head', (.070, -.145, .900), (.056, .052, .062), .04); e_('head', (0, -.158, .925), (.104, .046, .050), .04); e_('head', (0, -.182, .950), (.046, .030, .030), .035); e_('head', (.090, -.050, .885), (.054, .060, .074), .03)
e_('head', (.138, .015, .205), (.072, .088, .125), .05); c_('head', (.078, .104, .400), (.184, .104, .195), .040, .060, .04); e_('head', (.150, -.062, .255), (.044, .028, .085), .035); e_('head', (.112, -.020, .400), (.046, .062, .110), .06)
c_('jaw', (0, -.215, .02), (0, -.240, .60), .105, .070, .07); b.slab('jaw', h(0, -.252, .58), h(0, -.236, .800), .080 * H, .074 * H, V(0, 1, 0), .58, .05 * H); e_('jaw', (.060, -.215, .06), (.072, .120, .160), .06)
c_('head', (.108, .170, -.175), (.150, .255, -.190), .050, .044, .05)
K.nz = 1.0; K.freeze(); NO, NN = K.hit(h(0, -.062, .860), V(1, .06, 1.25), .4); b.ell('head', NO - NN * .022 * H + V(0, .018, .0) * H, np.array([.044, .026, .034]) * H, .04 * H, align(NN)[:, [0, 2, 1]] @ rot(0, 0, -28)); [b.cut('head', NO + V(x, y, z) * H, np.array(r) * H, .010 * H, align(NN)[:, [0, 2, 1]] @ rot(0, 0, a)) for x, y, z, r, a in ((0, -.004, 0, (.036, .017, .034), -30), (.012, .012, -.022, (.022, .012, .022), -58))]
K.mouth(-.200, .60, 1.06, .0060, .2, -5.)
K.look('wise', at=(.184, .010, .300), look=(.70, .02, .71), size=.092, top='#b84a06', low='#ffbe45', tilt=8, lid=.030, slit=.62, tall=.70, iris=(.02, -.03, .50), glow=.55, lash='#0d0a10', pupil='#140a08')
K.freeze(); FD = []   # the old bull's eye: a heavy lid that hangs over the outer corner, two bags below, and a cheekbone running back to the ear
def eyefold(pts, rad):
    D = K.dec[0]; q = catmull(np.c_[np.array(pts, float), np.zeros(len(pts))], 14)[:, :2]; r = np.interp(np.linspace(0, 1, len(q)), np.linspace(0, 1, len(rad)), rad) * H; w = K.drop(b.arrays(), D['o'] + (q[:, :1] * D['u'] + q[:, 1:] * D['v']) * D['z'], D['d'])
    [b.cap('head', w[i] - D['d'] * r[i] * .40, w[i + 1] - D['d'] * r[i + 1] * .40, r[i], r[i + 1], .010 * H) for i in range(len(q) - 1)]; FD.extend((*w[i], r[i]) for i in range(len(q)))
eyefold([(.25, 1.00), (.80, .86), (1.14, .58), (1.32, .24)], [.006, .012, .011, .003]); eyefold([(-.75, -.74), (-.15, -.98), (.50, -.92), (1.05, -.56)], [.004, .0095, .0105, .004]); eyefold([(-.30, -1.34), (.35, -1.46), (1.05, -1.20), (1.60, -.78)], [.003, .0075, .0085, .003])
ck = [K.hit(h(0, y, z), V(1, 0, 0), .5)[0] for y, z in ((-.100, .20), (-.085, .11), (-.055, .02), (-.010, -.06))]; [b.cap('head', ck[i] - V(r0 * .80, 0, 0) * H, ck[i + 1] - V(r1 * .80, 0, 0) * H, r0 * H, r1 * H, .060 * H) for i, (r0, r1) in enumerate(((.030, .052), (.052, .056), (.056, .036)))]
FD = np.array(FD); FT = cKDTree(FD[:, :3])

K.freeze()
# ================================================================ folds: a roll of skin with a crease on either side
def crease(bone, Q, w, k=.018): [b.p.append((0, bone, *Q[i], *Q[i + 1], w, w, 0, *np.eye(3).ravel(), k, -1)) for i in range(len(Q) - 1)]
def roll(bone, o, axis, a0, a1, w, up=(0, 1, 0), n=9, k=.035, tilt=0., cut=.0, ends=(1, 0)):
    ax = unit(V(*axis)); u = unit(V(*up) - ax * np.dot(V(*up), ax)); s = np.cross(ax, u); s = s if s[0] > 0 or abs(s[0]) < 1e-6 else -s; Q, C = [], []
    for a in np.linspace(a0, a1, n): d = unit(u * np.cos(a) + s * np.sin(a)); p, nn = K.hit(V(*o), d, .8); Q.append(p - nn * w * .35 + ax * tilt * np.cos(a)); o2 = V(*o) + ax * (tilt * np.cos(a) + w * 1.2); p2, n2 = K.hit(o2, d, .8); C.append(p2 + n2 * cut * .45)
    f = lambda q: np.sin(np.pi * np.clip((q + .35) / ((2 if not ends[1] else 1) * (n - 1) + .7), 0, 1)) ** .5
    for i in range(n - 1): b.cap(bone, Q[i], Q[i + 1], w * f(i), w * f(i + 1), k)
    if cut: crease(bone, C, cut)
for t, w in ((.04, .050), (.36, .046), (.68, .040)): o = lerp(N[0] + V(0, -.02, -.10), N[1] + V(0, -.02, .10), t); roll('neck' if t > .2 else 'chest', o, (0, -.10, 1), 1.15, np.pi, w, tilt=.05, cut=.012)
for y, w in ((.425, .006), (.388, .007), (.350, .006)): crease('fbR' if y > .37 else 'fcR', [(lambda q: q[0] + q[1] * .002)(K.hit(V(F_[2][0], y + .022 * (1 - np.cos(a_)), F_[2][2] + .01), V(np.sin(a_), 0, np.cos(a_)), .4)) for a_ in np.linspace(-1.25, 1.35, 11)], w, .016)   # wrist, front only
for y in (.735, .690): crease('fbR', [(lambda q: q[0] + q[1] * .003)(K.hit(V(F_[1][0], y - .07 * np.cos(a_), F_[1][2] + .03), V(np.sin(a_), 0, np.cos(a_)), .4)) for a_ in np.linspace(.35, 2.0, 11)], .007, .018)   # elbow
for y, w in ((.735, .020), (.670, .017)): roll('bbR', (R_[1][0], y, R_[1][2] - .02 - (.74 - y) * .8), (0, 1, .55), -.7, 1.3, w, (0, 0, 1), 11, .040, 0, .009, (1, 1))                                     # knee
for y, w in ((.475, .012), (.435, .013)): roll('bbR', (R_[2][0], y, R_[2][2] + .02), (0, 1, .5), .8, 2.9, w, (0, 0, 1), 9, .034, 0, .007, (1, 1))                                                        # hock
for bone, J, y in (('fcR', F_, .185), ('bcR', R_, .200)): crease(bone, [(lambda q: q[0] + q[1] * .003)(K.hit(V(J[3][0], y - .012 * np.cos(a), J[3][2]), V(np.sin(a), 0, np.cos(a)), .4)) for a in np.linspace(-np.pi, np.pi, 17)], .008, .014)   # ankle
LQ = [(lambda q: q[0] + q[1] * .004)(K.hit(h(0, y_, z_), V(np.sin(a), 0, np.cos(a)), .5)) for a, y_, z_ in ((0., -.128, .80), (.35, -.128, .80), (.70, -.130, .80), (1.05, -.132, .80), (1.40, -.140, .76), (1.57, -.152, .68), (1.57, -.168, .62))]; crease('head', LQ, .0075, .014)   # the lip has its own edge
for j, x_ in enumerate((.0, .055)): crease('hips', [(lambda q: q[0] + q[1] * .004)(K.hit(V(x_ + .012 * i_, 1.16 - .085 * i_, -.60), V(.02, 0, -1), .8)) for i_ in range(5)], .010, .02)   # under the tail
K.freeze()
# knobs on shoulder and haunch: rows that follow the muscle and shrink downwards
KP, KR = [], []
for edge, ox in (([(.83, 1.02), (.70, .915), (.50, .790), (.27, .690)], .05), ([(-.33, .945), (-.56, .820), (-.78, .740), (-.99, .668)], .05)):
    E = catmull(np.c_[np.array(edge), np.zeros(len(edge))], 60)[:, :2]
    for i in range(3):
        m = 9 - i
        for j in range(m): t = (j + .5 + .5 * (i % 2) * 0) / m; q = E[int((.04 + .92 * t) * 59)]; T_ = unit(np.append(E[min(59, int(t * 55) + 3)] - E[int(t * 55)], 0)); nrm = V(T_[1], -T_[0], 0) * (1 if T_[0] < 0 else -1); nrm = nrm if nrm[1] < 0 else -nrm; q = q + nrm[:2] * (.034 + .046 * i); p, n = K.hit(V(ox, q[1], q[0]), V(1, 0, 0), .6); KP.append(p); KR.append((.021 - .0035 * i) * (1 - .35 * abs(t - .45)))
KNOB = (cKDTree(np.array(KP)), np.array(KR))
# ================================================================ stone: five slabs from the neck to the rump. Each is a crescent whose tip trails back, its edge worn into steps
def outline(pts): return catmull(np.c_[np.array(pts + pts[:1], float), np.zeros(len(pts) + 1)], 140)[:-1, :2]
def hewn(pts): P = np.array(pts, float); a, b = np.roll(P, 1, 0), np.roll(P, -1, 0); return np.stack([lerp(P, a, .16), lerp(P, b, .16)], 1).reshape(-1, 2)  # straight edges with broken corners
def side_reg(pts, jag=.010, seed=1): Q = hewn(pts); return lambda P: poly(P[:, 2], P[:, 1], Q) + jag * (2.4 * facet(abx(P), 6., seed) + 1.2 * facet(abx(P), 15., seed + 2))
GR = [X(q) for q in ('#4b3d3a', '#947252', '#c69f6c', '#ecd29c')]; MOSS = [X(q) for q in ('#27300f', '#505c22', '#83853a', '#b9b268')]
STEP = ([0, .010, .030, .038, .078, .088, 9.], [.34, .52, .58, .80, .86, 1., 1.]); SOFT = ([0, .012, .045, .10, 9.], [.36, .60, .84, 1., 1.])
def strata(A): return smooth(.42, .58, noise3(A + 9, 3.4, 2))  # the steps show in some places and are worn away in others
def rise(A, d): return lerp(np.interp(d, *SOFT), np.interp(d, *STEP), strata(A))
def fissure(A, seed): l, _, e = cracks(A, .32, seed, .22, .036); return l * smooth(.50, .60, noise3(A + seed, 2.7, 2)), smooth(.12, .0, e)
def bed(A, reg): return -reg + .040 * (noise3(A, 4., 3) - .5)
def slabthick(reg, hi, seed, amp=.085, extra=None):
    def f(P): A = abx(P); d = bed(A, reg(P)); return np.maximum(hi * rise(A, d) + amp * (facet(A, 2.7, seed) + .42 * facet(A, 7., seed + 1)) * smooth(.0, .12, d) + .008 * (noise3(A, 14., 3) - .5) - .012 * fissure(A, seed)[0] + .013 * (bedding(A, False) - .5) + (extra(A) if extra else 0), .010)
    return f
OC, TA, RU, CR_, UM = '#a87a49', '#bd9562', '#8a4c31', '#dcc498', '#6b4634'   # ochre, tan, rust, cream, umber
BAND = [(.70, UM), (.755, RU), (.768, CR_), (.86, OC), (.90, RU), (.985, TA), (.998, UM), (1.05, OC), (1.068, CR_), (1.128, RU), (1.25, TA), (1.262, CR_), (1.285, OC), (1.345, RU), (1.358, UM), (1.44, OC), (1.462, CR_), (1.475, RU), (1.55, TA), (1.60, RU), (1.615, CR_), (9., OC)]
HB = dict(zip((OC, TA, RU, CR_, UM), (.45, .75, .30, 1., .0)))   # hard beds stand out as small ledges, soft ones are washed out
def bedding(A, col=True):
    """One block of canyon rock, laid down in layers and arched before the plates broke apart: the beds ignore the plate borders."""
    y, z = A[:, 1], A[:, 2]; u = y - .060 * np.exp(-((z - .55) / .55) ** 2) - .050 * (z - .2) + .070 * (noise3(A, 1.5, 2) - .5) + .016 * (noise3(A, 7., 2) - .5); k = np.zeros(len(A)); hb = np.full(len(A), HB[BAND[0][1]]); w = .004 + .010 * noise3(A + 7, 5., 2)
    c = np.tile(X(BAND[0][1]), (len(A), 1)) if col else None
    if col: fade = .30 + .62 * smooth(.34, .60, noise3(A + 17, 2.6, 3))
    for (e, _), (_, q) in zip(BAND, BAND[1:]):
        a = smooth(-w, w, u - e); hb = hb + (HB[q] - hb) * a
        if col: c = mix(c, X(q), a * (fade if q == CR_ else 1)); k = k + np.exp(-((u - e) / .0045) ** 2) * (HB[q] < .5)
    if not col: return hb
    lam = noise3(np.c_[A[:, 0] * .5, u * 16, z * .5], 5., 3) - .5; wash = noise3(A * V(1, .35, 1) + 5, 6., 3) - .5   # fine laminae, and rain that washed the colours down
    return c * (1 + .75 * lam + .30 * wash)[:, None], k * smooth(.30, .60, noise3(A + 11, 4., 2)), hb
def granite(A, N, reg, seed, dark=1.):
    f1 = facet(A, 2.7, seed); f2 = facet(A, 7., seed + 1); w = noise3(A, 3.0, 4) - .5; sp = noise3(A, 70., 2); g2 = noise3(A * V(1, 2.8, 1), 20., 3) - .5; d = bed(A, reg) if reg is not None else np.full(len(A), .3); v = .42 + .46 * f1 + .30 * f2 + .40 * w + .16 * N[:, 1] + .30 * g2; c = mix(GR[0], GR[1], smooth(.0, .46, v)); c = mix(c, GR[2], smooth(.42, .95, v)); c = mix(c, GR[3], smooth(.85, 1.15, v) * .6)
    ln = 0 * v; hb = .5
    if reg is not None: bc, ln, hb = bedding(A); c = mix(c, bc * lerp(.52, 1.16, smooth(.0, .95, v))[:, None], .60 + .28 * smooth(.35, .60, noise3(A + 21, 3.2, 3))) * (1 - .40 * ln)[:, None]
    z = strata(A) if reg is not None else 0 * d; top = sum(np.exp(-((d - x) / .007) ** 2) for x in (.042, .092)); low = sum(np.exp(-((d - x) / .0055) ** 2) for x in (.029, .077)); c = mix(c, GR[3], (top * z * (.30 if reg is None else .07) + smooth(.045, .012, d) * (.22 if reg is None else .08)) * smooth(.0, .012, d)); c = c * (1 - (.38 if reg is None else .26) * low * z)[:, None]; c = mix(c, X('#4b3c38'), smooth(.012, -.004, d) * .75); fs_ = fissure(A, seed)[0] if reg is not None else 0 * d; c = c * (1 - .50 * fs_)[:, None]
    pit = smooth(.70, .78, noise3(A + 3, 34., 2)); c = c * (1 + .44 * (sp - .5) - .30 * pit)[:, None] * dark; return c, .0030 * (sp - .5) + .007 * g2 - .004 * pit - .004 * fs_ - .0030 * ln + .0035 * (hb - .5)
def moss(A):
    q = noise3(A, 30., 3); _, i, e = cracks(A, .034, 5, .3); v = .16 + .66 * np.clip(e, 0, 1) + .4 * (q - .5); c = mix(MOSS[0], MOSS[1], smooth(.0, .45, v)); c = mix(c, MOSS[2], smooth(.40, .85, v)); return mix(c, MOSS[3], smooth(.85, 1.1, v)), .010 * smooth(0, .6, e) + .005 * (q - .5)
def slabpaint(reg, seed):
    def f(P, N): A = abx(P); c, h_ = granite(A, N, reg(P), seed); l, m = split(A); c = mix(c, c * V(1.25, .80, .50), m * .55); c = mix(c, X('#ffa030'), l); return c, h_, np.full(len(P), .74), X('#ff7d12') * (l * .75 + m * .035)[:, None]
    return f
def mosspaint(P, N): c, h_ = moss(abx(P)); return c, h_, np.full(len(P), .88), c * 0
# the amber breaks out in four groups, biggest where the shoulder works hardest. Under each group the stone is split and lit from inside
CG = [(.92, .15, ((0, 0, .20), (.055, -.045, .13))), (.45, .30, ((0, 0, .50), (0, .135, .30), (.085, -.02, .35), (.080, .105, .20), (.155, .035, .18), (0, -.150, .28), (.080, -.150, .19))),
      (-.05, .21, ((0, 0, .31), (.070, .050, .19), (0, -.105, .20), (.080, -.075, .135))), (-.52, .17, ((0, 0, .225), (.058, .045, .13), (.012, -.090, .14)))]; CR = []; GC = []
for z0, rg_, mem in CG:
    GC.append((K.hit(V(0, 1.1, z0), V(0, 1, 0), .9)[0], rg_))
    for x, dz, L_ in mem: p, n = K.hit(V(x, 1.1, z0 + dz), V(0, 1, 0), .9); CR.append((p, L_, .026 + .100 * L_, unit(V(x * 5.0, 1, -.38 + dz * 2.4)), x > .02, z0))
def split(A):
    """Glowing cracks: 0..1 line, and how near the group is."""
    m = np.max([smooth(1., .35, np.linalg.norm((A - p) * V(1, .75, 1), axis=1) / r) for p, r in GC], 0); _, _, e = cracks(A, .105, 17, .22); return smooth(.16, .07, e / (m + .02)) * (m > .03), m
def lip(A): return sum(.026 * np.exp(-((np.linalg.norm((A - p) * V(1, .6, 1), axis=1) / (r * 1.5)) ** 4)) for p, L_, r, *_ in CR) - .016 * split(A)[0]
S_ = [  # bone, outline (z, y): front edge down, tip, back edge up; height, seed
    ('neck', [(1.29, 1.90), (1.30, 1.34), (1.24, 1.12), (1.06, .955), (1.045, 1.16), (1.07, 1.40), (1.07, 1.90)], .046, 3),
    ('chest', [(1.12, 2.0), (1.12, 1.32), (1.04, 1.04), (.77, .81), (.755, 1.06), (.795, 1.40), (.80, 2.0)], .056, 5),
    ('chest', [(.86, 2.1), (.87, 1.32), (.76, .98), (.52, .80), (.125, .625), (.095, .92), (.135, 1.34), (.13, 2.1)], .070, 7),
    ('spine', [(.20, 2.0), (.20, 1.12), (.07, .92), (-.33, .715), (-.345, .98), (-.295, 1.34), (-.29, 2.0)], .058, 9),
    ('hips', [(-.22, 2.0), (-.22, 1.12), (-.36, .93), (-.62, .80), (-1.00, .665), (-1.09, .94), (-1.12, 1.20), (-1.03, 1.345), (-1.00, 1.42), (-1.00, 2.0)], .064, 11)]
RG = []
def channel(P): ax = np.abs(P[:, 0]); y = P[:, 1]; return np.where((P[:, 2] < -.80) & (y < 1.52), (np.interp(y, [.6, .8, 1.0, 1.2, 1.36, 1.46], [.215, .165, .120, .098, .080, .0]) - ax) * .95 + .016 * facet(abx(P), 7., 61) , -1.)
for i, (bone, pts, hi, sd) in enumerate(S_):
    r0 = side_reg(pts, .012, sd); pr = RG[-1] if i else None; RG.append((lambda r0, pr: (lambda P: smax(r0(P), .034 - pr(P), .02)) if pr else r0)(r0, pr)); zz = [q[0] for q in pts]; yy = [q[1] for q in pts]
    if bone == 'hips': g0 = RG.pop(); RG.append(lambda P: smax(g0(P), channel(P), .015))
    K.slabon(RG[-1], slabthick(RG[-1], hi, sd, extra=lip), bone, ((0, min(yy) - .04, min(zz) - .04), (.62, 1.90, max(zz) + .04)), slabpaint(RG[-1], sd), 8000 if sd in (7, 11) else 5500, round_=.012, ang=20.)
for i, bone in enumerate(('neck', 'chest', 'chest', 'spine')):  # moss: a soft seam that thins out down the side
    ra, rb = RG[i], RG[i + 1]; zz = [q[0] for q in S_[i][1]]; ylo = (1.22, 1.14, 1.06, 1.06)[i]
    rg = lambda P, ra=ra, rb=rb, ylo=ylo: np.maximum(np.maximum(-.012 - ra(P), -.012 - rb(P)), np.maximum(ra(P), rb(P)) - lerp(.010, .046, smooth(ylo - .04, ylo + .22, P[:, 1])) + .030 * (noise3(abx(P), 11., 2) - .5))
    K.slabon(rg, lambda P, ylo=ylo: lerp(.004, .036, smooth(ylo - .04, ylo + .20, P[:, 1])) + .030 * np.clip(cracks(abx(P), .055, 5, .3)[2], 0, 1), bone, ((0, ylo - .1, min(zz) - .12), (.62, 1.90, min(zz) + .16)), mosspaint, 1500, round_=.016, ang=60.)
# chamfron: one keystone slab from the crown over the brows to the horn seat. Its edge is the brow
FO = outline([(-.245, .60), (-.240, .20), (-.13, .158), (.02, .130), (.18, .112), (.32, .088), (.43, .048), (.52, .030), (.60, .030), (.70, .050), (.765, .10), (.77, .60)])
def face_reg(P): q = hq(P); return (poly(q[:, 2], q[:, 1], FO) + .008 * facet(abx(P), 14., 21)) * H
def face_th(P): q = hq(P); d = bed(abx(P), face_reg(P)); return .034 * rise(abx(P), d) + .030 * facet(abx(P), 6., 23) * smooth(.01, .06, d) + .030 * np.exp(-((q[:, 2] - .28) / .12) ** 2 - ((q[:, 0] - .14) / .07) ** 2)
K.slabon(face_reg, face_th, 'head', ((0, h(0, -.04, 0)[1], h(0, 0, -.32)[2]), (.26, h(0, .42, 0)[1], h(0, 0, .92)[2])), slabpaint(face_reg, 23), 5000, round_=.010, ang=20.)
# ================================================================ the horn: dark fibrous rock at the root, clear amber at the tip, and the second horn behind it
K.pal('amber', ['#6a2604', '#c2580a', '#f28c14', '#ffc04e'], glow=(.16, .28), rough=.62, edge=.30); K.pal('nail', ['#17110f', '#33261f', '#6e5644'], rough=.55); K.pal('grass', ['#33261a', '#7a5c30', '#cfae66'], rough=.8); K.pal('earhair', ['#2b1f1a', '#4e3a2e', '#8a6c50'], rough=.8); K.pal('ear', ['#54443f', '#5f4c44', '#7a6151'], rim='#94765c', rough=.75); K.pal('earin', ['#1d1417', '#5a3430', '#a06a56'], rough=.8)
class Horn:
    def __init__(o, pts, tr, L_, split, ov, seed): o.C = catmull([h(*q) for q in pts], 240); o.T = unit3(np.gradient(o.C, axis=0)); o.F = np.cross(o.T, V(1, 0, 0)); o.F *= np.sign(o.F[:, 2:]); o.tr = cKDTree(o.C); o.rad = lambda t: np.interp(t, *tr) * H; o.L = np.linalg.norm(np.diff(o.C, axis=0), axis=1).sum(); o.split, o.ov, o.sd = split, ov, seed
    def polar(o, P): _, j = o.tr.query(P); q = P - o.C[j]; s_ = (q * o.T[j]).sum(1); v = (q * o.F[j]).sum(1); return np.clip(j / 239. + s_ / o.L, 0, 1), np.hypot(P[:, 0], v / o.ov), np.arctan2(np.abs(P[:, 0]), v)
    def grow(o, t): return .5 + .5 * np.sin(6.283 * (t * 15 + .5 * np.sin(t * 9)))   # growth rings, uneven like years
    def mesh(o, n, seg):
        t = np.linspace(0, 1, n); a = np.arange(seg) / seg * 6.283; C = o.C[np.round(t * 239).astype(int)]; F = o.F[np.round(t * 239).astype(int)]; k = 1 + (.030 * (o.grow(t) - .5) * smooth(1., .5, t))[:, None] + .030 * np.cos(a * 9)[None] * smooth(.6, .1, t)[:, None]; r = o.rad(t)[:, None] * k; v = C[:, None] + V(1, 0, 0) * (np.sin(a)[None] * r)[..., None] + F[:, None] * (np.cos(a)[None] * r * o.ov)[..., None]; v = v.reshape(-1, 3); v = v + unit3(v - np.repeat(C, seg, 0)) * (.020 * facet(abx(v), 10., o.sd) * smooth(.65, .15, np.repeat(t, seg)))[:, None]
        f = np.array([q for i in range(n - 1) for j in range(seg) for q in ([i * seg + j, (i + 1) * seg + j, i * seg + (j + 1) % seg], [i * seg + (j + 1) % seg, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg])]); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (nn * (v[f].mean(1) - np.repeat(C[:-1], seg * 2, 0))).sum() > 0 else f[:, ::-1]; STONE.append(o.paint); K.parts.append(((v, f, np.full(len(v), len(STONE) - 1.)), 7, 'head', False))
    def paint(o, P, N):
        A = abx(P); t, r, ph = o.polar(P); g = o.grow(t); c = ramp(['#6a2406', '#a8440a', '#dc7410', '#f79a20', '#ffb23c', '#ffd27a'], np.clip((t - .12) / .88, 0, 1)); sw = noise3(np.c_[ph * .16, t * .5, t * 0 + o.sd], 14., 3); c = mix(c, X('#ffc860'), smooth(.52, .75, sw) * .35 * smooth(.3, .6, t)); c = mix(c, X('#8a3006'), smooth(.48, .25, sw) * .40)
        line = smooth(.78, .97, 1 - g) * smooth(.95, .45, t); c = c * (1 - .34 * line)[:, None]; gl = lerp(.02, .22, smooth(.4, .95, t)) * (1 - .5 * line); fb = noise3(np.c_[ph * 1.6, t * .55, t * 0 + 3], 9., 3); rk = mix(X('#2c2322'), X('#6d5747'), smooth(.25, .75, fb)); rk = mix(rk, X('#9a7c60'), smooth(.62, .9, fb) * .6) * (1 - .45 * smooth(.6, .97, 1 - g))[:, None]
        edge = o.split + .20 * (noise3(np.c_[ph * 2.2, t * .35, t * 0 + o.sd], 6., 3) - .5) * 2; rock = smooth(.035, -.015, t - edge); vein = smooth(.60, .72, noise3(np.c_[ph * 2.6, t * .45, t * 0 + 9], 7., 2)) * smooth(o.split - .32, o.split - .02, t); rock = rock * (1 - .9 * vein); c = mix(c, rk, rock)
        return c, -.0045 * smooth(.6, 1., 1 - g) * smooth(1., .4, t) + .004 * rock * (fb - .5), lerp(np.full(len(P), .32), .74, rock), c * (gl * (1 - rock))[:, None]
HN = Horn([(0, -.010, .630), (0, .200, .725), (0, .450, .805), (0, .730, .815), (0, 1.010, .710)], ([0, .14, .22, .34, .50, .70, .87, 1], [.150, .128, .110, .091, .073, .050, .027, .003]), .95, .50, 1.42, 51); HN.mesh(84, 32)
H2 = Horn([(0, .04, .340), (0, .200, .395), (0, .380, .415), (0, .560, .350)], ([0, .25, .45, .70, .88, 1], [.108, .086, .066, .041, .022, .002]), .5, .44, 1.55, 53); H2.mesh(46, 26)
# ---- his ring: the swollen collar of the horn root, turned to stone. Three worn bands, amber in the joints
def collar(o, bands, seed, tris, joints=4):
    W = np.array([b_[2] for b_ in bands]) * H
    def prof(s_): q = np.array([w * H * np.minimum(1, np.clip(1 - np.abs((s_ - c) / hh), 0, 1) * 3.2) for c, hh, w in bands]); return q.max(0), q.argmax(0)
    def joint(ph, i, x): a = ph / np.pi * joints * .5 + i * .37 + .10 * np.sin(ph * 3 + i); return np.abs(a - np.round(a)) * np.pi / joints * 2 * .15 * H     # metres to the nearest crack
    def parts(P): t, r, ph = o.polar(P); s_ = t * o.L / H + .010 * np.sin(ph * 2 + 1) + .008 * np.sin(ph * 5); p, i = prof(s_); return t, r, ph, s_, p, i
    def sdf(P): t, r, ph, s_, p, i = parts(P); A = abx(P); return r - o.rad(t) - p * (1 + .30 * facet(A, 9., seed + 4)) + .006 + .022 * facet(A, 8., seed) + .010 * facet(A, 20., seed + 1) + .012 * smooth(.012, .002, joint(ph, i, r))
    def paint(P, N): t, r, ph, s_, p, i = parts(P); x = p / W[i]; A = abx(P); c, h_ = granite(A + 3, N, None, seed); c = c * (.92 + .08 * i)[:, None] * lerp(.35, 1.0, smooth(.10, .80, x))[:, None]; c = mix(c, GR[3], smooth(.85, 1., x) * smooth(.2, .8, noise3(A, 12., 2)) * .22); c = c * (1 - .55 * smooth(.008, .002, joint(ph, i, r)))[:, None]; c = mix(c, X('#5b4a42'), smooth(bands[0][0] + .01, bands[0][0] - .05, s_) * .8); g = smooth(.34, .14, x) * (s_ > bands[0][0]) * (s_ < bands[-1][0]); c = mix(c, X('#ff8e1a'), g); return c, h_, np.full(len(P), .74), X('#ff7a10') * (g * .50)[:, None]
    r_ = .0065 if DR else .0042; c0 = o.C[int(np.mean([b_[0] for b_ in bands]) * H / o.L * 239)]; e = .27 * H; n = int(2 * e / r_); G = np.stack(np.meshgrid(*[(np.arange(n) - n / 2) * r_] * 3, indexing='ij'), -1).reshape(-1, 3) + c0; t, r, _ = o.polar(G); k = (np.abs(r - o.rad(t)) < .09 * H) & (t * o.L / H > bands[0][0] - .09) & (t * o.L / H < bands[-1][0] + .07); d = np.full(len(G), .05); d[k] = sdf(G[k]); v, f, _, _ = marching_cubes(d.reshape(n, n, n), 0.); v = (v - n / 2) * r_ + c0; t, r, _ = o.polar(v); f = f[((r - o.rad(t))[f] > -.004).any(1)]; q = o.C[np.round(t * 239).astype(int)]; u, iv = np.unique(f, return_inverse=True); v, f, q = v[u], iv.reshape(f.shape), q[u]; nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (nn * (v[f].mean(1) - q[f].mean(1))).sum() > 0 else f[:, ::-1]
    f0 = f; K.stone(v, f0, 'head', paint, tris, ang=26., keep=True)
collar(HN, ((.162, .030, .028), (.232, .046, .046), (.294, .022, .018)), 41, 6000); collar(H2, ((.150, .034, .028),), 43, 1600)
# ---- amber crystals: six cut faces, leaning back like the horn
def crescent(p, L_, r, d, mir, bone):
    P = [p - d * .06, p + d * L_ * .30 + V(0, .012, .0), p + d * L_ * .66 - V(0, 0, .02 * L_), p + d * L_ - V(0, .01, .14 * L_)]; v, f, t = sweep(P, np.array([r * .92, r * 1.04, r * .74, r * .03]), n=9, seg=6, up=(1, 0, 0)); C = np.repeat(catmull(P, 9), 6, 0); v[:-1] = C + (v[:-1] - C) * V(.90, 1.10, 1.10); v, f = harden(v, f, 20.); t = np.clip(((v - P[0]) @ d) / (L_ + .06), 0, 1); K.parts.append(((v, f, np.c_[t + 2 * K.T('amber'), np.full(len(v), .3)]), 8, bone, bool(mir)))
for p, L_, r, d, mir, z in CR: crescent(p, L_, r, d, mir, 'chest' if z > .14 else 'spine' if z > -.27 else 'hips')
# ---- tube ears, open to the front, with a fringe of dry hair
def trumpet(a, e, face, w, bone='head'):
    a, e = h(*a), h(*e); d = unit(e - a); L_ = np.linalg.norm(e - a); fz = unit(V(*face) - d * np.dot(V(*face), d)); sd = np.cross(d, fz); m, k = 15, 15; t = np.linspace(0, 1, m); C = a + d * (t * L_)[:, None] - fz * (np.sin(t * np.pi) * .10 * L_)[:, None]; R = PchipInterpolator([0, .22, .52, .80, .94, 1], [.62, .84, 1., .74, .36, .02])(t) * w * H; wr = np.interp(t, [0, .25, .45, .8, 1], [3.05, 2.75, 2.2, 1.75, 1.5]); u = np.linspace(-1, 1, k)
    for off, pal in ((0., 'ear'), (.010, 'earin')):
        ph = wr[:, None] * u[None]; rr = (R[:, None] - off * (1 - np.abs(u) ** 8)[None]).clip(.0005); v = (C[:, None] - fz * (np.cos(ph) * rr)[..., None] + sd * (np.sin(ph) * rr)[..., None]).reshape(-1, 3); f = np.array([q for i in range(m - 1) for j in range(k - 1) for q in ([i * k + j, i * k + j + 1, (i + 1) * k + j], [i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j])]); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); out = (nn * (v[f].mean(1) - np.repeat(C[:-1], (k - 1) * 2, 0))).sum() > 0; f = f if out == (off == 0) else f[:, ::-1]
        K.parts.append(((v, f, np.c_[np.repeat(t, k) + 2 * K.T(pal), np.tile(np.abs(u), m)]), 8, bone, True))
    for i in range(28): t_ = .42 + .0195 * i; j = int(t_ * (m - 1)); q = C[j] - fz * np.cos(wr[j]) * R[j] + sd * np.sin(wr[j]) * R[j] * (1 if sd[0] > 0 else -1); f_ = (i * .618) % 1; K.leaf(q - d * .008, d * (1.7 + .5 * f_) + sd * (1 if sd[0] > 0 else -1) * (.62 - .016 * i) + fz * (.30 * f_ - .10), fz, .034 + .030 * f_, .0034, 'earhair', bone, 'blade', .16, m=5)   # a soft fringe that lies along the rim
trumpet((.135, .220, -.185), (.300, .545, -.235), (.50, .10, 1), .090)
# nails and tail tuft
for bone, q, a, w in NAILS: K.ball(q, .068 * w, 'nail', bone, sq=(1.0, .84, .66), R=rot(-20, np.degrees(a)))
for i in range(34): a = i * 2.4; o = .006 + .0050 * (i % 5); d = V(np.cos(a) * .24, -1, np.sin(a) * .24 + .04); K.leaf(T[4] + V(np.cos(a) * o, .06 - .0042 * i, np.sin(a) * o), d, (np.cos(a), .2, np.sin(a)), .20 + .018 * (i % 5), .015, 'grass', 'tail4', 'blade', .06, mirror=False, m=8)
# ================================================================ hide: dark on the back, lighter below, warm at lips and ears; the wallow has dried on belly and legs
K.coat('#403838', '#4d4341', '#8a6c58', 'plain', .050, 1., tone=.35, rough=.76, mouthc='#2c1618', marks=[
    K.m_below('#8f7156', .60, .16, .0), K.m_below('#b8946c', .36, .12, .0), K.m_below('#7a5e48', .10, .06, .0), K.m_dots('#1c1112', [(NO - K.hc) / H + V(0, -.004, .004), (NO - K.hc) / H + V(.010, .010, -.018)], [.026, .016], head=True), K.m_head('#9c8070', (0, -.15, .93), (.20, .15, .24), .55), K.m_head('#5c4640', (0, -.262, .80), (.12, .045, .12), .6), K.m_line('#1e1012', [(.13, -.222, .640), (.14, -.232, .590), (.15, -.226, .545), (.16, -.204, .515)], .0085, head=True), K.m_head('#6a5449', (.13, -.10, .20), (.10, .10, .22), .7)])
# ================================================================ pose: a heavy walk that has just been interrupted. He turns his head and looks at you
def step(J, dz, dy=0., toe=0.):
    """Bends shoulder and elbow so the foot lands dz further forward, dy above the ground, flat (toe: tips the foot)."""
    R = lambda p, d: V(0, d[1] * np.cos(p) - d[2] * np.sin(p), d[1] * np.sin(p) + d[2] * np.cos(p)); D = [J[i + 1] - J[i] for i in range(3)]; goal = J[3] - J[0] + V(0, dy, dz); fn = lambda q: np.r_[(R(q[0], D[0]) + R(q[0] + q[1], D[1]) + R(toe, D[2]) - goal)[1:] * 20, q * .02]
    a, c = least_squares(fn, [0., .05]).x; return [a, 0, 0], [c, 0, 0], [toe - a - c, 0, 0]
P_ = dict(hips=[0, .05, 0], spine=[0, -.04, 0], chest=[0, .05, 0], neck=[.10, .10, 0], head=[.12, .12, -.02], tail0=[-.05, .1, 0], tail1=[-.15, 0, .25], tail2=[.1, 0, .1])
for n, J, dz, dy, toe in (('fR', F_, .17, 0., 0.), ('fL', F_, -.16, .012, .16), ('bR', R_, -.13, .012, .14), ('bL', R_, .19, 0., 0.)):
    for q, r in zip('abc', step(J, dz, dy, toe)): P_[n[0] + q + n[1]] = r
K.pose = P_
K.save(tris=52000)
