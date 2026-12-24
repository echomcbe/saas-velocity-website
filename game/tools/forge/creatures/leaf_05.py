"""LEAF 5. SECATOUR, the standard bearer.

One idea: a very small soldier who guards a whole garden, because he is the garden. It grows in him, in a lantern of living amber.
Power: the leaf banner that hovers over him, its green light runs along the armour and falls as seed, round blades of leaf cut themselves out of it and spin round him like saws, Raise The Banner and Cutting Disc

What is magic about it (the magic is amber glass)
  the lantern    the great round abdomen is clear amber held by ribs of thorny vine. You look through it into a night garden that goes on much further than he is long.
  the banner     one perfect leaf as tall as he is. No pole, no hand, it stands in the air because he wants it to.
  the blades     every bite in the edge of the banner is a disc that flies now, with a rim like a saw.
  heart head     garnet, with the helmet of a knight made of violet thorn wood. Mint light runs along every edge.
  the jaws       two rose thorns that close to a ring, amber at the points.
  the ground     wherever a foot has stood pale mushrooms come up, they have always followed him.
What is still a leafcutter soldier: the heart shaped head, six long legs, elbowed feelers, two knots in the waist, three pairs of spines, tiny sisters who ride on the leaf, the fungus garden.
The ring: the closed jaws, with one bright piece of leaf held between the points: the first thing he will do is offer it to you.
Colour: garnet and amber, violet thorns, mint light. Light: the banner first, the lantern answers it."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.spatial.transform import Rotation
from scipy.spatial import Delaunay
from skimage.measure import find_contours
import hero, kit
K = Beast('leaf_05'); GLOW = '#b9dc62'; b = K.b; B = b.bone; X = hexc; pi = np.pi; rr = np.random.default_rng(55)
# ------------------------------------------------------------------ colours
K.pal('jaw', ['#3a0a34', '#8a1242', '#e0344a', '#ff9444', '#ffeeb0'], glow=(0., .30), rough=.45); K.pal('thorn', ['#341050', '#762a8e', '#d45aa8', '#ffdcc8'], rough=.45); K.pal('tooth', ['#8a1242', '#ff8a4a', '#fff2c4'], rough=.45)
K.pal('bark', ['#2a0f48', '#7a3a9a'], rough=.6); K.pal('feeler', ['#4a1054', '#b82a5e', '#ffa04a'], rough=.5); K.pal('claw', ['#4a1054', '#ffb45a'], rough=.45); K.pal('hair', ['#ff9a4a', '#ffe6a8'], rough=.7)
K.pal('banner', ['#1f8a6a', '#3fd08a', '#b8ff9a'], rough=.55); K.pal('leafg', ['#128a5e', '#4fd070', '#d4ff8a'], rib='#f4ffd0', rough=.6); K.pal('vine', ['#3a1450', '#8a2e78', '#d8648a'], rough=.65); K.pal('stem', ['#a8ffd0', '#7af0b0', '#e8ffd8'], glow=.45, rough=.5)
K.pal('fung', ['#8a5ab8', '#cfa8ea', '#f6e8ff'], rough=.8); K.pal('cap', ['#f4fff0', '#a8ffd4', '#4fd0b0'], glow=.40, rough=.6); K.pal('mini', ['#c8303a', '#ff8a3a', '#ffd890'], rough=.5); K.pal('seed', ['#c8ffe0', '#ffffff'], glow=1., rough=.5); K.pal('disc', ['#d8ff9a', '#5fe08a'], rough=.5)
KIND = dict(disc='disc', bark='bark', banner='banner', leafg='leaf', jaw='horn', thorn='horn', fung='fung', cap='cap')
# ------------------------------------------------------------------ body: heart head held high, slim armoured back, two knots, round abdomen
K.S, K.L, K.H = .80, .4, .62; H = K.H; K.hc = V(0, 1.10, .60); K.nz = .3; K.nos = []; K.tc = V(0, .88, .14); K.nk = [K.hc]; K.nb = K.tc
B('root', None, [0, 0, 0]); B('chest', 'root', [0, .84, .02]); B('head', 'chest', [0, 1.02, .38]); B('jaw', 'head', K.hc + V(0, -.16, .10)); B('tail0', 'chest', [0, .80, -.20]); B('tail1', 'tail0', [0, .81, -.44])
K.tail = [V(0, .80, -.30), V(0, .95, -.90)]
b.ell('chest', [0, .93, .20], [.165, .165, .185], .06, rot(-14)); b.ell('chest', [0, .885, .02], [.130, .135, .165], .06); b.ell('chest', [0, .84, -.12], [.108, .118, .120], .05); b.cap('chest', [0, .96, .30], [0, 1.03, .44], .092, .080, .05)
b.ell('tail0', [0, .835, -.275], [.076, .098, .058], .022); b.ell('tail0', [0, .820, -.385], [.092, .104, .062], .018); b.cap('tail0', [0, .80, -.20], [0, .84, -.50], .045, .055, .03)
GC, GR = V(0, .985, -.915), V(.425, .415, .455); b.ell('tail1', GC, GR, .03, rot(10)); b.ell('tail1', GC + V(0, -.10, -.34), [.24, .22, .24], .12); b.ell('tail1', GC + V(0, -.19, -.56), [.060, .058, .110], .06, rot(-20)); inG = lambda P, k=1.18: np.linalg.norm((P - GC) / GR, axis=-1) < k
h, c, e = K.h, K._c, K._e; U = 1 / H; q_ = lambda x, y, z: (x * U, y * U, z * U)
e('head', q_(.150, .115, -.045), q_(.185, .195, .185), .05); e('head', q_(0, .0, .0), q_(.245, .215, .200), .06); e('head', q_(.150, -.065, .010), q_(.165, .175, .170), .05); e('head', q_(0, -.175, .080), q_(.185, .095, .130), .05)
b.cut('head', h(*q_(0, .330, -.02)), V(.050, .150, .30), .07); e('head', q_(.150, -.200, .105), q_(.072, .060, .075), .03); e('head', q_(0, -.205, .165), q_(.100, .050, .060), .03)
b.cut('head', h(*q_(.200, .025, .205)), V(.098, .072, .052), .035, rot(0, 32)); b.ell('head', h(*q_(.194, .020, .098)), V(.092, .084, .070), .015)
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
EY_ = [(-.98, -.04), (-.62, .46), (.0, .72), (.62, .72), (1.00, .28), (.92, -.26), (.50, -.62), (-.10, -.72), (-.66, -.54), (-.91, -.30)]
K.decal(q_(.196, .020, .170), (.50, .02, .86), .096 * U, EY_, 5, .010, dict(top='#0c8068', low='#d8ff8a', pupil='#14081e', lash='#2a0830', slit=.36, tall=.42, iris=(.02, -.10, 1.02), edge=.030, glow=.12))
def soft_eye(x, y, shape, base=hero.eye_paint, **k):
    """One iris from rim to rim, laid out in small cells like the eye of an insect: gold round the pupil, leaf green, deep green at the edge. No corner, no white; the dark rim is a thin broken line."""
    c, e = base(x, y, shape, **dict(k, spark=0., pupil=k['low'], slit=.01)); ins = smooth(.0, -.06, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape)); ix, iy, ir = k['iris']; u, v = (x - ix) / ir, (y - iy) / ir; r = np.hypot(u, v); CN = k.get('cells', 15)
    G = np.stack([u, v], -1) * (np.arcsin(np.minimum(r / 1.28, .98)) / np.maximum(r, 1e-4))[..., None] * CN; sz = np.array([1., 3 ** .5]); g1, g2 = np.mod(G, sz) - sz / 2, np.mod(G - sz / 2, sz) - sz / 2; g = np.where(((g1 ** 2).sum(-1) < (g2 ** 2).sum(-1))[..., None], g1, g2); ce = (G - g) / CN; ln = np.linalg.norm(ce, axis=-1); cu = ce * (1.28 * np.sin(np.minimum(ln, 1.5)) / np.maximum(ln, 1e-4))[..., None]   # hexagons on a ball, and the middle of each one
    wall = smooth(.36, .50, np.maximum(np.abs(g[..., 0]), np.abs(g[..., 0]) * .5 + np.abs(g[..., 1]) * 3 ** .5 / 2)); tone = noise3(np.c_[ce.reshape(-1, 2) * CN * 1.37, np.full(r.size, 3.)], 1., 1).reshape(r.shape) - .5; m = .45 * np.stack([u, v], -1) + .55 * cu; rm = np.hypot(m[..., 0], m[..., 1])
    I = np.stack([np.interp(rm + .22 * tone, [.36, .50, .66, .84, 1.08], [X(z)[i] for z in ('#ffc83c', '#e8f060', '#5fd668', '#12946a', '#0a4a50')]) for i in range(3)], -1); I = I * (1 + .35 * smooth(.2, -.8, v) - .28 * smooth(.0, .8, v))[..., None]; I = mix(I, I * .42, wall * .70); I = I + (.20 * smooth(.30, .04, np.hypot(g[..., 0] + .12, g[..., 1] - .16)) * smooth(1.05, .8, r))[..., None] * mix(I, V(1, 1, .9), .4)
    pu = smooth(1.10, .92, np.hypot(m[..., 0] / k['slit'], m[..., 1] / k['tall'])); I = mix(I, X(k['pupil']), pu); an = np.arctan2(v, u); gap = smooth(.46, .58, noise3(np.c_[np.cos(an).ravel() * 2.4, np.sin(an).ravel() * 2.4, np.full(r.size, 9.)], 1., 2).reshape(r.shape)); rgb = mix(mix(c[..., :3], I * .55, gap * .85), I, ins)
    from eyes import alive
    return alive(np.dstack([rgb, c[..., 3:]]), e * 0 + I * (ins * (1 - pu) * .30 * smooth(1.1, .7, r))[..., None], x, y, iris=(ix, iy, ir), pupil=(k['slit'], k['tall']), calm=1., edge=k['edge'], glint=.85)
hero.eye_paint = soft_eye; eyes0 = K._eyes
def eyes(*a, **k):   # the eye lies on the skin all the way round, the brow never cuts into it
    from scipy.ndimage import gaussian_filter
    o = eyes0(*a, **k); e_ = K.dec[0]; v = np.array(o['v'], float); nx, ny = 49, 37; n = nx * ny; p = v[:n]; xy = np.c_[(p - e_['o']) @ e_['u'], (p - e_['o']) @ e_['v']] / e_['z']; dep = (K.drop(K.b.arrays(), p, e_['d']) - p) @ e_['d'] + .0030
    top_ = np.interp(xy[:, 0], e_['shape'][:5, 0], e_['shape'][:5, 1]); w = 1. * (poly(xy[:, 0], xy[:, 1], e_['shape']) < .18); up = np.clip(dep, 0, .03) * w; up = np.maximum(up, gaussian_filter(up.reshape(ny, nx), 1.4).ravel())
    v[:n] += e_['d'] * up[:, None]; v[n:2 * n] += e_['d'] * V(-1, 1, 1) * up[:, None]; f = np.asarray(o['f']); far = np.tile(poly(xy[:, 0], xy[:, 1], e_['shape']), 2) > .16; return dict(o, v=v, f=f[~far[f].all(1)], rough=.85)   # nothing of the clear border is kept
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
K.pair('ana', 'head', h(*q_(.056, -.060, .195))); F0 = K.hit(h(*q_(.056, -.070, .05)), V(0, 0, 1), .5)[0]; F1 = V(.290, 1.600, .580); K.pair('anb', 'ana', F1); egg(F0, V(.030, .030, .022), 'feeler', 'anaR', True, (0, 0, 1), 7, 10)
tube([F0 - V(0, 0, .01), F0 + V(.006, .150, .064), lerp(F0, F1, .62) + V(-.045, .050, .062), F1], [.013, .0125, .014, .0185], 'feeler', 'anaR', 20, 8, True)
FL = catmull([F1, F1 + V(.085, .055, .085), F1 + V(.165, .040, .200), F1 + V(.205, -.035, .325)], 80); FR = .0125 * (1 + .18 * np.abs(np.sin(np.linspace(0, 11 * pi, 80)))) * np.interp(np.linspace(0, 1, 80), [0, .6, .9, 1], [1., 1.05, 1.5, .5]); tube(FL, FR, 'feeler', 'anbR', 0, 8, True)
# ------------------------------------------------------------------ the banner: one perfect leaf in a saddle of vine
TI = np.radians(14); BO, BU, BN, BL, BW = V(0, 1.50, -.16), V(0, np.cos(TI), -np.sin(TI)), V(0, np.sin(TI), np.cos(TI)), 1.24, .53; B('veil0', 'chest', BO)
wid = lambda t: BW * np.interp(t, [0, .05, .14, .28, .42, .60, .76, .88, .96, 1.], [.0, .42, .78, .97, 1., .90, .66, .36, .10, .0]); CUTS = [(.515, .56, .180), (.430, .77, .130), (-.515, .38, .150), (.545, .335, .100), (-.440, .72, .105)]
gx, gy = np.meshgrid(np.linspace(-.64, .64, 520), np.linspace(-.03, 1.03, 640)); sd = np.abs(gx) - wid(gy) * (1 + .040 * (2 * np.abs((gy * 17 - np.abs(gx) * 8) % 1 - .5) - .5)); sd = np.maximum(sd, np.maximum(-gy, gy - 1) * 9)
for cx, ct, r in CUTS: sd = np.maximum(sd, r - np.hypot(gx - cx, (gy - ct) * BL))
ct_ = max(find_contours(-sd, 0.), key=len); out = np.c_[np.interp(ct_[:, 1], [0, 519], [-.64, .64]), np.interp(ct_[:, 0], [0, 639], [-.03, 1.03]) * BL]; st_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(out, axis=0), axis=1))]; out = np.stack([np.interp(np.linspace(0, st_[-1], 260)[:-1], st_, out[:, k]) for k in (0, 1)], 1)
gi = np.stack(np.meshgrid(np.arange(-.60, .601, .050), np.arange(.02, BL, .050)), -1).reshape(-1, 2); gi[:, 0] += .02 * (np.round(gi[:, 1] / .05).astype(int) % 2) * np.sign(gi[:, 0]); di = np.interp(0, [0], [0]) + poly(gi[:, 0], gi[:, 1], out); Q2 = np.vstack([out, gi[di < -.018], np.c_[np.zeros(24), np.linspace(.01, BL * .985, 24)]]); tr = Delaunay(Q2).simplices; cc = Q2[tr].mean(1); tr = tr[poly(cc[:, 0], cc[:, 1], out) < 0]
def sail(x, y): t = y / BL; return BO + V(1, 0, 0) * x[:, None] + BU * y[:, None] + BN * (.17 * (np.abs(x) / BW) ** 1.8 * (1 - .4 * t) - .12 * t ** 2.2 + .016 * np.sin(8 * t + 5 * x) - .010 * np.cos(np.abs(x) * 0 + (t - .42 * np.abs(x)) * 2 * pi * 9) * np.minimum(1, np.abs(x) * 9))[:, None]
v = sail(Q2[:, 0], Q2[:, 1]); z = v[tr[0]]; tr = tr if np.cross(z[1] - z[0], z[2] - z[0]) @ BN > 0 else tr[:, ::-1]; flip = np.cross(v[tr[:, 1]] - v[tr[:, 0]], v[tr[:, 2]] - v[tr[:, 0]]) @ BN < 0; tr[flip] = tr[flip][:, ::-1]; mesh(np.vstack([v, v - BN * .006]), np.vstack([tr, tr[:, ::-1] + len(v)]), np.tile(np.clip(Q2[:, 1] / BL, 0, 1), 2), np.tile(np.abs(Q2[:, 0]) / BW, 2), 'banner', 'veil0', False)
MR = np.array([sail(np.zeros(1), np.array([y]))[0] for y in np.linspace(.0, BL * .93, 14)]); SD = V(0, .985, -.02)
tube(MR, [.021, .017, .013, .009, .004], 'stem', 'veil0', 24, 7, False)
a_ = np.linspace(0, 1, 26); CU = np.array([BO - BU * .16 * q + (V(0, -np.sin(5.6 * q), np.cos(5.6 * q)) * .055 * (1 - .75 * q) + V(0, .02, -.05)) * smooth(.25, .6, q) for q in a_]); tube(CU, [.021, .017, .013, .010, .007, .005], 'stem', 'veil0', 0, 7, False)   # the cut stalk curls up, it needs no ground
for i in range(17): q = (i + .5) / 17; f = i * 2.4; r = .035 + .11 * q; pz = BO + V(np.sin(f) * r, -.06 - .40 * q, np.cos(f) * r * .9); egg(pz, V(.7, 1.5, .7) * np.interp(q, [0, 1], [.013, .007]) * rr.uniform(.7, 1.4), 'seed', 'veil0', False, (0, 1, 0), 5, 7)   # its light falls down as seed
for u, z, l in ((0, -.06, .17), (-16, .02, .13), (17, .03, .14), (-20, -.12, .11), (21, -.11, .12), (4, .10, .12)):   # and sprouts on his back
    p_, n_ = back(u, z); d_ = unit(n_ + V(np.sin(u), .2, np.cos(u * 3)) * .25); tube([p_, p_ + d_ * l * .5, p_ + unit(d_ + V(.1, 0, .1)) * l], [.009, .007, .004], 'stem', 'chest', 6, 5, False); blade([(p_ + d_ * l * .92, unit(np.cross(d_, V(np.cos(u), 0, 1.))) * sg + d_ * .7, d_, l * .62, l * .17) for sg in (-1, 1)], 'leafg', 'chest', 6)
# ------------------------------------------------------------------ three small sisters ride along and keep watch
def rider(x, y, d2, s):
    o = sail(np.array([x]), np.array([y]))[0]; n = BN; d = unit(V(1, 0, 0) * d2[0] + BU * d2[1]); q = np.cross(n, d); w = lambda a, b_, c_: o + (d * a + q * b_ + n * (c_ + .20)) * s
    egg(w(.42, 0, .10), V(.19, .21, .17) * s, 'mini', 'veil0', False, d, 7, 9); egg(w(.05, 0, .06), V(.11, .24, .11) * s, 'mini', 'veil0', False, d, 6, 8); egg(w(-.44, 0, .08), V(.20, .27, .19) * s, 'mini', 'veil0', False, d, 7, 9)
    for sg in (-1, 1):
        for a, f_ in ((.16, .30), (.05, .0), (-.06, -.32)): tube([w(a, sg * .05, .04), w(a + f_ * .5, sg * .30, .22), w(a + f_, sg * .46, -.18)], [.035 * s, .030 * s, .015 * s], 'mini', 'veil0', 6, 4, False)
        tube([w(.54, sg * .08, .18), w(.72, sg * .24, .34), w(.96, sg * .20, .30)], [.022 * s, .022 * s, .026 * s], 'mini', 'veil0', 6, 4, False)
for a in ((-.20, .92, (.5, 1.), .125), (.18, .36, (-1., .45), .115), (-.30, .62, (.9, .7), .105)): rider(*a)
# ------------------------------------------------------------------ the garden on its back
def gas(a, f_): return K.hit(GC, V(np.sin(a) * np.cos(f_), np.cos(a) * np.cos(f_), np.sin(f_)), .7)
for i in range(26): a, f_ = rr.normal(0, .20), rr.normal(.10, .30); p, n = gas(a, f_); r = rr.uniform(.036, .062) * (1 - .5 * min(1, np.hypot(a / .8, (f_ - .12) / .8))); egg(p + n * r * .15, V(r, r * .8, r), 'fung', 'tail1', False, n, 6, 9, None, .35)
for a, f_, s_ in ((.02, .20, 1.75), (-.22, .02, 1.25), (.24, .06, 1.40), (.06, -.22, 1.15), (-.13, .46, 1.05), (.20, .44, .85), (-.25, .30, .80), (-.05, -.04, .95), (.16, -.42, .80)):
    p, n = gas(a, f_); u_ = unit(n + V(rr.uniform(-.25, .25), .5, rr.uniform(-.2, .2))); l = .105 * s_; t_ = p + u_ * l; tube([p, lerp(p, t_, .55) + V(.006, 0, .004), t_], [.017 * s_, .012 * s_, .013 * s_], 'fung', 'tail1', 7, 7, False); egg(t_ + u_ * .004, V(.046, .036, .046) * s_, 'cap', 'tail1', False, u_, 9, 13, [.55, .98, 1., .93, .74, .45])
blade([(gas(a, f_)[0], (np.sin(a) * 1.6, .25, f_ - .1), gas(a, f_)[1], .12 * s_, .034 * s_) for a, f_, s_ in ((.40, .22, 1.2), (-.40, .10, 1.2), (.38, -.22, 1.1), (-.34, .50, 1.), (.30, .66, 1.), (-.30, -.40, 1.1))], 'leafg', 'tail1', 7, .3, .5)
# ------------------------------------------------------------------ the lantern: ribs of vine hold the amber, from the waist to the tip
for a, w_ in ((28, .0), (-28, 1.), (152, 2.), (-152, 3.), (180, 4.)):
    f_ = np.radians(np.linspace(66, -74, 15)); P = []
    for q in f_: a_ = np.radians(a) + .10 * np.sin(q * 3 + w_); p, n = gas(a_, q); P.append(p + n * .010)
    tube(P + [GC + V(0, -.20, -.60)], [.014, .020, .023, .023, .020, .014, .008], 'vine', 'tail1', 40, 7, False, .06)
    for i in (3, 6, 9, 12): p, n = gas(np.radians(a) + .10 * np.sin(f_[i] * 3 + w_), f_[i]); thorn(p + n * .018, n * 1. + V(0, 0, -.4), V(0, 0, -1.), .060, .015, 'tail1', False, 'thorn', 6, 6)
    for i, sg in ((4, 1), (8, -1), (11, 1)): p, n = gas(np.radians(a) + .10 * np.sin(f_[i] * 3 + w_), f_[i]); sd_ = unit(np.cross(n, V(0, 0, 1.))) * sg; blade([(p + n * .02, sd_ + n * .5 + V(0, 0, -.5), n, .125, .034)], 'leafg', 'tail1', 6)
# ------------------------------------------------------------------ round blades of leaf with a rim like a saw; they circle him in the game
def saw(o, nrm, r, bone, spin=0., teeth=15):
    nrm = unit(V(*nrm)); u = unit(np.cross(nrm, V(.2, 1, .1))); w_ = np.cross(nrm, u); m = teeth * 2; a = np.arange(m + 1) / m * 2 * pi + spin; ro_ = np.where(np.arange(m + 1) % 2 == 0, 1.13, .90); O = np.cos(a)[:, None] * u + np.sin(a)[:, None] * w_; rows = [o + O * r * k + nrm * r * z for k, z in ((.04, .13), (.42, .11), (.78, .045))] + [o + O * r * (.92 * ro_)[:, None]]; g = np.vstack(rows); F = np.array([q for i in range(3) for j in range(m) for q in ([i * (m + 1) + j, i * (m + 1) + j + 1, (i + 1) * (m + 1) + j], [i * (m + 1) + j + 1, (i + 1) * (m + 1) + j + 1, (i + 1) * (m + 1) + j])]); z = g[F[m * 2]]; F = F if np.cross(z[1] - z[0], z[2] - z[0]) @ nrm > 0 else F[:, ::-1]; n_ = len(g); t = np.repeat([.04, .42, .78, 1.], m + 1); mesh(np.vstack([g, g - nrm * .006]), np.vstack([F, F[:, ::-1] + n_]), np.tile(t, 2), np.tile(np.arange(m + 1) / m, 8), 'disc', bone, False)
OC = V(0, 1.42, -.20)
for i, (y, r, nn) in enumerate(((2.02, .150, (.15, .75, .65)), (1.34, .185, (.55, .55, .62)), (1.02, .130, (.2, .9, .4)), (1.96, .165, (.35, .65, .60)), (1.50, .125, (-.3, .8, .5)), (1.18, .170, (-.25, .62, .72)))):
    f = np.radians((80, -40, -84, -130, 176, 128)[i]); o = V(np.sin(f) * 1.16, y, OC[2] + np.cos(f) * 1.16); B(f'orb{i}', 'chest', V(np.sin(f) * 1.16, OC[1], OC[2] + np.cos(f) * 1.16)); saw(o, nn, r, f'orb{i}', i * .7); back_ = V(np.cos(f), 0, -np.sin(f))
    for k in range(4): q = o + back_ * r * (1.35 + .62 * k) + rr.normal(size=3) * r * .20; blade([(q, back_ + rr.normal(size=3) * .5, rr.normal(size=3) + V(0, .8, .5), r * np.interp(k, [0, 3], [.62, .30]), r * np.interp(k, [0, 3], [.19, .09]))], 'leafg', f'orb{i}', 6)
# ------------------------------------------------------------------ fine golden bristles
def bristle(p, n, d, l, bone, mir=True): dd = unit(unit(V(*d)) * .75 + n * .65); a = unit(np.cross(dd, n + 1e-3)); q = np.cross(dd, a); r = .0022; v = np.array([p - n * .002 + a * r, p - n * .002 - a * r * .5 + q * r * .87, p - n * .002 - a * r * .5 - q * r * .87, p + dd * l]); F = np.array([[0, 1, 3], [1, 2, 3], [2, 0, 3]]); z = v[F[0]]; F = F if np.cross(z[1] - z[0], z[2] - z[0]) @ (z.mean(0) - v[:3].mean(0)) > 0 else F[:, ::-1]; BR.setdefault((bone, mir), []).append((v, F))
BR = {}
for i, P in enumerate(LEG):
    for j, m in ((0, 14), (1, 18), (2, 8)):
        for k in range(m): t = (k + rr.uniform(.1, .9)) / m; a, c_ = P[j], P[j + 1]; T = unit(c_ - a); u_ = unit(np.cross(T, V(0, 0, 1.))); w_ = np.cross(T, u_); q = rr.uniform(0, 6.28); p, n = K.hit(lerp(a, c_, t), u_ * np.cos(q) + w_ * np.sin(q), .12); bristle(p, n, T, rr.uniform(.018, .032), f'l{i}' + 'abc'[j] + 'R')
for k in range(0):
    a, f_ = rr.uniform(.25, 2.4), rr.uniform(-1.2, .9); p, n = gas(a, f_); bristle(p, n, V(0, -.2, -1), rr.uniform(.020, .036), 'tail1')
for k in range(46): a, q = rr.uniform(-.3, .9), rr.uniform(-1.25, .1); p, n = K.hit(h(*q_(0, -.03, .0)), V(np.cos(a) * np.cos(q), np.sin(q), np.sin(a) * np.cos(q)), .6); bristle(p, n, V(0, -1, .3), rr.uniform(.014, .026), 'head')
for (bone, mir), L in BR.items(): o = np.cumsum([0] + [4] * len(L)); mesh(np.vstack([q[0] for q in L]), np.vstack([q[1] + a for q, a in zip(L, o)]), np.tile([0, 0, 0, 1.], len(L)), np.zeros(4 * len(L)), 'hair', bone, mir)
# ------------------------------------------------------------------ paint
hq = lambda q: np.c_[np.abs(q[:, 0]), q[:, 1:]] * H
def m_face(A, N, q, P): a = hq(q); d = np.linalg.norm((a - V(0, -.09, .16)) / V(.24, .16, .16), axis=1); return smooth(1.15, .55, d) * .60, '#e8446a', 0.
def m_clyp(A, N, q, P): a = hq(q); d = np.linalg.norm((a - V(0, -.190, .19)) / V(.112, .085, .10), axis=1); r = .5 + .5 * np.cos(a[:, 0] * 2 * pi / .032); return smooth(1.12, .80, d) * .82, mix(mix(X('#86164c'), X('#a42852'), smooth(.0, 1.1, N[:, 1] + .5) * (.45 + .55 * r)), X('#4a0c3c'), smooth(-.140, -.235, a[:, 1]) * .80), 0.   # the shield over the jaws: fine ridges, no lip
def m_eye(A, N, q, P): e_ = K.dec[0]; return smooth(1.40, 1.02, np.linalg.norm((A - e_['o']) / (e_['z'] * V(1.05, .85, 1.3)), axis=1)) * .30, '#5e0f40', 0.
def m_groove(A, N, q, P): a = hq(q); return smooth(.006, .0015, a[:, 0]) * (a[:, 1] > -.16) * (a[:, 2] > .02) * .7, '#3a0a3c', 0.
def gz(P): return np.arctan2((P - GC)[:, 2], np.linalg.norm((P - GC)[:, :2], axis=1))   # along the abdomen
def rG(P): r = (P - GC) / GR; return r / np.maximum(1e-6, np.linalg.norm(r, axis=1))[:, None]
def m_amber(A, N, q, P):   # garnet above, clear amber below, slow clouds in it as in old resin
    r = rG(P); g = noise3(P * V(1, 1.6, 1), 3.6, 3); u = np.clip(.52 + .46 * r[:, 1] + .55 * (g - .5) - .10 * np.abs(r[:, 0]), 0, 1); c = ramp(['#fff0a8', '#ffc040', '#ff8426', '#d83440', '#7a1658', '#3a0f58'], u); return inG(P) * (P[:, 2] < -.47) * 1., c, .42 * smooth(.62, .05, u)
PANE = unit(V(1., -.04, .04))
def m_pane(A, N, q, P): return smooth(np.cos(np.radians(50)), np.cos(np.radians(47)), rG(A) @ PANE) * inG(P) * (P[:, 2] < -.47), '#4a1238', 0.
def m_rim(A, N, q, P): d = np.degrees(np.arccos(np.clip(rG(A) @ PANE, -1, 1))); return smooth(2.6, 1.0, np.abs(d - 51.5)) * inG(P) * (P[:, 2] < -.47), '#ffd46a', .7
def m_joint(A, N, q, P): o = np.zeros(len(A)); [np.maximum(o, smooth(.062, .034, np.linalg.norm(A - p, axis=1)), out=o) for L in LEG for p in L[1:3]]; return o * .85, '#ffae3c', .22
K.coat('#b81e4c', '#7e164c', '#3c1050', 'bare', .05, 1., tone=.30, gap=.3, nose=None, bellyw=.45, legs='#7a1a5a', marks=[m_face, m_clyp, m_groove, m_joint, m_eye, m_amber, m_pane, m_rim], rough=.40)
skin0, pal0 = K._skin, K._pal
def skin(P, N):
    c_, hm, ro, em = skin0(P, N); on = inG(P) * (P[:, 2] < -.47)
    d = noise3(P, 95., 2); pit = smooth(.66, .78, d); hm = hm - .0007 * pit * (1 - on) + .0010 * (noise3(P, 30., 3) - .5); c_ = c_ * (1 - .16 * pit * (1 - on))[:, None] * (.86 + .28 * noise3(P, 7., 3))[:, None]; return c_, hm, ro + .10 * (noise3(P, 20., 2) - .5), em
def pal(p, t, x, P, N, wob=0.):
    c_, hm, ro, em = pal0(p, t, x, P, N, wob); kind = KIND.get(next(k for k, v in K.pals.items() if v is p)); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]
    if kind == 'bark':  # ridges that run with the plate, deep cracks, moss in the old ones
        Q = P * V(17, 6, 6.5); g = noise3(Q + 1.6 * (noise3(P, 5., 2) - .5)[:, None], 1., 4); w = np.abs(noise3(Q * .8 + 7, 1., 3) - .5); cr = smooth(.055, .008, w); c_ = mix(X('#33115a'), X('#8a46b4'), smooth(.28, .72, g)); c_ = mix(c_, X('#c43a7a'), smooth(.45, .7, noise3(P, 6., 2)) * .45); c_ = c_ * (1 - .62 * cr)[:, None]; e_ = smooth(.22, .12, t); c_ = mix(c_, X('#8affc8'), e_ * .85); em = em + X('#4affb0') * (e_ * .55 + cr * .18 * smooth(.5, .1, t))[:, None]; hm = hm + .0050 * (g - .5) - .0060 * cr; ro = ro * 0 + .55
    elif kind == 'banner':
        Lq = P - BO; xx, yy = Lq[:, 0], Lq @ BU; ax, tl = np.abs(xx), yy / BL; mid = smooth(.013, .004, ax * (1 + .8 * tl)); vq = (tl - .42 * ax - .30 * ax * ax) * 9.; sv = smooth(.085, .020, np.abs((vq % 1) - .5) * (1. + .0 * ax)) * smooth(-.02, .05, tl); _, _, ne = cracks(np.c_[xx, yy, 0 * xx], .034, 5, .6); net = smooth(.12, .02, ne)
        blk = np.floor(vq + .5); tone_ = noise3(np.c_[blk * 1.7, np.sign(xx) * 3., 0 * xx], 1., 2); c_ = mix(X('#0f6a5c'), X('#3fd07a'), np.clip(.15 + .62 * smooth(.0, .40, ax) + .5 * (tone_ - .5) + .25 * (noise3(P, 6., 3) - .5), 0, 1)); c_ = mix(c_, X('#7af0a0'), net * .30); c_ = mix(c_, X('#e4ffc8'), np.clip(mid + sv * .75, 0, 1)); c_ = c_ * (1 - .16 * smooth(.20, .06, np.abs((vq % 1) - .5)) * (1 - sv))[:, None]
        dc = np.full(len(P), 9.); [np.minimum(dc, np.hypot(xx - cx, yy - ct * BL) - r, out=dc) for cx, ct, r in CUTS]; c_ = mix(c_, X('#fff0a0'), smooth(.030, .014, dc) * .75); c_ = mix(c_, X('#ffb84a'), smooth(.013, .005, dc)); ed = ax - wid(np.clip(tl, 0, 1)); c_ = mix(c_, X('#ffd86a'), smooth(-.045, -.004, ed) * .8); hm = hm + .0030 * np.clip(mid + sv, 0, 1) - .0010 * net; em = X('#5affb4') * (np.clip(mid + sv * .75, 0, 1) * .60 + .10 * net)[:, None] + X('#ffc04a') * (smooth(.013, .005, dc) * .4)[:, None] + c_ * .06
    elif kind == 'leaf': v = (t * 6 - x * 1.5) % 1; ln = smooth(.18, .05, np.abs(v - .5)) * smooth(1., .7, x) * smooth(.05, .15, t); c_ = mix(c_, X(p['rib']), ln * .35 + smooth(.10, .03, x) * .6); c_ = c_ * (1 - .22 * smooth(.75, 1., x))[:, None]
    elif kind == 'horn': g = noise3(np.c_[np.cos(x * 6.28) * 1.4, np.sin(x * 6.28) * 1.4, t * 2.2], 3., 3); ln = smooth(.09, .02, np.abs(g - .5)) * smooth(1., .5, t); c_ = c_ * (.84 + .32 * g)[:, None] * (1 - .30 * ln)[:, None]; hm = hm - .0014 * ln
    elif kind == 'disc':   # cut fresh: veins from the middle, the edge still full of light
        vn = smooth(.10, .02, np.abs(((x * 10) % 1) - .5)) * smooth(1., .7, t) * smooth(.05, .2, t); g = noise3(P, 24., 3); c_ = ramp(['#f4ffc0', '#a8f07a', '#3fd07a', '#1fa878'], np.clip(t * .95 + .3 * (g - .5), 0, 1)); c_ = mix(c_, X('#f0ffd0'), vn * .75); e_ = smooth(.80, .97, t); c_ = mix(c_, X('#fff6c0'), e_ * .85); em = X('#7affc0') * (vn * .30)[:, None] + X('#ffe08a') * (e_ * .60)[:, None]; ro = ro * 0 + .5
    elif kind == 'fung': g = noise3(P, 60., 3); c_ = c_ * (.74 + .40 * smooth(.25, .75, g))[:, None]; hm = hm + .0020 * (g - .5)
    elif kind == 'cap': g = noise3(np.c_[x * 18, t * 2., 0 * t], 1., 2); c_ = c_ * (.88 + .22 * g)[:, None]; c_ = mix(c_, X('#ffffff'), smooth(.60, .72, noise3(P, 48., 2)) * smooth(.35, .7, t) * .55)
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
turn('head', eul(.02, .30, .05)); turn('tail0', eul(.05, -.05, 0)); turn('veil0', eul(-.02, .16, -.05))
S0, E0, W0, T0 = [q * V(-1, 1, 1) for q in LEG[0]]; brow = at_('head', h(*q_(-.330, .135, .150))); Wr = brow + V(-.17, -.17, .10); A = S0; l1, l2 = np.linalg.norm(E0 - S0), np.linalg.norm(W0 - E0); D = min(np.linalg.norm(Wr - A), (l1 + l2) * .995); u = unit(Wr - A); ca = (l1 * l1 + D * D - l2 * l2) / (2 * l1 * D); pl = unit(V(-1., -.35, .1) - u * np.dot(V(-1., -.35, .1), u)); El = A + u * l1 * ca + pl * l1 * np.sqrt(max(0, 1 - ca * ca)); Wr = A + u * D
turn('l0aL', short(E0 - S0, El - A)); turn('l0bL', short(G['l0bL'][:3, :3] @ (W0 - E0), Wr - El)); turn('l0cL', short(G['l0cL'][:3, :3] @ (T0 - W0), brow - Wr))
K.pose = dict(POSE, root=[0, .06, 0])
if os.environ.get('COUNT'):
    from collections import Counter
    C_ = Counter()
    for (q, g, sl), mt, bn, mi in K.parts: C_[list(K.pi)[int(np.asarray(sl)[0, 0] // 2)]] += len(g) * (2 if mi else 1)
    print(C_, sum(C_.values()), len(b.p))
from wonder import wonder
wonder(K, sky='grove', window=[m_pane], colors=['#2a0f4a', '#f08a2e', '#b8ffd0'], heart=tuple(GC), shed=[('banner', .5)], into='light', flow=[('banner', .35)], trace='blossoms', power='banner', reach=.45)
K.save(res=.0070, tris=40000, head_tex=2.6)
