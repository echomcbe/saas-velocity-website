"""LEAF 5. SECATOUR, the standard bearer.

One idea: a very small soldier who takes a very big job seriously. It stands at the door of its garden, salutes everybody, and its flag is the finest leaf it ever cut.

Why each part is there (real animal -> what it became)
  heart head     soldiers of leafcutter ants have huge heart shaped heads, full of jaw muscle.
  jaws           their jaws are blades that cut leaves like a saw. Here they are two rose thorns that curve towards each other and close.
  the ring       the closed jaws, with one bright piece of leaf held between the points: the first thing it will do is offer it to you.
  thorns         three pairs of spines on the back are real. They are rose thorns now, for Bloomvale, where it cut its first rose bush.
  the banner     workers carry leaf pieces upright over their backs like sails. Its leaf stands in a saddle of vine, with the round bites of the cutters along the edge: every bite one march.
  three riders   tiny sister ants really ride on the leaves and guard the carriers against flies.
  the garden     leafcutters are farmers: they feed the leaves to a fungus and eat that. A small bed of it grows on its back, so the garden is always with it.
  bark armour    plates that overlap like the bark of the tree they march up every day.
  elbowed feelers, six long legs, two knots in the waist: true to life.
Motif: the thorn, big (jaws), medium (back, head), small (shins). Colour: 60 mahogany and bark, 30 leaf green, 10 cream garden and thorn tips. Nothing glows but the eyes, a little."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.spatial.transform import Rotation
from scipy.spatial import Delaunay
from skimage.measure import find_contours
import hero, kit
K = Beast('leaf_05'); GLOW = '#b9dc62'; b = K.b; B = b.bone; X = hexc; pi = np.pi; rr = np.random.default_rng(55)
# ------------------------------------------------------------------ colours
K.pal('jaw', ['#24100a', '#5a2014', '#93371f', '#cf7a44', '#f4d9a6'], rough=.35); K.pal('thorn', ['#4a1c10', '#8a3420', '#c4683a', '#f2d3a0'], rough=.4); K.pal('tooth', ['#5a2014', '#c98a58', '#f6e3b8'], rough=.35)
K.pal('bark', ['#4a3322', '#6f5036', '#94714c'], rough=.85); K.pal('feeler', ['#4a1a10', '#8a3420', '#b5532f'], rough=.45); K.pal('claw', ['#4a1a10', '#2a120c'], rough=.4); K.pal('hair', ['#a85a2c', '#e8b86a'], rough=.7)
K.pal('banner', ['#3f9a2e', '#58b83a', '#7ccb44'], rough=.5); K.pal('leafg', ['#3f8f2c', '#6cbf3c', '#c8ef7a'], rib='#eafaa8', rough=.6); K.pal('vine', ['#4d6428', '#8aa540', '#5d762e'], rough=.7); K.pal('stem', ['#5c7a2c', '#86ad3e', '#a9cf58'], rough=.6)
K.pal('fung', ['#cdbb94', '#efe6c8', '#fbf6e2'], rough=.85); K.pal('cap', ['#fff6dc', '#f3dfae', '#d9b578'], rough=.6); K.pal('mini', ['#8a3420', '#b5532f', '#d27a48'], rough=.45)
KIND = dict(bark='bark', banner='banner', leafg='leaf', jaw='horn', thorn='horn', fung='fung', cap='cap')
# ------------------------------------------------------------------ body: heart head held high, slim armoured back, two knots, round abdomen
K.S, K.L, K.H = .80, .4, .62; H = K.H; K.hc = V(0, 1.10, .60); K.nz = .3; K.nos = []; K.tc = V(0, .88, .14); K.nk = [K.hc]; K.nb = K.tc
B('root', None, [0, 0, 0]); B('chest', 'root', [0, .84, .02]); B('head', 'chest', [0, 1.02, .38]); B('jaw', 'head', K.hc + V(0, -.16, .10)); B('tail0', 'chest', [0, .80, -.20]); B('tail1', 'tail0', [0, .78, -.40])
K.tail = [V(0, .80, -.30), V(0, .80, -.70)]
b.ell('chest', [0, .93, .20], [.165, .165, .185], .06, rot(-14)); b.ell('chest', [0, .885, .02], [.130, .135, .165], .06); b.ell('chest', [0, .84, -.12], [.108, .118, .120], .05); b.cap('chest', [0, .96, .30], [0, 1.03, .44], .092, .080, .05)
b.ell('tail0', [0, .835, -.275], [.076, .098, .058], .022); b.ell('tail0', [0, .820, -.385], [.092, .104, .062], .018); b.cap('tail0', [0, .80, -.20], [0, .79, -.42], .045, .045, .02)
GC, GR = V(0, .83, -.70), V(.275, .255, .315); b.ell('tail1', GC, GR, .02, rot(8)); b.ell('tail1', GC + V(0, -.02, -.22), [.17, .155, .17], .10); b.ell('tail1', GC + V(0, -.045, -.38), [.060, .055, .075], .05)
h, c, e = K.h, K._c, K._e; U = 1 / H; q_ = lambda x, y, z: (x * U, y * U, z * U)
e('head', q_(.150, .115, -.045), q_(.185, .195, .185), .05); e('head', q_(0, .0, .0), q_(.245, .215, .200), .06); e('head', q_(.150, -.065, .010), q_(.165, .175, .170), .05); e('head', q_(0, -.175, .080), q_(.185, .095, .130), .05)
b.cut('head', h(*q_(0, .330, -.02)), V(.050, .150, .30), .07); e('head', q_(.150, -.200, .105), q_(.072, .060, .075), .03); e('head', q_(0, -.205, .165), q_(.100, .050, .060), .03)
b.cut('head', h(*q_(.205, .035, .205)), V(.082, .056, .050), .035, rot(0, 34)); b.ell('head', h(*q_(.200, .030, .110)), V(.070, .066, .062), .015)
# ---- legs: long, elbow high, every joint a hinge. Front pair, middle pair, hind pair
LEG = [[V(.105, .82, .24), V(.36, .985, .50), V(.52, .40, .70), V(.60, .045, .83)], [V(.115, .80, .06), V(.52, 1.03, .10), V(.76, .40, .10), V(.87, .045, .12)], [V(.105, .79, -.10), V(.46, 1.05, -.36), V(.70, .42, -.66), V(.81, .045, -.82)]]
for i, P in enumerate(LEG):
    pa = 'chest'
    for j in range(3): K.pair(f'l{i}' + 'abc'[j], pa, P[j]); pa = f'l{i}' + 'abc'[j]
    b.ell(f'l{i}aR', P[0] + V(.012, -.012, 0), [.062, .070, .066], .03); b.cap(f'l{i}aR', P[0], P[1], .046, .036, .02); m = lerp(P[0], P[1], .52); b.ell(f'l{i}aR', m + V(0, .004, 0), [.056, .19, .054], .03, align(P[1] - P[0])); b.ell(f'l{i}bR', P[1], [.041, .041, .041], .008)
    b.cap(f'l{i}bR', P[1], P[2], .026, .037, .012); b.ell(f'l{i}bR', lerp(P[1], P[2], .68), [.043, .20, .043], .02, align(P[2] - P[1])); T = P[3] - P[2]
    for k, r in enumerate((.026, .023, .021, .020)): a_, z_ = P[2] + T * (k / 4 + .04), P[2] + T * ((k + 1) / 4 - .02); b.cap(f'l{i}cR', a_, z_, r * .82, r, .006)
K.freeze()
# ------------------------------------------------------------------ eyes: dark leaf green under a strict brow of bark
EY_ = [(-1.05, -.34), (-.60, .06), (.0, .30), (.62, .46), (1.12, .44), (1.00, .02), (.56, -.36), (-.06, -.52), (-.68, -.50)]
K.decal(q_(.200, .030, .170), (.52, .02, .85), .078 * U, EY_, 5, .010, dict(top='#1d3a10', low='#8fc23a', pupil='#0a0f06', lash='#1c0b06', slit=.52, tall=.56, iris=(-.04, -.06, .66), edge=.06, glow=.12))
def soft_eye(x, y, shape, base=hero.eye_paint, **k):
    c, e = base(x, y, shape, **dict(k, spark=0., pupil=k['low'], slit=.01)); ins = smooth(.0, -.12, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape)); ix, iy, ir = k['iris']; r = np.hypot((x - ix) / ir, (y - iy) / ir)
    I = mix(hexc(k['low']), hexc(k['top']), smooth(-.42, .30, y)); I = I * (1 + .16 * np.sin(np.arctan2(y - iy, x - ix) * 26) * smooth(.45, .8, r) * smooth(1.1, .9, r))[..., None]; I = mix(I, hexc('#d6ee7c'), smooth(.45, .85, r) * smooth(-.06, -.40, y) * .6); I = mix(I, hexc('#14220a'), smooth(.88, 1.10, r) * .92); I = mix(I, hexc(k['pupil']), smooth(1.12, .84, np.hypot((x - ix) / (k['slit'] * ir), (y - iy) / (k['tall'] * ir)))); I = I * (1 - .55 * smooth(-.02, .36, y))[..., None]; rgb = mix(c[..., :3], I, ins)
    g = smooth(1.4, .4, np.hypot((x - ix + .20) / .095, (y - iy - .16) / .080)) * .85 * ins; g2 = smooth(1.4, .4, np.hypot((x - ix - .22) / .055, (y - iy + .20) / .045)) * .35 * ins; rgb = mix(rgb, V(1, .99, .92), np.maximum(g, g2)); return np.dstack([rgb, c[..., 3:]]), mix(e * .5, V(.55, .55, .50), g)
hero.eye_paint = soft_eye; eyes0 = K._eyes
def eyes(*a, **k): o = eyes0(*a, **k); e_ = K.dec[0]; return dict(o, v=o['v'] + e_['d'] * np.where(o['v'][:, :1] < 0, V(-1, 1, 1), V(1, 1, 1)) * .003, rough=.35)
K._eyes = eyes
# ------------------------------------------------------------------ builders
def mesh(v, f, t, x, pal, bone, mir): K.parts.append(((v, f, np.c_[np.asarray(t) * .98 + 2 * K.T(pal), x]), 8, bone, mir))
def tube(pts, rad, pal, bone, n=36, seg=10, mirror=False, gnarl=0., tw=3., up=(0, 0, 1), flat=1.):
    C = catmull(pts, n) if n else np.asarray(pts, float); n = len(C); T = unit3(np.gradient(C, axis=0)); t = np.linspace(0, 1, n); R = np.interp(t, np.linspace(0, 1, len(rad)), rad); A = [unit(np.cross(T[0], V(*up)))]
    for i in range(1, n): A.append(unit(A[-1] - T[i] * np.dot(A[-1], T[i])))
    A = np.array(A); Q = np.cross(A, T) * flat; a = np.linspace(0, 2 * pi, seg + 1); g = 1 + gnarl * (.6 * np.sin(3 * a[None] + tw * t[:, None] * 6) + .4 * np.sin(5 * a[None] - tw * 4 * t[:, None] + 1)); v = (C[:, None] + (A[:, None] * np.cos(a)[None, :, None] + Q[:, None] * np.sin(a)[None, :, None]) * (R[:, None] * g)[..., None]).reshape(-1, 3); m = seg + 1; F = []
    for i in range(n - 1):
        for j in range(seg): F += [[i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1]]
    F = np.array(F); q = v[F[seg]]; F = F if np.cross(q[1] - q[0], q[2] - q[0]) @ (q.mean(0) - C[0]) > 0 else F[:, ::-1]; mesh(v, F, np.repeat(t, m), np.tile(a / (2 * pi), n), pal, bone, mirror); return C, T
def egg(c_, r_, pal, bone, mirror=False, ax=(0, 1, 0), n=9, m=12, prof=None, lump=0.):
    a, t = np.linspace(-pi / 2, pi / 2, n), np.arange(m) / m * 2 * pi; pr = np.cos(a) if prof is None else np.interp((np.sin(a) + 1) / 2, np.linspace(0, 1, len(prof)), prof) * np.sqrt(np.maximum(0, 1 - np.abs(np.sin(a)) ** 6)); v = np.stack([np.outer(pr, np.cos(t)), np.outer(np.sin(a), np.ones(m)), np.outer(pr, np.sin(t))], 2).reshape(-1, 3); v = v * (1 + lump * np.sin(v[:, 0] * 5 + c_[0] * 40) * np.sin(v[:, 1] * 4.3 + 1) * np.sin(v[:, 2] * 5.2 + c_[2] * 40))[:, None] * r_ @ align(ax).T + c_; f_ = [q for i in range(n - 1) for j in range(m) for q in ([i * m + j, (i + 1) * m + j, i * m + (j + 1) % m], [i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m])]; mesh(v, np.array(f_), np.repeat(np.linspace(0, 1, n), m), np.tile(np.arange(m) / m, n), pal, bone, mirror)
def thorn(p, d, bend, l, r, bone, mirror=True, pal='thorn', n=10, seg=9):
    """A rose thorn: wide flat foot, one curve, hard point."""
    d = unit(V(*d)); bd = V(*bend); C = [p - d * r * .5, p + d * l * .30, p + d * l * .66 + bd * l * .16, p + d * l * .92 + bd * l * .46]; tube(C, np.array([1.25, .78, .42, .04]) * r, pal, bone, n, seg, mirror, 0., 0., np.cross(d, bd) if np.linalg.norm(np.cross(d, bd)) > .1 else (0, 0, 1), .78)
def shell(fn, us, vs, lift, pal, bone, mir=False, jag=.0, seed=1, tv=(0., 1.)):
    """One plate of bark that lies on the body. fn(u, v) gives a point of the skin and its normal; the border bends down into the skin, the front edge (v = 0) stands off."""
    nu, nv = len(us), len(vs); g = np.zeros((nv + 2, nu + 2, 3)); rj = np.random.default_rng(seed); jv = np.interp(np.arange(nu), np.linspace(0, nu - 1, 9), rj.uniform(-1, 1, 9)) * jag + rj.uniform(-.3, .3, nu) * jag
    for i in range(nv):
        for j in range(nu): w = i / (nv - 1); p, n = fn(us[j], vs[i] + jv[j] * (1 - w) ** 2 * (vs[-1] - vs[0])); g[i + 1, j + 1] = p + n * (lerp(lift, lift * .35, w ** .8) * (1 - .55 * abs(2 * j / (nu - 1) - 1) ** 4)); g[0, j + 1] = p - n * .004 if i == 0 else g[0, j + 1]; g[-1, j + 1] = p - n * .006 if i == nv - 1 else g[-1, j + 1]
    for i, k in ((0, 0), (nv + 1, nv - 1)): g[i, 0], g[i, -1] = g[i, 1], g[i, -2]
    for i in range(1, nv + 1): p, n = fn(us[0], vs[i - 1]); g[i, 0] = p - n * .005; p, n = fn(us[-1], vs[i - 1]); g[i, -1] = p - n * .005
    m = nu + 2; F = [q for i in range(nv + 1) for j in range(nu + 1) for q in ([i * m + j, i * m + j + 1, (i + 1) * m + j], [i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j])]; F = np.array(F); v = g.reshape(-1, 3); k = ((nv // 2) * (nu + 1) + nu // 2) * 2; z = v[F[k]]; pc, nc = fn(us[nu // 2], vs[nv // 2]); F = F if np.cross(z[1] - z[0], z[2] - z[0]) @ nc > 0 else F[:, ::-1]; t = np.repeat(np.linspace(*tv, nv + 2), m); mesh(v, F, t, np.tile(np.linspace(0, 1, m), nv + 2), pal, bone, mir)
def blade(items, pal, bone, nl=7, fold=.30, droop=.35, mir=False):
    """Real leaves: a folded, drooping blade with a pointed tip."""
    vv, ff, tt, xx = [], [], [], []; base = 0
    for o, d, n, l, w in items:
        d = unit(V(*d)); n = np.asarray(n, float); n = unit(n - d * np.dot(n, d)); s_ = np.cross(d, n); t = np.linspace(0, 1, nl); W = w * np.interp(t, [0, .12, .35, .6, .82, 1], [.08, .55, 1., .86, .42, .0]); C = np.asarray(o, float) + d * (t * l)[:, None] - n * (droop * l * t ** 2)[:, None]; g = np.stack([C + s_ * W[:, None] * k + n * (abs(k) * W * fold)[:, None] for k in (-1, -.5, 0, .5, 1)], 1); v = np.vstack([g.reshape(-1, 3), (g - n * .003).reshape(-1, 3)]); F = []
        for i in range(nl - 1):
            for j in range(4): a, c_, e_, f_ = i * 5 + j, i * 5 + j + 1, i * 5 + 5 + j, i * 5 + 6 + j; F += [[a, c_, e_], [c_, f_, e_]]
        F = np.array(F); z = v[F[8 * 2]]; F = F if np.cross(z[1] - z[0], z[2] - z[0]) @ n > 0 else F[:, ::-1]; F = np.vstack([F, F[:, ::-1] + nl * 5]); vv.append(v); ff.append(F + base); base += len(v); tt.append(np.tile(np.repeat(t, 5), 2)); xx.append(np.tile([1, .5, 0, .5, 1.], nl * 2))
    mesh(np.vstack(vv), np.vstack(ff), np.concatenate(tt), np.concatenate(xx), pal, bone, mir)
# ------------------------------------------------------------------ bark armour: plates that overlap from the shoulders to the waist, and a helmet with a strict brow
def back(u, z): a = np.radians(u); y0 = np.interp(z, [-.25, 0, .2, .36], [.83, .87, .90, .97]); return K.hit(V(0, y0, z), V(np.sin(a), np.cos(a), 0), .5)
for k, (z0, z1, a, l) in enumerate(((-.215, -.06, 66, .017), (-.110, .055, 74, .020), (.005, .175, 80, .024), (.125, .345, 84, .028))): shell(back, np.linspace(-a, a, 19), np.linspace(z0, z1, 6), l, 'bark', 'chest', False, .10, 10 + k)
def skull(u, w):
    """Helmet: u -1..1 from side to side, w from the brow (0) over the top to the neck (1)."""
    la = np.radians(50 * u); p0, p1 = lerp(-3, 27, abs(u) ** 1.25), lerp(104, 72, u * u); ps = np.radians(lerp(p0, p1, w)); return K.hit(h(*q_(0, -.01, -.03)), V(np.sin(la), np.cos(la) * np.sin(ps), np.cos(la) * np.cos(ps)), .7)
for k, (w0, w1, a, l) in enumerate(((.60, 1.0, .90, .016), (.29, .68, .97, .020), (.0, .37, 1.02, .032))): shell(skull, np.linspace(-a, a, 27), np.linspace(w0, w1, 6), l, 'bark', 'head', False, .07, 20 + k)
# ------------------------------------------------------------------ thorns
for (u, z), l, d, bd in (((40, .235), .200, (.62, .90, .12), (.25, .1, -1.)), ((38, .045), .165, (.50, 1., -.25), (.2, .0, -1.)), ((40, -.130), .135, (.45, .85, -.75), (.15, -.1, -1.))): p, n = back(u, z); thorn(p + n * .010, d, bd, l, .040 * (l / .2) ** .5, 'chest')
for x, y, z, l, d, bd in ((.215, .22, -.02, .165, (.75, .85, -.15), (-.15, .5, -.75)), (.300, .08, -.05, .105, (1., .30, -.30), (0, .5, -.8))): p, n = K.hit(h(*q_(x * .5, y * .5, z)), V(x, y, z * .3), .5); thorn(p, d, bd, l, .036 * (l / .16) ** .5, 'head')
for i, P in enumerate(LEG):  # one spur on the knee, small ones down the shin
    ax = unit(P[2] - P[1]); o_ = unit(V(P[1][0], .35, (P[1][2] - .1) * .8)); thorn(P[1] + o_ * .030, o_ + V(0, .6, 0), (0, -.4, 0), .070, .020, f'l{i}aR', True, 'thorn', 7, 7)
    for k, t in enumerate((.42, .64, .86)): q = unit(o_ - ax * np.dot(o_, ax)); p = lerp(P[1], P[2], t) + q * .034; thorn(p, q + ax * .7, ax * .5, .052, .013, f'l{i}bR', True, 'thorn', 6, 6)
    for sg in (-1, 1): f_ = unit(V(P[3][0], 0, P[3][2] - .1)); q = np.cross(f_, V(0, 1, 0)) * sg; tube([P[3], P[3] + f_ * .030 + q * .016 + V(0, -.004, 0), P[3] + f_ * .058 + q * .030 + V(0, -.024, 0)], [.014, .010, .002], 'claw', f'l{i}cR', 6, 6, True)
# ------------------------------------------------------------------ the ring: two great thorns that close, a bright piece of leaf between the points
JW = unit(V(0, -.80, .60)); JC = h(*q_(0, -.375, .270)); JR = .225; jp = lambda a, r=1., o=0.: JC + V(np.sin(a) * JR * r, 0, 0) - JW * np.cos(a) * JR * r + np.cross(V(1, 0, 0), JW) * o   # a = 0 at the mouth, pi at the points
K.pair('pin', 'head', h(*q_(.150, -.200, .120))); JA = [h(*q_(.150, -.185, .095))] + [jp(np.radians(a), r) for a, r in ((44, 1.02), (68, 1.10), (95, 1.10), (122, 1.04), (148, .99), (168, 1.0), (177, 1.02))]
JCv, JT = tube(JA, [.062, .078, .074, .064, .052, .038, .022, .003], 'jaw', 'pinR', 44, 14, True, .035, 1.5, np.cross(V(1, 0, 0), JW), .72)
for a, l in ((62, .050), (80, .062), (98, .066), (115, .060), (131, .050), (146, .040)): a = np.radians(a); p = jp(a, np.interp(np.degrees(a), [60, 100, 150], [.86, .86, .88])); d = unit(JC + JW * .03 - p); tube([p - d * .020, p + d * l * .45, p + d * l + JW * .012], [l * .42, l * .30, .001], 'tooth', 'pinR', 7, 8, True, 0., 0., (0, 0, 1), .7)
for a, l in ((66, .085), (92, .075), (118, .060)): a = np.radians(a); p = jp(a, 1.32 - .10 * (np.degrees(a) > 100)); d = unit(p - JC); thorn(p - d * .012, d + JW * .35, JW, l, .026, 'pinR', True, 'thorn', 8, 8)
jt = jp(pi); JN = np.cross(V(1, 0, 0), JW); JN = JN if JN[2] > 0 else -JN
def cutleaf(o, up, n, r, pal, bone):  # a round piece, cut as ants cut: one long bow and one straight side
    a = np.linspace(-2.45, 2.45, 26); up = unit(V(*up)); n = unit(V(*n) - up * np.dot(V(*n), up)); s_ = np.cross(up, n); rim = np.array([o + up * np.cos(q) * r + s_ * np.sin(q) * r * .92 for q in a]); mid = o - up * r * .2; rings = [mid + (rim - mid) * k + n * (.10 * r * (1 - k * k)) for k in (.35, .7, 1.)]; v = np.vstack([[mid + n * .10 * r]] + rings); m = len(a); F = [[0, 1 + j, 2 + j] for j in range(m - 1)] + [q for i in range(2) for j in range(m - 1) for q in ([1 + i * m + j, 1 + (i + 1) * m + j, 2 + i * m + j], [2 + i * m + j, 1 + (i + 1) * m + j, 2 + (i + 1) * m + j])]; F = np.array(F); z = v[F[0]]; F = F if np.cross(z[1] - z[0], z[2] - z[0]) @ n > 0 else F[:, ::-1]
    v2 = np.vstack([v, v - n * .005]); F = np.vstack([F, F[:, ::-1] + len(v)]); y = ((v2 - o) @ up) / r; mesh(v2, F, np.clip((y + 1) / 2, 0, 1), np.abs((v2 - o) @ s_) / r, pal, bone, False)
cutleaf(jt - JW * .060 + JN * .004, -JW, JN + V(0, .2, .1), .092, 'leafg', 'head')
# ------------------------------------------------------------------ feelers with an elbow
K.pair('ana', 'head', h(*q_(.070, -.060, .195))); F0 = K.hit(h(*q_(.070, -.070, .05)), V(0, 0, 1), .5)[0]; F1 = V(.235, 1.545, .640); K.pair('anb', 'ana', F1); egg(F0, V(.030, .030, .022), 'feeler', 'anaR', True, (0, 0, 1), 7, 10)
tube([F0 - V(0, 0, .01), F0 + V(.030, .13, .105), lerp(F0, F1, .62) + V(.015, .02, .075), F1], [.013, .0125, .014, .0185], 'feeler', 'anaR', 20, 8, True)
FL = catmull([F1, F1 + V(.085, .055, .085), F1 + V(.165, .040, .200), F1 + V(.205, -.035, .325)], 80); FR = .0125 * (1 + .18 * np.abs(np.sin(np.linspace(0, 11 * pi, 80)))) * np.interp(np.linspace(0, 1, 80), [0, .6, .9, 1], [1., 1.05, 1.5, .5]); tube(FL, FR, 'feeler', 'anbR', 0, 8, True)
# ------------------------------------------------------------------ the banner: one perfect leaf in a saddle of vine
B('flag', 'chest', [0, 1.02, -.03]); TI = np.radians(9); BO, BU, BN, BL, BW = V(0, 1.36, -.085), V(0, np.cos(TI), -np.sin(TI)), V(0, np.sin(TI), np.cos(TI)), 1.06, .43; B('flag1', 'flag', BO)
wid = lambda t: BW * np.interp(t, [0, .05, .14, .28, .42, .60, .76, .88, .96, 1.], [.0, .42, .78, .97, 1., .90, .66, .36, .10, .0]); CUTS = [(.415, .56, .150), (.350, .76, .110), (-.415, .38, .125), (.445, .345, .085)]
gx, gy = np.meshgrid(np.linspace(-.52, .52, 520), np.linspace(-.03, 1.03, 640)); sd = np.abs(gx) - wid(gy) * (1 + .022 * (2 * np.abs((gy * 17 - np.abs(gx) * 8) % 1 - .5) - .5)); sd = np.maximum(sd, np.maximum(-gy, gy - 1) * 9)
for cx, ct, r in CUTS: sd = np.maximum(sd, r - np.hypot(gx - cx, (gy - ct) * BL))
ct_ = max(find_contours(-sd, 0.), key=len); out = np.c_[np.interp(ct_[:, 1], [0, 519], [-.52, .52]), np.interp(ct_[:, 0], [0, 639], [-.03, 1.03]) * BL]; st_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(out, axis=0), axis=1))]; out = np.stack([np.interp(np.linspace(0, st_[-1], 260)[:-1], st_, out[:, k]) for k in (0, 1)], 1)
gi = np.stack(np.meshgrid(np.arange(-.48, .481, .040), np.arange(.02, BL, .040)), -1).reshape(-1, 2); gi[:, 0] += .02 * (np.round(gi[:, 1] / .04).astype(int) % 2) * np.sign(gi[:, 0]); di = np.interp(0, [0], [0]) + poly(gi[:, 0], gi[:, 1], out); Q2 = np.vstack([out, gi[di < -.018], np.c_[np.zeros(24), np.linspace(.01, BL * .985, 24)]]); tr = Delaunay(Q2).simplices; cc = Q2[tr].mean(1); tr = tr[poly(cc[:, 0], cc[:, 1], out) < 0]
def sail(x, y): t = y / BL; return BO + V(1, 0, 0) * x[:, None] + BU * y[:, None] + BN * (.17 * (np.abs(x) / BW) ** 1.8 * (1 - .4 * t) - .12 * t ** 2.2 + .016 * np.sin(8 * t + 5 * x) - .010 * np.cos(np.abs(x) * 0 + (t - .42 * np.abs(x)) * 2 * pi * 9) * np.minimum(1, np.abs(x) * 9))[:, None]
v = sail(Q2[:, 0], Q2[:, 1]); z = v[tr[0]]; tr = tr if np.cross(z[1] - z[0], z[2] - z[0]) @ BN > 0 else tr[:, ::-1]; flip = np.cross(v[tr[:, 1]] - v[tr[:, 0]], v[tr[:, 2]] - v[tr[:, 0]]) @ BN < 0; tr[flip] = tr[flip][:, ::-1]; mesh(np.vstack([v, v - BN * .006]), np.vstack([tr, tr[:, ::-1] + len(v)]), np.tile(np.clip(Q2[:, 1] / BL, 0, 1), 2), np.tile(np.abs(Q2[:, 0]) / BW, 2), 'banner', 'flag1', False)
MR = np.array([sail(np.zeros(1), np.array([y]))[0] for y in np.linspace(.0, BL * .93, 14)]); SD = V(0, .985, -.02)
tube([SD - V(0, .03, 0), SD + V(.012, .10, -.012), lerp(SD, BO, .62) + V(-.008, 0, -.004), BO], [.030, .024, .022, .021], 'stem', 'flag', 16, 9, False, .05); tube(MR, [.021, .017, .013, .009, .004], 'stem', 'flag1', 24, 7, False)
for k in range(4): a = np.linspace(0, 2 * pi, 15); y = .012 + .020 * k; tube(np.array([SD + V(np.cos(q) * (.034 - .002 * k), y + .008 * np.sin(q * 2 + k), np.sin(q) * (.034 - .002 * k)) for q in a]), [.0095, .0095], 'vine', 'flag', 30, 6, False)
for sx in (-1, 1): tube([SD + V(sx * .030, .035, .0), SD + V(sx * .085, .010, .055), back(sx * 46, .10)[0] + V(sx * .030, .010, 0), back(sx * 78, .11)[0] + V(sx * .026, -.01, 0)], [.0095, .0095, .009, .006], 'vine', 'chest', 18, 6, False)
blade([(SD + V(sx * .03, .03, .02), (sx, .35, .5), (0, 1., .2), .13, .034) for sx in (-1, 1)], 'leafg', 'flag')
# ------------------------------------------------------------------ three small sisters ride along and keep watch
def rider(x, y, d2, s):
    o = sail(np.array([x]), np.array([y]))[0]; n = BN; d = unit(V(1, 0, 0) * d2[0] + BU * d2[1]); q = np.cross(n, d); w = lambda a, b_, c_: o + (d * a + q * b_ + n * (c_ + .20)) * s
    egg(w(.42, 0, .10), V(.19, .21, .17) * s, 'mini', 'flag1', False, d, 7, 9); egg(w(.05, 0, .06), V(.11, .24, .11) * s, 'mini', 'flag1', False, d, 6, 8); egg(w(-.44, 0, .08), V(.20, .27, .19) * s, 'mini', 'flag1', False, d, 7, 9)
    for sg in (-1, 1):
        for a, f_ in ((.16, .30), (.05, .0), (-.06, -.32)): tube([w(a, sg * .05, .04), w(a + f_ * .5, sg * .30, .22), w(a + f_, sg * .46, -.18)], [.035 * s, .030 * s, .015 * s], 'mini', 'flag1', 6, 4, False)
        tube([w(.54, sg * .08, .18), w(.72, sg * .24, .34), w(.96, sg * .20, .30)], [.022 * s, .022 * s, .026 * s], 'mini', 'flag1', 6, 4, False)
for a in ((-.175, .77, (.5, 1.), .115), (.155, .30, (-1., .45), .105), (-.255, .52, (.9, .7), .095)): rider(*a)
# ------------------------------------------------------------------ the garden on its back
def gas(a, f_): return K.hit(GC, V(np.sin(a) * np.cos(f_), np.cos(a) * np.cos(f_), np.sin(f_)), .7)
for i in range(26): a, f_ = rr.normal(0, .30), rr.normal(.12, .28); p, n = gas(a, f_); r = rr.uniform(.030, .052) * (1 - .5 * min(1, np.hypot(a / .8, (f_ - .12) / .8))); egg(p + n * r * .15, V(r, r * .8, r), 'fung', 'tail1', False, n, 6, 9, None, .35)
for a, f_, s_ in ((.02, .20, 1.15), (-.30, .02, .85), (.32, .10, .95), (.10, -.18, .80), (-.16, .46, .75), (.24, .44, .60), (-.42, .32, .58), (-.08, -.02, .66)):
    p, n = gas(a, f_); u_ = unit(n + V(rr.uniform(-.25, .25), .5, rr.uniform(-.2, .2))); l = .105 * s_; t_ = p + u_ * l; tube([p, lerp(p, t_, .55) + V(.006, 0, .004), t_], [.017 * s_, .012 * s_, .013 * s_], 'fung', 'tail1', 7, 7, False); egg(t_ + u_ * .004, V(.046, .036, .046) * s_, 'cap', 'tail1', False, u_, 9, 13, [.55, .98, 1., .93, .74, .45])
blade([(gas(a, f_)[0], (np.sin(a) * 1.6, .25, f_ - .1), gas(a, f_)[1], .12 * s_, .034 * s_) for a, f_, s_ in ((.62, .22, 1.), (-.62, .10, 1.), (.55, -.22, .85), (-.50, .50, .8), (.40, .66, .8), (-.35, -.30, .85))], 'leafg', 'tail1', 7, .3, .5)
# ------------------------------------------------------------------ fine golden bristles
def bristle(p, n, d, l, bone, mir=True): dd = unit(unit(V(*d)) * .75 + n * .65); a = unit(np.cross(dd, n + 1e-3)); q = np.cross(dd, a); r = .0022; v = np.array([p - n * .002 + a * r, p - n * .002 - a * r * .5 + q * r * .87, p - n * .002 - a * r * .5 - q * r * .87, p + dd * l]); F = np.array([[0, 1, 3], [1, 2, 3], [2, 0, 3]]); z = v[F[0]]; F = F if np.cross(z[1] - z[0], z[2] - z[0]) @ (z.mean(0) - v[:3].mean(0)) > 0 else F[:, ::-1]; BR.setdefault((bone, mir), []).append((v, F))
BR = {}
for i, P in enumerate(LEG):
    for j, m in ((0, 14), (1, 18), (2, 8)):
        for k in range(m): t = (k + rr.uniform(.1, .9)) / m; a, c_ = P[j], P[j + 1]; T = unit(c_ - a); u_ = unit(np.cross(T, V(0, 0, 1.))); w_ = np.cross(T, u_); q = rr.uniform(0, 6.28); p, n = K.hit(lerp(a, c_, t), u_ * np.cos(q) + w_ * np.sin(q), .12); bristle(p, n, T, rr.uniform(.018, .032), f'l{i}' + 'abc'[j] + 'R')
for k in range(120):
    a, f_ = rr.uniform(.25, 2.4), rr.choice([-1.02, -.55, -.12, .34]) + rr.normal(0, .02); p, n = gas(a, f_); bristle(p, n, V(0, -.2, -1), rr.uniform(.020, .036), 'tail1')
for k in range(46): a, q = rr.uniform(-.3, .9), rr.uniform(-1.25, .1); p, n = K.hit(h(*q_(0, -.03, .0)), V(np.cos(a) * np.cos(q), np.sin(q), np.sin(a) * np.cos(q)), .6); bristle(p, n, V(0, -1, .3), rr.uniform(.014, .026), 'head')
for (bone, mir), L in BR.items(): o = np.cumsum([0] + [4] * len(L)); mesh(np.vstack([q[0] for q in L]), np.vstack([q[1] + a for q, a in zip(L, o)]), np.tile([0, 0, 0, 1.], len(L)), np.zeros(4 * len(L)), 'hair', bone, mir)
# ------------------------------------------------------------------ paint
hq = lambda q: np.c_[np.abs(q[:, 0]), q[:, 1:]] * H
def m_face(A, N, q, P): a = hq(q); d = np.linalg.norm((a - V(0, -.09, .16)) / V(.24, .16, .16), axis=1); return smooth(1.15, .55, d) * .8, '#b04a2a', 0.
def m_clyp(A, N, q, P): a = hq(q); d = np.linalg.norm((a - V(0, -.215, .19)) / V(.125, .050, .09), axis=1); return smooth(1.08, .92, d), mix(X('#4a1a10'), X('#7a2e1d'), smooth(.0, .9, N[:, 1] + .4)), 0.
def m_eye(A, N, q, P): e_ = K.dec[0]; return smooth(1.75, 1.05, np.linalg.norm((A - e_['o']) / (e_['z'] * V(1.05, .85, 1.3)), axis=1)) * .85, '#2c110a', 0.
def m_groove(A, N, q, P): a = hq(q); return smooth(.006, .0015, a[:, 0]) * (a[:, 1] > -.16) * (a[:, 2] > .02) * .7, '#2c110a', 0.
def gz(P): return np.arctan2((P - GC)[:, 2], np.linalg.norm((P - GC)[:, :2], axis=1))   # along the abdomen
SEG = (-1.02, -.55, -.12, .34)
def m_bands(A, N, q, P):
    z = gz(P) + (noise3(P, 9., 2) - .5) * .02; on = P[:, 2] < -.43; o = np.zeros(len(P))
    for s_ in SEG: o = np.maximum(o, smooth(.016, .004, np.abs(z - s_)))
    return o * on, '#2a100a', 0.
def m_gold(A, N, q, P):
    z = gz(P) + (noise3(P, 9., 2) - .5) * .02; on = P[:, 2] < -.43; o = np.zeros(len(P))
    for s_ in SEG: o = np.maximum(o, smooth(.0, .012, z - s_) * smooth(.085, .02, z - s_))
    return o * on * .7, '#c9743a', 0.
def m_joint(A, N, q, P): o = np.zeros(len(A)); [np.maximum(o, smooth(.062, .034, np.linalg.norm(A - p, axis=1)), out=o) for L in LEG for p in L[1:3]]; return o * .8, '#2f120b', 0.
K.coat('#8f3521', '#74291a', '#3f1a11', 'bare', .05, 1., tone=.30, gap=.3, nose=None, bellyw=.45, legs='#5e2115', marks=[m_face, m_clyp, m_groove, m_gold, m_bands, m_joint, m_eye], rough=.40)
skin0, pal0 = K._skin, K._pal
def skin(P, N):
    c_, hm, ro, em = skin0(P, N); z = gz(P); on = P[:, 2] < -.43; st__ = np.zeros(len(P))
    for s_ in SEG: st__ = st__ + smooth(.0, .02, z - s_) * smooth(.30, .0, z - s_)
    d = noise3(P, 95., 2); pit = smooth(.66, .78, d); hm = hm + .0065 * st__ * on - .0007 * pit + .0010 * (noise3(P, 30., 3) - .5); c_ = c_ * (1 - .16 * pit)[:, None] * (.86 + .28 * noise3(P, 7., 3))[:, None]; return c_, hm, ro + .10 * (noise3(P, 20., 2) - .5), em
def pal(p, t, x, P, N, wob=0.):
    c_, hm, ro, em = pal0(p, t, x, P, N, wob); kind = KIND.get(next(k for k, v in K.pals.items() if v is p)); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]
    if kind == 'bark':  # ridges that run with the plate, deep cracks, moss in the old ones
        Q = P * V(17, 6, 6.5); g = noise3(Q + 1.6 * (noise3(P, 5., 2) - .5)[:, None], 1., 4); w = np.abs(noise3(Q * .8 + 7, 1., 3) - .5); cr = smooth(.055, .008, w); c_ = mix(X('#3f2a1b'), X('#9c7850'), smooth(.28, .72, g)); c_ = mix(c_, X('#6b3a24'), smooth(.45, .7, noise3(P, 6., 2)) * .45); c_ = c_ * (1 - .62 * cr)[:, None]; e_ = smooth(.24, .10, t); c_ = mix(c_, X('#c79c68'), e_ * .55 * smooth(.3, .6, g)); hm = hm + .0050 * (g - .5) - .0060 * cr; ms = smooth(.54, .66, noise3(P, 11., 3) + .10 * N[:, 1]) * smooth(.15, .5, t); c_ = mix(c_, mix(X('#5d7f2a'), X('#94b848'), noise3(P, 60., 2)), ms * .85); hm = hm + .003 * ms * noise3(P, 70., 2)
    elif kind == 'banner':
        Lq = P - BO; xx, yy = Lq[:, 0], Lq @ BU; ax, tl = np.abs(xx), yy / BL; mid = smooth(.013, .004, ax * (1 + .8 * tl)); vq = (tl - .42 * ax - .30 * ax * ax) * 9.; sv = smooth(.085, .020, np.abs((vq % 1) - .5) * (1. + .0 * ax)) * smooth(-.02, .05, tl); _, _, ne = cracks(np.c_[xx, yy, 0 * xx], .034, 5, .6); net = smooth(.12, .02, ne)
        blk = np.floor(vq + .5); tone_ = noise3(np.c_[blk * 1.7, np.sign(xx) * 3., 0 * xx], 1., 2); c_ = mix(X('#3d9a2c'), X('#7fd046'), np.clip(.15 + .62 * smooth(.0, .40, ax) + .5 * (tone_ - .5) + .25 * (noise3(P, 6., 3) - .5), 0, 1)); c_ = mix(c_, X('#a6e05e'), net * .30); c_ = mix(c_, X('#d3f28c'), np.clip(mid + sv * .75, 0, 1)); c_ = c_ * (1 - .16 * smooth(.20, .06, np.abs((vq % 1) - .5)) * (1 - sv))[:, None]
        dc = np.full(len(P), 9.); [np.minimum(dc, np.hypot(xx - cx, yy - ct * BL) - r, out=dc) for cx, ct, r in CUTS]; c_ = mix(c_, X('#e8e08a'), smooth(.030, .014, dc) * .75); c_ = mix(c_, X('#8a6428'), smooth(.013, .005, dc)); ed = ax - wid(np.clip(tl, 0, 1)); c_ = mix(c_, X('#c8ef7a'), smooth(-.030, -.004, ed) * .7); hm = hm + .0030 * np.clip(mid + sv, 0, 1) - .0010 * net; em = c_ * .05
    elif kind == 'leaf': v = (t * 6 - x * 1.5) % 1; ln = smooth(.18, .05, np.abs(v - .5)) * smooth(1., .7, x) * smooth(.05, .15, t); c_ = mix(c_, X(p['rib']), ln * .35 + smooth(.10, .03, x) * .6); c_ = c_ * (1 - .22 * smooth(.75, 1., x))[:, None]
    elif kind == 'horn': g = noise3(np.c_[np.cos(x * 6.28) * 1.4, np.sin(x * 6.28) * 1.4, t * 2.2], 3., 3); ln = smooth(.09, .02, np.abs(g - .5)) * smooth(1., .5, t); c_ = c_ * (.84 + .32 * g)[:, None] * (1 - .30 * ln)[:, None]; hm = hm - .0014 * ln
    elif kind == 'fung': g = noise3(P, 60., 3); c_ = c_ * (.74 + .40 * smooth(.25, .75, g))[:, None]; hm = hm + .0020 * (g - .5)
    elif kind == 'cap': g = noise3(np.c_[x * 18, t * 2., 0 * t], 1., 2); c_ = c_ * (.88 + .22 * g)[:, None]; c_ = mix(c_, X('#a87a44'), smooth(.60, .72, noise3(P, 48., 2)) * smooth(.35, .7, t) * .55)
    return c_, hm, ro, em
K._skin, K._pal = skin, pal; K.shade = (.56, .55, .48); K.alive = .06
# ------------------------------------------------------------------ pose: attention! One front foot at the brow, the other five in line
HEADS = {q[0]: np.array(q[2], float) for q in b.bones}; PAR = {q[0]: q[1] for q in b.bones}; G = {q: np.eye(4) for q in HEADS}; POSE = {}
def under(q): o = [q]; [o.append(r) for r in HEADS if PAR[r] in o and r not in o]; return o
def turn(q, R):
    p = (G[q] @ np.r_[HEADS[q], 1])[:3]; M = np.eye(4); M[:3, :3] = R; M[:3, 3] = p - R @ p; POSE[q] = [float(x) for x in Rotation.from_matrix(R).as_euler('xyz')]
    for r in under(q): G[r] = M @ G[r]
eul = lambda x, y, z: Rotation.from_euler('xyz', [x, y, z]).as_matrix(); at_ = lambda q, p: (G[q] @ np.r_[p, 1])[:3]
def short(a, c_): a, c_ = unit(a), unit(c_); return Rotation.align_vectors([c_, np.cross(np.cross(a, c_), c_) + 1e-9], [a, np.cross(np.cross(a, c_), a) + 1e-9])[0].as_matrix() if np.linalg.norm(np.cross(a, c_)) > 1e-4 else np.eye(3)
turn('head', eul(.02, .30, .05)); turn('tail0', eul(.05, -.05, 0)); turn('flag', eul(-.02, .10, -.03))
S0, E0, W0, T0 = [q * V(-1, 1, 1) for q in LEG[0]]; brow = at_('head', h(*q_(-.330, .135, .150))); Wr = brow + V(-.17, -.17, .10); A = S0; l1, l2 = np.linalg.norm(E0 - S0), np.linalg.norm(W0 - E0); D = min(np.linalg.norm(Wr - A), (l1 + l2) * .995); u = unit(Wr - A); ca = (l1 * l1 + D * D - l2 * l2) / (2 * l1 * D); pl = unit(V(-1., -.35, .1) - u * np.dot(V(-1., -.35, .1), u)); El = A + u * l1 * ca + pl * l1 * np.sqrt(max(0, 1 - ca * ca)); Wr = A + u * D
turn('l0aL', short(E0 - S0, El - A)); turn('l0bL', short(G['l0bL'][:3, :3] @ (W0 - E0), Wr - El)); turn('l0cL', short(G['l0cL'][:3, :3] @ (T0 - W0), brow - Wr))
K.pose = dict(POSE, root=[0, .06, 0])
if os.environ.get('COUNT'):
    from collections import Counter
    C_ = Counter()
    for (q, g, sl), mt, bn, mi in K.parts: C_[list(K.pi)[int(np.asarray(sl)[0, 0] // 2)]] += len(g) * (2 if mi else 1)
    print(C_, sum(C_.values()), len(b.p))
K.save(res=.0070, tris=60000, head_tex=2.6)
