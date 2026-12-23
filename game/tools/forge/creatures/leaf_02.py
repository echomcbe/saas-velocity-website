"""LEAF 2. TARROWMOSS, the hill that woke up.

One idea: a hill sat up one evening, yawned, and turned out to be somebody. The evening stayed up there with him.
Power: the late sun, stored in the pond on his shoulder, it runs down his arms as honey light into the root claws; roots shoot up before them, wind round boulders and lift them out of the ground, Branch Hook and Tripod Drop

What is magic about it (the magic is a landscape)
  the hill       no back but a real hill: living meadow, orchids, and one old oak bent by a wind that blows only up there.
  the evening    up there it is always late afternoon: low honey light from one side and long shadows, whatever the time is down here.
  the pond       lies tilted on his shoulder and does not run out. It mirrors a sunset that nobody else can see. One thin thread falls over his side and turns into moths before it reaches the ground.
  the oak        bears the evening as fruit: pods full of honey light, the seed of the next hill (his story).
  root claws     his hooks are old roots. Where he sets them down the ground wakes: roots climb and carry stones as if they weighed nothing.
  the face       heartwood and river clay under a hood of moss, brows of fern that reach past his head, the evening in his eyes.
What is still a giant sloth: the huge arched back on heavy haunches, long arms with three hooks, dark sweeps through the eyes, the slow smile, moths in the fur.
The ring: the forgotten wreath of fern and orchid on his brow.
Colour: lime moss, teal shade, orchid pink, honey light. Light: the pond and the fruit; the claws answer it."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.spatial.transform import Rotation
import hero
K = Beast('leaf_02'); GLOW = '#ffc65a'; b = K.b; B = b.bone; X = hexc; pi = np.pi; rr = np.random.default_rng(22)
MOSS = ['#06363c', '#0c5c50', '#2f8f45', '#8cc63c', '#dcee7a']; HON = X('#ffc65a')
for n in ('moss', 'hood', 'beard', 'grass', 'fern', 'crown', 'inner', 'trunk', 'root', 'sproutl', 'stone', 'cloth', 'claw'): K.pal(n, ['#2f8f45', '#8cc63c'], rough=.7)
K.pal('petal', ['#fff0f4', '#f6b2cc', '#e87aa8', '#d95c94'], rough=.55); K.pal('lip', ['#ffd24a', '#c2286c', '#e64d8c'], rough=.5); K.pal('heart', ['#ff9d1f', '#ffd24a', '#fff0a0'], glow=(.35, .8))
K.pal('water', ['#ff9a5a', '#ffd76a'], glow=.4, rough=.08); K.pal('fall', ['#ffd76a', '#ff9ab0'], glow=.4, rough=.1); K.pal('lamp', ['#ff7a3a', '#ffd76a', '#ff7a3a'], glow=.9); K.pal('string', ['#5a3a2a', '#5a3a2a']); K.pal('moth', ['#eaffc0', '#a8f0a0', '#5fd0a0'], glow=.5); K.pal('spark', ['#ffe9a0', '#fff6d0'], glow=1.)
K.SHAPES = dict(K.SHAPES, orchid=([0, .18, .5, .8, 1], [.16, .60, 1., .78, .06]), broad=([0, .2, .55, .82, 1], [.14, .74, 1., .80, .22]))
# ------------------------------------------------------------------ body: a hill on heavy haunches, propped on two long arms
K.S, K.L, K.H = 1.3, .6, .98; H = K.H; K.hc = V(0, 1.30, .98); NK = V(0, 1.26, .52); K.nk = [NK, K.hc]; K.nb = NK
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
e('head', (0, .050, -.040), (.215, .205, .220), .06); e('head', (0, -.015, .100), (.185, .155, .125), .06); e('head', (.112, -.072, .095), (.084, .088, .095), .05); c('head', (.020, .118, .196), (.158, .050, .140), .032, .034, .050); e('head', (0, .020, .205), (.034, .070, .045), .04)
e('head', (0, -.070, .205), (.106, .064, .085), .045); e('head', (0, -.036, .278), (.042, .030, .028), .018); e('head', (.027, -.042, .274), (.026, .024, .026), .012); b.cut('head', h(.024, -.044, .304), V(.010, .008, .013) * H, .008 * H, rot(0, 0, -24))
e('jaw', (0, -.142, .165), (.096, .044, .098), .045); K.mouth(-.118, .13, .36, .0015, .13, 0., -.034); b.p[-5:] = []; del K.mz
b.cut('head', h(.100, .010, .266), V(.078, .056, .046) * H, .030 * H, rot(0, 26)); b.ell('head', h(.096, .008, .174), V(.082, .070, .054) * H, .012 * H)
EY_ = [(-1.00, -.06), (-.66, .17), (-.08, .25), (.50, .15), (1.04, -.14), (.82, -.40), (.32, -.55), (-.26, -.55), (-.78, -.36)]
K.decal((.098, .008, .230), (.42, -.02, .90), .078, EY_, -16, .012, dict(top='#e0568c', low='#ffc850', pupil='#0a2a30', lash='#06262c', slit=.50, tall=.50, iris=(.0, -.12, .64), edge=.045, glow=.25))
def evening_eye(x, y, shape, base=hero.eye_paint, **k):
    """The evening in his eye: a pink sky that runs into honey at the horizon, under a heavy lid."""
    c_, e_ = base(x, y, shape, **dict(k, spark=0., pupil=k['low'], slit=.01)); ins = smooth(.0, -.12, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape)); ix, iy, ir = k['iris']; r = np.hypot((x - ix) / ir, (y - iy) / ir); an = np.arctan2(y - iy, x - ix); q = (y - iy) / ir
    I = np.stack([np.interp(q + .05 * np.sin(x * 14), [-1, -.45, .0, .45, 1.], [X(z)[i] for z in ('#fff0a8', '#ffd45a', '#ffa648', '#e8748c', '#9a4a8a')]) for i in range(3)], -1); I = I * (1 + .16 * np.sin(an * 34) * smooth(.50, .85, r) * smooth(1.1, .9, r))[..., None]; I = mix(I, X('#0c3a40'), smooth(.88, 1.06, r)); pu = smooth(1.12, .86, np.hypot((x - ix) / (k['slit'] * ir), (y - iy) / (k['tall'] * ir))); I = mix(I, X(k['pupil']), pu); rgb = mix(c_[..., :3], I, ins); from eyes import alive
    return alive(np.dstack([rgb, c_[..., 3:]]), e_ * 0 + I * (ins * (1 - pu) * .25 * smooth(1.1, .8, r))[..., None], x, y, iris=(ix, iy, ir), pupil=(k['slit'], k['tall']), calm=.6, edge=k['edge'])
hero.eye_paint = evening_eye; eyes0 = K._eyes
def eyes(*a, **k):   # the eye lies on the skin in both corners too, only the middle of the upper lid may cover it
    from scipy.ndimage import gaussian_filter
    o = eyes0(*a, **k); e_ = K.dec[0]; v = np.array(o['v'], float); nx, ny = 49, 37; n = nx * ny; p = v[:n]; xy = np.c_[(p - e_['o']) @ e_['u'], (p - e_['o']) @ e_['v']] / e_['z']; dep = (K.drop(K.b.arrays(), p, e_['d']) - p) @ e_['d'] + .0030
    top_ = np.interp(xy[:, 0], e_['shape'][:5, 0], e_['shape'][:5, 1]); w = np.maximum(smooth(.30, .60, np.abs(xy[:, 0] - .05)), smooth(.02, .14, top_ - xy[:, 1])) * (poly(xy[:, 0], xy[:, 1], e_['shape']) < .10); up = np.clip(dep, 0, .03) * w; up = np.maximum(up, gaussian_filter(up.reshape(ny, nx), 1.4).ravel())
    v[:n] += e_['d'] * up[:, None]; v[n:2 * n] += e_['d'] * V(-1, 1, 1) * up[:, None]; return dict(o, v=v, rough=.85)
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
def flats(items, pal, bone, mir=False, thick=.0022):
    """Many small pointed leaves as one light mesh: (root, direction, normal, length, half width)."""
    vv, ff, tt, xx = [], [], [], []
    for k, (o, d, n, l, w) in enumerate(items): d = unit(d); n = unit(n - d * np.dot(n, d)); q = np.cross(d, n); pts = np.array([o, o + d * l * .40 + q * w, o + d * l * .44 + n * w * .40, o + d * l * .40 - q * w, o + d * l - n * l * .12]); vv.append(np.vstack([pts, pts - n * thick])); g = np.array([[0, 2, 1], [0, 3, 2], [1, 2, 4], [2, 3, 4]]); g2 = np.vstack([g, g[:, ::-1] + 5]); z = pts[g[0]]; g2 = g2 if np.cross(z[1] - z[0], z[2] - z[0]) @ n > 0 else g2[:, ::-1]; ff.append(g2 + 10 * k); tt.append(np.tile([.05, .45, .40, .45, 1.], 2)); xx.append(np.tile([0, 1, .5, 1, .5], 2))
    mesh(np.vstack(vv), np.vstack(ff), np.concatenate(tt), np.concatenate(xx), pal, bone, mir)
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
PC, PN = ground(.40, .20); PN = unit(PN * .5 + V(.46, .42, .66)); PC = PC + PN * .050; PU = unit(np.cross(V(0, 1, 0), PN)); PW = np.cross(PN, PU); pe = lambda a, r=1., z=0.: PC + (PU * np.cos(a) * .245 + PW * np.sin(a) * .200) * r * (1 + .07 * np.sin(2 * a + 1) + .05 * np.sin(3 * a)) + PN * z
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
def wet_(Q): return min(np.linalg.norm(Q[:, None] - PCW[None], axis=2).min(0)[:20].min() - .20, np.linalg.norm(Q[:, None] - PCW[None], axis=2).min(0)[20:].min() - .07) < 0
for row, (el, L_, W, cnt, off) in enumerate(((47, .40, .100, 9, .040), (30, .46, .108, 10, .032), (12, .46, .110, 10, .025), (-8, .42, .106, 10, .018), (-30, .36, .100, 9, .012))):
    for i in range(cnt):
        ph = np.interp(i + (.5 if row % 2 else .12), [0, cnt], [26 if row < 3 else 50, 180]); q, g = np.radians(ph), np.radians(el + rr.uniform(-4, 4)); z0 = -.26 + .10 * np.cos(q); p, n = K.hit(V(0, 1.02, z0), V(np.sin(q) * np.cos(g), np.sin(g), np.cos(q) * np.cos(g)), 1.3)
        if p[0] < .03: p[0] = .03
        k = rr.uniform(.86, 1.14); bn = 'chest' if p[2] > .10 else 'spine' if p[1] > .75 else 'hips'; drape(p, n, V(n[0] * .15, -1, -.16), L_ * k, W * rr.uniform(.85, 1.15), 'moss', bn, off, True, rr.uniform(-1, 1) * .035)
for x, z in ((.32, .40), (.45, .22), (.45, .48), (.58, .34)): p, n = K.hit(V(x, .95, z), V(.12, 1, .05), 1.); drape(p, n, V(.8, -.7, .15), .34, .088, 'moss', 'chest', .040, True, rr.uniform(-1, 1) * .02)
def sleeve(a, c_, ts, angs, L_, W, bone, off=.012):
    T = unit(c_ - a); u = unit(np.cross(T, V(0, 0, 1.))); u = u if u[0] > 0 else -u; f_ = np.cross(u, T); f_ = f_ if f_[2] > 0 else -f_
    for i, t in enumerate(ts):
        for an in angs:
            an = np.radians(an + (25 if i % 2 else 0)); d = u * np.cos(an) + f_ * np.sin(an); o = lerp(a, c_, t); p, n = K.hit(o, d, .5)
            if np.linalg.norm(p - o) > .32: continue
            rear = smooth(.2, -.9, np.sin(an)); drape(p, n, T * .7 + V(0, -.7, -.25 * rear), L_ * (1 + .5 * rear) * rr.uniform(.9, 1.1), W, 'moss', bone, off + .010 * (len(ts) - i), True, rr.uniform(-1, 1) * .015, .012)
sleeve(S_, E_, (.80, .42, .10), (-110, -60, -10, 40, 90), .30, .070, 'faR'); sleeve(E_, W_, (.42, .06), (-120, -72, -24, 24, 72, 120), .22, .054, 'fbR'); sleeve(N_, F_, (.05,), (-60, -10, 40, 90, 140), .24, .062, 'bbR')
for t, r_ in ((.80, .26), (.45, .32), (.12, .34)):
    for k in range(4): a = (k + .5 * (.3 < t < .5)) * .9; o = lerp(TL[0] + V(0, .05, .10), TL[3], t); p, n = K.hit(o, V(np.sin(a), np.cos(a), 0), .5); drape(p, n, V(0, -.25, -1.), r_, .070, 'moss', 'tail1' if t > .3 else 'hips', .012, p[0] > .01)
for i, (y, z) in enumerate(((.58, .60), (.78, .68), (.98, .74))):   # breast
    for k in range(4): x = (k + .5 * (i % 2)) * .135; p, n = K.hit(V(x, y, .15), V(x * .5, 0, 1.), .9); drape(p, n, (x * .3, -1., .05), .32, .078, 'moss', 'chest', .014 + .010 * i, p[0] > .02, rr.uniform(-1, 1) * .02 * (k > 0))
# hood and beard frame the face
for i, (zq, L_, w, off) in enumerate(((-.17, .36, .066, .020), (-.05, .32, .056, .030), (.055, .22, .040, .034))):
    for an in np.linspace(24 + 9 * (i % 2), 150, 8 - i): a = np.radians(an); p, n = K.hit(h(0, -.01, zq), V(np.sin(a), np.cos(a), 0), .4); drape(p, n, (np.sin(a) * .45, -1., -.35 + .35 * (i == 2)), L_ * (1 + .25 * (an > 110)) * rr.uniform(.9, 1.1), w, 'hood', 'head', off * .6, True, rr.uniform(-1, 1) * .015, .014)
for k, (x, z, L_, W) in enumerate(((.0, .238, .44, .026), (.028, .232, .38, .022), (.055, .215, .42, .026), (.082, .188, .34, .022), (.104, .155, .38, .026), (.126, .115, .30, .024), (.140, .070, .34, .028), (.014, .17, .46, .030), (.050, .14, .42, .030), (.090, .10, .38, .030), (.0, .09, .36, .034), (.045, .05, .34, .034))):
    p, n = K.hit(h(x, -.12, z), V(x * 3, -1, .10), .3); w = rr.uniform(-.03, .03); lock([p - n * .02, p + V(x * .3 + w * .3, -L_ * .30, .034), p + V(x * .5 - w, -L_ * .64, .012 + w * .5), p + V(x * .35 + w, -L_, -.030)], V(x * 5, .1, 1), W, 'beard', 'head', x > 0, .55, 9, 6, ([0, .15, .4, .7, .9, 1], [.7, 1., .90, .56, .24, .01]))
for d, L_, w, y0 in ((V(.86, .52, .06), .50, .125, .090), (V(.95, .16, -.10), .36, .095, .060)): p, n = K.hit(h(.085, y0, .06), V(.25, .1, 1), .4); frond(p + V(0, .004, .008), d, V(-.10, -.15, 1), L_, w, 'head', True, -.16, 11, 'fern', -.22)   # the brows
# ------------------------------------------------------------------ the forgotten wreath
RC, RR, RA = h(0, .245, -.030), .235 * H, unit(V(0, .85, .53)); RU = unit(V(0, 0, 1.) - RA * RA[2]); ringp = lambda a, r=1.: RC + (V(1, 0, 0) * np.sin(a) + RU * np.cos(a)) * RR * r
for k in range(3): tube([ringp(a) + (unit(ringp(a) - RC) * np.cos(a * 5 + k * 2.094) + RA * np.sin(a * 5 + k * 2.094)) * .024 for a in np.linspace(0, 2 * pi, 60)], [.022] * 4, 'root', 'head', 60, 6, False, .3, .7)
its = []
for i in range(90): a = i / 90 * 2 * pi; o = unit(ringp(a) - RC); q = i * 2.4; n = o * np.cos(q) + RA * np.sin(q); T = np.cross(RA, o) * (1 if i % 2 else 1); its.append((ringp(a) + n * .036, T * .8 + n * .75, n, rr.uniform(.060, .095), rr.uniform(.020, .028)))
flats(its, 'crown', 'head')
for a in (.80, 2.4, 3.2, 4.0, 5.45): o = unit(ringp(a) - RC); frond(ringp(a) + RA * .03, o * .6 + RA * .8, o * -.3 + RA, .22, .070, 'head', False, -.35, 7)
for a, s_, tw in ((.52, .108, .2), (.02, .078, -.3), (1.12, .080, .5), (1.72, .064, .1), (4.5, .066, .2), (5.18, .086, -.4), (5.72, .096, .3)): o = unit(ringp(a) - RC); fc = o * .8 + RA * .55; orchid(ringp(a) + unit(fc) * .045, fc, s_, 'head', False, tw)
# ------------------------------------------------------------------ the landscape
its = []
for i in range(300):
    a, r = i * 2.39996, np.sqrt((i + .5) / 300); x, z = np.sin(a) * r * .60, -.28 + np.cos(a) * r * .78; p, n = ground(x, z); ed = smooth(.6, 1., r)
    if p[1] < 1.42: continue
    for k in range(3): d = unit(n + V(0, .5, 0) + VR * .35 + V(rr.uniform(-.5, .5), 0, rr.uniform(-.5, .5)) * (.6 + ed)); its.append((p - n * .01, d, unit(np.cross(d, V(rr.uniform(-1, 1), .1, rr.uniform(-1, 1)))), rr.uniform(.050, .105) * (1 + .3 * ed), .0085))
flats(its, 'grass', 'spine')
for x, z, s_, a0 in ((-.30, .18, 1.0, -.5), (.44, -.44, 1.1, 1.5), (-.44, -.36, 1.0, -1.6), (.20, -.88, 1., 2.8), (.56, -.10, .9, 1.4)):
    p, n = ground(x, z)
    for k in range(4): a = a0 + (k - 1.5) * .75; frond(p, V(np.sin(a), 0, np.cos(a)) * .8 + n * .9, n, .30 * s_ * (1 - .12 * abs(k - 1.5)), .092 * s_, 'spine', False, -.55, 8)
for x, z, s_ in ((.06, .32, .070), (-.14, .28, .080), (.60, .12, .078), (.52, -.30, .084), (.36, -.66, .070), (-.40, .02, .076), (.24, -.02, .060)):
    p, n = ground(x, z); t_ = p + n * rr.uniform(.10, .15) + V(0, .02, 0); tube([p, lerp(p, t_, .6) + V(.01, 0, .01), t_], [.007, .006, .005], 'sproutl', 'spine', 6, 5); orchid(t_, n * .4 + V(x * .6 + .2, .15, .8), s_, 'spine', False, rr.uniform(-.4, .4))
# the pond on his shoulder
ra, aa = np.linspace(0, 1, 9), np.linspace(0, 2 * pi, 37); v = np.array([pe(a, r) for r in ra for a in aa]); F = np.array([q for i in range(8) for j in range(36) for q in ([i * 37 + j, i * 37 + j + 1, (i + 1) * 37 + j], [i * 37 + j + 1, (i + 1) * 37 + j + 1, (i + 1) * 37 + j])]); z = v[F[80]]; F = F if np.cross(z[1] - z[0], z[2] - z[0]) @ PN > 0 else F[:, ::-1]; mesh(v, F, .5 + .5 * ((v - PC) @ PW) / .19, .5 + .5 * ((v - PC) @ PU) / .25, 'water', 'spine', False)
for i in range(19):
    a = LA + .30 + i / 18 * (2 * pi - .60); k = rr.uniform(.75, 1.2); egg(pe(a, 1.06, -.012), V(.046, .034, .040) * k, 'stone', 'spine', False, PN + rr.normal(size=3) * .3, 6, 8, .22, i)
its = []
for i in range(60): a = LA + .35 + rr.uniform(0, 1) * (2 * pi - .7); o = unit(pe(a) - PC); d = unit(PN + o * rr.uniform(.1, .8) + V(0, .3, 0)); its.append((pe(a, 1.16, -.02), d, unit(np.cross(d, rr.normal(size=3))), rr.uniform(.06, .12), .009))
flats(its, 'grass', 'spine')
for a, r_, s_ in ((2.2, .45, .040), (3.3, .62, .032), (1.2, .55, .034)): p = pe(a, r_, .003); leafg([p - PU * s_, p, p + PU * s_], PN, s_ * .95, 'sproutl', 'spine', False, .02, .0, .0, 2, 7, 5, ([0, .15, .5, .85, 1], [.1, .75, 1., .75, .1]), .002)
orchid(pe(2.0, .45, .012), PN, .042, 'spine', False, .3)
# one thin thread runs over his side and falls; it never lands
leafg(WF, WN, .050, 'fall', 'spine', False, -.20, .0, .06, 5, 36, 7, ([0, .1, .25, .5, .72, .88, 1.], [1.0, .95, .80, .95, .90, .55, .06]), .003)
for o, k in ((.055, 0), (-.050, 1)): leafg([WC[j] + V(-.4, 0, .75) * o * np.interp(j, [16, 34, 58], [.4, 1., 1.3]) for j in ((16, 26, 38, 50), (22, 32, 42, 55))[k]], WN, .013, 'fall', 'spine', False, .0, .0, .1, 3, 16, 3, ([0, .3, .7, 1], [.1, 1., .8, .0]), .002)
for i in range(16): u = rr.uniform(.62, 1.06); p = WC[int(min(1, u) * 59)] + rr.normal(size=3) * .035 * (1 + 2 * max(0, u - .8)) + V(0, -.5 * max(0, u - .95), 0); egg(p, V(.75, 1.4, .75) * rr.uniform(.006, .012), 'spark', 'spine', False, (0, 1, 0), 4, 6)
# the oak, bent by a wind that blows only up here
tp, tn = ground(-.04, -.36); TR = [tp - V(0, .08, 0), tp + V(.0, .14, .0) - VR * .03, tp + V(0, .32, 0) - VR * .02, tp + V(0, .47, .02) + VR * .07, tp + V(0, .56, .02) + VR * .22]; TT_, _, _ = tube(TR, [.115, .074, .060, .050, .030], 'trunk', 'spine', 30, 11, False, 0., 1., .10, 1.4)
for a, l, r in ((.5, .34, .040), (1.5, .38, .044), (2.6, .30, .036), (3.7, .32, .036), (4.7, .38, .042), (5.7, .30, .036)):
    q = []
    for t in (0., .25, .5, .78, 1.): d = l * t; x, z = tp[0] + np.sin(a + .5 * t) * (d + .03), tp[2] + np.cos(a + .5 * t) * (d + .03); g, n = ground(x, z); q.append(g + n * (.085 * (1 - t) ** 2 + .008 - .02 * t))
    tube(q, [r * 1.25, r, r * .74, r * .46, r * .10], 'trunk', 'spine', 12, 7, False, 0, 1, .06)
PF = [(VR * .06 + V(0, .74, -.02), .220), (VR * .26 + V(0, .72, -.04), .190), (VR * .45 + V(0, .66, .0), .155), (VR * .62 + V(0, .58, .02), .118), (VR * .76 + V(0, .50, .03), .080), (VR * -.15 + V(0, .64, .06), .150), (VR * .16 + V(0, .60, .18), .150), (VR * .22 + V(0, .58, -.22), .165), (VR * .40 + V(0, .54, .16), .110)]
for o, r in PF[2:]: tube([TT_[20], lerp(TT_[24], tp + o, .55) + V(0, -.03, 0), tp + o - V(0, r * .3, 0)], [.028, .020, .010], 'trunk', 'spine', 9, 6, False)
its = []
for o, r in PF:
    c_ = tp + o; egg(c_, V(1, .72, 1) * r * .90, 'inner', 'spine', False, (0, 1, 0), 7, 11, .12); m = int(1250 * r * r + 22)
    for i in range(m): y = 1 - 1.80 * (i + .5) / m; a = i * 2.39996; n = V(np.sqrt(1 - y * y) * np.cos(a), y, np.sqrt(1 - y * y) * np.sin(a)); p = c_ + n * V(1, .76, 1) * r * rr.uniform(.86, .98); its.append((p, VR * .9 + V(n[0], -.35 + .3 * (y < 0), n[2]) * .45 + n * .25 + rr.normal(size=3) * .22, n + V(0, .3, 0), rr.uniform(.075, .110), rr.uniform(.024, .032)))
flats(its, 'crown', 'spine')
# a branch over the pond; the oak bears pods full of evening light
BR_ = [TT_[15], tp + V(.10, .40, .14), tp + V(.24, .46, .32), tp + V(.40, .42, .46)]; BC_, _, _ = tube(BR_, [.036, .028, .020, .008], 'trunk', 'spine', 22, 7, False)
def pod(p, s_, bone, line):
    """A ripe pod: heart shaped, five ribs, a fine tip, light inside. p: its middle."""
    pr = np.array([(0, 1.), (.42, .98), (.80, .78), (1., .40), (.96, .0), (.74, -.42), (.42, -.80), (.16, -1.10), (0, -1.42)]); m = 15; t = np.arange(m) / m * 2 * pi; v = np.stack([np.outer(pr[:, 0] * .86, np.cos(t) * (1 + .09 * np.cos(5 * t))), np.outer(pr[:, 1], np.ones(m)), np.outer(pr[:, 0] * .86, np.sin(t) * (1 + .09 * np.cos(5 * t)))], 2).reshape(-1, 3) * s_ + p; n_ = len(pr); F = np.array([q for i in range(n_ - 1) for j in range(m) for q in ([i * m + j, i * m + (j + 1) % m, (i + 1) * m + j], [i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j])]); mesh(v, F, np.repeat(np.linspace(0, 1, n_), m), np.tile(np.arange(m) / m, n_), 'lamp', bone, False)
    top = p + V(0, s_, 0); tube([line, lerp(line, top, .5) + V(.008, 0, .004), top], [.0055, .0045, .0060], 'sproutl', bone, 5, 4)
    for k in range(3): a = k * 2.1 + p[0] * 9; o = V(np.cos(a), 0, np.sin(a)); leafg([top, top + o * s_ * .62 + V(0, .10 * s_, 0), top + o * s_ * 1.15 - V(0, .42 * s_, 0)], V(0, 1, 0) + o * .5, s_ * .34, 'sproutl', bone, False, .1, .1, .0, 2, 5, 5, ([0, .3, .7, 1], [.3, 1., .7, .0]), .002)
for j, l, s_ in ((9, .10, .050), (15, .13, .058), (21, .09, .046)): pod(BC_[j] - V(0, l + s_, 0), s_, 'spine', BC_[j])
for o, l, s_ in ((VR * .66 + V(0, .50, .06), .12, .046), (VR * .44 + V(0, .50, .16), .14, .052), (VR * -.18 + V(0, .54, .10), .12, .046)): pod(tp + o - V(0, l, 0), s_, 'spine', tp + o + V(0, .03, 0))
# ------------------------------------------------------------------ the claws call: stones rise, roots carry them. The stones circle him in the game, the roots are for the picture
def stone(c_, r, bone, sd):
    egg(c_, V(1, .82, .95) * r, 'stone', bone, False, unit(V(.2 * np.sin(sd), 1, .2 * np.cos(sd))), 10, 14, .30, sd); its = []
    for i in range(int(26 + 150 * r)): a = i * 2.39996; q = np.sqrt((i + .5) / (26 + 150 * r)) * .80; d = V(np.sin(a) * q, np.sqrt(1 - q * q), np.cos(a) * q); its.append((c_ + d * V(1, .82, .95) * r * .97, d + V(0, .4, 0) + rr.normal(size=3) * .25, unit(np.cross(d, rr.normal(size=3))), rr.uniform(.045, .085) * (.6 + 2.5 * r), .010))
    flats(its, 'grass', bone)
    for k in range(3): a = k * 2.1 + sd; p = c_ + V(np.sin(a) * .5, -.66, np.cos(a) * .5) * r; tube([p, p + V(np.sin(a) * .10, -.55, np.cos(a) * .1) * r, p + V(np.sin(a + 1) * .25, -1.15, np.cos(a + 1) * .25) * r], [.10 * r, .06 * r, .008 * r], 'root', bone, 7, 5, False, .1, .6)
    a = np.linspace(0, 1.25 * 2 * pi, 22) + sd; tube([c_ + V(np.sin(q) * 1.02, -.25 + .50 * i / 21 + .10 * np.sin(q * 2), np.cos(q) * .98) * r for i, q in enumerate(a)], [.02 * r, .13 * r, .12 * r, .10 * r, .02 * r], 'root', bone, 30, 6, False, .25, 1.)
ST_ = [(V(-1.12, 1.30, .92), .190), (V(-1.36, .72, .62), .130), (V(-.80, 1.86, .96), .125), (V(-.42, .50, 1.62), .095), (V(1.02, 1.86, -.30), .110), (V(-.98, 1.90, -.62), .100)]
for i in range(6): f = -i * 2 * pi / 6; B(f'orb{i}', 'root', V(np.sin(f), 1.1, np.cos(f)))
for i, (c_, r) in enumerate(ST_): stone(c_, r, f'orb{i}', i * 1.7 + .4)
B('perch0', 'root', V(0, 0, 0))
def climb(g0, c_, r, r0, turns, amp, sd):
    """A root that breaks out of the ground, winds upward like a corkscrew and closes round a stone."""
    n = 60; t = np.linspace(0, 1, n); base = catmull([g0 - V(0, .06, 0), g0 + V(0, .16, 0), lerp(g0, c_, .5) + V(-.10 * np.sin(sd), .02, .10 * np.cos(sd)), c_ + V(0, -r * 1.1, 0)], n); a = t * turns * 2 * pi + sd; P = base + np.stack([np.sin(a), 0 * a, np.cos(a)], 1) * (amp * np.sin(pi * np.clip(t * 1.05, 0, 1)) ** .7)[:, None]; e0 = a[-1]; q = np.linspace(0, 1.1 * 2 * pi, 22)[1:]; W2 = np.array([c_ + V(np.sin(e0 + z) * 1.08, -.85 + 1.35 * i / 20, np.cos(e0 + z) * 1.04) * V(1, 1, 1) * r * V(np.interp(i, [0, 5, 20], [.55, 1., 1.0]), 1, np.interp(i, [0, 5, 20], [.55, 1., 1.0])) for i, z in enumerate(q)]); Q = np.vstack([P, W2]); C, T, R = tube(Q, [r0, r0 * .92, r0 * .80, r0 * .62, r0 * .42, r0 * .10], 'root', 'perch0', 66, 6, False, 0., 1., .10, 5)
    for k, j in enumerate(range(14, 80, 7)): j = int(j * 65 / 83); s_ = np.interp(j, [14, 64], [.075, .120]); o = unit(np.cross(T[j], V(np.cos(k * 2.4), .3, np.sin(k * 2.4)))); d = unit(o + T[j] * .7 + V(0, .3, 0)); leafg([C[j] + o * R[j] * .8, C[j] + d * s_ * .5 + V(0, .008, 0), C[j] + d * s_], V(0, .6, .5) + o * .4, s_ * .28, 'sproutl', 'perch0', False, .25, .25, .0, 3, 6, 5)
    return C
climb(V(-1.02, 0, 1.28), ST_[0][0], ST_[0][1], .062, 1.5, .10, .5); climb(V(-1.34, 0, .84), ST_[1][0], ST_[1][1], .046, 1.2, .07, 2.2); climb(V(-.66, 0, 1.16), ST_[2][0], ST_[2][1], .050, 2.1, .09, 4.); climb(V(-.30, 0, 1.70), ST_[3][0], ST_[3][1], .034, 1., .05, 1.2)
for (x, z), k in (((-1.02, 1.28), 1.2), ((-1.34, .84), 1.), ((-.66, 1.16), 1.), ((-.30, 1.70), .8), ((.60, 1.42), .8), ((.86, .60), .6)):   # broken ground and young grass where they came up
    for i in range(6): f = i * 1.05 + x * 5; r = rr.uniform(.08, .13) * k; egg(V(x + np.sin(f) * r, .010, z + np.cos(f) * r), V(.040, .026, .034) * k * rr.uniform(.6, 1.2), 'stone', 'perch0', False, V(np.sin(f) * .5, 1, np.cos(f) * .5), 5, 7, .3, i + x)
    its = []
    for i in range(22): f = i * 2.4; r = k * .17 * np.sqrt((i + .5) / 22); g = V(np.sin(f) * .4, 1, np.cos(f) * .4) + rr.normal(size=3) * .2; its.append((V(x + np.sin(f) * r, -.01, z + np.cos(f) * r), g, unit(np.cross(g, rr.normal(size=3))), rr.uniform(.08, .15) * k, .011))
    flats(its, 'grass', 'perch0')
# ------------------------------------------------------------------ moths: what the water turns into, and what has always lived in the moss
def moth(p, s_, bone, hd_, op=.6):
    f = unit(V(*hd_)); r = unit(np.cross(V(0, 1, 0), f)); u = np.cross(f, r); egg(p, V(.10, .42, .10) * s_, 'moth', bone, False, f, 5, 6)
    for sg in (-1, 1):
        o = r * sg * np.cos(op) + u * np.sin(op); leafg([p, p + (o * .55 + f * .30) * s_, p + (o * 1.05 + f * .38) * s_], u * np.cos(op) - r * sg * np.sin(op), s_ * .34, 'moth', bone, False, .0, .1, .0, 2, 6, 5, ([0, .2, .55, .85, 1], [.12, .55, 1., .85, .25]), .0015); leafg([p, p + (o * .40 - f * .25) * s_, p + (o * .72 - f * .52) * s_], u * np.cos(op) - r * sg * np.sin(op), s_ * .25, 'moth', bone, False, .0, .0, .0, 2, 5, 5, ([0, .3, .7, 1], [.12, .8, 1., .2]), .0015)
end = WC[-1]
for i, (o, s_) in enumerate(((V(.03, -.04, .05), .070), (V(.12, .10, .12), .085), (V(-.02, -.16, .16), .060), (V(.20, .26, .02), .095), (V(.10, -.10, -.06), .055))): moth(end + o, s_, 'spine', V(.5, .6, .4) + rr.normal(size=3) * .5, .5 + .3 * (i % 3))
for i, (p, s_) in enumerate(((V(.62, 2.34, .30), .085), (V(-.36, 2.42, .30), .075), (V(.05, 2.20, .55), .065), (V(.95, 2.05, .25), .075), (V(-.62, 2.10, .30), .065), (V(.92, 2.60, -.50), .070))): moth(p, s_, f'orb{i}', V(-.3, .3, .9) + rr.normal(size=3) * .6, .4 + .25 * (i % 3))
# ------------------------------------------------------------------ paint
hq = lambda q: np.c_[np.abs(q[:, 0]), q[:, 1:]]
sun = lambda P, N: smooth(-.05, .85, N @ SUN) * smooth(1.05, 1.75, P[:, 1])   # low light that only falls up there
def mossc(P, N, v): c_ = ramp(MOSS, np.clip(v, 0, 1)); s_ = sun(P, N); return mix(c_, c_ * V(1.12, .95, .60) + HON * .24, s_ * .80)
hgt = lambda P: np.interp(P[:, 1], [.1, .6, 1.1, 1.6, 2.1], [.20, .32, .46, .62, .72])
def base(A, N, q, P):
    g = noise3(P, 38., 3); big = noise3(P, 6., 2); v = hgt(P) + .42 * (g - .5) + .30 * (big - .5) + .10 * N[:, 1]; c_ = mossc(P, N, v); j = tp + V(0, .02, 0) - SUN * V(1, 0, 1) * .05; d = P - j; along_ = -(d @ unit(SUN * V(1, 0, 1))); across = np.abs(d @ unit(np.cross(SUN * V(1, 0, 1), V(0, 1, 0)))); sh = smooth(-.02, .05, along_) * smooth(.75, .55, along_) * smooth(1.15, .75, across / np.interp(along_, [0, .22, .30, .5, .7], [.05, .05, .15, .19, .08])) * smooth(1.5, 1.7, P[:, 1])
    return np.ones(len(P)), mix(c_, X('#0c5c50'), sh * .7), 0.
def dots(A, N, q, P): Q = P / .055; k = np.floor(Q); f = Q - k - .5; r_ = np.sin(k @ V(12.9898, 78.233, 37.719)) * 43758.5453 % 1; o = np.stack([np.sin(k @ V(a, b_, c_)) * .22 for a, b_, c_ in ((3.1, 7.7, 1.3), (9.2, 1.1, 5.7), (4.4, 2.9, 8.3))], 1); return smooth(.17, .11, np.linalg.norm(f - o, axis=1)) * (r_ > .86) * smooth(1.5, 1.62, P[:, 1]) * (np.linalg.norm(P - K.hc, axis=1) > .5), np.where((r_ > .93)[:, None], X('#ffd0e0'), X('#fff2b0')), .1
def mask(A, N, q, P): a = hq(q); d = np.linalg.norm((a - V(0, -.030, .150)) / V(.190, .165, .200), axis=1) + .05 * (noise3(P, 30., 2) - .5); g = noise3(P * V(1, .35, 1), 60., 3); return smooth(1.08, .94, d) * smooth(-.02, .05, q[:, 2]), mix(mix(X('#fff0cc'), X('#e4cf94'), smooth(.45, 1.02, d)), X('#c9a878'), .35 * smooth(.45, .75, g)), .03
def blush(A, N, q, P): return smooth(.075, .02, np.linalg.norm((hq(q) - V(.118, -.095, .19)), axis=1)) * .30, '#f0889a', 0.
ST = catmull([V(.046, .052, .250), V(.084, .022, .230), V(.134, -.030, .195), V(.172, -.100, .130), V(.180, -.175, .060)], 120)
def stripe(A, N, q, P): d, i = K._st.query(hq(q), workers=-1); t = i / 119.; w = np.interp(t, [0, .20, .42, .70, 1], [.010, .046, .058, .040, .006]); return smooth(1.10, .90, d / w), ramp(['#0a3f46', '#0f6a60', '#1f9068'], np.clip(t + .3 * (noise3(P, 40., 2) - .5), 0, 1)), 0.
K._st = cKDTree(np.array([(K.hit(h(*(s_ * .3)), unit(s_ * .7), .5)[0] - K.hc) / H for s_ in ST]))
def lidm(A, N, q, P):
    e_ = K.dec[0]; r = (A - e_['o']) / e_['z']; x, y = r @ e_['u'], r @ e_['v']; near = np.linalg.norm(r, axis=1) < 2.2; d = np.full(len(A), 9.); sh = catmull(np.c_[np.vstack([e_['shape'], e_['shape'][:1]]), np.zeros(len(e_['shape']) + 1)], 90)[:-1, :2]
    if near.any(): d[near] = poly(x[near], y[near], sh)
    up = smooth(-.24, .02, y) * smooth(1.35, .85, np.abs(x)); w = .05 + .05 * up; m = np.maximum(smooth(.03, -.03, d - w), smooth(.10, -.04, d - .42) * up * .95); return m, mix(X('#2f9a72'), X('#06262c'), smooth(.03, -.03, d - w) * smooth(-.09, -.02, d)), 0.
def lipline(A, N, q, P): a = np.abs(q[:, 0]); return smooth(.0080, .0025, np.abs(P[:, 1] - K.my(P)) / H / np.interp(a, [0, .05, .090, .108], [1., .95, .7, .2])) * smooth(.112, .102, a) * (q[:, 2] > .13), '#4a3a34', 0.
def nose(A, N, q, P): d = np.linalg.norm((hq(q) - V(0, -.034, .285)) / V(.056, .038, .046), axis=1); return smooth(1.06, .94, d), mix(X('#0a3038'), X('#2a6a66'), smooth(.2, .9, N[:, 1])), 0.
def nostril(A, N, q, P): return smooth(1.15, .8, np.linalg.norm((hq(q) - V(.024, -.044, .304)) / V(.013, .011, .020), axis=1)), '#04181c', 0.
hand = lambda A: np.maximum(smooth(.30, .22, np.linalg.norm(A - at_h, axis=1)) * (A[:, 2] > .55), smooth(.17, .11, A[:, 1]) * (A[:, 2] > -.2) * (A[:, 0] > .4) * smooth(.24, .20, np.linalg.norm((A - at_f) * V(1, .5, 1), axis=1))); at_h, at_f = W_ + V(0, -.10, .08), F_ + V(.06, -.05, .12)
def rootm(A, N, q, P): g = noise3(P * V(1, 1, .22), 62., 3); return hand(A), ramp(['#1d1a2c', '#3a2c40', '#6a4a52', '#a87c62'], np.clip(.42 + 1.2 * (g - .5) + .22 * N[:, 1], 0, 1)), 0.
def sapm(A, N, q, P): n = noise3(P * V(1, 1, .25) + 3, 15., 2); return smooth(.030, .008, np.abs(n - .5)) * hand(A) * (A[:, 2] > .4), '#ffb63e', 1.2
K.coat('#2f8f45', '#2f8f45', '#2f8f45', 'bare', .05, .8, tone=.10, gap=.3, nose=None, mouthc='#5a2a30', marks=[base, dots, rootm, sapm, mask, blush, stripe, lidm, lipline, nose, nostril])
skin0, pal0 = K._skin, K._pal
def skin(P, N): c_, hm, ro, em = skin0(P, N); fc = smooth(.24, .20, np.linalg.norm((P - K.hc - V(0, -.03, .16) * H), axis=1)); m = 1 - np.maximum(fc, hand(np.c_[np.abs(P[:, 0]), P[:, 1:]])); return c_, hm + (.014 * (noise3(P, 70., 3) - .5) * m + .006 * (noise3(P * V(1, 1, .22), 62., 3) - .5) * hand(np.c_[np.abs(P[:, 0]), P[:, 1:]])), ro * 0 + lerp(.62, .88, m), em
def sky(u, v):
    """The evening in the pond: pink above, honey at the horizon, a low sun and three ranges of hills. u across, v up, 0..1."""
    c_ = ramp(['#ffe9a0', '#ffc65a', '#ff8f6a', '#e0689c', '#8a5ab8'], np.clip((v - .30) / .70, 0, 1)); s_ = np.hypot((u - .56) / .9, (v - .42)); c_ = mix(c_, X('#fffbe0'), smooth(.115, .090, s_)); c_ = mix(c_, c_ + X('#ffb050') * .5, smooth(.40, .05, s_))
    for hh, am, f_, co, ph in ((.36, .07, 7., '#c86a8a', 1.), (.25, .06, 9., '#5a5a86', 3.), (.13, .06, 12., '#0f5c60', 5.)): c_ = mix(c_, X(co), smooth(.012, -.012, v - hh - am * np.sin(u * f_ + ph) - .02 * np.sin(u * f_ * 2.7)))
    return c_
def pal(p, t, x, P, N, wob=0.):
    c_, hm, ro, em = pal0(p, t, x, P, N, wob); nm = next(k for k, v in K.pals.items() if v is p); s_ = np.abs(x - .5) * 2; one = np.ones(len(t))
    if nm in ('moss', 'hood', 'beard'):
        g = noise3(np.c_[x * 9, t * 1.6, P[:, 1] * 1.2 + P[:, 2] + P[:, 0]], 1., 3); f = noise3(P, 60., 3); v = hgt(P) + {'moss': -.02, 'hood': .10, 'beard': .20}[nm] + np.interp(t, [0, .3, .75, 1], [.0, .02, .16, .40]) + .46 * (g - .5) + .24 * (f - .5) - .16 * s_ ** 2; c_ = mossc(P, N, v); em = em + c_ * (.10 * smooth(.6, 1., t))[:, None]; hm = hm + .0030 * (g - .5) + .0030 * (f - .5); ro = one * .78
        if nm == 'moss': bd = mossc(P, N, hgt(P) + .42 * (noise3(P, 38., 3) - .5) + .30 * (noise3(P, 6., 2) - .5) + .10 * N[:, 1]); w = smooth(.62, .10, t); c_ = mix(c_, bd, w); hm = hm + .010 * (noise3(P, 70., 3) - .5) * w
        if nm == 'beard': c_ = mix(c_, X('#ffe9bd'), smooth(.3, 1., t) * .45)
    elif nm in ('grass', 'crown', 'fern', 'sproutl', 'inner'):
        q = {'grass': ['#0f6a50', '#4fa83c', '#b8dc4c', '#f2f49a'], 'crown': ['#0c5c50', '#2f8f45', '#8cc63c', '#dcee7a'], 'fern': ['#0b5a4e', '#249058', '#86d060', '#dcf69a'], 'sproutl': ['#1f7a48', '#4fb848', '#b4e65a', '#ecfaa0'], 'inner': ['#06363c', '#0a4a46', '#0f6a50', '#1f7a48']}[nm]; g = noise3(P, 13., 2); u = P[:, 0] * 0 + (t * .8 + .1 if nm != 'crown' else .15 + .35 * t + .35 * smooth(-.4, .9, N[:, 1])) + .5 * (g - .5); c_ = ramp(q, np.clip(u, 0, 1)); w = (sun(P, N) if nm != 'crown' else smooth(-.1, .7, N @ SUN)) * (.85 if nm != 'inner' else .3); c_ = mix(c_, c_ * V(1.2, .95, .5) + HON * .30, w * (P[:, 1] > 1.2)); rb = smooth(.22, .06, s_) if nm in ('crown', 'sproutl') else 0 * t; c_ = mix(c_, X('#f4fbb0'), rb * .35); em = c_ * (.05 + .10 * smooth(.4, 1., t))[:, None]
    elif nm == 'trunk': a = x * 2 * pi; g = noise3(np.c_[np.cos(a) * 1.6, np.sin(a) * 1.6, t * 8.], 2.4, 3); c_ = ramp(['#1d1a2c', '#41303e', '#7a5550', '#c08f6a'], np.clip(.42 + 1.2 * (g - .5) + .1 * N[:, 1], 0, 1)); c_ = mix(c_, c_ * V(1.3, 1., .6) + HON * .25, smooth(.1, .9, N @ SUN) * .8); c_ = mix(c_, X('#5fae45'), smooth(.45, .9, N[:, 1] + .5 * (g - .5)) * .7); hm = hm + .004 * (g - .5)
    elif nm == 'root': a = x * 2 * pi; g = noise3(np.c_[np.cos(a) * 1.4, np.sin(a) * 1.4, t * 9.], 2.2, 3); c_ = ramp(['#1d1a2c', '#4a3440', '#7a5a48', '#6f9a3a', '#a8dc4a', '#e8f88a'], np.clip(t * .95 + .30 * (g - .5) + .02, 0, 1)); sv = smooth(.050, .012, np.abs(noise3(np.c_[np.cos(a) * .9, np.sin(a) * .9, t * 11], 1., 2) - .5)) * smooth(1., .7, t) * smooth(.0, .06, t); c_ = mix(c_, X('#ffc65a'), sv); em = X('#ffb03a') * (sv * 1.0)[:, None] + c_ * (.12 * smooth(.5, 1., t))[:, None]; hm = hm + .004 * (g - .5)
    elif nm == 'claw': a = x * 2 * pi; g = noise3(np.c_[P[:, 0] * 8, t * 1.6, P[:, 1] * 8], 4.6, 3); c_ = ramp(['#241a2c', '#4a3440', '#94705a', '#e4bc84', '#fff0c0'], np.clip(t * .92 + .34 * (g - .5) + .04, 0, 1)); ln = smooth(.05, .012, np.abs(noise3(np.c_[P[:, 0] * 7 + 4, t * 2.4, P[:, 2] * 1.4], 3.2, 2) - .5)) * smooth(.95, .5, t) * smooth(.0, .1, t); c_ = mix(c_, X('#ffc65a'), ln); em = X('#ffb03a') * (ln * 1.1)[:, None] + HON * (smooth(.7, 1., t) * .22)[:, None]; hm = hm + .003 * (g - .5); ro = one * .5
    elif nm == 'stone': g = noise3(P, 11., 4); cr = smooth(.035, .008, np.abs(noise3(P + 7, 7., 3) - .5)); c_ = ramp(['#2f3a4c', '#5a6a78', '#93a3a0', '#cfd4bc'], np.clip(.42 + 1.3 * (g - .5) + .22 * N[:, 1], 0, 1)); c_ = c_ * (1 - .45 * cr)[:, None]; c_ = mix(c_, X('#4f9a3c'), smooth(.35, .75, N[:, 1] + .9 * (noise3(P, 16., 2) - .5)) * .85); hm = hm + .010 * (g - .5) - .004 * cr; ro = one * .85
    elif nm == 'water': rp = .010 * np.sin(np.hypot(x - .5, t - .5) * 90); c_ = sky(x + rp, t * .92 + .04 + rp); em = c_ * .55; ro = one * .08; ed = smooth(.42, .5, np.hypot(x - .5, t - .5)); c_ = mix(c_, X('#fff2c8'), ed * .6)
    elif nm == 'fall': g = noise3(np.c_[x * 9, t * 5 - 1, 0 * t], 1., 3); c_ = mix(ramp(['#ffd98a', '#ffb0a0', '#c8a8e8', '#a8f0d0'], t), X('#fffbe8'), smooth(.42, .72, g) * .75); em = c_ * .50; ro = one * .12
    elif nm == 'cloth': k = ((np.floor(x * 6) + np.floor(t * 6)) % 2); c_ = mix(X('#fff4e0'), X('#e8628e'), k * .9)
    elif nm == 'lamp': q = x * 5; rb = smooth(.10, .02, np.abs((q + .5) % 1 - .5)); nt = smooth(.075, .02, np.abs(noise3(P, 34., 2) - .5)); k = smooth(.0, .30, t) * smooth(1., .62, t); c_ = ramp(['#ff7a2e', '#ffa63c', '#ffd766', '#fff3b4'], np.clip(.12 + k * .95 - .12 * noise3(P, 9., 2), 0, 1)); c_ = mix(c_, X('#e2541e'), np.maximum(rb, nt * .5) * .65); em = c_ * (.35 + .60 * k ** 2)[:, None]
    elif nm == 'moth': k = np.hypot((x - .5) * 2.2, (t - .62) * 2.6); c_ = ramp(['#d4ffd0', '#8fe8b0', '#3fb898'], np.clip(t * .8 + .3 * s_, 0, 1)); c_ = mix(c_, X('#fff6c0'), smooth(.42, .30, k)); c_ = mix(c_, X('#f07aa8'), smooth(.22, .12, k)); em = c_ * .55
    return c_, hm, ro, em
K._skin, K._pal = skin, pal; K.shade = (.50, .58, .62); K.alive = .08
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
# ------------------------------------------------------------------ alive in the game: the pond is a window into his evening; leaves of light where he sets his hands
from wonder import wonder
wonder(K, sky='land', window=['water', 'fall'], colors=['#8a4a86', '#ff9a6a', '#ffe9a0'], heart=tuple(PC), flow=['moss', 'beard', 'grass', 'crown'], trace='blossoms', power='fcL', reach=.42)
K.save(res=.0085, tris=33000, head_tex=2.2)
