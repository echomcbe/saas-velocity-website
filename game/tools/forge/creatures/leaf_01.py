"""LEAF 1. SYLVARN, the forest that walks.

One idea: a hollow old oak that got up one night and learned to walk like a stag, because it still has one last tree to plant.
Power: the amber light in his hollow chest, golden sap races up from it into the antlers and they grow and blossom while you look, the hind body comes apart into flying blossom, Behind You and Blossom Trail

What is magic about it (the magic is the body)
  hollow chest   the breast is an old tree trunk with an open hollow. Golden light lives inside, and in the light floats the last seedling he guards (his story).
  woven legs     no bone, no hoof: living roots plaited round each other, one can look between them. They spread on the ground, and where they touch it, it blooms.
  golden sap     the light of the chest runs on under the bark, down the legs and up the antlers, in thin veins.
  bark to fur    the wood of the trunk runs on as long fibres, the fibres loosen, turn jade green and are fur. There is no border.
  blossom        from the hips back he is no longer wood or fur but one great cherry tree in flower; it thins out into a train of petals.
  the ring       his antlers are two plaited cherry branches that have grown together over his head: his ring.
  the petals     come off his haunch, sweep round him and fly on ahead. They never land. A lost child only has to follow them home (his story).
  hoofprints     a small round garden opens in every print he leaves.
  the eyes       golden, with the year rings of a tree where others have an iris.
What is still a stag: the noble neck, long face, antlers, four long legs, the lifted forefoot.
Motif: the plait, big (ring), medium (legs, back), small (tail). Colour: moss teal fur, dark lilac bark, coral blossom, gold sap. Light: only in the chest; the hearts of the blossoms answer it a little."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.spatial.transform import Rotation
import hero
K = Beast('leaf_01'); GLOW = '#ffc95a'; b = K.b; B = b.bone; X = hexc; pi = np.pi; rr = np.random.default_rng(11)
BARK = ['#1a1028', '#362044', '#5a3a62', '#8a6484', '#c9a0b4']; FUR = ['#07393c', '#0f6a58', '#22a873', '#74dc86', '#d4f7a0']
for n in ('mane', 'cape', 'tailh', 'twig', 'jleaf', 'ear', 'petal', 'sprout', 'sap', 'bough'): K.pal(n, ['#22a873', '#74dc86'], rough=.55)
K.pal('grow', ['#ffb63a', '#ffe08a', '#c8f58a'], glow=(.9, .5)); K.pal('gold', ['#ffb02a', '#ffd766', '#fff2c0'], glow=1.); K.pal('heart', ['#ff9d1f', '#ffd24a', '#fff0a0'], glow=(.3, .7)); K.pal('bud', ['#5c2438', '#e8546a', '#ff9c8c'], rough=.5); K.pal('mote', ['#ffd76a', '#fff2b8'], glow=1.)
# ------------------------------------------------------------------ skeleton
K.S, K.L, K.H = 1.45, .5, .95; H = K.H; K.hc = V(0, 2.26, .76); NK = [V(0, 1.62, .27), V(0, 1.86, .42), V(0, 2.07, .56)]; K.nk = NK; K.nb = NK[0]
S_, E_, W_ = V(.190, 1.10, .30), V(.215, .66, .375), V(.200, .155, .335); A_, N_, J_, F_ = V(.150, 1.28, -.50), V(.215, .90, -.330), V(.190, .56, -.690), V(.195, .150, -.590)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.32, -.48]); B('spine', 'hips', [0, 1.32, -.14]); B('chest', 'spine', [0, 1.32, .18]); B('neck', 'chest', NK[0]); B('neck1', 'neck', NK[1]); B('head', 'neck1', K.hc + V(0, -.10, -.12)); B('jaw', 'head', K.hc + V(0, -.07, .02))
TP = catmull([V(0, 1.35, -.62), V(0, 1.46, -.80), V(0, 1.42, -1.00), V(0, 1.20, -1.15), V(0, .92, -1.22), V(0, .66, -1.30), V(0, .46, -1.44)], 64); p_ = 'hips'
for i in range(5): p_ = B(f'tail{i}', p_, TP[int(i / 5 * 63)])
K.tail = [TP[int(q)] for q in np.linspace(0, 63, 6)]; tb = lambda q: f'tail{min(4, int(q * 5))}'
for n, par, js in (('f', 'chest', (S_, E_, W_)), ('b', 'hips', (A_, N_, J_, F_))):
    for i, p in enumerate(js): K.pair(n + 'abcd'[i], par if i == 0 else n + 'abcd'[i - 1], p)
# ------------------------------------------------------------------ the hollow trunk, the neck, a slim waist, the hip knot
TC, TR = V(0, 1.250, .270), V(.300, .470, .300)
b.ell('chest', TC, TR, .06, rot(-6)); b.ell('chest', V(0, 1.56, .23), V(.205, .185, .200), .08); b.cap('neck', V(0, 1.58, .24), V(0, 1.86, .41), .170, .126, .08); b.cap('neck1', V(0, 1.86, .41), V(0, 2.16, .62), .126, .104, .06)
b.cap('spine', V(0, 1.34, .10), V(0, 1.35, -.16), .130, .094, .06); b.cap('spine', V(0, 1.35, -.16), V(0, 1.345, -.42), .094, .120, .06); b.ell('hips', V(0, 1.315, -.50), V(.165, .160, .200), .06); b.ell('hips', V(.095, 1.24, -.50), V(.095, .165, .155), .05, rot(-20, 0, 8))
for i in range(8): b.cap(tb((i + .5) / 26), TP[int(i * 63 / 26)], TP[int((i + 1) * 63 / 26)], .060 - .004 * i, .056 - .004 * i, .03)
def strand(P, R, bone, k=.010, m=0):
    """One living root in the body: a rope of capsules. bone: function of the point."""
    n = m or max(6, int(np.linalg.norm(np.diff(np.asarray(P, float), axis=0), axis=1).sum() / .075)); C = catmull(P, n + 1); r = np.interp(np.linspace(0, 1, n + 1), np.linspace(0, 1, len(R)), R)
    for i in range(n): b.cap(bone(lerp(C[i], C[i + 1], .5)), C[i], C[i + 1], r[i], r[i + 1], k)
    return C
def onhull(ph, y, off=0.): u = np.clip((y - TC[1]) / TR[1], -.98, .98); s = np.sqrt(1 - u * u); a = np.radians(ph); return V((TR[0] * s + off) * np.sin(a), y, TC[2] + (y - TC[1]) * -.10 + (TR[2] * s + off) * np.cos(a))
def rope(C, env, ph, turns, u):
    """Point u of a plait round the centre line C (n,3): env radius, ph start angle."""
    n = len(C); T = unit3(np.gradient(C, axis=0)); j = np.clip(u * (n - 1), 0, n - 1); g = lambda A: np.array([np.interp(j, np.arange(n), A[:, q]) for q in range(3)]); t = unit(g(T)); a_ = unit(V(0, 0, 1) - t * t[2]); b_ = np.cross(t, a_); a = np.radians(ph) + turns * 2 * pi * u; return g(C) + (b_ * np.sin(a) + a_ * np.cos(a)) * np.interp(u, np.linspace(0, 1, len(env)), env)
TOES = []
def foot(bone, w, y0=.0, angs=(8, 62, 128, 205, 292), L_=(.175, .150, .125, .120, .135)):
    """The roots spread over the ground like fingers; the ankle is the knot they come from."""
    b.ell(bone, w + V(0, -.012, 0), V(.044, .050, .044), .020)
    for a, l in zip(angs, L_):
        a = np.radians(a); d = V(np.sin(a), 0, np.cos(a)); q = V(d[2], 0, -d[0]); wv = rr.uniform(-.02, .02); P = [w + d * .012 + V(0, .015, 0), w * V(1, 0, 1) + d * l * .34 + V(0, w[1] * .52, 0), w * V(1, 0, 1) + d * l * .66 + q * wv + V(0, .030, 0), w * V(1, 0, 1) + d * l + q * wv * 2 + V(0, .010, 0)]; C = catmull(P, 8)
        for i in range(7): b.cap(bone, C[i], C[i + 1], np.interp(i / 7, [0, .5, 1], [.024, .017, .008]), np.interp((i + 1) / 7, [0, .5, 1], [.024, .017, .008]), .010)
        TOES.append((bone, C, d))
fb_ = lambda p: 'chest' if p[1] > 1.02 else 'faR' if p[1] > E_[1] else 'fbR'
def bb_(p): return 'hips' if p[1] > 1.20 else 'baR' if p[1] > N_[1] + (p[2] - N_[2]) * -.3 else 'bbR' if p[1] > J_[1] else 'bcR'
FC = catmull([V(.185, 1.12, .29), V(.205, .92, .315), E_, V(.208, .40, .360), W_], 60); BC = catmull([V(.140, 1.30, -.47), V(.200, 1.08, -.40), N_, V(.205, .72, -.530), J_, V(.192, .36, -.655), F_], 80)
FE, BE = [.100, .086, .062, .052, .056, .050, .026], [.115, .108, .080, .058, .050, .052, .026]
for ph, y0, r0 in ((42, 1.56, .042), (92, 1.62, .046), (150, 1.50, .040)):   # from the shoulder down into the forelegs
    p0 = {42: 20, 92: 140, 150: 260}[ph]; strand([onhull(ph - 6, y0, -.012), onhull(ph, 1.40, .010), onhull(ph + 2, 1.22, .010)] + [rope(FC, FE, p0, 1.25, u) for u in np.linspace(.14, 1, 13)], [r0 * .8, r0, r0, r0 * .92, r0 * .80, r0 * .70, r0 * .62, r0 * .58, r0 * .54], fb_, .006)
for ph, r0 in ((14, .034), (68, .034), (118, .034)): strand([onhull(ph, 1.62, -.012), onhull(ph + 3, 1.45, .006), onhull(ph - 2, 1.24, .008), onhull(ph + 4, 1.05, .004), onhull(ph, .92, -.015)] if ph > 30 else [onhull(26, 1.62, -.012), onhull(33, 1.48, .008), onhull(39, 1.25, .010), onhull(36, 1.04, .008), onhull(18, .88, -.012)], [r0 * .7, r0, r0 * 1.1, r0, r0 * .5], lambda q: 'chest', .008)
foot('fcR', W_)
def flank(z, a, off=0.): c_ = V(0, np.interp(z, [-.5, -.15, .2], [1.33, 1.345, 1.30]), z); rx = np.interp(z, [-.52, -.30, -.12, .10, .24], [.175, .140, .122, .190, .270]); ry = np.interp(z, [-.52, -.30, -.12, .10, .24], [.165, .145, .130, .225, .36]); a = np.radians(a); return c_ + V((rx + off) * np.sin(a), (ry + off) * np.cos(a), 0)
for ph, a1, a0, r0 in ((20, 30, 40, .042), (140, 84, 88, .044), (260, 135, 142, .040)):   # along the waist into the hind legs
    strand([flank(.20, a0, -.01), flank(.05, a0 - 8, .008), flank(-.12, a1 - 6, .014), flank(-.30, a1, .010)] + [rope(BC, BE, ph, 1.35, u) for u in np.linspace(.08, 1, 16)], [r0 * .7, r0 * .85, r0 * .8, r0 * .95, r0 * 1.05, r0, r0 * .82, r0 * .66, r0 * .58, r0 * .54, r0 * .52], lambda p: 'spine' if p[2] > -.32 else bb_(p), .006)
for a0, a1, r0 in ((62, 108, .026), (112, 60, .026), (165, 118, .026)): strand([flank(.18, a0, -.008), flank(.02, lerp(a0, a1, .3), .010), flank(-.16, lerp(a0, a1, .65), .012), flank(-.34, a1, .006), flank(-.48, a1 + 4, -.012)], [r0 * .8, r0, r0, r0, r0 * .6], lambda q: 'spine' if q[2] > -.32 else 'hips', .006)   # thin ones cross over them: a basket
foot('bdR', F_, angs=(6, 60, 130, 208, 296))
# the hollow: cut, then a rolled rim of old wood round it
HC = V(0, 1.250, .52); [b.cut('chest', HC + V(0, y_, .06), V(x_, h_, .34), .015) for y_, x_, h_ in ((-.10, .160, .215), (.08, .118, .235))]; b.cut('chest', V(0, 1.235, .315), V(.205, .335, .180), .02)
def mouthx(v): return np.interp(v, [-1, -.86, -.6, -.25, .15, .5, .78, 1.], [.0, .088, .150, .172, .152, .108, .056, .0])   # half width of the opening at height v
HV = .335; RIM = []
for q in np.linspace(0, 1, 23): v_ = -np.cos(q * pi); x = mouthx(v_) + .010 * np.sin(q * 17); y = HV * v_; f_ = np.sqrt(max(0, 1 - (x / TR[0]) ** 2 - ((y - .01) / TR[1]) ** 2)); RIM.append(V(x, HC[1] + y, TC[2] - y * .10 + TR[2] * f_ + .006))
for i in range(22):
    r0, r1 = [.038 + .010 * np.sin(j * 1.7) + .008 * np.sin(j * .7 + 2) for j in (i, i + 1)]
    for sg in (V(1, 1, 1), V(-1, 1, 1)): b.cap('chest', RIM[i] * sg, RIM[i + 1] * sg, r0, r1, .016)
for (x0, y0, x1, y1, r0) in ((.10, .40, .235, .02, .030), (.055, .43, .150, .20, .026), (.235, .06, .130, -.40, .032), (.175, -.20, .060, -.44, .028)):   # folds of bark that run in over the edge
    P = [];
    for u in np.linspace(0, 1, 6): x, y = lerp(x0, x1, u), lerp(y0, y1, u) ; x = x + .020 * np.sin(u * 7); f_ = np.sqrt(max(.02, 1 - (x / TR[0]) ** 2 - ((y - .01) / TR[1]) ** 2)); P.append(V(x, HC[1] + y, TC[2] - y * .10 + TR[2] * f_ + .008))
    for sg in (V(1, 1, 1), V(-1, 1, 1)):
        for i in range(5): b.cap('chest', P[i] * sg, P[i + 1] * sg, r0 * [.4, .9, 1.1, 1., .8, .4][i], r0 * [.4, .9, 1.1, 1., .8, .4][i + 1], .012)
# ------------------------------------------------------------------ head: a long fine face, wide brow, small muzzle
h, c, e = K.h, K._c, K._e; K.nos = []; K.nz = .52
e('head', (0, .030, -.035), (.150, .150, .200), .06); e('head', (0, .088, .075), (.110, .070, .140), .07); c('head', (0, .036, .12), (0, -.018, .335), .083, .046, .06); c('head', (0, -.018, .335), (0, -.060, .572), .046, .0315, .04); e('head', (.052, -.112, .080), (.050, .066, .092), .05); e('head', (.080, -.060, .015), (.066, .118, .150), .06)
e('head', (.0135, -.084, .535), (.0195, .0330, .085), .030); e('head', (0, -.082, .592), (.0270, .0290, .0270), .024); e('head', (0, -.056, .592), (.0370, .0225, .0190), .034); e('head', (.0220, -.056, .593), (.0165, .0170, .0160), .022); c('head', (.040, .112, .190), (.136, .112, .050), .026, .032, .036); c('head', (.116, -.026, .150), (.066, -.046, .318), .027, .012, .045)
c('head', (.056, .102, .222), (.114, .110, .196), .010, .013, .050); c('head', (.114, .110, .196), (.168, .076, .130), .013, .009, .050)   # the brow, it keeps the sun out of his eyes
c('jaw', (0, -.110, .02), (0, -.126, .540), .066, .0205, .05); e('jaw', (0, -.127, .568), (.0190, .0175, .030), .020)
b.cut('head', h(.0275, -.056, .612), V(.0056, .0095, .016) * H, .004 * H, rot(0, 40, 34)); b.cut('head', h(.092, -.080, .345), V(.034, .046, .092) * H, .045 * H, rot(0, -13)); e('head', (.094, .026, .140), (.075, .070, .092), .040); K.nz = .66; K.mouth(-.1240, .43, .68, .0010, .2, -9.); b.p.pop(); del K.mz; my0 = K.my; myw = lambda P: my0(P) - H * .060; K.my = lambda P: my0(P) - H * (.003 * np.clip(np.abs(P[:, 0]) / H / .026, 0, 1.4) ** 2 + .10 * np.clip(.600 - (P[:, 2] - K.hc[2]) / H, 0, .14))
K.decal((.142, .030, .205), (.68, .05, .73), .086, [(-1.12, -.24), (-.76, .08), (-.16, .29), (.46, .27), (1.10, -.08), (.88, -.34), (.42, -.53), (-.20, -.59), (-.80, -.47)], 0, .014, dict(top='#8a3a06', low='#ffc23a', pupil='#1a0a12', lash='#2c1622', slit=.48, tall=.50, iris=(-.04, -.09, .60), edge=.040, glow=.30))
def ring_eye(x, y, shape, base=hero.eye_paint, **k):
    """A golden eye that keeps year rings like a tree; warm and awake."""
    c_, e_ = base(x, y, shape, **dict(k, spark=0., slit=.01)); ins = smooth(.0, -.10, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape)); ix, iy, ir = k['iris']; dx, dy = (x - ix) / ir, (y - iy) / ir; r = np.hypot(dx, dy); an = np.arctan2(dy, dx); w = r + .018 * np.sin(an * 3 + 1) + .012 * np.sin(an * 7)
    I = np.stack([np.interp(w, [.3, .55, .80, 1.02, 1.2], [X(q)[i] for q in ('#ffe48a', '#ffbe38', '#d97a1c', '#5f5a24', '#1a2420')]) for i in range(3)], -1); rg = smooth(.30, .5, np.abs(((w * 8.5) % 1) - .5)); I = I * (1 - .20 * rg * smooth(.50, .62, w) * smooth(1.08, .95, w))[..., None]; I = I * (.60 + .58 * smooth(.75, -.55, dy))[..., None]; I = mix(I, X('#fff0b4'), np.exp(-((dx - .10) / .46) ** 2 - ((dy + .60) / .24) ** 2) * .55)
    pu = smooth(1.12, .88, np.hypot(dx / k['slit'], dy / k['tall'])); I = mix(I, X(k['pupil']), pu); rgb = mix(c_[..., :3], I, ins); from eyes import alive
    o_, g_ = alive(np.dstack([rgb, c_[..., 3:]]), e_ * 0 + I * (ins * (1 - pu) * .22 * smooth(1.2, .8, w))[..., None], x, y, iris=(ix, iy, ir), pupil=(k['slit'], k['tall']), calm=.7, edge=k['edge'], glint=0.)
    win = smooth(1.32, .66, ((np.abs(dx + .30) / .092) ** 3 + (np.abs(dy - .34 + .4 * (dx + .30) ** 2) / .120) ** 3) ** (1 / 3)) * ins * .92; o_[..., :3] = mix(o_[..., :3], V(.97, .985, 1.), win); return o_, mix(g_, V(.80, .84, .90), win * .75)   # one small window of sky
hero.eye_paint = ring_eye; eyes0 = K._eyes
def eyes(*a, **k):
    from scipy.ndimage import gaussian_filter   # the eye lies on the skin in both corners too, only the middle of the upper lid may cover it
    o = eyes0(*a, **k); e_ = K.dec[0]; v = np.array(o['v'], float); nx, ny = 49, 37; n = nx * ny; p = v[:n]; xy = np.c_[(p - e_['o']) @ e_['u'], (p - e_['o']) @ e_['v']] / e_['z']; dep = (K.drop(K.b.arrays(), p, e_['d']) - p) @ e_['d'] + .0028
    top_ = np.interp(xy[:, 0], e_['shape'][:5, 0], e_['shape'][:5, 1]); w = np.maximum(smooth(.55, .85, np.abs(xy[:, 0])), smooth(.01, .10, top_ - xy[:, 1])) * (poly(xy[:, 0], xy[:, 1], e_['shape']) < .10); up = np.clip(dep, 0, .03) * w; up = np.maximum(up, gaussian_filter(up.reshape(ny, nx), 1.4).ravel())
    v[:n] += e_['d'] * up[:, None]; v[n:2 * n] += e_['d'] * V(-1, 1, 1) * up[:, None]; f = np.asarray(o['f']); far = np.tile(poly(xy[:, 0], xy[:, 1], e_['shape']), 2) > .16; return dict(o, v=v, f=f[~far[f].all(1)], rough=.85)
K._eyes = eyes
K.freeze()
# ------------------------------------------------------------------ builders
def mesh(v, f, t, x, pal, bone, mir): K.parts.append(((v, f, np.c_[np.clip(t, 0, 1) * .98 + 2 * K.T(pal), x]), 8, bone, bool(mir)))
def turnout(v, F, c0): z = v[F[0]]; return F if np.cross(z[1] - z[0], z[2] - z[0]) @ (z.mean(0) - c0) > 0 else F[:, ::-1]
LP = ([0, .07, .20, .38, .58, .78, .92, 1.], [.10, .42, .80, 1., .92, .58, .24, .0])
def leafg(path, nrm, W, pal, bone, mir=False, fold=.22, sweep=.35, wave=.05, veins=6, m=14, w=7, prof=LP, thick=.004, rim_=True):
    """A free leaf or petal along a path; nrm: where its face looks."""
    M = catmull(path, m); t = np.linspace(0, 1, m); T = unit3(np.gradient(M, axis=0)); N = np.broadcast_to(np.asarray(nrm, float), T.shape); N = unit3(N - T * (T * N).sum(1)[:, None]); S = np.cross(T, N); s = np.linspace(-1, 1, w); wd = W * np.interp(t, *prof)[:, None]; a_ = np.abs(s)[None]; g = M[:, None] + S[:, None] * (s[None] * wd * (1 + wave * np.cos(2 * pi * veins * t)[:, None] * a_ ** 2))[..., None] + T[:, None] * (a_ ** 1.4 * wd * sweep)[..., None] + N[:, None] * (a_ * wd * fold + wave * .5 * W * np.sin(2 * pi * veins * t)[:, None] * a_ ** 2)[..., None]
    n = unit3(np.cross(np.gradient(g, axis=0), np.gradient(g, axis=1))); n[0], n[-1] = n[1], n[-2]; tk = thick * np.minimum(1, 4 * (1 - t) + .15)[:, None, None]; v = np.vstack([(g + n * tk / 2).reshape(-1, 3), (g - n * tk / 2).reshape(-1, 3)]); i, j = np.meshgrid(np.arange(m - 1), np.arange(w - 1), indexing='ij'); a = (i * w + j).ravel(); F = np.vstack([np.c_[a, a + w, a + 1], np.c_[a + 1, a + w, a + w + 1]]); k = len(a) // 2; z = v[F[k]]; F = F if np.cross(z[1] - z[0], z[2] - z[0]) @ n.reshape(-1, 3)[F[k, 0]] > 0 else F[:, ::-1]
    Q = m * w
    if not rim_: return mesh(v, np.vstack([F, F[:, ::-1] + Q]), np.tile(np.repeat(t, w), 2), np.tile(np.linspace(0, 1, w), 2 * m), pal, bone, mir)
    rim = np.r_[np.arange(m) * w, (m - 1) * w + np.arange(1, w), (np.arange(m) * w + w - 1)[::-1][1:], np.arange(1, w - 1)[::-1]]; q = np.roll(rim, -1); R = turnout(v, np.vstack([np.c_[rim, q, rim + Q], np.c_[q, q + Q, rim + Q]]), g.reshape(-1, 3).mean(0)); mesh(v, np.vstack([F, F[:, ::-1] + Q, R]), np.tile(np.repeat(t, w), 2), np.tile(np.linspace(0, 1, w), 2 * m), pal, bone, mir)
def tube(pts, rad, pal, bone, n=20, seg=8, mir=False, t0=0., t1=1.):
    C = catmull(pts, n) if len(pts) != n else np.asarray(pts, float); T = unit3(np.gradient(C, axis=0)); t = np.linspace(0, 1, n); R = np.interp(t, np.linspace(0, 1, len(rad)), rad); A = [unit(np.cross(T[0], V(.13, .2, 1)))]
    for i in range(1, n): A.append(unit(A[-1] - T[i] * np.dot(A[-1], T[i])))
    A = np.array(A); D = np.cross(A, T); a = np.linspace(0, 2 * pi, seg + 1); v = (C[:, None] + (A[:, None] * np.cos(a)[None, :, None] + D[:, None] * np.sin(a)[None, :, None]) * R[:, None, None]).reshape(-1, 3); m = seg + 1; F = np.array([q for i in range(n - 1) for j in range(seg) for q in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1])]); mesh(v, turnout(v, F, C[0]), np.repeat(lerp(t0, t1, t), m), np.tile(a / (2 * pi), n), pal, bone, mir); return C, T, R
def egg(c_, r_, pal, bone, mir=False, ax=(0, 1, 0), n=7, m=10): a, t = np.linspace(-pi / 2, pi / 2, n), np.arange(m) / m * 2 * pi; v = np.stack([np.outer(np.cos(a), np.cos(t)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(t))], 2).reshape(-1, 3) * r_ @ align(V(*ax)).T; F = np.array([q for i in range(n - 1) for j in range(m) for q in ([i * m + j, (i + 1) * m + j, i * m + (j + 1) % m], [i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m])]); mesh(v + c_, F, np.repeat(np.linspace(0, 1, n), m), np.tile(t / (2 * pi), n), pal, bone, mir)
def tear(c_, r_, pal, bone, ax, n=8, m=8): a, t = np.linspace(-pi / 2, pi / 2, n), np.arange(m) / m * 2 * pi; y = np.sin(a); w = np.cos(a) * np.where(y < 0, (1 + y * .985) ** .55, 1.); v = np.stack([np.outer(w, np.cos(t)), np.outer(np.where(y < 0, y * 2.9, y), np.ones(m)), np.outer(w, np.sin(t))], 2).reshape(-1, 3) * r_ @ align(V(*ax)).T; F = np.array([q for i in range(n - 1) for j in range(m) for q in ([i * m + j, (i + 1) * m + j, i * m + (j + 1) % m], [i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m])]); mesh(v + c_, F, np.repeat(np.linspace(0, 1, n), m), np.tile(t / (2 * pi), n), pal, bone, False)
PET = ([0, .22, .55, .80, .93, 1], [.16, .55, .98, 1., .72, .30])
def blossom(p, face, R_, bone='head', mir=True, spin=0., cup=.30, fine=False):
    n = unit(V(*face)); u = unit(np.cross(V(0, 1, .1), n)); w = np.cross(n, u); p = np.asarray(p, float)
    for lay in range(2 if fine else 1):
        for i in range(5): a = spin + (i + .5 * lay) * 2 * pi / 5; d = u * np.cos(a) + w * np.sin(a); s_ = R_ * (1 - .30 * lay); o = p + n * .10 * R_ * lay; leafg([o + d * R_ * .04, o + d * s_ * .38 + n * s_ * cup * .20, o + d * s_ * .74 + n * s_ * cup * .75, o + d * s_ * 1.02 + n * s_ * cup * .95], n - d * .2, s_ * .40, 'petal', bone, mir, -.16, .10, .02, 2, 7 if fine else 4, 5 if fine else 3, PET, .0016, fine)
    egg(p + n * R_ * .10, V(1, .62, 1) * R_ * .17, 'heart', bone, mir, n, 7 if fine else 4, 10 if fine else 5)
def settle(C, off, pull=.05):
    """Lays a path on the finished body: pushes it out where it is too deep, pulls it in where it floats too far."""
    C = np.array(C, float); e_ = .004
    for _ in range(4): d = field(K.base, C); g = np.stack([field(K.base, C + V(*(np.eye(3)[i] * e_))) - d for i in range(3)], 1); g = unit3(g); C = C + g * np.where(d < off, off - d, np.where(d > off + pull, off + pull - d, 0))[:, None] * .8
    return C, g
def lay(P, off, n=11, up=.012):
    """Few points are laid on the body, a smooth curve goes through them; the tip lifts off."""
    P = np.vstack([P[:1], catmull(P[1:], 8)]); C, g = settle(P[1:], off, .02); C[1:-1] = .5 * C[1:-1] + .25 * (C[:-2] + C[2:]); C[0] = lerp(C[0], P[1], .5); C[1:-1] = .5 * C[1:-1] + .25 * (C[:-2] + C[2:]); C[-1] += g[-1] * up * 2.2; C[-2] += g[-2] * up * .5; C[:, 0] = np.maximum(C[:, 0], .003); return catmull(np.vstack([P[:1], C]), n), np.vstack([g[:1], g])
def lock(P, nrm, W, pal, bone, mir=True, flat=.42, n=9, seg=6, root=.55, tw=0.):
    """One heavy, soft lock of hair: lens shaped, thick in the middle, runs out to a point."""
    C = catmull(P, n); T = unit3(np.gradient(C, axis=0)); N = np.broadcast_to(np.asarray(nrm, float), T.shape) if np.ndim(nrm) == 1 else np.stack([np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(nrm)), nrm[:, i]) for i in range(3)], 1); N = unit3(N - T * (T * N).sum(1)[:, None]); S = np.cross(T, N); t = np.linspace(0, 1, n); R = W * np.interp(t, [0, .15, .38, .62, .84, 1], [root, .82, 1., .78, .36, .012]); a = np.arange(seg) / seg * 2 * pi; ca, sa = np.cos(a), np.sin(a); v = (C[:, None] + S[:, None] * (ca[None] * R[:, None])[..., None] + N[:, None] * (np.sign(sa) * np.abs(sa) ** 1.3 * R[:, None] * flat * np.where(sa > 0, 1.25, .6))[..., None]).reshape(-1, 3); F = np.array([q for i in range(n - 1) for j in range(seg) for q in ([i * seg + j, (i + 1) * seg + j, i * seg + (j + 1) % seg], [i * seg + (j + 1) % seg, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg])]); mesh(v, turnout(v, F, C[0]), np.repeat(t, seg), np.tile(.5 + .5 * ca * .98, n), pal, bone, mir)
# ------------------------------------------------------------------ mane: falls from jaw and crest, long over the breast, and frames the hollow like a curtain
NL = catmull([V(0, 1.54, .22), NK[0], NK[1], NK[2], K.hc + V(0, -.02, -.10)], 60)
def nring(t, a, far=.6): j = t * 59; o = V(*[np.interp(j, np.arange(60), NL[:, i]) for i in range(3)]); T = unit(NL[min(59, int(j) + 2)] - NL[max(0, int(j) - 2)]); U = unit(V(0, 0, -1) + T * T[2]); d = U * np.cos(a) + V(1, 0, 0) * np.sin(a); p, n = K.hit(o, d, far); return p, n, T
for row, (t, L_, n_, W) in enumerate(((.95, .34, 7, .042), (.83, .42, 8, .046), (.70, .46, 8, .050), (.56, .46, 8, .052), (.42, .44, 8, .054), (.28, .34, 7, .054))):
    for i in range(n_):
        a = (i + (.5 if row % 2 else .08)) / n_ * pi * .985; fr = smooth(1.9, 2.9, a)
        if row > 2 and fr > .15: continue   # the hollow stays open
        if row == 0 and a > 2.5: continue   # here hangs the beard
        p, n, T = nring(t, a); L2 = L_ * rr.uniform(.86, 1.12) * (1 - .10 * fr * (row > 1)); dn = unit(V(.04 * np.sin(a), -1, lerp(-.55, .30, fr))); sd = np.cross(dn, n); wv = rr.uniform(.5, 1.1) * (-1) ** (i + row) * .030
        P = np.array([p - n * .03 + V(0, .03, 0), p + dn * L2 * .22, p + dn * L2 * .50 + sd * wv, p + dn * L2 * .78 - sd * wv * .7, p + dn * L2 + sd * wv * 1.2]); C, g = lay(P, .012 + .006 * (5 - row)); lock(C, g, W * rr.uniform(.85, 1.15), 'mane', 'neck1' if t > .60 else 'neck' if t > .30 else 'chest')
# ------------------------------------------------------------------ cape: the fibres of the trunk loosen on the shoulder and blow back over the flank as fur
for row, (y, L_, n_, W) in enumerate(((1.66, .80, 6, .050), (1.56, .82, 7, .052), (1.45, .74, 7, .050), (1.34, .60, 5, .046))):
    for i in range(n_):
        if row > 1 and i == 0: continue
        ph = 66 + (i + (.5 if row % 2 else 0)) * 17.5; a = np.radians(ph); p, n = K.hit(V(0, y, TC[2] + .02), V(np.sin(a), 0, np.cos(a)), .6); bk = smooth(60, 160, ph); L2 = L_ * rr.uniform(.80, 1.14); wv = rr.uniform(.4, 1.) * (-1) ** (i + row) * .030; zt = p[2] - L2 * lerp(.86, 1., bk); yt = lerp(1.10, 1.42, bk) - .03 * row; xt = lerp(.27, .05, bk); E0 = V(xt, yt, zt)
        P = np.array([p - n * .035 + V(0, .13, .05), p - n * .006 + V(0, .03, .01), lerp(p, E0, .36) + V(.05 * (1 - bk), .060, 0), lerp(p, E0, .72) + V(.015, .005 + wv, 0), E0 + V(0, -.075 + wv, .035)]); C, g = lay(P, .014 + .010 * (3 - row), 13, .010); lock(C, g, W * rr.uniform(.8, 1.2), 'cape', 'chest' if i < 3 else 'spine', n=11, root=.12)
# ------------------------------------------------------------------ tail: a willow curtain
JOBS = []; TT = unit3(np.gradient(TP, axis=0))
for row in range(8):
    t = .05 + row * .110; j = int(t * 63); T = TT[j]; U = unit(np.cross(T, V(1, 0, 0)));
    for i in range(4 if row < 3 else 5):
        a = (i + .5 * (row % 2)) / (3.5 if row < 3 else 4.5) * pi; d = U * np.cos(a) + V(1, 0, 0) * np.sin(a); rd = np.interp(t, [0, .3, 1], [.050, .060, .026]); L_ = np.interp(t, [0, .5, 1], [.40, .46, .40]) * rr.uniform(.85, 1.15); j2 = lambda k: TP[min(63, int(j + k * L_ / 1.75 * 63))] + (TT[63] * max(0, j + k * L_ / 1.75 * 63 - 63) / 63 * 1.75); sp = V(np.sin(a), 0, 0); wv = rr.uniform(-.03, .03); P = [TP[j] + d * rd * .5, j2(.3) + d * (rd + .012), j2(.65) + d * (rd * .9 + .018) + sp * (.02 + .5 * wv), j2(1.) + d * (.02 + .02 * (i % 2)) + sp * (.035 + wv)]; P = np.array(P); P[:, 0] = np.maximum(P[:, 0], .003); lock(P, d, .040 * rr.uniform(.85, 1.15), 'tailh', tb(min(.99, t + .06)), True, .45, 9, 6)
for t, a, R_ in ((.02, .3, .078), (.02, 1.3, .080), (.09, .8, .080), (.10, 1.9, .072), (.17, .35, .076), (.18, 1.35, .074), (.26, .8, .070), (.27, 2.1, .062), (.35, .3, .064), (.37, 1.4, .062), (.46, .8, .056), (.48, 2.2, .048), (.57, .4, .050), (.60, 1.6, .046), (.70, .9, .042), (.80, 1.7, .036), (.88, .6, .032)): j = int(t * 63); U = unit(np.cross(TT[j], V(1, 0, 0))); d = unit(U * np.cos(a) + V(1, 0, 0) * np.sin(a)); JOBS.append((TP[j] + d * np.interp(t, [0, .3, 1], [.075, .095, .085]), d + V(0, .15, 0), R_, tb(t)))
BLC = []
for i in range(420):   # even points over haunch and thigh, no two too close
    th, y = rr.uniform(0, pi), rr.uniform(.98, 1.60); z0 = rr.uniform(-.72, -.22); o = V(0, np.clip(y, 1.18, 1.40), np.clip(z0, -.52, -.30)); d = unit(V(np.sin(th) + .02, (y - 1.28) * 2.2, np.cos(th) * -.7 if z0 < -.5 else (z0 + .5) * .6)); q = K.hit(o, d, .5)
    if q is None: continue
    p, n = q
    if p[0] < .02 or p[2] > -.26 + .06 * np.sin(p[1] * 23) or p[1] < 1.02: continue
    R_ = np.interp(p[2], [-.70, -.45, -.26], [.082, .076, .046]) * np.interp(p[1], [1.02, 1.2], [.65, 1.]) * rr.uniform(.85, 1.12)
    if all(np.linalg.norm(p - c) > .80 * (R_ + r2) for c, r2 in BLC): BLC.append((p, R_)); JOBS.append((p + n * .012, n + V(0, .25, -.05), R_, 'baR' if p[1] < 1.20 else 'hips'))
print('haunch blossoms', len(BLC))
# ------------------------------------------------------------------ ears are leaves, a chin beard, a brow of leaves
for d, L_, W, up, pal in ((V(.98, .10, -.36), .36, .068, .02, 'ear'), (V(.86, -.32, -.42), .25, .046, -.02, 'ear')): d = unit(d); p, n = K.hit(h(.05, .07, -.08), V(1, .12 + up, -.10), .4); leafg([p - n * .02, p + d * L_ * .30 + V(0, .020, 0), p + d * L_ * .68 + V(0, .012, 0), p + d * L_ + V(0, -.040, -.02)], V(.12, .55, .85), W, pal, 'head', True, .42, .30, .03, 5, 16, 9)
for x, z, L_, W in ((0, .380, .050, .015), (.014, .350, .085, .019), (0, .318, .120, .023), (.026, .290, .095, .021), (.010, .255, .175, .027), (.038, .232, .115, .022), (.021, .195, .215, .029), (.046, .168, .150, .025), (.030, .125, .235, .029), (.050, .095, .165, .025)): p, n = K.hit(h(x * .5, -.10, z), V(x * 4, -1, 0), .3); w_ = np.sin(z * 71 + x * 90) * .18; lock([p - n * .012 + V(0, 0, .010), p + V(x * .3, -L_ * .30, -L_ * .06), p + V(x * .5, -L_ * .62, -L_ * (.28 + w_ * .5)), p + V(x * .2, -L_ * .88, -L_ * (.62 + w_))], V(x * 8, 0, 1), W, 'mane', 'jaw', x > 0, .5, 9, 7)   # the beard, blown back by his own walk
for x, z0, L_, W, dx in ((0, .070, .235, .0165, 0), (.022, .060, .200, .0150, .006), (.043, .040, .165, .0145, .012), (.060, .010, .150, .0140, .026), (.016, .000, .150, .0150, .004)):   # a forelock of moss
    pts = []
    for u in (0., .25, .55, .80, 1.): zz = z0 + L_ * u; pts.append(K.hit(h(x + dx * np.sin(u * 2.4) - .004 * u * (x > 0), .06, zz), V(0, 1, .22), .4)[0])
    P = np.array([pts[0] - V(0, .012, .02)] + pts); C, g = lay(P, .006, 11, .003); lock(C, g, W, 'mane', 'head', x > 0, .40, 11, 6, .5)
for i in range(13):   # moss on temple, cheek and jaw: many small flat tufts, all lie to the back
    y = lerp(.128, -.142, i / 12); z0 = np.interp(y, [-.142, -.10, -.05, .0, .05, .10, .128], [.235, .200, .125, .060, .108, .085, .020]); z = z0 - .017 * (i % 2) + rr.uniform(-.004, .004)
    while z > -.135:
        q = K.hit(h(.02, y + rr.uniform(-.005, .005), z), V(1, .04, .05), .4); low = smooth(-.03, -.12, y) * smooth(.12, -.08, z); z -= .031 + .010 * low
        if q is None or q[1][0] < .25 or np.linalg.norm((q[0] - h(.142, .030, .205)) / H * V(.6, 1, 1)) < .072: continue
        p, n = q; d = unit(V(.02, -.16 - .55 * low + rr.uniform(-.16, .16), -1.)); d = unit(d - n * (d @ n)); l = (.074 + .050 * low) * rr.uniform(.8, 1.3); P = np.array([p - n * .008 - d * .012, p + d * l * .35, p + d * l * .70, p + d * l]); C, g = lay(P, .0022, 5, .0030); lock(C, g, .0088 * rr.uniform(.8, 1.25), 'mane', 'head', True, .11, 5, 4, .08)
for x, y, dx, dy, L_, W in ((.096, -.056, -.35, -.62, .036, .0065), (.090, -.068, -.32, -.66, .042, .0070), (.084, -.080, -.30, -.70, .038, .0065), (.079, -.090, -.28, -.72, .030, .0060), (.103, -.046, -.40, -.55, .030, .0060), (.110, -.036, -.42, -.50, .026, .0055)):   # and it creeps in over the edge of the mask under the cheekbone
    q = K.hit(h(x, y, .02), V(0, 0, 1), .6)
    if q is None: continue
    p, n = q; d = unit(V(dx, dy, .35)); d = unit(d - n * (d @ n)); P = np.array([p - n * .004 - d * .008, p + d * L_ * .35, p + d * L_ * .7, p + d * L_]); C, g = lay(P, .0025, 5, .0015); lock(C, g, W, 'mane', 'head', True, .17, 5, 4, .45)
# ------------------------------------------------------------------ the ring: two plaited branches grown together
LEAN = .42; EX, EY, EZ = V(1, 0, 0), V(0, np.cos(LEAN), -np.sin(LEAN)), V(0, np.sin(LEAN), np.cos(LEAN)); B0 = h(.066, .150, -.020); RX, RY = .60, .62; CC = V(0, B0[1], B0[2]) + EY * (RY + .10)
def ring(deg, dr=0., dz=0.): a = np.radians(deg); return CC + EX * (RX + dr) * np.sin(a) - EY * (RY + dr) * np.cos(a) + EZ * (dz - .10 * np.sin(a) ** 2)
rad_ = lambda deg: EX * np.sin(np.radians(deg)) - EY * np.cos(np.radians(deg)); tan_ = lambda deg: EX * np.cos(np.radians(deg)) + EY * np.sin(np.radians(deg))
RC = catmull([B0 - EY * .05, B0 + EX * .018 + EY * .035, B0 + EX * .085 + EY * .070] + [ring(q) for q in (26, 45, 65, 85, 105, 125, 145, 163, 181)], 90)
for k, r0 in ((0, .046), (1, .042), (2, .036)):   # three strands
    C = np.array([rope(RC, [.016, .034, .040, .036, .030, .022, .010], k * 120, 3.6, u) for u in np.linspace(0, 1, 60)]); tube(C, [r0 * 1.15, r0 * 1.08, r0, r0 * .82, r0 * .64, r0 * .46, r0 * .20], 'bough', 'head', 60, 8, True, .0, .75)
def twig(p, d0, d1, l, r0, n=12): d0, d1 = unit(d0), unit(d1); return tube([p - d0 * r0, p + d0 * l * .35, p + d0 * l * .62 + d1 * l * .14, p + d0 * l * .74 + d1 * l * .45], [r0, r0 * .75, r0 * .5, .003], 'twig', 'head', n, 6, True, .35, 1.)
near = lambda deg: RC[int(np.argmin(np.linalg.norm(RC - ring(deg), axis=1)))]
for deg, l, r0 in ((30, .30, .030), (52, .46, .030), (76, .52, .028), (100, .44, .024), (123, .34, .020), (146, .25, .016), (166, .17, .012)):   # the crown of a tree: all twigs rise
    p = near(deg); C, T, _ = twig(p, rad_(deg) + tan_(deg) * .25 + EZ * .10, tan_(deg) * .5 + rad_(deg) * .45 + EY * .9, l, r0)
    C2, T2, _ = twig(C[5], T[5] * .6 + rad_(deg) * .6 - EY * .15 + EZ * .3, EY * .6 + rad_(deg) * .7, l * .42, r0 * .5, 9)
    for q, D, s_ in ((C[-1], T[-1], 1.), (C2[-1], T2[-1], .85)): blossom(q - D * .004, D * .55 + EZ * .9, .058 * s_ * (1 if l < .3 else 1.15), 'head', True, deg)
    for q, sg in ((7, 1), (9, -1)): d = unit(T[q] + tan_(deg) * sg * .9 + EZ * .2); leafg([C[q], C[q] + d * .05 + EZ * .01, C[q] + d * .10 + EZ * .012, C[q] + d * .145], EZ, .027, 'jleaf', 'head', True, .25, .3, .0, 4, 6, 5, LP, .002, False)
    if deg > 40: egg(C[8] + rad_(deg) * .018 + EZ * .016, V(.8, 1.3, .8) * .017, 'bud', 'head', True, T[8] + EZ * .5)
for i, (deg, R_, side, z) in enumerate(((44, .052, .6, .8), (60, .066, -.5, .9), (72, .050, .7, .7), (84, .080, -.2, 1.), (95, .054, -1., .5), (103, .066, .8, .8), (113, .090, -.1, 1.), (121, .056, -1., .5), (130, .072, .9, .7), (137, .098, -.3, 1.), (146, .062, -1.1, .4), (151, .078, .9, .7), (158, .100, -.1, 1.), (166, .066, -1.1, .6), (170, .078, 1.0, .7), (78, .056, .4, -.9), (106, .064, -.2, -1.), (128, .074, .3, -1.), (148, .080, -.2, -1.), (166, .080, .4, -1.))): p = near(deg); n = unit(rad_(deg) * side * .7 + EZ * z); blossom(p + n * (.052 + .010 * (i % 2)), n + EZ * .35 * np.sign(z), R_, 'head', True, i * 1.1, .34)
blossom(ring(180, .0, .075), EZ + EY * .1, .150, 'head', False, pi / 2, .36, True); blossom(ring(180, .01, -.06), -EZ, .110, 'head', False, 0., .36)
for i, deg in enumerate((38, 50, 58, 68, 80, 90, 99, 110, 118, 126, 134, 142, 153, 161, 172)): p = near(deg); s_ = (-1) ** i; d = unit(rad_(deg) * s_ + tan_(deg) * .8 + EZ * .15 * (-1) ** (i // 2)); q = p + rad_(deg) * s_ * .03; l = .13 + .03 * np.sin(i * 2.1); leafg([q, q + d * l * .35 + EZ * .012, q + d * l * .7 + EZ * .012, q + d * l], EZ, .034, 'jleaf', 'head', True, .25, .3, .0, 4, 7, 5, LP, .002, False)
for p, d, R_, bn in JOBS: blossom(p, d, R_, bn, True, R_ * 90, .4)
# roots of the antlers grip the brow and run down as the lines of the face
for a, l in ((.6, .10), (1.35, .15), (2.2, .10), (4.2, .13)):
    d = V(np.cos(a), 0, np.sin(a)); pts = [B0 + EY * .040 + d * .022]
    for s_ in (.4, .75, 1.): o = B0 + d * (.030 + l * s_ * .7) + V(0, .12, 0); g = np.linspace(0, .5, 200); fz = field(K.base, o - V(0, 1, 0) * g[:, None]); i_ = np.nonzero(fz < 0)[0]; pts.append(o - V(0, g[i_[0]] if len(i_) else .1, 0) + V(0, .008 * (1 - s_) - .004, 0))
    tube(pts, [.030, .021, .013, .003], 'twig', 'head', 10, 7, True, 0., .4)
# ------------------------------------------------------------------ the last tree: a seedling that floats in the light of the hollow
B('orb0', 'chest', HC + V(0, -.02, -.10)); SB = HC + V(0, -.135, -.050)
egg(SB, V(.030, .034, .030), 'heart', 'orb0', False, (0, 1, 0), 9, 12)
for a in np.arange(5) * 1.2566: d = V(np.cos(a), 0, np.sin(a)); tube([SB + V(0, -.02, 0), SB + d * .022 + V(0, -.040, 0), SB + d * .020 + V(0, -.066, 0), SB + d * .034 + V(0, -.092, 0)], [.007, .005, .0035, .001], 'sap', 'orb0', 8, 5)
ST, _, _ = tube([SB + V(0, .02, 0), SB + V(.010, .095, .006), SB + V(-.008, .180, .012), SB + V(.004, .255, .018)], [.011, .009, .007, .004], 'sap', 'orb0', 12, 6)
for q, a, l, w in ((5, .1, .110, .036), (5, 3.0, .104, .034), (8, .9, .090, .030), (8, 2.4, .088, .030), (11, .35, .078, .026), (11, 2.85, .078, .026), (11, 1.6, .070, .024)): d = unit(V(np.cos(a), .62 + .08 * (q - 5), np.sin(a) * .8 + .25)); leafg([ST[q], ST[q] + d * l * .35 + V(0, .008, 0), ST[q] + d * l * .7 + V(0, .008, 0), ST[q] + d * l], V(0, .7, .9) - d * .2, w, 'sprout', 'orb0', False, .25, .2, .03, 4, 9, 5)
B('orb1', 'chest', HC + V(0, .02, .05))
for x, y, z, r in ((.055, .10, .03, .008), (-.060, .03, .02, .007), (.030, .160, .06, .006), (.070, -.09, .05, .007), (-.035, -.15, .05, .006), (-.03, .17, .10, .005), (.05, .22, .14, .005)): egg(HC + V(x, y, z), V(1, 1, 1) * r, 'mote', 'orb1', False, (0, 1, 0), 5, 7)
# ------------------------------------------------------------------ the train: the blossom of his haunch lets go, sweeps round him and flies on ahead
for i, bn in enumerate(('orb2', 'orb3', 'orb4')): f = pi / 2 - i * 2 * pi / 3; B(bn, 'root', V(np.sin(f), .8, np.cos(f)))
PL = catmull([V(.06, 1.42, -.46), V(.24, 1.52, -.78), V(.62, 1.46, -1.06), V(1.02, 1.22, -.86), V(1.18, .92, -.26), V(1.06, .58, .42), V(.72, .32, 1.02), V(.18, .28, 1.36), V(-.34, .48, 1.46), V(-.74, .82, 1.34), V(-1.00, 1.18, 1.10)], 300); PT = unit3(np.gradient(PL, axis=0)); r3 = np.random.default_rng(5); FL = []
for i in range(330):
    u = r3.uniform(0, 1) ** 1.25; j = int(u * 299); T = PT[j]; o1 = unit(np.cross(T, V(0, 1, 0))); o2 = np.cross(o1, T); w_ = np.interp(u, [0, .10, .35, .7, 1], [.150, .160, .110, .075, .045]); p = PL[j] + o1 * np.clip(r3.normal(), -1.7, 1.7) * w_ + o2 * np.clip(r3.normal(), -1.7, 1.7) * w_; l = r3.uniform(.7, 1.25) * np.interp(u, [0, .5, 1], [.112, .104, .066]); p[1] = max(p[1], .06)
    if len(FL) >= 185 or any(np.linalg.norm(p - q) < .060 for q in FL) or field(K.base, (p * V(1, 1, 1))[None])[0] < .05: continue
    FL.append(p); bn = 'hips' if u < .13 else 'orb2' if u < .42 else 'orb3' if u < .72 else 'orb4'; d = unit(T * 1.0 + r3.normal(size=3) * .55); n = unit(r3.normal(size=3) + V(.5, .3, .8))
    if i % 9 == 0 and u < .75: blossom(p, n, l * .62, bn, False, i, .45)
    elif i % 6 == 1: leafg([p - d * l * .6, p - d * l * .2 + n * l * .08, p + d * l * .25 + n * l * .08, p + d * l * .7], n, l * .26, 'jleaf', bn, False, .25, .3, .0, 4, 6, 5, LP, .002, False)
    else: leafg([p - d * l * .5, p - d * l * .15 + n * l * .06, p + d * l * .2 + n * l * .16, p + d * l * .5 + n * l * .34], n, l * .40, 'petal', bn, False, .20, .10, .0, 2, 6, 5, PET, .002, False)
# ------------------------------------------------------------------ sap that races up: drops of gold climb in two winding lines from the hollow round the neck into the antlers
for k in range(2):
    U_ = np.linspace(.10, 1, 8) ** .92; ce = catmull([HC + V(0, .10, .10), V(0, 1.72, .56), V(0, 1.95, .56), V(0, 2.18, .60), B0 * V(0, 1, 1) + V(0, .05, .02)], 60); rx = np.interp(U_, [0, .2, .6, 1], [.05, .235, .215, .115]); a_ = pi * (.15 + 1.0 * k) + U_ * 2 * pi * 1.15; C = np.stack([np.interp(U_, np.linspace(0, 1, 60), ce[:, q]) for q in range(3)], 1) + np.stack([np.sin(a_) * rx, 0 * a_, np.cos(a_) * rx * .75], 1); TA = unit3(np.gradient(C, axis=0))
    for i in range(8):
        if field(K.base, C[i][None])[0] < .012: continue
        r_ = .0125 * (1.15 - .5 * U_[i]) * (1.2 if i % 3 == 0 else .85); tear(C[i], r_, 'gold', 'chest' if U_[i] < .22 else 'neck' if U_[i] < .5 else 'neck1' if U_[i] < .8 else 'head', TA[i])
# ------------------------------------------------------------------ new growth: golden shoots push out of the crown, uncurl and set buds
for deg, l, bend in ((40, .20, 1), (64, .30, -1), (88, .34, 1), (112, .30, -1), (134, .26, 1), (156, .22, -1), (173, .16, 1)):
    p = near(deg); D = unit(rad_(deg) + EY * .55 + EZ * .12 * bend); Q = unit(np.cross(EZ, D)) * bend; cr = l * .17; top = p + D * l; ce = top + Q * cr; a = np.linspace(pi, pi - 2.6 * pi, 12); tube([p, p + D * l * .4 - Q * l * .07, p + D * l * .8 - Q * l * .03] + [ce + Q * np.cos(q) * r + D * np.sin(q) * r for q, r in zip(a, cr * np.linspace(1, .2, 12))], [.011, .008, .006, .0045, .004, .005], 'grow', 'head', 26, 5, True); egg(ce, V(1, 1.2, 1) * .013, 'gold', 'head', True, D, 5, 7)
    for q, sg in ((.45, 1), (.72, -1)): o = p + D * l * q; g = unit(D * .6 + Q * sg); leafg([o, o + g * l * .16 + EZ * .006, o + g * l * .32], EZ, l * .07, 'jleaf', 'head', True, .25, .2, .0, 3, 5, 5, LP, .002, False)
# ------------------------------------------------------------------ paint
fib = lambda P, sc, f=1., s=0.: noise3(P * V(*sc) + s, f, 3)
def furmask(P, N):
    """1 where the wood has turned to fur: head, neck, back and the top of the haunch; the border runs out in fibres."""
    y, z = P[:, 1], P[:, 2]; n = fib(P, (52, 9, 34), 1.) - .5; nk = smooth(1.62, 1.80, y + .22 * n); bk = smooth(-.34, -.46, z) * smooth(1.14, 1.34, y + .26 * n) + smooth(.16, -.04, z) * smooth(1.40, 1.48, y + .2 * n); return np.clip(np.maximum(nk, bk), 0, 1)
def barkc(P, N, along='y'): leg = smooth(1.12, .98, P[:, 1]); a_, b_ = fib(P, (75, 9, 75), 1.), fib(P, (80, 80, 12), 1.); g = np.where((P[:, 2] < .12) & (P[:, 1] > 1.05), b_, a_); big = noise3(P, 7., 3); v = np.clip(.36 + 1.25 * (g - .5) + .8 * (big - .5) + .12 * N[:, 1], 0, 1); return ramp(BARK, v), g, leg
def sap(P):
    """Veins of golden light under the bark: strongest near the chest, thinner towards the ground."""
    n = noise3(P * V(1, .09, 1) + 8.3, 10., 2); ln = smooth(.034, .004, np.abs(n - .5)); d = np.linalg.norm((P - HC) * V(1, .8, 1), axis=1); near = smooth(.62, .26, d) * (P[:, 1] > .80); legs = .42 * smooth(.12, .45, P[:, 1]) * smooth(1.10, .85, P[:, 1]) * smooth(.46, .60, noise3(P + 3, 4., 2)); return np.clip(ln * np.maximum(near, legs), 0, 1)
def sapm(A, N, q, P): m = sap(P) * (1 - furmask(P, N)); return smooth(.0, .55, m), mix(X('#9a3a1e'), X('#ffc65a'), smooth(.35, .95, m)), .15 + .85 * smooth(.35, .95, m)
def bark(A, N, q, P): c_, g, leg = barkc(P, N); ms = smooth(.42, .86, N[:, 1] + 1.1 * (noise3(P, 11.3, 4) - .5) + .35 * (noise3(P, 45., 2) - .5)) * .85 * smooth(.02, .10, P[:, 1]); c_ = mix(c_, ramp(FUR, .30 + .5 * (noise3(P, 60., 2))), ms); tip = smooth(.060, .0, P[:, 1]) * smooth(.07, .16, np.minimum(np.hypot(np.abs(P[:, 0]) - W_[0], P[:, 2] - W_[2]), np.hypot(np.abs(P[:, 0]) - F_[0], P[:, 2] - F_[2]))); return np.ones(len(P)), mix(c_, X('#7fe08a'), tip * .85), 0.
def furr(A, N, q, P): m = furmask(P, N); g = np.where(q[:, 2] > -.25, fib(P, (70, 26, 12)), fib(P, (62, 11, 24))); g = np.where((P[:, 2] < .1), fib(P, (62, 30, 10)), g); v = np.clip(.42 + np.where(q[:, 2] > -.25, .40, .75) * (g - .5) + .25 * (noise3(P, 6., 2) - .5) - .25 * (1 - m), 0, 1); return m, ramp(FUR, v), 0.
def hollow(A, N, q, P):
    r = np.hypot(A[:, 0] / .165, (A[:, 1] - HC[1]) / .305); inn = (A[:, 2] < TC[2] + TR[2] * .86) & (A[:, 2] > .11) & (np.abs(A[:, 0]) < .22) & (np.abs(A[:, 1] - 1.24) < .36); O = V(0, 1.235, .315); fac = ((O - P) * N).sum(1); m = inn * (fac > 0) * smooth(1.35, 1.10, np.linalg.norm((A - O) / V(.205, .335, .180), axis=1)); g = fib(P, (60, 8, 60)); core = np.hypot(P[:, 0] / .15, (P[:, 1] - 1.13) / .26); return m, ramp(['#4a140a', '#a83c0c', '#ee8418', '#ffc64a'], np.clip(.98 - .72 * core + .8 * (g - .5), 0, 1)), .62
def inner(A, N, q, P):
    """The light of the chest runs on inside the basket of the waist."""
    z = A[:, 2]; cy = np.interp(z, [-.42, -.16, .10], [1.345, 1.35, 1.34]); r = np.interp(z, [-.42, -.16, .10], [.120, .094, .130]); d = np.hypot(A[:, 0], A[:, 1] - cy) - r; m = smooth(.012, .003, d) * smooth(-.44, -.34, z) * smooth(.20, .12, z) * smooth(1.42, 1.36, A[:, 1]); return m, mix(X('#ff8a1a'), X('#ffe08a'), noise3(P, 22., 3)), 1.1
def rimw(A, N, q, P):   # the thick edge of the hollow: dark old wood in front, warmer and brighter the deeper it goes
    v_ = (A[:, 1] - HC[1]) / HV; r = 1 + (np.abs(A[:, 0]) - mouthx(np.clip(v_, -1, 1))) / .15 + np.maximum(0, np.abs(v_) - .97) * 2; m = smooth(.94, .84, r + .10 * (noise3(P, 14., 2) - .5)) * (A[:, 2] > TC[2] + .04) * (np.abs(v_) < 1.05); w = smooth(.3, .5, np.abs(((r * 16 + .8 * noise3(P, 9., 2)) % 1) - .5)); u = np.clip((A[:, 2] - TC[2] - .06) / .17 + .30 * (noise3(P, 11., 2) - .5), 0, 1); return m, ramp(['#ffb03c', '#d9762a', '#7c3a2a', '#3a1c34'], u) * (1 - .35 * w)[:, None], .55 * (1 - u) ** 1.5
# face: heartwood blaze in the form of a leaf, dark sweep round the eye, small nose
hq = lambda q: np.c_[np.abs(q[:, 0]), q[:, 1:]]
FA = unit(V(0, -.19, .50)); FU = V(0, FA[2], -FA[1]); FO = V(0, .040, .0); KN = None
def grain_(q):
    a = hq(q) - FO; al = a @ FA; hi = a @ FU; ph = np.arctan2(a[:, 0], hi + .085); la = ph * .125; e_ = V(.150, .030, .215) - FO; ae = e_ @ FA; le = np.arctan2(e_[0], e_ @ FU + .085) * .125; dx, dy = la - le, (al - ae) * .72; d2 = dx ** 2 + dy ** 2 + 1e-6; rk = .062; psi = np.where(d2 > rk ** 2, dx * (1 - rk ** 2 / d2), 0) + le; kn = np.sqrt(d2); s_ = np.where(kn > rk * 1.55, psi, psi); return al, la, hi, kn, s_
def calm(q): al, la, hi, kn, s_ = grain_(q); return smooth(.150, .105, la - .16 * np.clip(al - .1, 0, 1))
EDA = [-.10, -.03, .05, .11, .17, .25, .34, .46, .62]; EDW, EDB = [.002, .008, .017, .025, .028, .036, .060, .130, .36], [.012, .030, .060, .105, .160, .190, .225, .300, .42]   # half width of the pale wood, and of the bark round it
def edges(q, P): al, la, hi, kn, s_ = grain_(q); st = noise3(np.c_[la * 88, al * 8, np.sign(P[:, 0]) * .0 + 2.7], 1., 3) - .5; f_ = noise3(np.c_[la * 190, al * 11, 0 * al + 9.1], 1., 2) - .5; return al, la, st, f_, la / np.interp(al, EDA, EDW), la / np.interp(al, EDA, EDB)
def facem(q, P): al, la, st, f_, e0, e1 = edges(q, P); return smooth(1.10, .90, e1 + .75 * st + .30 * f_) * (q[:, 1] > -.26) * smooth(-.075, .035, al + .30 * st + .10 * f_) * np.where(q[:, 2] > .20, smooth(-.014, .002, (P[:, 1] - myw(P)) / H), 1.)
PLT = [(.052, .104, .034, .013, .5), (.080, .046, .044, .015, -.35), (.112, -.012, .046, .018, -.8), (.036, .084, .030, .008, .25), (.090, .098, .036, .017, .4), (.086, -.050, .040, .011, -.6)]
def plates_(q):
    """Slabs of bark that have grown in over the pale wood: how much of one lies here, and its raised edge. Not the same on both sides."""
    a = np.where(q[:, 0] < 0, 1., 0.); y, z, x = q[:, 1], q[:, 2], np.abs(q[:, 0]); o, ed = np.zeros(len(q)), np.zeros(len(q)); st = noise3(q * V(60, 60, 14) + 4., 1., 2) - .5
    for i, (x0, y0, l, w, t) in enumerate(PLT):
        s_ = 1 + .30 * np.sin(i * 2.3 + a * 2.); dx, dy = x - x0 * (1 + .10 * (a - .5) * (-1) ** i), y - y0 - .012 * (a - .5) * (-1) ** i; u, v = dx * np.sin(t) + dy * np.cos(t), dx * np.cos(t) - dy * np.sin(t); d = np.maximum(np.abs(u) / (l * s_), np.abs(v) / (w * s_)) + .45 * st; o = np.maximum(o, smooth(1.04, .92, d) * (z > .04)); ed = np.maximum(ed, smooth(.16, .03, np.abs(d - .98)) * (z > .04))
    return o, ed
def face_(A, N, q, P):
    """Heartwood that is still partly in its bark: cream on the bridge of the nose, rose, then violet on the cheeks."""
    al, la, st, f_, e0, e1 = edges(q, P); kn, s_ = grain_(q)[3:]; m = facem(q, P); w = s_ * 112 + 1.3 * (noise3(P, 9., 2) - .5) + .3 * al; ln = smooth(.26, .48, np.abs((w % 1) - .5)) * (.45 + 1.1 * noise3(P, 26., 2)); bg = ramp(['#d9a878', '#f0cf9c', '#f8e4bc', '#f0cd9c', '#d9a07a'], np.clip(np.interp(al, [.0, .12, .30, .50, .65], [0, .3, .55, .75, 1.]) + .16 * f_ + .10 * (noise3(P, 12., 3) - .5), 0, 1)); rg = smooth(.24, .46, np.abs((((kn + .010 * (noise3(P, 16., 2) - .5)) * 92) % 1) - .5)) * smooth(.158, .100, kn) * smooth(.050, .064, kn); c_ = mix(mix(bg, X('#b8764e'), np.clip(ln, 0, 1) * .55 * calm(q) * (1 - smooth(.158, .100, kn))), X('#a0603e'), rg * .62)
    pl = plates_(q); k = np.clip((e0 - .74) / 1.05 + 1.15 * st + .42 * f_ + .95 * pl[0], 0, 1); bk = ramp(BARK, np.clip(.34 + 1.15 * st + .75 * f_ + .16 * N[:, 1], 0, 1)); mid = ramp(['#f0cd9c', '#c58a72', '#8a5a78', '#5a3a62'], k); c_ = np.where(k[:, None] < .02, c_, mix(mix(c_, mid, smooth(0, .30, k)), bk, smooth(.50, 1., k))); ey = smooth(.115, .055, kn); c_ = c_ * (1 - .55 * pl[1])[:, None]; return m, mix(c_, X('#2c1a38'), ey * .55), .03
def cracks_(q, P):   # fine cracks in the wood: from the roots of the antlers over the brow, and down the temple; the sap in them is his power
    al, la, hi, kn, s_ = grain_(q); ph = la / .125; sd = np.where(P[:, 0] < 0, 7.3, 0.); o = np.zeros(len(P)); g = np.zeros(len(P))
    for k, (a0, a1, p0, p1, w) in enumerate(((-.01, .50, .47, .40, .0040), (.03, .24, 1.34, 1.16, .0036))):
        u = (al - a0) / (a1 - a0); n = noise3(np.c_[al * 15, sd + k * 3.1, 0 * al], 1., 2) - .5 + .35 * (noise3(np.c_[al * 48, sd + k * 5.7, 0 * al], 1., 2) - .5); d = np.abs(ph - lerp(p0, p1, u) - .07 * n) * .125; on = smooth(-.02, .03, u) * smooth(1., .82, u); w_ = w * (1.05 - .75 * np.clip(u, 0, 1)); o = np.maximum(o, smooth(1.25, .55, d / w_) * on); g = np.maximum(g, np.exp(-(d / (w_ * 3.4)) ** 2) * on)
    o, g = [z * (P[:, 1] > K.hc[1] - .14) * smooth(.050, .070, kn) for z in (o, g)]; return o, g, smooth(.24, -.02, al)
def glowm(A, N, q, P): o, g, up = cracks_(q, P); return np.maximum(smooth(.0, .5, o), g * .45) * facem(q, P), mix(X('#2f9a52'), X('#c8ff9a'), smooth(.25, .9, o) * (.55 + .45 * up)), .12 + (.35 + .80 * up) * smooth(.25, .9, o)
def sweep_(A, N, q, P): a = hq(q); C = catmull([V(.150, .040, .130), V(.168, .052, .070), V(.172, .072, .000), V(.170, .110, -.070)], 60); d, j = cKDTree(C).query(a, workers=-1); w = .013 * np.sin(pi * np.clip(j / 59 * .86 + .10, 0, 1)); return smooth(1.2, .7, d / w) * .8, '#1c1426', 0.
def browm(A, N, q, P): a = hq(q); d = np.linalg.norm((a - V(.128, .060, .215)) / V(.066, .024, .090), axis=1); return smooth(1.15, .35, d) * .30 * facem(q, P), '#3a2444', 0.   # the brow casts a soft shade into the socket
def nose(A, N, q, P): a = hq(q); wx = .0455 * (1 - .50 * np.clip((-.054 - a[:, 1]) / .034, 0, 1)); d = np.linalg.norm((a - V(0, -.0600, .608)) / np.c_[wx, 0 * wx + .0280, 0 * wx + .036], axis=1); up = smooth(-.058, -.040, a[:, 1]); r_ = (a - V(.0275, -.056, .611)) @ rot(0, 0, 34); hole = smooth(1.2, .75, np.hypot(r_[:, 0] / .0062, r_[:, 1] / .0104)); pit = noise3(P, 150., 2); return 1 - smooth(.95 - .22 * up, 1.10 + .24 * up, d + (.10 + .22 * up) * (noise3(P, 60., 2) - .5)), mix(mix(X('#241426'), X('#6e5068'), np.clip(smooth(.15, .95, N[:, 1]) * .8 + .25 * (pit - .5), 0, 1)), X('#0c0610'), hole), 0.
def lips(A, N, q, P): d = (P[:, 1] - K.my(P)) / H; z = q[:, 2]; ok = smooth(.465, .525, z) * (z < .70) * (np.abs(q[:, 0]) < .1); return smooth(.0036, .0012, np.abs(d) / np.interp(z, [.465, .52, .58], [.35, .8, 1.])) * ok * .85, '#4a2436', 0.
K.coat('#22a873', '#22a873', '#22a873', 'bare', .04, 1., tone=.05, gap=.2, nose=None, mouthc='#241020', rough=.70, marks=[bark, sapm, furr, face_, browm, glowm, sweep_, nose, lips, inner, rimw, hollow])
skin0, pal0 = K._skin, K._pal
def grv(P): q = (P - K.hc) / H; g_ = grain_(q); w = g_[4] * 112 + 1.3 * (noise3(P, 9., 2) - .5) + .3 * g_[0]; return smooth(.26, .48, np.abs((w % 1) - .5)) * calm(q) * facem(q, P) * (P[:, 1] > 1.9)
def skin(P, N): c_, hm, ro, em = skin0(P, N); m = furmask(P, N); g = np.where((P[:, 2] < .12) & (P[:, 1] > 1.05), fib(P, (80, 80, 12)), fib(P, (75, 9, 75))); return c_, hm - .0022 * cracks_((P - K.hc) / H, P)[0] * facem((P - K.hc) / H, P) + (.0065 * (1 - m) + .0030 * m) * (g - .5) * (P[:, 1] < 2.0) + .0012 * (g - .5) * (P[:, 1] >= 2.0) - .0008 * grv(P) + .0040 * plates_((P - K.hc) / H)[0] * facem((P - K.hc) / H, P), ro, em
def pal(p, t, x, P, N, wob=0.):
    c_, hm, ro, em = pal0(p, t, x, P, N, wob); nm = next(k for k, v in K.pals.items() if v is p); s_ = np.abs(x - .5) * 2; one = np.ones(len(t))
    if nm in ('mane', 'cape', 'tailh'):
        g = noise3(np.c_[x * 16, t * 2.2, P[:, 1] * 1.5 + P[:, 2]], 1., 3); q = {'mane': [.05, .28, .50, .84, 1.1], 'cape': [0, .28, .50, .82, 1.1], 'tailh': [.12, .34, .50, .74, 1.0]}[nm]; fi = noise3(np.c_[x * 34, t * 3.0, P[:, 1] * 1.2 + P[:, 2]], 1., 2); v = np.interp(t, [0, .25, .55, .85, 1], q) + .50 * (g - .5) + .42 * (fi - .5) - .22 * s_ ** 2; c_ = ramp(FUR, np.clip(v, 0, 1)); hm = hm + .0022 * (g - .5); ro = one * .58
        if nm == 'cape': w = smooth(.24, .02, t + .6 * (g - .5)) * .70; c_ = mix(c_, ramp(BARK, np.clip(.24 + 1.1 * (g - .5), 0, 1)), w)
        if nm == 'tailh': c_ = mix(ramp(['#3a2a5c', '#7a4a98', '#c882c4', '#ff9a9c', '#ffd8b8'], np.clip(v * .55 + .62 * smooth(1.35, .50, P[:, 1]), 0, 1)), c_, smooth(1.30, 1.42, P[:, 1]) * .35)
        em = em + c_ * (.10 * smooth(.6, 1., t))[:, None]
    elif nm in ('twig', 'bough'):   # fine grain that runs with the wood; the sap lies in threads between the fibres, green where it leaves the brow, gold above
        big_ = nm == 'bough'; cu, su = np.cos(x * 6.283), np.sin(x * 6.283); T_ = t * (26 if big_ else 5); g = noise3(np.c_[cu * 4.2, su * 4.2, T_ * .55], 1., 3); f_ = noise3(np.c_[cu * 9., su * 9., T_ * .40], 1., 2); c_ = ramp(BARK, np.clip(.16 + .34 * t + .62 * (g - .5) + .55 * (f_ - .5), 0, 1))
        v1 = np.abs(noise3(np.c_[cu * 1.5, su * 1.5, T_ * .16 + 3], 1., 2) - .5); v2 = np.abs(noise3(np.c_[cu * 2.8 + 5, su * 2.8, T_ * .22], 1., 2) - .5); th = np.interp(t, [0, .35, .8, 1], [1., .75, .55, .2] if big_ else [.9, .35, .0, .0]); sv = np.clip(smooth(.075, .018, v1) + .0 * v2, 0, 1) * th * .85; so = smooth(.190, .03, v1) * th; near_ = smooth(.42, .06, np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - B0, axis=1)); hue = mix(ramp(['#ffb23c', '#ffd873'], np.clip(g, 0, 1)), X('#9dffa6'), near_ * .9)
        c_ = mix(c_, hue * X('#e8a24a'), so * .38); c_ = mix(c_, hue, sv); em = em + hue * (sv * 1.10 + so * .10)[:, None]; c_ = mix(c_, ramp(FUR, .5 + .5 * g), smooth(.20, 1.05, N[:, 1] + .8 * (noise3(P, 14., 2) - .5)) * .62 * smooth(.8, .3, t)); hm = hm + .0035 * (g - .5) + .0015 * (f_ - .5); ro = one * .72
    elif nm in ('jleaf', 'ear', 'sprout'):
        q = {'jleaf': ['#0f6a58', '#22a873', '#8fe88a'], 'ear': ['#0c5a50', '#1f9f72', '#a8f29a'], 'sprout': ['#0f7a4a', '#2fb866', '#a4f07c']}[nm]; vn = np.maximum(smooth(.10, .03, s_), smooth(.09, .03, np.abs(((t - s_ * .16) * 6 % 1) - .5)) * .7 * smooth(1., .7, s_)); c_ = ramp(q, np.clip(t * .9 + .25 * s_, 0, 1)) * (.88 + .24 * noise3(P, 40., 2))[:, None]
        if nm == 'ear': c_ = mix(c_, X('#ff9c96'), smooth(.75, .1, s_) * smooth(.95, .35, t) * .55 * (N[:, 2] > 0))
        c_ = mix(c_, X('#eaffb4'), vn * .75); em = c_ * ((.10 + .25 * vn) * (1 if nm != 'sprout' else 1.4))[:, None]
    elif nm == 'grow': c_ = ramp(['#ffae2a', '#ffd458', '#d8f27a', '#9be86a'], t); em = c_ * (.75 * smooth(1., .1, t) + .18)[:, None]
    elif nm == 'sap': c_ = mix(X('#7a3a1c'), X('#1f8f52'), smooth(.0, .4, t)); em = c_ * .25
    elif nm == 'petal': c_ = ramp(['#ffe9c8', '#ffb3a4', '#ff7a78', '#f2486a'], np.clip(t * .95 + .10 * s_, 0, 1)) * (.90 + .20 * noise3(np.c_[x * 14, t * 2, P[:, 0] * 4], 1., 2))[:, None]; em = c_ * (.10 + .16 * smooth(.5, .0, t))[:, None]; ro = one * .55
    return c_, hm, ro, em
K._skin, K._pal = skin, pal; K.shade = (.66, .52, .70); K.alive = .10
# ------------------------------------------------------------------ pose: he lifts a forefoot; flowers stay where it stood
K.pose = dict(neck=[-.06, .12, 0], neck1=[-.04, .14, 0], head=[.14, .22, -.03], faR=[-.80, 0, .05], fbR=[1.30, 0, 0], fcR=[-.10, 0, 0], baR=[.10, 0, 0], bbR=[-.08, 0, 0], baL=[-.12, 0, 0], bbL=[.10, 0, 0], tail1=[.06, .10, 0], tail2=[.05, .12, 0], root=[0, -.12, 0])
if os.environ.get('COUNT'):
    from collections import Counter
    C_ = Counter()
    for (q, g, sl), mt, bn, mi in K.parts: C_[list(K.pi)[int(np.asarray(sl)[0, 0] // 2)]] += len(g) * (2 if mi else 1)
    print(C_, sum(C_.values()), len(b.p))
# ------------------------------------------------------------------ alive in the game: one window, the amber light in the hollow; petals leave the ring, blossoms stay where he walked
from wonder import wonder
def light_(A, N, q, P): O = V(0, 1.235, .315); d = np.linalg.norm((A - O) / V(.205, .335, .180), axis=1); return hollow(A, N, q, P)[0] * smooth(.80, .90, d) * smooth(TC[2] + .13, TC[2] + .08, A[:, 2]), 0, 0.
TKD = cKDTree(TP)
def tailend(A, N, q, P): d, j = TKD.query(A, workers=-1); return smooth(.70, .97, j / 63.) * (d < .17), 0, 0.   # only the tip of the tail comes apart
wonder(K, sky='amber', window=[light_], colors=['#5a1a0a', '#dc7418', '#ffc450'], heart=tuple(HC + V(0, -.12, -.2)), ends=[tailend], into='petals', shed=['petal'], flow=[('mane', .4), ('cape', .4), ('tailh', .1)], trace='blossoms', power=tuple(CC), reach=.34)
K.save(res=.0060, tris=27000, head_tex=2.4)
