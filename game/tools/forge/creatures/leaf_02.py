"""LEAF 2. TARROWMOSS, the hill that woke up.

One idea: a hill sat up one evening, yawned, and turned out to be somebody. The evening stayed up there with him.
Power: the spring in the pond on his shoulder makes everything grow, its light runs down his arms as sap into the root claws; roots shoot up before them, wind round boulders and lift them out of the ground, Branch Hook and Tripod Drop

What is magic about it (the magic is a landscape)
  the hill       no back but a real hill: living meadow, orchids, and one old oak bent by a wind that blows only up there.
  the evening    up there it is always late afternoon: low honey light from one side and long shadows, whatever the time is down here.
  the pond       lies tilted on his shoulder and does not run out: clear green water with a morning sky in it that nobody else can see. A few thin threads fall over his side and turn into moths before they reach the ground.
  the grove      one old bent oak and the young wood round it bear the evening as fruit: pods full of honey light, the seed of the next hill (his story).
  eight metres   you are as tall as his hand. So the trees on him are real trees, the lanterns are as big as your head, and his eyes are small and far up.
  root claws     his hooks are old roots. Where he sets them down the ground wakes: roots climb and carry stones as if they weighed nothing.
  the face       a plate of old driftwood, pale and worn; its grain parts round the eyes, small leaves grow in over the edge, moss has become his lids. Amber eyes that run into dark green.
What is still a giant sloth: the huge arched back on heavy haunches, long arms with three hooks, the dark sweep behind the eye (here it is moss), a broad flat face that is never in a hurry, moths in the fur.
The ring: the forgotten wreath of fern and orchid on his brow.
Colour: lime moss, teal shade, clear water, orchid pink, honey light. Light: the fruit of the oak; the claws answer it."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.spatial.transform import Rotation
import hero, kit
K = Beast('leaf_02'); GLOW = '#ffc65a'; b = K.b; B = b.bone; X = hexc; pi = np.pi; rr = np.random.default_rng(22)
MOSS = ['#06363c', '#0c5c50', '#2f8f45', '#8cc63c', '#dcee7a']; HON = X('#ffc65a')
for n in ('moss', 'hood', 'beard', 'grass', 'fern', 'crown', 'inner', 'trunk', 'root', 'sproutl', 'stone', 'cloth', 'claw'): K.pal(n, ['#2f8f45', '#8cc63c'], rough=.7)
K.pal('petal', ['#fff0f4', '#f6b2cc', '#e87aa8', '#d95c94'], rough=.55); K.pal('lip', ['#ffd24a', '#c2286c', '#e64d8c'], rough=.5); K.pal('heart', ['#ff9d1f', '#ffd24a', '#fff0a0'], glow=(.35, .8))
K.pal('water', ['#159a96', '#8fecc8'], glow=.2, rough=.10); K.pal('fall', ['#8fecd4', '#f0fffa'], glow=.3, rough=.15); K.pal('lamp', ['#ff7a3a', '#ffd76a', '#ff7a3a'], glow=.9); K.pal('string', ['#5a3a2a', '#5a3a2a']); K.pal('moth', ['#eaffc0', '#a8f0a0', '#5fd0a0'], glow=.5); K.pal('spark', ['#c8fff0', '#ffffff'], glow=.6)
K.SHAPES = dict(K.SHAPES, orchid=([0, .18, .5, .8, 1], [.16, .60, 1., .78, .06]), broad=([0, .2, .55, .82, 1], [.14, .74, 1., .80, .22]))
# ------------------------------------------------------------------ body: a hill on heavy haunches, propped on two long arms
K.S, K.L, K.H = 1.3, .6, .90; H = K.H; K.hc = V(0, 1.30, .98); NK = V(0, 1.26, .52); K.nk = [NK, K.hc]; K.nb = NK
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .52, -.52]); B('spine', 'hips', [0, .86, -.34]); B('chest', 'spine', [0, 1.18, .12]); B('neck', 'chest', NK); B('head', 'neck', K.hc + V(0, -.06, -.16)); B('jaw', 'head', K.hc + V(0, -.10, .02) * H)
TL = [V(0, .32, -.98), V(0, .19, -1.18), V(0, .11, -1.36), V(0, .10, -1.52)]; K.tail = TL; p_ = 'hips'
for i in range(3): p_ = B(f'tail{i}', p_, TL[i])
b.ell('hips', [0, .47, -.52], [.54, .43, .52], .18); b.ell('hips', [.34, .42, -.40], [.30, .39, .42], .12); b.ell('spine', [0, 1.14, -.28], [.70, .92, .74], .20, rot(14)); b.ell('chest', [0, 1.08, .24], [.50, .54, .42], .18); b.ell('chest', [.37, 1.24, .26], [.24, .32, .28], .12, rot(-10, 0, 14))
b.cap('neck', [0, 1.26, .38], K.hc + V(0, -.02, -.14), .31, .21, .12); b.chain(['tail0', 'tail1', 'tail2'], [V(0, .40, -.82)] + TL[1:], (.26, .17, .12, .07), .12)
DC, DR = V(0, 1.14, -.28), V(.70, .92, .74)
S_, E_, W_ = V(.48, 1.28, .34), V(.84, .84, .44), V(.66, .27, .88); K.pair('fa', 'chest', S_); K.pair('fb', 'fa', E_); K.pair('fc', 'fb', W_)
b.cap('faR', S_, E_, .190, .125, .08); b.ell('faR', lerp(S_, E_, .40) + V(.02, 0, .01), [.170, .25, .180], .06, align(E_ - S_)); b.cap('fbR', E_, W_, .120, .072, .06); b.ell('fbR', lerp(E_, W_, .30) + V(.01, 0, 0), [.140, .20, .140], .05, align(W_ - E_))
A_, N_, F_ = V(.36, .44, -.44), V(.70, .44, .00), V(.74, .15, -.02); K.pair('ba', 'hips', A_); K.pair('bb', 'ba', N_); K.pair('bc', 'bb', F_)
b.cap('baR', A_, N_, .25, .170, .10); b.ell('baR', lerp(A_, N_, .5) + V(.02, 0, 0), [.21, .28, .22], .07, align(N_ - A_)); b.cap('bbR', N_, F_, .150, .100, .06)
# hands of root: a knot, three thick strands, three great hooks
CL = []
def hook(p, d, up, L_, r, bone):
    d = unit(V(*d)); p = np.asarray(p, float); u = V(*up); P = [p - d * r * 1.6 - u * r * .4, p + d * L_ * .20 + u * L_ * .17, p + d * L_ * .54 + u * L_ * .20, p + d * L_ * .86 - u * L_ * .02, p + d * L_ * 1.0 - u * L_ * .40]; P[-1][1] = max(P[-1][1], .004); K.hard2(P, np.array([1., 1.05, .86, .54, .03]) * r, 'claw', bone, n=20, seg=9, flat=1., up=(1, 0, 0)); CL.append((p, d))
hd = unit(V(-.10, 0, 1.)); hs = V(hd[2], 0, -hd[0]); at = lambda o, x, y, z: V(o[0], 0, o[2]) + hs * x + hd * z + V(0, y, 0)
b.ell('fcR', at(W_, .0, .125, .045), [.125, .092, .120], .05); b.cap('fcR', W_, at(W_, 0, .14, .06), .080, .095, .05)
for x, l, r in ((-.096, .42, .046), (.004, .48, .052), (.102, .40, .046)): a, c = at(W_, x, .130, .08), at(W_, x * 1.12, .120, .200); b.cap('fcR', a, c, .064, .056, .014); b.cap('fcR', E_ * .35 + W_ * .65 + V(x * .5, 0, .02), a + V(0, .015, 0), .042, .052, .012); hook(c + hd * .02, hd + hs * x * .9, (0, 1, 0), l, r, 'fcR')
fd = unit(V(.56, 0, 1.)); hs = V(fd[2], 0, -fd[0]); hd = fd
b.cap('bcR', F_, at(F_, 0, .095, .10), .105, .095, .05); b.ell('bcR', at(F_, .0, .075, .10), [.125, .075, .20], .05, rot(0, 29)); b.ell('bcR', at(F_, 0, .07, -.08), [.10, .07, .10], .05)
for x, l, r in ((-.080, .20, .030), (.0, .235, .034), (.080, .20, .030)): a, c = at(F_, x, .080, .22), at(F_, x * 1.1, .070, .285); b.cap('bcR', a, c, .050, .043, .02); hook(c + hd * .015, hd + hs * x * .9, (0, 1, 0), l, r, 'bcR')
# ------------------------------------------------------------------ head: broad and round like a river stone, flat in front, big calm eyes
h, c, e = K.h, K._c, K._e; K.nz = .27; K.nos = []
e('head', (0, .050, -.040), (.236, .208, .220), .06); e('head', (0, -.015, .100), (.210, .160, .124), .06); e('head', (.128, -.074, .092), (.088, .090, .095), .05); c('head', (.020, .116, .196), (.186, .058, .138), .034, .036, .055); e('head', (0, .020, .205), (.034, .070, .045), .04)
e('head', (0, -.074, .235), (.100, .066, .115), .05); e('head', (0, -.078, .325), (.072, .052, .060), .035); e('head', (0, -.050, .378), (.044, .031, .022), .014); e('head', (.026, -.056, .374), (.024, .022, .022), .010); b.cut('head', h(.025, -.058, .402), V(.0095, .0078, .014) * H, .006 * H, rot(0, 14, -24))
e('jaw', (0, -.142, .175), (.090, .042, .105), .045); e('jaw', (0, -.136, .285), (.054, .026, .056), .024); MY0, MZ0, MZ1, PHT = -.106, .225, .370, -.066
def mouthy(P):   # an animal's mouth: split under the nose, down over the edge of the lip, then level along the muzzle
    a, z = np.abs(P[:, 0]) / H, (P[:, 2] - K.hc[2]) / H; return K.hc[1] + H * (MY0 - .013 * smooth(.0, .030, a) + .010 * smooth(MZ1 - .05, MZ0, z))
K.my = lambda P: K.hc[1] + H * (MY0 - .012) + 0 * P[:, 0]   # level; the painted line is short and lies in the beard
b.cut('head', h(.128, .010, .256), V(.066, .056, .040) * H, .032 * H, rot(0, 28)); b.ell('head', h(.122, .008, .164), V(.070, .064, .050) * H, .012 * H)
EY_ = [(-.90, -.10), (-.66, .32), (-.06, .54), (.56, .40), (.90, -.06), (.78, -.50), (.32, -.80), (-.28, -.82), (-.68, -.62), (-.86, -.36)]
K.decal((.124, .008, .218), (.55, -.02, .83), .067, EY_, -5, .015, dict(top='#2f5a2a', low='#ffc24a', pupil='#06140f', lash='#1b3a22', slit=.48, tall=.48, iris=(.0, -.16, .86), edge=.022, glow=.20)); LIFT = True
def old_eye(x, y, shape, base=hero.eye_paint, **k):
    """Amber that runs into the green of deep moss: one great round pupil, no white anywhere, and very much time."""
    c_, e_ = base(x, y, shape, **dict(k, spark=0., pupil=k['low'], slit=.01)); ins = smooth(.0, -.12, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape)); ix, iy, ir = k['iris']; r = np.hypot((x - ix) / ir, (y - iy) / ir); an = np.arctan2(y - iy, x - ix); q = (y - iy) / ir
    fib = .5 + .5 * np.sin(an * 41 + 2.2 * np.sin(an * 5)); u = r + .10 * (fib - .5) * smooth(.5, .7, r) + .10 * smooth(-.1, .9, q); I = np.stack([np.interp(u, [.44, .56, .70, .86, 1.02], [X(z)[i] for z in ('#ffd968', '#f8ac34', '#b4842a', '#46702c', '#103626')]) for i in range(3)], -1); I = I * (1 + .22 * (fib - .5) * smooth(.50, .62, r) * smooth(1.05, .9, r))[..., None] * (1 + .30 * smooth(.1, -.8, q) - .22 * smooth(.1, .9, q))[..., None]
    pu = smooth(1.10, .90, np.hypot((x - ix) / (k['slit'] * ir), (y - iy) / (k['tall'] * ir))); I = mix(I, X(k['pupil']), pu); rgb = mix(c_[..., :3], I, ins); from eyes import alive
    return alive(np.dstack([rgb, c_[..., 3:]]), e_ * 0 + I * (ins * (1 - pu) * .22 * smooth(1.0, .7, r))[..., None], x, y, iris=(ix, iy, ir), pupil=(k['slit'], k['tall']), calm=.75, edge=k['edge'])
# the evening eye, the fur of the face, mask, stripe, lid and mouth line further down belong to his two younger stages; they borrow them from here
def evening_eye(x, y, shape, base=hero.eye_paint, **k):
    """The evening in his eye: a pink sky that runs into honey at the horizon, under a heavy lid."""
    c_, e_ = base(x, y, shape, **dict(k, spark=0., pupil=k['low'], slit=.01)); ins = smooth(.0, -.12, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape)); ix, iy, ir = k['iris']; r = np.hypot((x - ix) / ir, (y - iy) / ir); an = np.arctan2(y - iy, x - ix); q = (y - iy) / ir
    I = np.stack([np.interp(q + .05 * np.sin(x * 14), [-1, -.45, .0, .45, 1.], [X(z)[i] for z in ('#fff0a8', '#ffd45a', '#ffa648', '#e8748c', '#9a4a8a')]) for i in range(3)], -1); I = I * (1 + .16 * np.sin(an * 34) * smooth(.50, .85, r) * smooth(1.1, .9, r))[..., None]; I = mix(I, X('#0c3a40'), smooth(.88, 1.06, r)); pu = smooth(1.12, .86, np.hypot((x - ix) / (k['slit'] * ir), (y - iy) / (k['tall'] * ir))); I = mix(I, X(k['pupil']), pu); rgb = mix(c_[..., :3], I, ins); from eyes import alive
    return alive(np.dstack([rgb, c_[..., 3:]]), e_ * 0 + I * (ins * (1 - pu) * .25 * smooth(1.1, .8, r))[..., None], x, y, iris=(ix, iy, ir), pupil=(k['slit'], k['tall']), calm=.6, edge=k['edge'])
hero.eye_paint = old_eye; eyes0 = K._eyes
def eyes(*a, **k):   # the eye lies on the skin in both corners too, only the middle of the upper lid may cover it
    from scipy.ndimage import gaussian_filter
    o = eyes0(*a, **k); e_ = K.dec[0]; v = np.array(o['v'], float); nx, ny = 49, 37; n = nx * ny; p = v[:n]; xy = np.c_[(p - e_['o']) @ e_['u'], (p - e_['o']) @ e_['v']] / e_['z']; dep = (K.drop(K.b.arrays(), p, e_['d']) - p) @ e_['d'] + .0030
    top_ = np.interp(xy[:, 0], e_['shape'][:5, 0], e_['shape'][:5, 1]); w = 1. * (poly(xy[:, 0], xy[:, 1], e_['shape']) < .18) if globals().get('LIFT') else np.maximum(smooth(.30, .60, np.abs(xy[:, 0] - .05)), smooth(.02, .14, top_ - xy[:, 1])) * (poly(xy[:, 0], xy[:, 1], e_['shape']) < .10); up = np.clip(dep, 0, .03) * w; up = np.maximum(up, gaussian_filter(up.reshape(ny, nx), 1.4).ravel())
    v[:n] += e_['d'] * up[:, None]; v[n:2 * n] += e_['d'] * V(-1, 1, 1) * up[:, None]; f = np.asarray(o['f']); far = np.tile(poly(xy[:, 0], xy[:, 1], e_['shape']), 2) > .16; return dict(o, v=v, f=f[~far[f].all(1)], rough=.85)   # nothing of the clear border is kept
K._eyes = eyes
K.freeze()
for i in range(18):   # the ground of the meadow is not flat
    z = lerp(-.84, .34, (i + .5) / 18) + rr.uniform(-.03, .03); a = (.12, .62, .34, .92)[i % 4] + rr.uniform(-.06, .06); p, n = K.hit(V(0, DC[1] - .10, z), V(np.sin(a), np.cos(a), 0), 1.2); b.ell('spine' if z < .1 else 'chest', p - n * .030, V(.150, .070, .135) * rr.uniform(.75, 1.15), .05, align(n))
K.freeze()
# ------------------------------------------------------------------ builders
def mesh(v, f, t, x, pal, bone, mir): K.parts.append(((v, f, np.c_[np.clip(t, 0, 1) * .98 + 2 * K.T(pal), x]), 8, bone, bool(mir)))
def turnout(v, F, c0): z = v[F[0]]; return F if np.cross(z[1] - z[0], z[2] - z[0]) @ (z.mean(0) - c0) > 0 else F[:, ::-1]
LP = ([0, .07, .20, .38, .58, .78, .92, 1.], [.10, .42, .80, 1., .92, .58, .24, .0])
def leafg(path, nrm, W, pal, bone, mir=False, fold=.22, sweep=.35, wave=.05, veins=6, m=14, w=7, prof=LP, thick=.003):
    """A free leaf, petal, cloth or ribbon of water along a path; nrm: where its face looks. Two faces, no rim."""
    M = catmull(path, m); t = np.linspace(0, 1, m); T = unit3(np.gradient(M, axis=0)); N = np.broadcast_to(np.asarray(nrm, float), T.shape); N = unit3(N - T * (T * N).sum(1)[:, None]); S = np.cross(T, N); s = np.linspace(-1, 1, w); wd = W * np.interp(t, *prof)[:, None]; a_ = np.abs(s)[None]; g = M[:, None] + S[:, None] * (s[None] * wd * (1 + wave * np.cos(2 * pi * veins * t)[:, None] * a_ ** 2))[..., None] + T[:, None] * (a_ ** 1.4 * wd * sweep)[..., None] + N[:, None] * (a_ * wd * fold + wave * .5 * W * np.sin(2 * pi * veins * t)[:, None] * a_ ** 2)[..., None]
    n = unit3(np.cross(np.gradient(g, axis=0), np.gradient(g, axis=1))); n[0], n[-1] = n[1], n[-2]; v = np.vstack([(g + n * thick / 2).reshape(-1, 3), (g - n * thick / 2).reshape(-1, 3)]); i, j = np.meshgrid(np.arange(m - 1), np.arange(w - 1), indexing='ij'); a = (i * w + j).ravel(); F = np.vstack([np.c_[a, a + w, a + 1], np.c_[a + 1, a + w, a + w + 1]]); k = len(a) // 2; z = v[F[k]]; F = F if np.cross(z[1] - z[0], z[2] - z[0]) @ n.reshape(-1, 3)[F[k, 0]] > 0 else F[:, ::-1]
    mesh(v, np.vstack([F, F[:, ::-1] + m * w]), np.tile(np.repeat(t, w), 2), np.tile(np.linspace(0, 1, w), 2 * m), pal, bone, mir)
def tube(pts, rad, pal, bone, n=20, seg=8, mir=False, t0=0., t1=1., gnarl=0., tw=3.):
    C = catmull(pts, n) if len(pts) != n else np.asarray(pts, float); T = unit3(np.gradient(C, axis=0)); t = np.linspace(0, 1, n); R = np.interp(t, np.linspace(0, 1, len(rad)), rad); A = [unit(np.cross(T[0], V(.13, .2, 1)))]
    for i in range(1, n): A.append(unit(A[-1] - T[i] * np.dot(A[-1], T[i])))
    A = np.array(A); D = np.cross(A, T); a = np.linspace(0, 2 * pi, seg + 1); g = 1 + gnarl * (.6 * np.sin(3 * a[None] + tw * t[:, None] * 6) + .4 * np.sin(5 * a[None] - tw * 4 * t[:, None] + 1)); v = (C[:, None] + (A[:, None] * np.cos(a)[None, :, None] + D[:, None] * np.sin(a)[None, :, None]) * (R[:, None] * g)[..., None]).reshape(-1, 3); m = seg + 1; F = np.array([q for i in range(n - 1) for j in range(seg) for q in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1])]); mesh(v, turnout(v, F, C[0]), np.repeat(lerp(t0, t1, t), m), np.tile(a / (2 * pi), n), pal, bone, mir); return C, T, R
def egg(c_, r_, pal, bone, mir=False, ax=(0, 1, 0), n=7, m=10, lump=0., sd=0.):
    a, t = np.linspace(-pi / 2, pi / 2, n), np.arange(m) / m * 2 * pi; v = np.stack([np.outer(np.cos(a), np.cos(t)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(t))], 2).reshape(-1, 3); x_ = v[:, 0].copy(); v = v * (1 + lump * (noise3(v + sd, 1.3, 2) - .5) * 2)[:, None] * r_ @ align(V(*ax)).T; F = np.array([q for i in range(n - 1) for j in range(m) for q in ([i * m + j, (i + 1) * m + j, i * m + (j + 1) % m], [i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m])]); mesh(v + c_, F, np.repeat(np.linspace(0, 1, n), m), .5 + .5 * x_, pal, bone, mir)
def flats(items, pal, bone, mir=False, thick=.0022, one=False):
    """Many small pointed leaves as one light mesh: (root, direction, normal, length, half width)."""
    vv, ff, tt, xx = [], [], [], []
    for k, (o, d, n, l, w) in enumerate(items): d = unit(d); n = unit(n - d * np.dot(n, d)); q = np.cross(d, n); pts = np.array([o, o + d * l * .40 + q * w, o + d * l * .44 + n * w * .40, o + d * l * .40 - q * w, o + d * l - n * l * .12]); vv.append(np.vstack([pts, pts - n * thick])); g = np.array([[0, 2, 1], [0, 3, 2], [1, 2, 4], [2, 3, 4]]); g2 = np.vstack([g, g[:, ::-1] + 5]); z = pts[g[0]]; g2 = g2 if np.cross(z[1] - z[0], z[2] - z[0]) @ n > 0 else g2[:, ::-1]; ff.append((g2[:4] if one else g2) + 10 * k); tt.append(np.tile([.05, .45, .40, .45, 1.], 2)); xx.append(np.tile([0, 1, .5, 1, .5], 2))
    mesh(np.vstack(vv), np.vstack(ff), np.concatenate(tt), np.concatenate(xx), pal, bone, mir)
def blades(items, pal, bone):
    """Grass as fine as it is on a hill of eight metres: one narrow triangle each, seen from both sides."""
    vv, ff, tt, xx = [], [], [], []
    for k, (o, d, n, l, w) in enumerate(items): d = unit(d); n = unit(n - d * np.dot(n, d)); q = np.cross(d, n); P3 = np.array([o - q * w, o + q * w, o + d * l]); vv.append(np.vstack([P3, P3 - n * .0006])); ff.append(np.array([[0, 1, 2], [5, 4, 3]]) + 6 * k); tt.append([.05, .05, 1.] * 2); xx.append([0., 1., .5] * 2)   # each side has its own points, or their normals cancel out
    mesh(np.vstack(vv), np.vstack(ff), np.concatenate(tt), np.concatenate(xx), pal, bone, False)
def flower(p, face, R_, bone, pal='petal'):
    n = unit(V(*face)); u = np.cross(V(.1, 1, .2), n); u = unit(u); w = np.cross(n, u); a0 = p[0] * 40; flats([(p, u * np.sin(a) + w * np.cos(a) + n * .35, n, R_, R_ * .42) for a in a0 + np.arange(5) * 1.2566], pal, bone)
def frond(p, d, n, L_, w, bone, mir=False, bend=-.45, pairs=9, pal='fern', curl=0.):
    """A fern: arched rib with two rows of pointed leaflets that grow and shrink along it."""
    d = unit(V(*d)); n = np.asarray(n, float); n = unit(n - d * np.dot(n, d)); s_ = np.cross(d, n); t = np.linspace(0, 1, 40); C = np.asarray(p, float) + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2.2)[:, None] + s_ * (curl * L_ * t ** 2)[:, None]; T = unit3(np.gradient(C, axis=0)); NN = unit3(np.cross(s_, T)); NN = NN * np.sign((NN @ n).mean()); it = []
    for i in range(pairs):
        ti = .12 + .82 * (i / (pairs - 1)) ** .92; j = int(ti * 39); l = w * np.interp(ti, [0, .28, .6, 1], [.55, 1., .74, .18])
        for sg in (-1, 1): it.append((C[j], s_ * sg + T[j] * (.45 + .5 * ti) - NN[j] * .12, NN[j], l, l * .21))
    it.append((C[36], T[36], NN[36], w * .30, w * .05)); flats(it, pal, bone, mir); tube([C[0] - d * .02, C[12], C[25], C[38]], np.array([.010, .008, .005, .001]) * (L_ / .4) ** .5, 'sproutl', bone, 9, 5, mir)
def orchid(p, face, R_, bone, mir=False, spin=0.):
    n = unit(V(*face)); u = np.cross(V(0, 1, 0), n); u = unit(u) if np.linalg.norm(u) > .1 else V(1, 0, 0); w = np.cross(n, u); p = np.asarray(p, float); dr = lambda a: u * np.sin(a + spin) + w * np.cos(a + spin)
    for a in (0., 2.25, -2.25): K.leaf(p, dr(a) + n * .10, n, R_, R_ * .25, 'petal', bone, 'orchid', -.10, 0., .15, mir, thick=.003, m=5)
    for a in (1.18, -1.18): K.leaf(p + n * .06 * R_, dr(a) + n * .16, n, R_ * 1.02, R_ * .46, 'petal', bone, 'broad', .06, 0., .12, mir, thick=.003, m=6)
    K.leaf(p + n * .10 * R_, dr(pi) + n * .55, n - dr(pi) * .4, R_ * .55, R_ * .24, 'lip', bone, 'broad', -.35, 0., -.3, mir, thick=.003, m=6); egg(p + n * R_ * .16, V(1, .9, 1) * R_ * .13, 'heart', bone, mir, n, 5, 7)
def settle(C, off, pull=.05):
    C = np.array(C, float); e_ = .004
    for _ in range(4): d = field(K.base, C); g = np.stack([field(K.base, C + V(*(np.eye(3)[i] * e_))) - d for i in range(3)], 1); g = unit3(g); C = C + g * np.where(d < off, off - d, np.where(d > off + pull, off + pull - d, 0))[:, None] * .8
    return C, g
def lay(P, off, n=11, up=.012, pull=.03):
    """A smooth curve laid on the body; the tip lifts off."""
    P = np.vstack([P[:1], catmull(P[1:], 8)]); C, g = settle(P[1:], off, pull); C[1:-1] = .5 * C[1:-1] + .25 * (C[:-2] + C[2:]); C[0] = lerp(C[0], P[1], .5); C[1:-1] = .5 * C[1:-1] + .25 * (C[:-2] + C[2:]); C[-1] += g[-1] * up * 2.2; C[-2] += g[-2] * up * .5; C[:, 0] = np.maximum(C[:, 0], .003); C[:, 1] = np.maximum(C[:, 1], .02); return catmull(np.vstack([P[:1], C]), n), np.vstack([g[:1], g])
RB = ([0, .12, .32, .56, .78, .92, 1], [.30, .84, 1., .84, .52, .20, .01])   # a cushion of moss that hangs: full to the end, then a soft tip
def lock(P, nrm, W, pal, bone, mir=True, flat=.28, n=9, seg=7, prof=RB):
    C = catmull(P, n); T = unit3(np.gradient(C, axis=0)); N = np.broadcast_to(np.asarray(nrm, float), T.shape) if np.ndim(nrm) == 1 else np.stack([np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(nrm)), nrm[:, i]) for i in range(3)], 1); N = unit3(N - T * (T * N).sum(1)[:, None]); S = np.cross(T, N); t = np.linspace(0, 1, n); R = W * np.interp(t, *prof); a = np.arange(seg) / seg * 2 * pi; ca, sa = np.cos(a), np.sin(a); v = (C[:, None] + S[:, None] * (ca[None] * R[:, None])[..., None] + N[:, None] * (np.sign(sa) * np.abs(sa) ** 1.2 * R[:, None] * flat * np.where(sa > 0, 1.25, .5))[..., None]).reshape(-1, 3); F = np.array([q for i in range(n - 1) for j in range(seg) for q in ([i * seg + j, (i + 1) * seg + j, i * seg + (j + 1) % seg], [i * seg + (j + 1) % seg, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg])]); mesh(v, turnout(v, F, C[0]), np.repeat(t, seg), np.tile(.5 + .5 * ca * .98, n), pal, bone, mir)
# ------------------------------------------------------------------ where the water lies and runs (the moss leaves it free)
def ground(x, z): return K.hit(V(x, .85, z), V(x * .55, 1., (z + .28) * .35), 1.7)
SUN = unit(V(.80, .34, -.10)); VR = V(.866, 0, -.5); LA = -.62   # the low sun; to the right in the picture; where the pond runs over
PC, PN = ground(.40, .20); PN = unit(PN * .5 + V(.46, .42, .66)); PC = PC + PN * .050; PU = unit(np.cross(V(0, 1, 0), PN)); PW = np.cross(PN, PU); pe = lambda a, r=1., z=0.: PC + (PU * np.cos(a) * .215 + PW * np.sin(a) * .170) * r * (1 + .07 * np.sin(2 * a + 1) + .05 * np.sin(3 * a)) + PN * z
q0 = pe(LA, 1.02, .006); q1 = pe(LA, 1.22, -.005); side = [K.hit(V(0, y, -.08), V(1, 0, -.06), 1.2) for y in (1.36, 1.18, 1.0)]; WF = [pe(LA, .80, .004), q0, q1] + [p + n * .085 for p, n in side]; WF += [WF[-1] + V(.030, -.22, 0), WF[-1] + V(.045, -.44, .01), WF[-1] + V(.05, -.62, .02)]
WC = catmull(WF, 60); WN = V(.75, .15, .55)
PCW = np.vstack([pe(a, .8)[None] for a in np.linspace(0, 6.28, 19)] + [PC[None], WC[::2]])
# ------------------------------------------------------------------ moss hangs from the hill in heavy cushions, four storeys, like a slope seen from the valley
def drape(p, n, d, L_, W, pal, bone, off, mir=True, wv=0., up=.018, thin=2):
    n = unit(np.asarray(n, float)); d = unit(V(*d) - n * np.dot(V(*d), n) * .9); sd = np.cross(d, n)
    for k in range(1 + thin):
        o, l, w, ph = ((0, 1., 1., 0.), (.72, 1.16, .40, .5), (-.78, .92, .46, -.6))[k]; q = p + sd * o * W; l = l * L_ * (rr.uniform(.88, 1.12) if k else 1); P = np.array([q - n * .06 - d * l * .22, q + d * l * .10, q + d * l * .42 + sd * (wv + ph * W * .3), q + d * l * .74 - sd * wv * .6, q + d * l + sd * (wv * .8 + ph * W * .4) + V(0, -.02, 0)]); C, g = lay(P, off + (.010 if k else 0), 10 if k == 0 else 7, up)
        for sg in ((1,) if not mir else (1, -1)):   # the pond side stays free where the water lies
            Q = C * V(sg, 1, 1)
            if sg == 1 and mir and pal == 'moss' and bone != 'head' and wet_(Q): continue
            if sg == 1 and not mir: lock(C, g, W * w, pal, bone, False, n=8 if k == 0 else 6, seg=5 if k == 0 else 3); continue
            lock(Q, g * V(sg, 1, 1), W * w, pal, bone if bone[-1] != 'R' else bone[:-1] + ('R' if sg == 1 else 'L'), False, n=8 if k == 0 else 6, seg=5 if k == 0 else 3)
def fringe(p, n, d, L_, W, bone, off, mir=True, wv=0., up=.018, m=9, rows=6):
    """Moss that hangs: one soft pleated curtain, its lower edge runs out in tips of different length."""
    n = unit(np.asarray(n, float)); d = unit(V(*d) - n * np.dot(V(*d), n) * .9); sd = np.cross(d, n); G3 = []
    for o in (-1., 0., 1.): q = p + sd * o * W; P = np.array([q - n * .06 - d * L_ * .22, q + d * L_ * .10, q + d * L_ * .42 + sd * (wv + o * W * .06), q + d * L_ * .74 - sd * wv * .6, q + d * L_ + sd * (wv * .8 - o * W * .12) + V(0, -.02, 0)]); C, g = lay(P, off, 12, up); G3.append((C, unit3(np.stack([np.interp(np.linspace(0, 1, 12), np.linspace(0, 1, len(g)), g[:, i]) for i in range(3)], 1))))
    X_ = np.linspace(-1, 1, m); fl = np.array([rr.uniform(.86, 1.) if j % 2 else rr.uniform(.50, .70) for j in range(m)]); fl[[0, -1]] = rr.uniform(.45, .60, 2); u = np.linspace(0, 1, rows) ** .9; gr = np.zeros((rows, m, 3))
    for j in range(m):
        a = X_[j] + 1; k = min(1, int(a)); w = a - k; tt = u * fl[j]; ev = lambda M: np.stack([np.interp(tt, np.linspace(0, 1, 12), M[:, i]) for i in range(3)], 1); c_ = lerp(ev(G3[k][0]), ev(G3[k + 1][0]), w); nn = unit3(lerp(ev(G3[k][1]), ev(G3[k + 1][1]), w)); pl = (1. if j % 2 else -.75) * .16 * W * np.sin(pi * np.clip(u * 1.1, 0, 1)) ** .7 + (.012 if j % 2 else -.004) * u ** 2 - .6 * off * abs(X_[j]) ** 4; gr[:, j] = c_ + nn * pl[:, None] + sd * ((rr.uniform(-.3, .3) * W * .5) * u ** 2)[:, None]
    F = np.array([q for i in range(rows - 1) for j in range(m - 1) for q in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1])]); v = gr.reshape(-1, 3); z = v[F[(m - 1) * 2 * (rows // 2) + m - 1]]; F = F if np.cross(z[1] - z[0], z[2] - z[0]) @ n > 0 else F[:, ::-1]; t = (u[:, None] * (fl / fl.max())[None]).ravel(); x = np.tile(np.linspace(0, 1, m), rows)
    for sg in ((1, -1) if mir else (1,)):
        Q = v * V(sg, 1, 1)
        if sg == 1 and mir and bone != 'head' and wet_(Q): continue
        mesh(Q, F if sg == 1 else F[:, ::-1], t, x, 'moss', bone if bone[-1] != 'R' else bone[:-1] + ('R' if sg == 1 else 'L'), False)
def wet_(Q): return min(np.linalg.norm(Q[:, None] - PCW[None], axis=2).min(0)[:20].min() - .20, np.linalg.norm(Q[:, None] - PCW[None], axis=2).min(0)[20:].min() - .07) < 0
for row, (el, L_, W, cnt, off) in enumerate(((48, .28, .082, 12, .056), (39, .30, .084, 13, .051), (30, .32, .086, 13, .046), (21, .33, .088, 13, .041), (12, .33, .088, 13, .035), (3, .32, .088, 13, .030), (-6, .31, .086, 13, .025), (-15, .30, .084, 13, .020), (-25, .28, .082, 13, .014), (-36, .26, .080, 12, .009))):
    for i in range(cnt):
        ph = np.interp(i + (.5 if row % 2 else .12), [0, cnt], [26 if row < 6 else 50, 180]); q, g = np.radians(ph), np.radians(el + rr.uniform(-4, 4)); z0 = -.26 + .10 * np.cos(q); p, n = K.hit(V(0, 1.02, z0), V(np.sin(q) * np.cos(g), np.sin(g), np.cos(q) * np.cos(g)), 1.3)
        if p[0] < .03: p[0] = .03
        k = rr.uniform(.86, 1.14); bn = 'chest' if p[2] > .10 else 'spine' if p[1] > .75 else 'hips'; fringe(p, n, V(n[0] * .15, -1, -.16), L_ * k, W * rr.uniform(.85, 1.15), bn, off, True, rr.uniform(-1, 1) * .025, .018, 7, 5)
for x, z in ((.32, .40), (.45, .22), (.45, .48), (.58, .34)): p, n = K.hit(V(x, .95, z), V(.12, 1, .05), 1.); fringe(p, n, V(.8, -.7, .15), .34, .096, 'chest', .050, True, rr.uniform(-1, 1) * .02)
def sleeve(a, c_, ts, angs, L_, W, bone, off=.012):
    T = unit(c_ - a); u = unit(np.cross(T, V(0, 0, 1.))); u = u if u[0] > 0 else -u; f_ = np.cross(u, T); f_ = f_ if f_[2] > 0 else -f_
    for i, t in enumerate(ts):
        for an in angs:
            an = np.radians(an + (25 if i % 2 else 0)); d = u * np.cos(an) + f_ * np.sin(an); o = lerp(a, c_, t); p, n = K.hit(o, d, .5)
            if np.linalg.norm(p - o) > .32: continue
            rear = smooth(.2, -.9, np.sin(an)); fringe(p, n, T * .7 + V(0, -.7, -.25 * rear), L_ * .86 * (1 + .5 * rear) * rr.uniform(.9, 1.1), W * .95, bone, off + .010 * (len(ts) - i), True, rr.uniform(-1, 1) * .015, .012, 7)
sleeve(S_, E_, (.84, .58, .32, .06), (-115, -72, -29, 14, 57, 100), .27, .062, 'faR'); sleeve(E_, W_, (.42, .06), (-120, -72, -24, 24, 72, 120), .22, .054, 'fbR'); sleeve(N_, F_, (.05,), (-60, -10, 40, 90, 140), .24, .062, 'bbR')
for t, r_ in ((.80, .26), (.45, .32), (.12, .34)):
    for k in range(4): a = (k + .5 * (.3 < t < .5)) * .9; o = lerp(TL[0] + V(0, .05, .10), TL[3], t); p, n = K.hit(o, V(np.sin(a), np.cos(a), 0), .5); fringe(p, n, V(0, -.25, -1.), r_, .076, 'tail1' if t > .3 else 'hips', .012, p[0] > .01)
for i, (y, z) in enumerate(((.58, .60), (.78, .68), (.98, .74))):   # breast
    for k in range(4): x = (k + .5 * (i % 2)) * .135; p, n = K.hit(V(x, y, .15), V(x * .5, 0, 1.), .9); fringe(p, n, (x * .3, -1., .05), .32, .086, 'chest', .014 + .010 * i, p[0] > .02, rr.uniform(-1, 1) * .02 * (k > 0))
# hood and beard frame the face
for i, (zq, L_, w, off) in enumerate(((-.17, .36, .066, .020), (-.05, .32, .056, .030), (.055, .22, .040, .034))):
    for an in np.linspace(24 + 9 * (i % 2), 150, 8 - i): a = np.radians(an); p, n = K.hit(h(0, -.01, zq), V(np.sin(a), np.cos(a), 0), .4); drape(p, n, (np.sin(a) * .45, -1., -.35 + .35 * (i == 2)), L_ * (1 + .25 * (an > 110)) * rr.uniform(.9, 1.1), w, 'hood', 'head', off * .6, True, rr.uniform(-1, 1) * .015, .014)
BE = ((.0, .238, .46, .036), (.022, .236, .30, .013), (.036, .230, .40, .024), (.058, .215, .34, .012), (.072, .200, .42, .034), (.094, .172, .28, .014), (.106, .150, .37, .026), (.124, .118, .24, .013), (.134, .090, .33, .032), (.146, .055, .26, .018), (.014, .17, .50, .030), (.048, .14, .42, .040), (.086, .10, .40, .024), (.112, .06, .32, .034), (.0, .09, .38, .040), (.045, .05, .34, .034))
BE += ((.012, .225, .36, .018), (.046, .19, .47, .020), (.083, .185, .25, .010), (.118, .10, .40, .018), (.030, .20, .27, .010), (.070, .12, .45, .022))
for k, (x, z, L_, W) in enumerate(BE):
    L_, W = L_ * .92 * rr.uniform(.80, 1.15), W * .80 * rr.uniform(.70, 1.18)
    p, n = K.hit(h(x * 1.2, -.12, .045 + (z - .05) * .42), V(x * 3, -1, .02), .4); w = rr.uniform(-.04, .04); Pb = [p - n * .02, p + V(x * .3 + w * .3, -L_ * .22, .034), p + V(x * .5 - w * 1.2, -L_ * .46, .020 + w * .5), p + V(x * .42 + w * 1.1, -L_ * .74, .004 - w * .4), p + V(x * .35 + w * .3, -L_, -.030)]; lock(Pb, V(x * 5, .1, 1), W, 'beard', 'head', x > 0, .50 if W > .02 else .8, 9, 6 if W > .02 else 4, ([0, .15, .4, .7, .9, 1], [.7, 1., .90 + .2 * np.sin(k * 2.), .52, .22, .06]))
    if W < .015: continue
    Cb = catmull(Pb, 20); TB = globals().setdefault('TB_', [])
    for r in range(7): jt = int(rr.integers(1, 17)); f = rr.uniform(-1.2, 1.2); o_ = unit(V(np.sin(f), .1, np.cos(f))); TB.append((Cb[jt] + o_ * W * .45, unit(V(0, -1., 0) + o_ * .55 + rr.normal(size=3) * .16), o_, rr.uniform(.030, .062), rr.uniform(.0060, .0105)))
    for r in range(3): j_ = (13, 15, 17)[r]; o = Cb[j_]; a = k * 2.1 + r * 2.4; e_ = V(np.sin(a), 0, .5 * np.cos(a)); l = L_ * rr.uniform(.20, .32); tube([o, o + e_ * .012 + V(0, -l * .35, 0), o + e_ * rr.uniform(.018, .036) + V(0, -l * .72, .006), o + e_ * rr.uniform(.004, .030) + V(0, -l, 0)], [W * .24, W * .17, .0035, .0012], 'beard', 'head', 6, 3, x > 0, .72, 1.)
flats(TB_, 'hood', 'head', True)   # moss that has caught in the beard: no strand is a smooth rope
# small leaves and tufts of moss grow in over the edge of the wood
onface = lambda x, y: K.hit(h(x, y, .02), V(0, 0, 1.), .6); PLC, PLR = V(0, -.030), V(.222, .186)
its, lea = [], []
for i in range(150):
    a = np.radians(lerp(3, 158, (i + .5) / 150) + rr.uniform(-2, 2)); k = rr.uniform(.93, 1.10); x, y = PLC[0] + PLR[0] * np.sin(a) * k, PLC[1] + PLR[1] * np.cos(a) * k; p, n = onface(x, y); o_ = V(np.sin(a), np.cos(a), 0)
    if n[2] < .02: continue
    if i % 3: its.append((p - n * .004, unit(o_ * rr.uniform(-.5, .7) + n * .40 + V(0, -.45, .0) + rr.normal(size=3) * .22), n, rr.uniform(.026, .050), rr.uniform(.004, .007)))
    else: lea.append((p - n * .003, unit(o_ * rr.uniform(-1., -.2) + n * .34 + V(0, -.40, .0) + rr.normal(size=3) * .30), n, rr.uniform(.030, .052), rr.uniform(.009, .014)))
flats(its, 'hood', 'head', True); flats(lea, 'crown', 'head', True)
# the lids are moss: short tufts hang over the upper rim of the eye and run back into the hood along the temple
its = []; E0 = K.dec[0]; eyep = lambda x, y: K.hit(E0['o'] + E0['z'] * (E0['u'] * x + E0['v'] * y) - E0['d'] * .14, E0['d'], .34)
for r_, (y0, L_) in enumerate(((.17, .019), (.32, .026), (.54, .034), (.80, .042))):
    for i in range(22):
        x = lerp(-.92, 1.06, (i + .5 * (r_ % 2)) / 21.5) * (1 + .10 * r_); p, n = eyep(x, np.interp(x, [q[0] for q in EY_[:5]], [q[1] for q in EY_[:5]]) + y0 + rr.uniform(-.03, .03))
        if abs(p[0]) / H < (.074, .090, .104, .116)[r_]: continue
        sd_ = np.sign(p[0]) * V(1, 0, -.35); d = unit(sd_ * (.55 + .45 * abs(x)) - E0['v'] * (.42 - .04 * r_) + n * .30 + rr.normal(size=3) * .12); its.append((p - n * .003, d, n, L_ * rr.uniform(.8, 1.2), rr.uniform(.0042, .0062)))
MB = catmull([V(.176, .012, 0), V(.196, .030, 0), V(.214, .050, 0), V(.226, .066, 0)], 40)
for i in range(70): m_ = MB[int(rr.integers(0, 40))] + V(rr.uniform(-.012, .012), rr.uniform(-.040, .040), 0); p, n = onface(m_[0], m_[1]); its.append((p - n * .003, unit(V(.7, -.35, -.5) + n * .30 + rr.normal(size=3) * .16), n, rr.uniform(.028, .048), rr.uniform(.0045, .0070)))
flats(its, 'hood', 'head', True)
for x, y, L_, W in ((.060, -.132, .20, .012), (.076, -.122, .25, .015), (.092, -.112, .21, .012), (.108, -.104, .28, .016), (.124, -.092, .22, .013), (.140, -.080, .27, .015), (.156, -.062, .22, .012)):   # the beard begins beside the mouth and hides its ends
    p, n = onface(x, y); w = rr.uniform(-.012, .012); lock([p - n * .020 + V(0, .012, 0), p + n * .010 + V(x * .10, -L_ * .20, .004), p + n * .014 + V(x * .22 + w, -L_ * .60, -.004), p + n * .004 + V(x * .20 - w, -L_, -.022)], n, W, 'beard', 'head', True, .50, 10, 6, ([0, .08, .22, .45, .7, .9, 1], [.10, .50, .95, 1., .58, .24, .05]))
its = []   # moss covers the roots of the beard and of the two ferns
for i in range(110): t = rr.uniform(0, 1); x, y = lerp(.052, .172, t) + rr.uniform(-.008, .008), np.interp(t, [0, .5, 1], [-.126, -.092, -.046]) + rr.uniform(-.016, .010); p, n = onface(x, y); its.append((p - n * .003, unit(V(.25 + .3 * t, -1., -.05) + n * .34 + rr.normal(size=3) * .14), n, rr.uniform(.026, .046), rr.uniform(.0050, .0075)))
for i in range(64): f = rr.uniform(0, 6.28); r_ = .030 * rr.uniform(.2, 1) ** .5; p, n = onface(.108 + r_ * np.cos(f), .086 + 1.3 * r_ * np.sin(f)); its.append((p - n * .003, unit(V(.8, .25 + .5 * np.sin(f), -.1) + n * .55 + rr.normal(size=3) * .16), n, rr.uniform(.026, .044), rr.uniform(.0050, .0075)))
flats(its, 'hood', 'head', True)
for d, L_, w, y0 in ((V(.86, .52, .06), .36, .086, .090), (V(.95, .16, -.10), .27, .068, .060), (V(.62, .80, .02), .22, .056, .105)): p, n = K.hit(h(.100, y0, .06), V(.25, .1, 1), .4); frond(p - n * .010, d, V(-.10, -.15, 1), L_, w, 'head', True, -.16, 11, 'fern', -.22)   # the brows
# ------------------------------------------------------------------ the forgotten wreath
RC, RR, RA = h(0, .245, -.030), .235 * H, unit(V(0, .85, .53)); RU = unit(V(0, 0, 1.) - RA * RA[2]); ringp = lambda a, r=1.: RC + (V(1, 0, 0) * np.sin(a) + RU * np.cos(a)) * RR * r
for k in range(3): tube([ringp(a) + (unit(ringp(a) - RC) * np.cos(a * 7 + k * 2.094) + RA * np.sin(a * 7 + k * 2.094)) * .019 for a in np.linspace(0, 2 * pi, 60)], [.016] * 4, 'root', 'head', 60, 6, False, .3, .7)
its = []
for i in range(130): a = i / 130 * 2 * pi; o = unit(ringp(a) - RC); q = i * 2.4; n = o * np.cos(q) + RA * np.sin(q); T = np.cross(RA, o) * (1 if i % 2 else 1); its.append((ringp(a) + n * .028, T * .8 + n * .75, n, rr.uniform(.040, .062), rr.uniform(.013, .019)))
flats(its, 'crown', 'head')
for a in (.80, 1.45, 2.4, 3.2, 4.0, 4.8, 5.45): o = unit(ringp(a) - RC); frond(ringp(a) + RA * .03, o * .6 + RA * .8, o * -.3 + RA, .15, .046, 'head', False, -.35, 6)
for a, s_, tw in ((1.55, .070, .2), (2.35, .058, -.3), (4.05, .070, .3), (4.75, .054, -.4)): o = unit(ringp(a) - RC); fc = o * .8 + RA * .55; orchid(ringp(a) + unit(fc) * .045, fc, s_, 'head', False, tw)
for i in range(16):
    a = i / 16 * 2 * pi + .2; o = unit(ringp(a) - RC)
    if np.cos(a) > .35: continue   # the brow stays free, it is not a crown
    fc = o * rr.uniform(.3, 1.) + RA * rr.uniform(.3, 1.); flower(ringp(a) + unit(fc) * .040, fc, rr.uniform(.024, .036), 'head')
# ------------------------------------------------------------------ the landscape
its = []
for i in range(1150):
    a, r = i * 2.39996, np.sqrt((i + .5) / 1150); x, z = np.sin(a) * r * .60, -.28 + np.cos(a) * r * .78; p, n = ground(x, z); ed = smooth(.6, 1., r)
    if p[1] < 1.36: continue
    for k in range(3): d = unit(n + V(0, .5, 0) + VR * .35 + V(rr.uniform(-.5, .5), 0, rr.uniform(-.5, .5)) * (.6 + ed)); its.append((p - n * .01, d, unit(np.cross(d, V(rr.uniform(-1, 1), .1, rr.uniform(-1, 1)))), rr.uniform(.024, .054) * (1 + .3 * ed), .0040))
blades(its, 'grass', 'spine')
for x, z, s_, a0 in ((-.30, .18, 1.0, -.5), (.44, -.44, 1.1, 1.5), (-.44, -.36, 1.0, -1.6), (.20, -.88, 1., 2.8), (.58, -.08, 1.1, 1.4), (.14, .36, .9, .2), (-.10, .10, .8, 4.), (.40, -.24, .8, .8), (-.02, -.60, .9, 2.)):
    p, n = ground(x, z)
    for k in range(3): a = a0 + (k - 1.) * 1.05; frond(p, V(np.sin(a), 0, np.cos(a)) * .8 + n * .9, n, .155 * s_ * (1 - .12 * abs(k - 1.)), .048 * s_, 'spine', False, -.55, 6)
for i in range(46):   # flowers, small as they are on a real hill, in drifts
    x, z = ((.06, .30), (-.16, .24), (.56, .04), (.50, -.34), (.10, -.06), (-.36, -.06))[i % 6]; x, z = x + rr.normal() * .070, z + rr.normal() * .070; p, n = ground(x, z)
    if p[1] < 1.30 or np.linalg.norm(p - PC) < .22: continue
    flower(p + n * .020, n + V(x * .3 + .2, .1, .5) * .6, rr.uniform(.017, .028), 'spine', 'petal' if i % 3 else 'lip')
# the pond on his shoulder
ra, aa = np.linspace(0, 1, 9), np.linspace(0, 2 * pi, 37); v = np.array([pe(a, r) for r in ra for a in aa]); F = np.array([q for i in range(8) for j in range(36) for q in ([i * 37 + j, i * 37 + j + 1, (i + 1) * 37 + j], [i * 37 + j + 1, (i + 1) * 37 + j + 1, (i + 1) * 37 + j])]); z = v[F[80]]; F = F if np.cross(z[1] - z[0], z[2] - z[0]) @ PN > 0 else F[:, ::-1]; mesh(v, F, .5 + .5 * ((v - PC) @ PW) / .165, .5 + .5 * ((v - PC) @ PU) / .22, 'water', 'spine', False)
for i in range(34):
    a = LA + .26 + i / 33 * (2 * pi - .52); k = rr.uniform(.55, 1.30); egg(pe(a, 1.05 + rr.uniform(-.02, .05), -.008), V(.026, .019, .023) * k, 'stone', 'spine', False, PN + rr.normal(size=3) * .3, 5, 7, .22, i)
its = []
for i in range(150): a = LA + .35 + rr.uniform(0, 1) * (2 * pi - .7); o = unit(pe(a) - PC); d = unit(PN + o * rr.uniform(.1, .8) + V(0, .3, 0)); its.append((pe(a, rr.uniform(1.08, 1.18), -.012), d, unit(np.cross(d, rr.normal(size=3))), rr.uniform(.035, .075), .0045))
blades(its, 'grass', 'spine')
for a, r_, s_ in ((2.2, .45, .030), (3.3, .62, .026), (1.2, .58, .028), (4.5, .55, .022), (2.75, .72, .020), (2.55, .30, .019), (3.0, .42, .022), (1.55, .74, .018), (3.7, .78, .018), (.75, .30, .020)): p = pe(a, r_, .003); leafg([p - PU * s_, p, p + PU * s_], PN, s_ * .95, 'sproutl', 'spine', False, .02, .0, .0, 2, 7, 5, ([0, .15, .5, .85, 1], [.1, .75, 1., .75, .1]), .002)
for a, r_ in ((2.2, .45), (1.2, .58), (3.0, .42)): flower(pe(a, r_, .010), PN, .022, 'spine')
# a second pond higher up feeds the first
P2, N2 = ground(.10, -.10); N2 = unit(N2 * .6 + V(.40, .45, .55)); P2 = P2 + N2 * .022; U2 = unit(np.cross(V(0, 1, 0), N2)); W2_ = np.cross(N2, U2); p2 = lambda a, r=1., z=0.: P2 + (U2 * np.cos(a) * .098 + W2_ * np.sin(a) * .070) * r * (1 + .10 * np.sin(2 * a + 2)) + N2 * z
aa = np.linspace(0, 2 * pi, 25); v = np.vstack([P2[None]] + [np.array([p2(a, r) for a in aa]) for r in (.4, .75, 1.)]); F = np.array([[0, 1 + j, 2 + j] for j in range(24)] + [q for i in range(2) for j in range(24) for q in ([1 + i * 25 + j, 1 + (i + 1) * 25 + j, 2 + i * 25 + j], [2 + i * 25 + j, 1 + (i + 1) * 25 + j, 2 + (i + 1) * 25 + j])]); z = v[F[3]]; F = F if np.cross(z[1] - z[0], z[2] - z[0]) @ N2 > 0 else F[:, ::-1]; mesh(v, F, .5 + .5 * ((v - P2) @ W2_) / .072, .5 + .5 * ((v - P2) @ U2) / .10, 'water', 'spine', False)
for i in range(18): a = i / 18 * 2 * pi; k = rr.uniform(.6, 1.2); egg(p2(a, 1.06, -.008), V(.019, .014, .017) * k, 'stone', 'spine', False, N2 + rr.normal(size=3) * .3, 4, 6, .22, i + 50)
g0, g1 = p2(-.9, .92, .008), pe(1.9, .92, .010); mid_ = [K.hit(V(*(lerp(g0, g1, q) - N2 * .15)), N2, .5) for q in (.25, .5, .75)]
for o in (-.012, .0, .012): leafg([g0 + U2 * o] + [p_ + n_ * .016 + U2 * o * (1.5 + np.sin(k_ * 2 + o * 90)) for k_, (p_, n_) in enumerate(mid_)] + [g1 + U2 * o], N2, .010, 'fall', 'spine', False, -.2, .0, .12, 5, 14, 3, ([0, .1, .9, 1.], [.6, 1., 1., .6]), .002)
# one thin thread runs over his side and falls; it never lands
ACR = unit(V(-.4, 0, .75))
for k, (o, j0, j1, w) in enumerate(((-.034, 0, 52, .0080), (-.021, 0, 58, .0055), (-.007, 0, 49, .0090), (.006, 0, 59, .0060), (.019, 0, 54, .0095), (.031, 0, 57, .0055), (.044, 12, 45, .0040), (-.046, 16, 47, .0040))): js = np.linspace(j0, j1, 7); leafg([WC[int(j)] + ACR * (o * np.interp(j, [0, 8, 20, 59], [.50, .60, 1., 1.5]) + .007 * np.sin(j * .33 + k * 2.)) + unit(WN) * .006 * np.sin(k * 2.4 + j * .1) for j in js], WN, w, 'fall', 'spine', False, -.35, .0, .14, 6 + k % 3, 24, 3, ([0, .08, .5, .8, 1.], [.55 if j0 == 0 else .05, 1., .85, .55, .03]), .002)
# mist: finer and wider the deeper it falls
for i in range(44): u = rr.uniform(.45, 1.08); p = WC[int(min(1, u) * 59)] + rr.normal(size=3) * .030 * (1 + 3.5 * max(0, u - .6)) + V(0, -.5 * max(0, u - .95), 0); egg(p, V(.8, 1.2, .8) * rr.uniform(.003, .007), 'spark', 'spine', False, (0, 1, 0), 3, 5)
# the oak, bent by a wind that blows only up here
tp, tn = ground(-.04, -.36); KO = .70; TR = [tp - V(0, .08, 0)] + [tp + q * KO for q in (V(.0, .14, .0) - VR * .03, V(0, .32, 0) - VR * .02, V(0, .47, .02) + VR * .07, V(0, .56, .02) + VR * .22)]; TT_, _, _ = tube(TR, np.array([.105, .070, .058, .048, .030]) * KO, 'trunk', 'spine', 30, 11, False, 0., 1., .10, 1.4)
for a, l, r in ((.5, .34, .040), (1.5, .38, .044), (2.6, .30, .036), (3.7, .32, .036), (4.7, .38, .042), (5.7, .30, .036)):
    q = []; l, r = l * .60, r * .60
    for t in (0., .25, .5, .78, 1.): d = l * t; x, z = tp[0] + np.sin(a + .5 * t) * (d + .03), tp[2] + np.cos(a + .5 * t) * (d + .03); g, n = ground(x, z); q.append(g + n * (.058 * (1 - t) ** 2 + .006 - .016 * t))
    tube(q, [r * 1.25, r, r * .74, r * .46, r * .10], 'trunk', 'spine', 12, 7, False, 0, 1, .06)
PF = [(VR * .06 + V(0, .74, -.02), .220), (VR * .26 + V(0, .72, -.04), .190), (VR * .45 + V(0, .66, .0), .155), (VR * .62 + V(0, .58, .02), .118), (VR * .76 + V(0, .50, .03), .080), (VR * -.15 + V(0, .64, .06), .150), (VR * .16 + V(0, .60, .18), .150), (VR * .22 + V(0, .58, -.22), .165), (VR * .40 + V(0, .54, .16), .110)]; PF = [(o * KO, r * KO) for o, r in PF]
for o, r in PF[2:]: tube([TT_[20], lerp(TT_[24], tp + o, .55) + V(0, -.02, 0), tp + o - V(0, r * .3, 0)], [.020, .014, .007], 'trunk', 'spine', 9, 6, False)
its = []
for o, r in PF:
    c_ = tp + o; egg(c_, V(1, .72, 1) * r * .90, 'inner', 'spine', False, (0, 1, 0), 7, 11, .12); m = int(4300 * r * r + 30)
    for i in range(m): y = 1 - 1.80 * (i + .5) / m; a = i * 2.39996; n = V(np.sqrt(1 - y * y) * np.cos(a), y, np.sqrt(1 - y * y) * np.sin(a)); p = c_ + n * V(1, .76, 1) * r * rr.uniform(.86, .98); its.append((p, VR * .9 + V(n[0], -.35 + .3 * (y < 0), n[2]) * .45 + n * .25 + rr.normal(size=3) * .22, n + V(0, .3, 0), rr.uniform(.042, .062), rr.uniform(.013, .018)))
flats(its, 'crown', 'spine', one=True)
def pod(line, l, s_, bone):
    """A ripe pod: heart shaped, a fine tip, light inside, on its thread."""
    p = np.asarray(line, float) - V(0, l + s_, 0); pr = np.array([(0, 1.), (.60, .92), (1., .42), (.86, -.18), (.42, -.80), (0, -1.42)]); m = 8; t = np.arange(m) / m * 2 * pi; v = np.stack([np.outer(pr[:, 0] * .86, np.cos(t)), np.outer(pr[:, 1], np.ones(m)), np.outer(pr[:, 0] * .86, np.sin(t))], 2).reshape(-1, 3) * s_ + p; n_ = len(pr); F = np.array([q for i in range(n_ - 1) for j in range(m) for q in ([i * m + j, i * m + (j + 1) % m, (i + 1) * m + j], [i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j])]); mesh(v, F, np.repeat(np.linspace(0, 1, n_), m), np.tile(np.arange(m) / m, n_), 'lamp', bone, False); tube([line, lerp(line, p, .5) + V(.004, 0, .002), p + V(0, s_, 0)], [.0032, .0028, .0060], 'sproutl', bone, 4, 3)
for o, l, s_ in ((VR * .66 + V(0, .50, .06), .07, .026), (VR * .52 + V(0, .52, .14), .12, .030), (VR * .40 + V(0, .50, .20), .06, .024), (VR * .28 + V(0, .52, .10), .14, .032), (VR * .16 + V(0, .54, .26), .08, .026), (VR * -.18 + V(0, .54, .10), .10, .028), (VR * -.06 + V(0, .54, .22), .06, .022), (VR * .74 + V(0, .48, .0), .11, .024), (VR * .10 + V(0, .56, -.24), .10, .026)): pod(tp + o * KO + V(0, .02, 0), l, s_, 'spine')
def tree(x, z, k, kind, sd):
    """A young tree of the grove. kind: 0 round, 1 slim and pointed, 2 in blossom."""
    g = np.random.default_rng(sd); p, n = ground(x, z); up = unit(V(0, 1, 0) + VR * .10 + n * .15); top = p + up * .46 * k; mid = p + up * .22 * k + V(g.uniform(-.03, .03), 0, .02) * k; tube([p - n * .03, p + n * .02, mid, top], np.array([.062, .044, .032, .012]) * k, 'trunk', 'spine', 9, 6, False, 0., 1., .08); its = []
    PU_ = [(up * .50 * k, .200 * k), (up * .40 * k + VR * .15 * k, .150 * k), (up * .38 * k - VR * .13 * k + V(0, 0, .06) * k, .145 * k), (up * .42 * k + V(.02, 0, .16) * k, .130 * k)] if kind != 1 else [(up * (.26 + .20 * i) * k, (.150 - .034 * i) * k) for i in range(4)]
    for o, r in PU_:
        c_ = p + o; egg(c_, V(1, .78 if kind != 1 else 1.05, 1) * r * .90, 'inner' if kind != 2 else 'petal', 'spine', False, (0, 1, 0), 5, 8, .12); m = int(3000 * r * r + 26)
        for i in range(m): y = 1 - 1.80 * (i + .5) / m; a = i * 2.39996; n_ = V(np.sqrt(1 - y * y) * np.cos(a), y, np.sqrt(1 - y * y) * np.sin(a)); its.append((c_ + n_ * V(1, .80 if kind != 1 else 1.08, 1) * r * g.uniform(.86, .98), VR * .35 + V(n_[0], -.45 if kind != 1 else .5, n_[2]) * .6 + n_ * .25 + g.normal(size=3) * .25, n_ + V(0, .3, 0), g.uniform(.030, .046) * (.75 + .5 * k), g.uniform(.010, .014) * (.75 + .5 * k)))
    flats(its, 'crown' if kind != 2 else 'petal', 'spine', one=True)
    if kind != 1:
        for o, r in PU_[1:3]: pod(p + o - V(0, r * .5, 0), .04 * k + .02, .020 + .006 * k, 'spine')
for q in ((.27, -.36, .56, 0, 1), (.46, -.60, .44, 1, 2), (-.33, -.52, .60, 0, 3), (-.36, -.12, .46, 2, 4), (.10, -.76, .42, 1, 5), (.30, -.84, .40, 0, 6), (-.12, .22, .30, 1, 7), (-.02, .16, .24, 1, 8), (.56, -.24, .34, 2, 9), (-.50, -.40, .36, 1, 10)): tree(*q)
# ------------------------------------------------------------------ the claws call: stones rise, roots carry them. The stones circle him in the game, the roots are for the picture
def stone(c_, r, bone, sd):
    egg(c_, V(1, .82, .95) * r, 'stone', bone, False, unit(V(.2 * np.sin(sd), 1, .2 * np.cos(sd))), 10, 14, .30, sd); its = []
    for i in range(int(90 + 600 * r)): a = i * 2.39996; q = np.sqrt((i + .5) / (90 + 600 * r)) * .84; d = V(np.sin(a) * q, np.sqrt(1 - q * q), np.cos(a) * q); its.append((c_ + d * V(1, .82, .95) * r * .97, d + V(0, .4, 0) + rr.normal(size=3) * .25, unit(np.cross(d, rr.normal(size=3))), rr.uniform(.026, .056) * (.6 + 2.5 * r), .0045))
    blades(its, 'grass', bone)
    for k in range(3): a = k * 2.1 + sd; p = c_ + V(np.sin(a) * .5, -.66, np.cos(a) * .5) * r; tube([p, p + V(np.sin(a) * .10, -.55, np.cos(a) * .1) * r, p + V(np.sin(a + 1) * .25, -1.15, np.cos(a + 1) * .25) * r], [.10 * r, .06 * r, .008 * r], 'root', bone, 7, 5, False, .1, .6)
    a = np.linspace(0, 1.25 * 2 * pi, 22) + sd; tube([c_ + V(np.sin(q) * 1.02, -.25 + .50 * i / 21 + .10 * np.sin(q * 2), np.cos(q) * .98) * r for i, q in enumerate(a)], [.02 * r, .13 * r, .12 * r, .10 * r, .02 * r], 'root', bone, 30, 6, False, .25, 1.)
ST_ = [(V(-1.12, 1.30, .92), .190), (V(-1.36, .72, .62), .130), (V(-.80, 1.86, .96), .125), (V(-.42, .50, 1.62), .095), (V(1.02, 1.86, -.30), .110), (V(-.98, 1.90, -.62), .100)]
for i in range(6): f = -i * 2 * pi / 6; B(f'orb{i}', 'root', V(np.sin(f), 1.1, np.cos(f)))
for i, (c_, r) in enumerate(ST_): stone(c_, r, f'orb{i}', i * 1.7 + .4)
# ------------------------------------------------------------------ moths: what the water turns into, and what has always lived in the moss
def moth(p, s_, bone, hd_, op=.6):
    f = unit(V(*hd_)); r = unit(np.cross(V(0, 1, 0), f)); u = np.cross(f, r); egg(p, V(.10, .42, .10) * s_, 'moth', bone, False, f, 3, 5)
    for sg in (-1, 1):
        o = r * sg * np.cos(op) + u * np.sin(op); leafg([p, p + (o * .55 + f * .30) * s_, p + (o * 1.05 + f * .38) * s_], u * np.cos(op) - r * sg * np.sin(op), s_ * .34, 'moth', bone, False, .0, .1, .0, 2, 5, 3, ([0, .2, .55, .85, 1], [.12, .55, 1., .85, .25]), .0015); leafg([p, p + (o * .40 - f * .25) * s_, p + (o * .72 - f * .52) * s_], u * np.cos(op) - r * sg * np.sin(op), s_ * .25, 'moth', bone, False, .0, .0, .0, 2, 4, 3, ([0, .3, .7, 1], [.12, .8, 1., .2]), .0015)
end = WC[-1]
for i in range(12): o = V(.05, -.10, .06) + V(rr.uniform(-.05, .22), 0, rr.uniform(-.08, .18)) + V(0, rr.uniform(-.16, .46), 0); moth(end + o, rr.uniform(.026, .044), 'spine', V(.5, .6, .4) + rr.normal(size=3) * .5, .5 + .3 * (i % 3))
for i in range(22): f = i * 2.39996; r = rr.uniform(.35, .95); moth(V(np.sin(f) * r * 1.05, rr.uniform(2.00, 2.62) - .30 * r, -.25 + np.cos(f) * r), rr.uniform(.026, .046), f'orb{i % 6}', V(-.3, .3, .9) + rr.normal(size=3) * .8, .4 + .25 * (i % 3))
# ------------------------------------------------------------------ paint
hq = lambda q: np.c_[np.abs(q[:, 0]), q[:, 1:]]
sun = lambda P, N: smooth(-.05, .85, N @ SUN) * smooth(1.05, 1.75, P[:, 1])   # low light that only falls up there
def mossc(P, N, v): c_ = ramp(MOSS, np.clip(v, 0, 1)); s_ = sun(P, N); return mix(c_, c_ * V(1.12, .95, .60) + HON * .24, s_ * .80)
hgt = lambda P: np.interp(P[:, 1], [.1, .6, 1.1, 1.6, 2.1], [.20, .32, .46, .62, .72])
def base(A, N, q, P):
    g = noise3(P, 64., 3); big = noise3(P, 7., 2); v = hgt(P) + .42 * (g - .5) + .30 * (big - .5) + .10 * N[:, 1]; c_ = mossc(P, N, v); j = tp + V(0, .02, 0) - SUN * V(1, 0, 1) * .05; d = P - j; along_ = -(d @ unit(SUN * V(1, 0, 1))) / KO; across = np.abs(d @ unit(np.cross(SUN * V(1, 0, 1), V(0, 1, 0)))) / KO; sh = smooth(-.02, .05, along_) * smooth(.75, .55, along_) * smooth(1.15, .75, across / np.interp(along_, [0, .22, .30, .5, .7], [.05, .05, .15, .19, .08])) * smooth(1.5, 1.7, P[:, 1])
    return np.ones(len(P)), mix(c_, X('#0c5c50'), sh * .7), 0.
def dots(A, N, q, P): Q = P / .030; k = np.floor(Q); f = Q - k - .5; r_ = np.sin(k @ V(12.9898, 78.233, 37.719)) * 43758.5453 % 1; o = np.stack([np.sin(k @ V(a, b_, c_)) * .22 for a, b_, c_ in ((3.1, 7.7, 1.3), (9.2, 1.1, 5.7), (4.4, 2.9, 8.3))], 1); return smooth(.17, .11, np.linalg.norm(f - o, axis=1)) * (r_ > .86) * smooth(1.5, 1.62, P[:, 1]) * (np.linalg.norm(P - K.hc, axis=1) > .5), np.where((r_ > .93)[:, None], X('#ffd0e0'), X('#fff2b0')), .1
def mask(A, N, q, P): a = hq(q); d = np.linalg.norm((a - V(0, -.030, .150)) / V(.190, .165, .290), axis=1) + .05 * (noise3(P, 30., 2) - .5); g = noise3(P * V(1, .35, 1), 60., 3); return smooth(1.08, .94, d) * smooth(-.02, .05, q[:, 2]), mix(mix(X('#fff0cc'), X('#e4cf94'), smooth(.45, 1.02, d)), X('#c9a878'), .35 * smooth(.45, .75, g)), .03
ST = catmull([V(.064, -.012, .235), V(.106, -.002, .225), V(.150, -.040, .190), V(.180, -.105, .130), V(.184, -.180, .060)], 120)
def stripe(A, N, q, P): d, i = K._st.query(hq(q), workers=-1); t = i / 119.; w = np.interp(t, [0, .20, .42, .70, 1], [.008, .040, .054, .042, .008]); return smooth(1.10, .90, d / w), ramp(['#0a3f46', '#0f6a60', '#1f9068'], np.clip(t + .3 * (noise3(P, 40., 2) - .5), 0, 1)), 0.
K._st = cKDTree(np.array([(K.hit(h(*(s_ * .3)), unit(s_ * .7), .5)[0] - K.hc) / H for s_ in ST]))
def lidm(A, N, q, P):
    e_ = K.dec[0]; r = (A - e_['o']) / e_['z']; x, y = r @ e_['u'], r @ e_['v']; near = np.linalg.norm(r, axis=1) < 2.2; d = np.full(len(A), 9.); sh = catmull(np.c_[np.vstack([e_['shape'], e_['shape'][:1]]), np.zeros(len(e_['shape']) + 1)], 90)[:-1, :2]
    if near.any(): d[near] = poly(x[near], y[near], sh)
    up = smooth(-.24, .02, y) * smooth(1.35, .85, np.abs(x)); w = .018 + .020 * up; rim = smooth(.03, -.03, d - w); fold = smooth(.050, .008, np.abs(d - .24)) * up * .55; return np.maximum(rim, fold), mix(X('#24483e'), X('#0c3236'), rim), 0.   # the rim of the eye and one fold of skin over it
def lipline(A, N, q, P):   # one dark line with the split under the nose, no lips
    a, z = np.abs(q[:, 0]), q[:, 2]; y = (P[:, 1] - K.my(P)) / H; gap = smooth(1.3, .6, np.abs(y) / np.interp(z, [MZ0, MZ0 + .06, MZ1], [.0014, .0032, .0042])) * smooth(MZ0, MZ0 + .04, z) * (a < .13); ph = smooth(.0040, .0015, a) * (z > MZ1 - .06) * smooth(-.003, .003, y) * smooth(PHT + .006, PHT, q[:, 1]); return np.maximum(gap, ph) * .92, '#1d2a2a', 0.
def nose(A, N, q, P): d = np.linalg.norm((hq(q) - V(0, -.050, .384)) / V(.054, .037, .044), axis=1); return smooth(1.06, .94, d), mix(X('#0a3038'), X('#2a6a66'), smooth(.2, .9, N[:, 1])), 0.
def nostril(A, N, q, P): return smooth(1.15, .8, np.linalg.norm((hq(q) - V(.025, -.058, .402)) / V(.012, .010, .020), axis=1)), '#04181c', 0.
hand = lambda A: np.maximum(smooth(.30, .22, np.linalg.norm(A - at_h, axis=1)) * (A[:, 2] > .55), smooth(.17, .11, A[:, 1]) * (A[:, 2] > -.2) * (A[:, 0] > .4) * smooth(.24, .20, np.linalg.norm((A - at_f) * V(1, .5, 1), axis=1))); at_h, at_f = W_ + V(0, -.10, .08), F_ + V(.06, -.05, .12)
def rootm(A, N, q, P): g = noise3(P * V(1, 1, .22), 62., 3); return hand(A), ramp(['#1d1a2c', '#3a2c40', '#6a4a52', '#a87c62'], np.clip(.42 + 1.2 * (g - .5) + .22 * N[:, 1], 0, 1)), 0.
def sapm(A, N, q, P): v1 = np.abs(noise3(P * V(1, 1, .25) + 3, 15., 2) - .5); v2 = np.abs(noise3(P * V(1, 1, .30) + 9, 30., 2) - .5); ln = np.clip(smooth(.019, .005, v1) + .5 * smooth(.020, .006, v2), 0, 1); so = smooth(.10, .0, v1); return np.maximum(ln, so * .45) * hand(A) * (A[:, 2] > .4), mix(X('#c87a34'), X('#ffc65a'), ln), .10 + 1.05 * ln
def grain(P):   # driftwood: the grain runs down the face and parts round the eyes as it does round a knot
    q = (P - K.hc) / H; x, y, z = q.T; ex, ey, R2 = .124, .006, .076 ** 2; psi = x + .010 * (noise3(np.c_[0 * x + 2, y * 9, x * 3], 1., 2) - .5)
    for sg in (1, -1): dx, dy = x - sg * ex, (y - ey) * 1.05; psi = psi - dx * R2 / np.maximum(dx * dx + dy * dy, R2 * .5)
    g = noise3(np.c_[psi * 46, y * 5, z * 5], 1., 3); fi = noise3(np.c_[psi * 135, y * 11, z * 9 + 3], 1., 2); ring = smooth(.34, .48, np.abs(((psi * 34 + 1.6 * noise3(np.c_[psi * 7, y * 3, 0 * z], 1., 2)) % 1) - .5)); w_ = noise3(np.c_[psi * 5, y * 7, 0 * z + 7], 1., 2); cr = smooth(.030, .006, np.abs(noise3(np.c_[psi * 17, y * 2.1, 0 * z + 5], 1., 2) - .5)) * smooth(.52, .64, w_); calm = np.exp(-((np.abs(x) - .150) / .055) ** 2 - ((y + .072) / .036) ** 2) * .85 + np.exp(-(x / .060) ** 2 - ((y + .122) / .032) ** 2) * .75; return .5 + (.6 * g + .4 * fi - .5) * (1 - .6 * calm), ring * (1 - calm), cr * (1 - calm)   # quiet wood under the eyes and round the mouth
def plate(q, P): a = hq(q); d = np.linalg.norm((a - V(0, -.030, .150)) / V(.226, .190, .300), axis=1) + .16 * (noise3(P, 22., 3) - .5); return smooth(1.05, .95, d) * smooth(-.04, .03, q[:, 2]), d
def wood(A, N, q, P):
    m, d = plate(q, P); g, ring, cr = grain(P); c_ = ramp(['#7d6348', '#b3966e', '#dcc9a2', '#f3e8cc'], np.clip(.66 + .95 * (g - .5) - .16 * ring, 0, 1)); c_ = mix(c_, X('#cbc6b4'), .45 * smooth(.40, .70, noise3(P, 9., 2))); c_ = mix(c_, X('#4a382a'), cr * .80); c_ = mix(c_, X('#6d5a3c'), smooth(.72, 1.0, d) * .55); c_ = mix(c_, X('#7d9a4a'), smooth(.70, 1.02, d + .5 * (noise3(P, 34., 3) - .5)) * .55); return m, c_, .02
K._mb = cKDTree(MB[:, :2])
def mosslid(A, N, q, P):   # moss grows down to the rim of the eye; one thin dark green line holds the eye
    e_ = K.dec[0]; r = (A - e_['o']) / e_['z']; x, y = r @ e_['u'], r @ e_['v']; near = np.linalg.norm(r, axis=1) < 2.6; d = np.full(len(A), 9.); sh = catmull(np.c_[np.vstack([e_['shape'], e_['shape'][:1]]), np.zeros(len(e_['shape']) + 1)], 90)[:-1, :2]
    if near.any(): d[near] = poly(x[near], y[near], sh)
    n_ = noise3(P, 48., 3) - .5; a = hq(q); up = smooth(-.10, .12, y) * smooth(1.05, .80, d + .8 * n_) * smooth(.078, .118, a[:, 0] + .05 * n_); td, ti = K._mb.query(a[:, :2], workers=-1); te = smooth(1.15, .85, td / np.interp(ti, [0, 39], [.034, .060]) + 1.1 * n_) * (q[:, 2] > -.02); rim = smooth(.02, -.02, d - .020); g = noise3(P, 64., 3); return np.maximum(rim, np.maximum(up, te)), mix(mossc(P, N, hgt(P) + .10 + .42 * (g - .5) + .10 * N[:, 1]), X('#16341f'), rim), 0.
def softmouth(A, N, q, P): a, z = np.abs(q[:, 0]), q[:, 2]; y = (P[:, 1] - K.my(P)) / H; return smooth(1.4, .5, np.abs(y) / (.0034 * np.interp(a, [0, .028, .046], [1., .8, .3]))) * smooth(.050, .034, a) * (z > .26) * .72, '#4a3a2a', 0.
r9 = np.random.default_rng(9); K._ck = [(c0, cKDTree(r9.uniform(-1, 1, (n_, 3)) * hw)) for c0, hw, n_ in ((at_h, V(.36, .36, .46), 1500), (at_f, V(.34, .30, .36), 1000))]
def cracks(A, N, q, P):   # the light sits in the cracks of the old roots, sharp and branching, never in spots
    ln, ha, H_ = np.zeros(len(A)), np.zeros(len(A)), hand(A); wob = np.stack([noise3(P + o, 17., 2) - .5 for o in (0., 5., 11.)], 1) * .040; wide = .45 + 1.3 * smooth(.35, .70, noise3(P + 3, 8., 2)); on = smooth(.40, .50, noise3(P + 21, 7., 2))
    for c0, T_ in K._ck:
        z = (np.abs(A - c0) < .5).all(1) & (H_ > .01)
        if z.any(): d_, _ = T_.query((A[z] - c0) * V(1, 1, .55) + wob[z], k=2, workers=-1); e_ = d_[:, 1] - d_[:, 0]; ln[z] = np.maximum(ln[z], smooth(1.3, .5, e_ / (.0052 * wide[z]))); ha[z] = np.maximum(ha[z], smooth(.020, .003, e_))
    ln, ha = ln * H_ * on, ha * H_ * on; return np.maximum(ln, ha * .55), mix(X('#7a3a1e'), X('#ffc65a'), ln), 1.10 * ln
K.coat('#2f8f45', '#2f8f45', '#2f8f45', 'bare', .05, .8, tone=.10, gap=.3, nose=None, mouthc='#5a2a30', marks=[base, dots, rootm, cracks, wood, mosslid, softmouth, nose, nostril])
skin0, pal0 = K._skin, K._pal
def furface(P):   # short soft fur, combed away from the nose
    q = (P - K.hc) / H; a = np.arctan2(q[:, 1] + .034, np.abs(q[:, 0]) + 1e-4); r = np.hypot(q[:, 0], q[:, 1] + .034); s1 = noise3(np.c_[a * 26, r * 26, q[:, 2] * 8], 1., 2); s2 = noise3(np.c_[a * 58, r * 44, q[:, 2] * 8 + 5], 1., 2); return (.6 * s1 + .4 * s2 - .5) * smooth(.050, .085, r) * (P[:, 2] > K.hc[2] - .02)
def skin(P, N):
    c_, hm, ro, em = skin0(P, N); fc = smooth(.24, .20, np.linalg.norm((P - K.hc - V(0, -.03, .20) * H) * V(1, 1, .80), axis=1)); m = 1 - np.maximum(fc, hand(np.c_[np.abs(P[:, 0]), P[:, 1:]])); fu = furface(P) * fc; c_ = np.clip(c_ * (1 + 1.05 * fu)[:, None], 0, 1); return c_, hm + .0075 * fu + (.011 * (noise3(P, 110., 3) - .5) * m + .006 * (noise3(P * V(1, 1, .22), 62., 3) - .5) * hand(np.c_[np.abs(P[:, 0]), P[:, 1:]])), ro * 0 + lerp(.78, .88, m), em
def water_(u, v):
    """Clear spring water: deep and green in the middle, pale over the stones, a morning sky and soft rings on it. u across, v up, 0..1."""
    Q = np.c_[u, v, 0 * u]; r = np.hypot(u - .5, v - .5) * 2; n = noise3(Q * 5. + 2, 1., 3); c_ = ramp(['#0a4a5c', '#0f7f86', '#2ab8a4', '#8fecc4', '#d8fbd8'], np.clip(r ** 2.2 * .92 + .42 * (n - .5) + .10, 0, 1)); bed = smooth(.030, .0, np.abs(noise3(Q * 11., 1., 2) - .5)) * smooth(.45, .95, r); c_ = mix(c_, X('#e8ffd8'), bed * .35)
    cl = smooth(.50, .72, noise3(np.c_[u * 3.2 + 4, v * 8.5, 0 * u], 1., 3)) * smooth(.30, .75, v) * smooth(1.02, .80, r); c_ = mix(c_, X('#c8f0ff'), cl * .72); rg = 0
    for cx, cy, f_, w_ in ((.62, .36, 15., 1.), (.30, .60, 19., .7), (.88, .30, 17., .9)): d = np.hypot(u - cx, (v - cy) * 1.15); rg = np.maximum(rg, smooth(.30, .47, np.abs(((d * f_) % 1) - .5)) * np.exp(-(d / .20) ** 2) * smooth(.02, .05, d) * w_)
    c_ = mix(c_, X('#f4fffa'), rg * .60); return c_, cl, rg
def pal(p, t, x, P, N, wob=0.):
    c_, hm, ro, em = pal0(p, t, x, P, N, wob); nm = next(k for k, v in K.pals.items() if v is p); s_ = np.abs(x - .5) * 2; one = np.ones(len(t))
    if nm in ('moss', 'hood', 'beard'):
        g = noise3(np.c_[x * 9, t * 1.6, P[:, 1] * 1.2 + P[:, 2] + P[:, 0]], 1., 3); f = noise3(P, 60., 3); v = hgt(P) + {'moss': -.02, 'hood': .10, 'beard': .20}[nm] + np.interp(t, [0, .3, .75, 1], [.0, .02, .16, .40]) + .46 * (g - .5) + .24 * (f - .5) - .16 * s_ ** 2; c_ = mossc(P, N, v); em = em + c_ * (.10 * smooth(.6, 1., t))[:, None]; hm = hm + .0030 * (g - .5) + .0030 * (f - .5); ro = one * .78
        st = noise3(np.c_[x * (20 if nm == 'moss' else 5 if nm == 'beard' else 11) + .5 * np.sin(t * 6), t * 1.7, P[:, 0] * 3 + P[:, 2] * 3], 1., 2); c_ = c_ * (.62 + .72 * smooth(.22, .78, st))[:, None]; hm = hm + .0055 * (st - .5)
        if nm == 'beard': c_ = mix(c_, X('#e6dca8'), smooth(.80, 1., t) * .75)
        if nm == 'moss': bd = mossc(P, N, hgt(P) + .42 * (noise3(P, 38., 3) - .5) + .30 * (noise3(P, 6., 2) - .5) + .10 * N[:, 1]); w = smooth(.62, .10, t); c_ = mix(c_, bd, w); hm = hm + .010 * (noise3(P, 70., 3) - .5) * w
        if nm == 'beard': bd = mossc(P, N, v + .50 * (noise3(P, 44., 3) - .5)); w = .75 * smooth(.95, .35, t); c_ = mix(c_, bd, w); c_ = mix(c_, X('#ffe9bd'), smooth(.45, 1., t) * .45); hm = hm + .012 * (noise3(P, 70., 3) - .5) * w; ro = one * .88
    elif nm in ('grass', 'crown', 'fern', 'sproutl', 'inner'):
        q = {'grass': ['#0f6a50', '#4fa83c', '#b8dc4c', '#f2f49a'], 'crown': ['#0c5c50', '#2f8f45', '#8cc63c', '#dcee7a'], 'fern': ['#0b5a4e', '#249058', '#86d060', '#dcf69a'], 'sproutl': ['#1f7a48', '#4fb848', '#b4e65a', '#ecfaa0'], 'inner': ['#06363c', '#0a4a46', '#0f6a50', '#1f7a48']}[nm]; g = noise3(P, 13., 2); u = P[:, 0] * 0 + (t * .8 + .1 if nm != 'crown' else .15 + .35 * t + .35 * smooth(-.4, .9, N[:, 1])) + .5 * (g - .5); c_ = ramp(q, np.clip(u, 0, 1)); w = (sun(P, N) if nm != 'crown' else smooth(-.1, .7, N @ SUN)) * (.85 if nm != 'inner' else .3); c_ = mix(c_, c_ * V(1.2, .95, .5) + HON * .30, w * (P[:, 1] > 1.2)); rb = smooth(.22, .06, s_) if nm in ('crown', 'sproutl') else 0 * t; c_ = mix(c_, X('#f4fbb0'), rb * .35); em = c_ * (.05 + .10 * smooth(.4, 1., t))[:, None]
    elif nm == 'trunk': a = x * 2 * pi; g = noise3(np.c_[np.cos(a) * 1.6, np.sin(a) * 1.6, t * 8.], 2.4, 3); c_ = ramp(['#1d1a2c', '#41303e', '#7a5550', '#c08f6a'], np.clip(.42 + 1.2 * (g - .5) + .1 * N[:, 1], 0, 1)); c_ = mix(c_, c_ * V(1.3, 1., .6) + HON * .25, smooth(.1, .9, N @ SUN) * .8); c_ = mix(c_, X('#5fae45'), smooth(.45, .9, N[:, 1] + .5 * (g - .5)) * .7); hm = hm + .004 * (g - .5)
    elif nm == 'root': a = x * 2 * pi; g = noise3(np.c_[np.cos(a) * 1.4, np.sin(a) * 1.4, t * 9.], 2.2, 3); c_ = ramp(['#1d1a2c', '#4a3440', '#7a5a48', '#6f9a3a', '#a8dc4a', '#e8f88a'], np.clip(t * .95 + .30 * (g - .5) + .02, 0, 1)); v1 = np.abs(noise3(np.c_[np.cos(a) * 1.4, np.sin(a) * 1.4, t * 9], 1., 2) - .5); v2 = np.abs(noise3(np.c_[np.cos(a) * 2.6 + 5, np.sin(a) * 2.6, t * 14], 1., 2) - .5); th = smooth(1., .7, t) * smooth(.0, .06, t); sv = np.clip(smooth(.024, .006, v1) + .5 * smooth(.017, .004, v2), 0, 1) * th; so = smooth(.12, .0, v1) * th; c_ = c_ * (.80 + .4 * noise3(np.c_[np.cos(a) * 5, np.sin(a) * 5, t * 16], 1., 2))[:, None]; c_ = mix(c_, X('#c87a34'), so * .40); c_ = mix(c_, X('#ffc65a'), sv); em = X('#ffb03a') * (sv * .9 + so * .08)[:, None] + c_ * (.12 * smooth(.5, 1., t))[:, None]; hm = hm + .004 * (g - .5)
    elif nm == 'claw': a = x * 2 * pi; g = noise3(np.c_[P[:, 0] * 8, t * 1.6, P[:, 1] * 8], 4.6, 3); c_ = ramp(['#241a2c', '#4a3440', '#94705a', '#e4bc84', '#fff0c0'], np.clip(t * .92 + .34 * (g - .5) + .04, 0, 1)); v1 = np.abs(noise3(np.c_[P[:, 0] * 9 + 4, t * 2.6, P[:, 2] * 1.6], 3.2, 2) - .5); th = smooth(.90, .35, t) * smooth(.0, .1, t); ln = smooth(.024, .006, v1) * th; c_ = mix(c_, X('#c87a34'), smooth(.12, .0, v1) * th * .40); c_ = mix(c_, X('#ffc65a'), ln); em = X('#ffb03a') * (ln * 1.1)[:, None] + HON * (smooth(.7, 1., t) * .22)[:, None]; hm = hm + .003 * (g - .5); ro = one * .5
    elif nm == 'stone': g = noise3(P, 11., 4); cr = smooth(.035, .008, np.abs(noise3(P + 7, 7., 3) - .5)); c_ = ramp(['#2f3a4c', '#5a6a78', '#93a3a0', '#cfd4bc'], np.clip(.42 + 1.3 * (g - .5) + .22 * N[:, 1], 0, 1)); c_ = c_ * (1 - .45 * cr)[:, None]; c_ = mix(c_, X('#4f9a3c'), smooth(.35, .75, N[:, 1] + .9 * (noise3(P, 16., 2) - .5)) * .85); hm = hm + .010 * (g - .5) - .004 * cr; ro = one * .85
    elif nm == 'water': c_, cl, rg = water_(x, t); em = c_ * (.12 + .30 * cl + .25 * rg)[:, None]; hm = hm + .0025 * rg; ro = one * .12
    elif nm == 'fall': g = noise3(np.c_[x * 5, t * 9, P[:, 0] * 9], 1., 3); c_ = mix(ramp(['#3fc8b4', '#8fecd4', '#c8fff0', '#f4fffc'], np.clip(t * .7 + .8 * (g - .4), 0, 1)), X('#ffffff'), smooth(.58, .78, g) * .8); em = c_ * .30; ro = one * .15
    elif nm == 'cloth': k = ((np.floor(x * 6) + np.floor(t * 6)) % 2); c_ = mix(X('#fff4e0'), X('#e8628e'), k * .9)
    elif nm == 'lamp': q = x * 5; rb = smooth(.10, .02, np.abs((q + .5) % 1 - .5)); nt = smooth(.075, .02, np.abs(noise3(P, 34., 2) - .5)); k = smooth(.0, .30, t) * smooth(1., .62, t); c_ = ramp(['#ff7a2e', '#ffa63c', '#ffd766', '#fff3b4'], np.clip(.12 + k * .95 - .12 * noise3(P, 9., 2), 0, 1)); c_ = mix(c_, X('#e2541e'), np.maximum(rb, nt * .5) * .65); em = c_ * (.35 + .60 * k ** 2)[:, None]
    elif nm == 'moth': k = np.hypot((x - .5) * 2.2, (t - .62) * 2.6); c_ = ramp(['#d4ffd0', '#8fe8b0', '#3fb898'], np.clip(t * .8 + .3 * s_, 0, 1)); c_ = mix(c_, X('#fff6c0'), smooth(.42, .30, k)); c_ = mix(c_, X('#f07aa8'), smooth(.22, .12, k)); em = c_ * .55
    return c_, hm, ro, em
def oldskin(P, N):   # his own skin: worn wood on the face, moss on the rest (skin above is the one of the young ones)
    c_, hm, ro, em = skin0(P, N); f = np.c_[np.abs(P[:, 0]), P[:, 1:]]; pl, _ = plate((P - K.hc) / H, P); hd_ = hand(f); m = 1 - np.maximum(pl, hd_); g, ring, cr = grain(P); ns = smooth(1.06, .92, np.linalg.norm((hq((P - K.hc) / H) - V(0, -.050, .384)) / V(.054, .037, .044), axis=1)); pb = smooth(.0, .15, np.abs(noise3(P, 58., 2) - .5)); c_ = c_ * (1 + ns * (.55 * (pb - .62) + .35 * (noise3(P, 16., 2) - .5)))[:, None]; hm = hm + ns * (.0075 * (pb - .5) + .004 * (noise3(P, 130., 2) - .5)); return c_, hm + (.0060 * (g - .5) - .0016 * ring - .0060 * cr) * pl + .011 * (noise3(P, 110., 3) - .5) * m + .006 * (noise3(P * V(1, 1, .22), 62., 3) - .5) * hd_, ro * 0 + lerp(.76, .88, m), em
K._skin, K._pal = oldskin, pal; K.shade = (.50, .58, .62); K.alive = .08
# ------------------------------------------------------------------ pose: he has half sat up, one hand on the ground, the other calls the stones
PO = {}
def step(side, J, names, d, tilt=(0, 0, 0)):
    from scipy.optimize import minimize
    m = V(1 if side == 'R' else -1, 1, 1); A, E, W = [q * m for q in J]; T = W + V(*d); ro = lambda a: Rotation.from_euler('xyz', a)
    def f(a): R1, R2 = ro(a[:3]), ro(a[3:]); e_ = A + R1.apply(E - A); w = e_ + (R2 * R1).apply(W - E); return 400 * ((w - T) ** 2).sum() + .02 * (a ** 2).sum() + 6 * max(0, (E - e_)[0] * m[0] - .02) ** 2
    a = minimize(f, np.zeros(6), method='BFGS').x; R3 = ro(tilt) * (ro(a[3:]) * ro(a[:3])).inv(); PO[names[0] + side] = list(a[:3]); PO[names[1] + side] = list(a[3:]); PO[names[2] + side] = list(R3.as_euler('xyz'))
step('L', (S_, E_, W_), ('fa', 'fb', 'fc'), (-.10, .46, .06), (-.62, -.25, .22)); step('R', (S_, E_, W_), ('fa', 'fb', 'fc'), (.02, 0, .10))
K.pose = dict(neck=[-.02, .10, 0], head=[.02, .16, -.05], **PO)
if os.environ.get('COUNT'):
    from collections import Counter
    C_ = Counter()
    for (q, g, sl), mt, bn, mi in K.parts: C_[list(K.pi)[int(np.asarray(sl)[0, 0] // 2)]] += len(g) * (2 if mi else 1)
    print(C_, sum(C_.values()), len(b.p))
# ------------------------------------------------------------------ alive in the game: moss, beard, tree and falling water move by themselves; blossoms where he sets his hands
from wonder import wonder
wonder(K, flow=['moss', 'beard', 'grass', 'crown', 'fall'], trace='blossoms', power='fcL', reach=.42)
U0_ = kit.unwrap
def unwrap(v, f, n, tex):   # the great paws stand nearest to you: their skin gets finer paint than the back
    w = v.copy()
    for c_ in (at_h, at_f):
        for sg in (1, -1): o = c_ * V(sg, 1, 1); w += (v - o) * (.75 * smooth(.50, .32, np.linalg.norm(v - o, axis=1)))[:, None]
    return U0_(w, f, n, tex)
kit.unwrap = unwrap
K.save(res=.0085, tris=25000, head_tex=2.4)
