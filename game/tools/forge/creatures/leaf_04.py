"""LEAF 4. HUTANOR, the elder in whom the year never ends.

One idea: his hair is a whole year. On one shoulder it is late autumn, the leaves let go, and while they fall they turn young again, fly up and grow on the other arm, where it is always spring.
Power: the golden throat in which his call ripens, it runs time backwards in the leaves: they lift off the ground, stream round him from crimson to green and take root on his staff, Long Call and Four Hands

What is magic about it (the magic is time)
  the hair       a broad tent of leaves from crimson over gold to jade, all of it one slow turning year.
  the stream     fallen leaves that fly up again. They leave the autumn shoulder and land in the spring.
  the throat     a pouch of amber light under the chin, the sound of all forests in it.
  cheek fans     the plates of an old orangutan have opened into two ginkgo leaves, the oldest leaf there is. One is gold, one is green.
  the staff      a stem he once planted. It blossoms and bears fruit at the same time, because beside him every month is now.
What is still an orangutan: very long arms, one closed fist on the ground, hands instead of feet, broad cheeks, the long quiet upper lip, the look of a grandfather.
The ring: a collar he wove himself, three branches over and under, with one ripe fig as its stone.
Colour: crimson and tangerine, gold in the middle, jade and lime; the face is evening violet. Light: only the throat, the fruit answers it."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.spatial.transform import Rotation
import hero, kit
K = Beast('leaf_04'); GLOW = '#e2b45c'; b = K.b; B = b.bone; X = hexc; pi = np.pi; rr = np.random.default_rng(44)
# ------------------------------------------------------------------ colours
for n_ in ('orange', 'red', 'gold', 'hair'): K.pal(n_, ['#5a1430', '#f0541e', '#ffc23c'], rough=.7)
YEAR = dict(orange=(['#5a1236', '#b8203a', '#f0481e', '#ff8a24', '#ffc84a'], ['#7a4a1c', '#d8922a', '#ffce3c', '#fff08a', '#fffbd0'], ['#0e4a4a', '#128a5e', '#2fbf5a', '#8ce04a', '#e8ff96']),
            red=(['#4a0f3c', '#94163e', '#dc2a30', '#ff5426', '#d01e4c'], ['#7a3a1c', '#d8762a', '#ffb43c', '#ffe07a', '#ffc85a'], ['#0c3f52', '#0f7a70', '#1fb48a', '#5fe0a0', '#c8ffd4']),
            gold=(['#6a1830', '#d8401c', '#ff9024', '#ffc83c', '#fff29a'], ['#8a5a1c', '#ecae2c', '#ffe04a', '#fff69a', '#ffffd8'], ['#146048', '#3fb04a', '#a8e03c', '#e4ff70', '#ffffd0']),
            hair=(['#46103c', '#9a1c3c', '#e4482a', '#ff8636', '#ffc870'], ['#744220', '#d08a2c', '#ffc844', '#ffec90', '#fffbd0'], ['#0c3a4c', '#117a66', '#35b86a', '#8ce46a', '#dcffa8']))
def season(P, w=.10):
    """0 = deep autumn on his left, 1 = spring on his right. The border wanders a little."""
    return smooth(-.42, .50, P[:, 0] + w * 2 * (noise3(P, 3.5, 2) - .5))
def yearc(nm, t, k): A_, M_, S_p = [ramp(q, np.clip(t, 0, 1)) for q in YEAR[nm]]; return mix(mix(A_, M_, smooth(.18, .50, k)), S_p, smooth(.50, .80, k))
K.pal('beard', ['#6a3f9a', '#a884d4', '#e4ccf4', '#fff4e0'], rough=.8)
K.pal('twig', ['#5a3a5a', '#a87a5c', '#f0c890', '#b8845c'], rough=.8); K.pal('twig2', ['#6a3f5a', '#b8845c', '#f4d4a0', '#a87450'], rough=.8); K.pal('trunk', ['#3a2350', '#6a4468', '#a87868', '#e0b080'], rough=.85); K.pal('vine', ['#1f8a4a', '#8ce04a', '#1f8a4a'], rough=.7)
K.pal('leafg', ['#0f7a52', '#3fc45a', '#c8f46a'], rib='#f4ffc0', rough=.6); K.pal('fig', ['#3a1460', '#7a2a9a', '#c04ab0', '#ff8ac0'], rough=.45); K.pal('mango', ['#ff6a24', '#ffb43c', '#fff09a'], glow=.45, rough=.4); K.pal('ramb', ['#a01e5a', '#e84a7a', '#ffb0c0'], rough=.5); K.pal('spine', ['#c8382e', '#e6a04a', '#c8d060'], rough=.6)
K.pal('nail', ['#4a3070', '#b49ae0', '#efe4ff'], rough=.5); K.pal('bloom', ['#ffd24a', '#ff6fa8', '#ffb4d0', '#fff0f4'], glow=.08, rough=.6); K.pal('fly', ['#ff5426', '#ffc83c'], rough=.6)
KIND = dict(orange='leafhair', red='leafhair', gold='leafhair', hair='hair', beard='hair', twig='bark', twig2='bark', trunk='bark', leafg='leaf', fig='fig', fly='fly')
# ------------------------------------------------------------------ body: a pot belly on short bent legs, wide shoulders, very long arms
K.S, K.L, K.H = 1.35, .4, 1.06; H = K.H; K.hc = V(0, 1.63, .34); NK = V(0, 1.42, .08); K.nk = [NK, K.hc]; K.nb = NK
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .58, -.28]); B('spine', 'hips', [0, .80, -.18]); B('chest', 'spine', [0, 1.06, -.06]); B('neck', 'chest', NK); B('head', 'neck', K.hc + V(0, -.08, -.16)); B('jaw', 'head', K.hc + V(0, -.12, .02))
K.tail = [V(0, .50, -.50), V(0, .46, -.54)]
b.ell('hips', [0, .56, -.27], [.27, .23, .24], .10); b.ell('hips', [.14, .52, -.30], [.16, .18, .19], .08); b.ell('spine', [0, .80, -.07], [.355, .32, .335], .12, rot(10)); b.ell('chest', [0, 1.08, -.02], [.375, .30, .285], .12, rot(12)); b.ell('chest', [0, 1.29, -.05], [.33, .19, .22], .12); b.ell('chest', [.17, 1.17, .14], [.19, .14, .13], .07, rot(-6, 20, -8))
b.cap('neck', [0, 1.36, .04], K.hc + V(0, -.05, -.12), .215, .180, .10); b.ell('neck', [0, 1.33, .275], [.178, .176, .160], .06)   # the throat pouch of the long call
S_, E_, W_ = V(.40, 1.32, .01), V(.72, .88, -.02), V(.86, .34, .20); K.pair('fa', 'chest', S_); K.pair('fb', 'fa', E_); K.pair('fc', 'fb', W_)
b.ell('faR', S_ + V(.01, -.02, 0), [.165, .180, .170], .07); b.cap('faR', S_, E_, .125, .092, .06); b.ell('faR', lerp(S_, E_, .45) + V(.01, 0, .02), [.112, .19, .118], .05, align(E_ - S_)); b.cap('fbR', E_, W_, .092, .062, .05); b.ell('fbR', lerp(E_, W_, .30) + V(.006, 0, .008), [.112, .185, .115], .05, align(W_ - E_)); b.ell('fbR', E_ + V(.004, 0, -.028), [.076, .082, .078], .03)
A_, N_, F_ = V(.17, .52, -.24), V(.42, .42, .03), V(.34, .135, -.14); K.pair('ba', 'hips', A_); K.pair('bb', 'ba', N_); K.pair('bc', 'bb', F_)
b.cap('baR', A_, N_, .155, .105, .08); b.ell('baR', lerp(A_, N_, .45) + V(.01, .01, 0), [.135, .19, .140], .05, align(N_ - A_)); b.cap('bbR', N_, F_, .098, .058, .05); b.ell('bbR', lerp(N_, F_, .32) + V(.0, 0, -.02), [.092, .130, .092], .04, align(F_ - N_))
# ---- hands: long fingers closed to a fist. The tunnel inside the fist is where the staff goes
def fist(bn, w, d, dors):
    d = unit(d); f = unit(dors - d * np.dot(dors, d)); s = np.cross(d, f); s = s if s[0] > 0 else -s; q = lambda x, u, z: w + s * x + d * u + f * z; R = np.stack([s, d, f], 1); b.ell(bn, q(0, .060, .008), V(.092, .082, .052), .03, R)
    for x, r, dn in ((-.069, .0300, .0), (-.023, .0325, .008), (.024, .0320, .005), (.069, .0275, -.006)):
        a, m, e, g = q(x, .105 + dn * .5, .036), q(x * 1.04, .200 + dn, .046), q(x, .214 + dn, -.030), q(x * .94, .128, -.056); b.cap(bn, a, m, r, r * .90, .010); b.ell(bn, a + f * .004, V(1.05, 1.0, 1.0) * r * 1.06, .010, R); b.ell(bn, m, V(1, 1, 1) * r * 1.0, .006, R); b.cap(bn, m, e, r * .92, r * .86, .005); b.cap(bn, e, g, r * .86, r * .70, .006)
    t0, t1, t2 = q(-.070, .040, -.010), q(-.096, .115, -.040), q(-.050, .165, -.082); b.cap(bn, t0, t1, .032, .028, .02); b.cap(bn, t1, t2, .028, .022, .006); K.nail.append((bn, t2 + d * .008, unit(t2 - t1), unit(-f), .015)); return s, d, f, q(0, .162, -.004)
K.nail = []; HS, HD, HF, GRIP = fist('fcR', W_, V(-.04, -1, .04), V(.06, .1, 1.))
# ---- feet: hands again. Long curled toes, the big toe stands off like a thumb
fd = unit(V(.50, 0, 1.)); fs = V(fd[2], 0, -fd[0]); at = lambda x, y, z: V(F_[0], 0, F_[2]) + fs * x + fd * z + V(0, y, 0)
b.ell('bcR', at(0, .060, -.025), [.058, .058, .070], .03); b.cap('bcR', at(0, .075, .0), at(0, .060, .130), .056, .050, .03); b.ell('bcR', at(.0, .052, .115), [.080, .048, .080], .03, rot(0, 27))
for x, l, r in ((-.040, .120, .0265), (.002, .135, .0275), (.043, .125, .0260), (.078, .100, .0235)):
    a, m, e = at(x, .058, .160), at(x * 1.25, .066, .160 + l * .62), at(x * 1.32, .026, .160 + l); b.cap('bcR', a, m, r, r * .92, .010); b.cap('bcR', m, e, r * .92, r * .80, .006); K.nail.append(('bcR', e + V(0, .012, 0) + fd * .012, unit(fd + V(0, -.55, 0)), unit(V(0, 1, 0) + fd * .5), .013))
a, m, e = at(-.050, .052, .040), at(-.128, .050, .085), at(-.150, .028, .160); b.cap('bcR', a, m, .034, .031, .02); b.cap('bcR', m, e, .031, .025, .006); K.nail.append(('bcR', e + V(0, .012, 0) + fd * .012, unit(fd + V(0, -.5, 0)), unit(V(0, 1, 0) + fd * .5), .015))
# ------------------------------------------------------------------ head: high dome, small close eyes, flat nose, wide soft muzzle, two plates of bark
h, c, e = K.h, K._c, K._e; K.nz = .30; K.nos = []
e('head', (0, .105, -.045), (.186, .205, .205), .06); e('head', (0, .030, .085), (.160, .155, .112), .06); c('head', (.024, .116, .176), (.158, .094, .118), .030, .032, .045); e('head', (.108, -.044, .112), (.056, .060, .060), .04)
e('head', (0, -.020, .194), (.022, .054, .024), .025); e('head', (.027, -.068, .240), (.024, .019, .026), .012); e('head', (0, -.060, .248), (.020, .019, .026), .012)
e('head', (0, -.136, .160), (.124, .080, .118), .045); e('head', (0, -.150, .226), (.094, .048, .070), .04); e('jaw', (0, -.216, .152), (.098, .044, .100), .045); e('jaw', (0, -.210, .222), (.066, .028, .046), .025); c('head', (.038, -.062, .206), (.104, -.136, .186), .012, .020, .022)
b.cut('head', h(.024, -.078, .270), V(.0105, .0058, .018) * H, .006 * H, rot(20, 0, 26)); b.cut('head', h(.100, .036, .222), V(.074, .052, .042) * H, .028 * H, rot(0, 22)); b.ell('head', h(.096, .034, .136), V(.080, .066, .052) * H, .012 * H)
K.mouth(-.184, .06, .32, .0015, .12, 0., -.030); b.p[-5:] = []; del K.mz; K.my = lambda P: K.hc[1] + H * (-.186 - .012 * smooth(.03, .11, np.abs(P[:, 0]) / H))
PC = V(0, -.030, 0)   # the cheek plates: two ginkgo fans. A soft notch in the middle, the upper lobe swings up
fan = lambda th: (1 - .20 * np.exp(-((th - .10) / .15) ** 2)) * (1 + .22 * np.sin(th)) * np.clip(np.cos((th - .10) * .98), .02, 1) ** .30
for r0, k0, tw, zz, n_, sm in ((.262, .128, .060, .066, 13, .022), (.205, .080, .060, .092, 9, .010)):
    for th in np.radians(np.linspace(76, -62, n_)):
        ra = V(np.cos(th), np.sin(th), 0); nn = unit(V(-.42 * np.cos(th), -.15 * np.sin(th), 1)); ra = unit(ra - nn * np.dot(ra, nn)); Rm = np.stack([ra, np.cross(nn, ra), nn], 1); w = fan(th); b.ell('head', h(*(PC + V(np.cos(th) * r0 * (.55 + .45 * w), np.sin(th) * r0 * (.55 + .45 * w), zz - .05 * (1 - w)))), V(k0 * w * (1 + .035 * np.sin(th * 13)), tw, .024) * H, sm * H, Rm)
EY_ = [(-.90, -.08), (-.66, .32), (-.08, .54), (.52, .44), (.90, -.02), (.79, -.44), (.34, -.72), (-.26, -.75), (-.67, -.56), (-.86, -.33)]
K.decal((.100, .032, .200), (.34, -.02, .94), .071, EY_, -8, .012, dict(top='#c8381e', low='#ffc83c', pupil='#160a24', lash='#24123c', slit=.44, tall=.47, iris=(.0, -.10, .92), edge=.026, glow=.05))
def soft_eye(x, y, shape, base=hero.eye_paint, **k):
    """The whole year in one eye: autumn at the upper lid, gold, and young green at the lower rim. An old kind lid over it."""
    c_, e_ = base(x, y, shape, **dict(k, spark=0., pupil=k['low'], slit=.01)); ins = smooth(.0, -.12, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape)); ix, iy, ir = k['iris']; r = np.hypot(x - ix, y - iy) / ir; q = (y - iy) / ir + .06 * np.sin(np.arctan2(y - iy, x - ix) * 9)
    I = np.stack([np.interp(q, [-1, -.62, -.2, .25, .8], [X(z)[i] for z in ('#5fc84a', '#d8dc4a', '#ffc63a', '#f28a24', '#a8361c')]) for i in range(3)], -1); I = mix(I, X('#3a1a4c'), smooth(.92, 1.10, r)); pu = smooth(1.12, .88, np.hypot((x - ix) / (k['slit'] * ir), (y - iy) / (k['tall'] * ir))); I = mix(I, X(k['pupil']), pu); rgb = mix(c_[..., :3], I, ins)
    from eyes import alive
    return alive(np.dstack([rgb, c_[..., 3:]]), e_ * 0 + I * (ins * (1 - pu) * .22 * smooth(1.1, .8, r))[..., None], x, y, iris=(ix, iy, ir), pupil=(k['slit'], k['tall']), calm=.35, edge=k['edge'])
hero.eye_paint = soft_eye; eyes0 = K._eyes
def eyes(*a, **k):   # the eye lies on the skin all the way round, the brow never cuts into it
    from scipy.ndimage import gaussian_filter
    o = eyes0(*a, **k); e_ = K.dec[0]; v = np.array(o['v'], float); nx, ny = 49, 37; n = nx * ny; p = v[:n]; xy = np.c_[(p - e_['o']) @ e_['u'], (p - e_['o']) @ e_['v']] / e_['z']; dep = (K.drop(K.b.arrays(), p, e_['d']) - p) @ e_['d'] + .0030
    top_ = np.interp(xy[:, 0], e_['shape'][:5, 0], e_['shape'][:5, 1]); w = 1. * (poly(xy[:, 0], xy[:, 1], e_['shape']) < .18); up = np.clip(dep, 0, .03) * w; up = np.maximum(up, gaussian_filter(up.reshape(ny, nx), 1.4).ravel())
    v[:n] += e_['d'] * up[:, None]; v[n:2 * n] += e_['d'] * V(-1, 1, 1) * up[:, None]; f = np.asarray(o['f']); far = np.tile(poly(xy[:, 0], xy[:, 1], e_['shape']), 2) > .16; return dict(o, v=v, f=f[~far[f].all(1)], rough=.85)   # nothing of the clear border is kept
K._eyes = eyes
K.freeze()
for bn, p, d, n, r in K.nail: K.hard2([p - d * r * .6, p + d * r * .5, p + d * r * 1.15 - n * r * .25], np.array([1.0, .95, .25]) * r, 'nail', bn, n=5, seg=8, flat=.45, up=n)
# ------------------------------------------------------------------ builders
def mesh(v, f, t, x, pal, bone, mir): K.parts.append(((v, f, np.c_[np.asarray(t) * .98 + 2 * K.T(pal), x]), 8, bone, mir))
def tube(pts, rad, pal, bone, n=36, seg=10, mirror=False, gnarl=0., tw=3., up=(0, 0, 1), xf=None):
    C = catmull(pts, n) if n else np.asarray(pts, float); n = len(C); T = unit3(np.gradient(C, axis=0)); t = np.linspace(0, 1, n); R = np.interp(t, np.linspace(0, 1, len(rad)), rad); A = [unit(np.cross(T[0], V(*up)))]
    for i in range(1, n): A.append(unit(A[-1] - T[i] * np.dot(A[-1], T[i])))
    A = np.array(A); Q = np.cross(A, T); a = np.linspace(0, 2 * pi, seg + 1); g = 1 + gnarl * (.6 * np.sin(3 * a[None] + tw * t[:, None] * 6) + .4 * np.sin(5 * a[None] - tw * 4 * t[:, None] + 1)); v = (C[:, None] + (A[:, None] * np.cos(a)[None, :, None] + Q[:, None] * np.sin(a)[None, :, None]) * (R[:, None] * g)[..., None]).reshape(-1, 3); m = seg + 1; F = []
    for i in range(n - 1):
        for j in range(seg): F += [[i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1]]
    F = np.array(F); q = v[F[seg]]; F = F if np.cross(q[1] - q[0], q[2] - q[0]) @ (q.mean(0) - C[0]) > 0 else F[:, ::-1]; mesh(v if xf is None else xf(v), F, np.repeat(t, m), np.tile(a / (2 * pi), n), pal, bone, mirror); return C, T
def egg(c_, r_, pal, bone, mirror=False, ax=(0, 1, 0), n=11, m=14, prof=None, xf=None):
    a, t = np.linspace(-pi / 2, pi / 2, n), np.arange(m) / m * 2 * pi; pr = np.cos(a) if prof is None else np.interp((np.sin(a) + 1) / 2, np.linspace(0, 1, len(prof)), prof) * np.sqrt(np.maximum(0, 1 - np.abs(np.sin(a)) ** 6)); v = np.stack([np.outer(pr, np.cos(t)), np.outer(np.sin(a), np.ones(m)), np.outer(pr, np.sin(t))], 2).reshape(-1, 3) * r_ @ align(ax).T + c_; f_ = [q for i in range(n - 1) for j in range(m) for q in ([i * m + j, (i + 1) * m + j, i * m + (j + 1) % m], [i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m])]; mesh(v if xf is None else xf(v), np.array(f_), np.repeat(np.linspace(0, 1, n), m), np.tile(np.abs(np.sin(t * 3.5)), n), pal, bone, mirror)
# ------------------------------------------------------------------ pose: he has stopped on his way and leans on his staff. Solved first, because hair hangs down whatever the arm does
HEADS = {q[0]: np.array(q[2], float) for q in b.bones}; PAR = {q[0]: q[1] for q in b.bones}; G = {q: np.eye(4) for q in HEADS}; POSE = {}
def under(q): o = [q]; [o.append(r) for r in HEADS if PAR[r] in o and r not in o]; return o
def turn(q, R):
    """Turns a bone and all that hangs on it about its joint. World axes, in the order of the calls, as the game does it."""
    p = (G[q] @ np.r_[HEADS[q], 1])[:3]; M = np.eye(4); M[:3, :3] = R; M[:3, 3] = p - R @ p; POSE[q] = [float(x) for x in Rotation.from_matrix(R).as_euler('xyz')]
    for r in under(q): G[r] = M @ G[r]
eul = lambda x, y, z: Rotation.from_euler('xyz', [x, y, z]).as_matrix(); at_ = lambda q, p: (G[q] @ np.r_[p, 1])[:3]
def short(a, c_): a, c_ = unit(a), unit(c_); return Rotation.align_vectors([c_, np.cross(np.cross(a, c_), c_) + 1e-9], [a, np.cross(np.cross(a, c_), a) + 1e-9])[0].as_matrix() if np.linalg.norm(np.cross(a, c_)) > 1e-4 else np.eye(3)
def reach(sd, wrist, pole, hand, tw=.5):
    """Two bone arm: shoulder and elbow bring the wrist to its place, the hand gets its turn, the forearm shares half of the twist."""
    m = V(1 if sd == 'R' else -1, 1, 1); S0, E0, W0 = S_ * m, E_ * m, W_ * m; A = at_('fa' + sd, S0); l1, l2 = np.linalg.norm(E0 - S0), np.linalg.norm(W0 - E0); D = min(np.linalg.norm(wrist - A), (l1 + l2) * .998); u = unit(wrist - A); c_ = (l1 * l1 + D * D - l2 * l2) / (2 * l1 * D); pl = unit(pole - u * np.dot(pole, u)); El = A + u * l1 * c_ + pl * l1 * np.sqrt(max(0, 1 - c_ * c_)); Wr = A + u * D
    turn('fa' + sd, short(G['fa' + sd][:3, :3] @ (E0 - S0), El - A)); g = G['fb' + sd][:3, :3]; Ra = short(g @ (W0 - E0), Wr - El); Rb = short(hand @ (W0 - E0), Wr - El) @ hand @ g.T; r = Rotation.from_matrix(Rb @ Ra.T).as_rotvec() * tw; turn('fb' + sd, Rotation.from_rotvec(r).as_matrix() @ Ra); turn('fc' + sd, hand @ G['fc' + sd][:3, :3].T)
frame = lambda a, c_: np.stack([unit(a), unit(c_ - unit(a) * np.dot(unit(a), c_)), np.cross(unit(a), unit(c_ - unit(a) * np.dot(unit(a), c_)))], 1)
turn('spine', eul(.03, .06, 0)); turn('chest', eul(.03, .10, .03)); turn('neck', eul(.02, .12, .0)); turn('head', eul(.03, .14, .07))
SX, SY = V(.86, 0, .42), unit(V(.055, 1, -.02)); GP = SX + SY * 1.13; UP_, OUT = SY, unit(V(-.10, .05, 1.)); hand = frame(UP_, OUT) @ frame(-HS, HD).T; reach('R', GP - hand @ (GRIP - W_), V(.8, -1., -.35), hand)   # the right fist closes round the staff, thumb up
ML = np.diag([-1., 1., 1.]); reach('L', V(-.62, W_[1] - .070, .36), V(-.8, .1, -1.), eul(0, -.10, 0))
STAFF = lambda v: (np.c_[v, np.ones(len(v))] @ np.linalg.inv(G['fcR']).T)[:, :3]   # from the place where the staff stands into the hand that holds it
K.pose = dict(POSE, root=[0, .10, 0])
# ------------------------------------------------------------------ hair
def hugged(p, n, d, l):
    """A line on the skin: l = steps in metres."""
    E, d0 = [np.asarray(p, float)], unit(d); d_ = d0
    for s_ in l:
        d_ = unit(d_ * .72 + d0 * .28 + V(0, -.10, 0)); d_ = unit(d_ - n * np.dot(d_, n)); q = E[-1] + d_ * s_
        for _ in range(2): n = grads(b.arrays(), q[None])[0]; q = q - n * field(b.arrays(), q[None])[0]
        E.append(q)
    return np.array(E)
LK, HAIR = [], {}
PROF = dict(hair=([0, .16, .40, .66, .86, 1], [.70, 1., 1., .74, .38, .015]), leaf=([0, .14, .34, .50, .60, .72, .84, 1], [.66, .92, .88, .62, .56, 1.08, .88, .012]), blade=([0, .10, .30, .55, .80, 1], [.04, .50, 1., .92, .50, .010]), beard=([0, .15, .40, .62, .82, 1], [.70, 1., .84, .48, .18, .006]))
def lock(p, n, d, L_, w, pal, bone, mir=True, curl=0., sag=.25, lift=.045, kind=None, m=7, g=V(0, -1, 0), hug=False):
    """One strand of hair. Kind 'leaf': its last third opens into a slender autumn leaf."""
    kind = kind or ('leaf' if KIND[pal] == 'leafhair' else 'hair'); n = unit(np.asarray(n, float)); d = unit(V(*d) - n * np.dot(V(*d), n)); sd = np.cross(d, n); t = np.linspace(0, 1, m) if kind == 'hair' else np.array([0, .20, .44, .61, .73, .87, 1.]); ph = rr.uniform(0, 6); C = hugged(p, n, d, np.diff(t) * L_) if hug else p + d * (t * L_)[:, None]
    E = C + g * (sag * L_ * t ** 2)[:, None] + sd * (curl * L_ * .10 * np.sin(t * 4.4 + ph) - curl * L_ * .10 * np.sin(ph))[:, None] + n * (L_ * .04 * np.sin(t * 5.5 + ph))[:, None]; LK.append((E, np.interp(t, *PROF[kind]) * w, n, pal, bone, mir, lerp(-.006, lift, smooth(0, .60, t)), t * (.62 if kind == 'hair' and KIND[pal] == 'leafhair' else 1.)))
def lay():
    """Pushes every strand out of the body so that it lies on the hair below; what hangs free keeps hanging."""
    A = b.arrays(); n_ = [len(l[0]) for l in LK]; E = np.vstack([l[0] for l in LK]); W = np.concatenate([l[6] for l in LK]); NN = np.vstack([np.tile(l[2], (len(l[0]), 1)) for l in LK]); idx = np.cumsum([0] + n_); HANG = np.concatenate([np.full(len(l[0]), -9. if l[5] == 'R' else .115 if l[5] == 'L' else .03) for l in LK])
    for _ in range(6):
        gp = W - field(A, E); m = gp > 0; G = unit3(grads(A, E[m]) + .35 * NN[m]); E[m] += G * gp[m][:, None] * .85; low = np.clip(HANG - E[:, 1], 0, .5); E[:, 1] += low; E += unit3(NN * V(1, 0, 1)) * (low * .55)[:, None]
        for a, c_ in zip(idx[:-1], idx[1:]): E[a + 1:c_ - 1] = E[a + 1:c_ - 1] * .76 + (E[a:c_ - 2] + E[a + 2:c_]) * .12
    for (E0, R, n, pal, bone, mir, _, tt), a, c_ in zip(LK, idx[:-1], idx[1:]):
        P = E[a:c_]; m = len(P); T = unit3(np.gradient(P, axis=0)); N = grads(A, P); N = unit3(N * .6 + n); N = unit3(N - T * (T * N).sum(1)[:, None]); Q = np.cross(T, N); R = R[:, None]; v = np.stack([P - Q * R, P + N * R * .40, P + Q * R], 1).reshape(-1, 3); f_ = np.array([q for i in range(m - 1) for k in range(3) for q in ([i * 3 + k, i * 3 + (k + 1) % 3, (i + 1) * 3 + k], [i * 3 + (k + 1) % 3, (i + 1) * 3 + (k + 1) % 3, (i + 1) * 3 + k])]); z = v[f_[0]]; f_ = f_ if np.cross(z[1] - z[0], z[2] - z[0]) @ N[0] > 0 else f_[:, ::-1]
        for lf in ((mir == 'L',) if isinstance(mir, str) else (False, True) if mir else (False,)): mesh(v * V(-1, 1, 1) if lf else v, f_[:, ::-1] if lf else f_, np.repeat(tt, 3), np.tile([0., .5, 1.], m), pal, bone[:-1] + 'L' if lf and bone[-1] == 'R' else bone, False); HAIR[len(K.parts) - 1] = (m, 3)
def tone(): return rr.choice(['orange', 'red', 'gold', 'hair'], p=[.40, .24, .11, .25])
# ------------------------------------------------------------------ the cloak. Rows from the hem upwards, every row covers the roots of the one below
def fall(n, back=.10): return V(0, -1., -back) + V(n[0], 0, n[2]) * .22
cols = [(.10, 9.), (.11, 25.), (.12, 41.), (.12, 57.), (.10, 74.)] + [(z, 90.) for z in np.linspace(.09, -.24, 6)] + [(-.20, a) for a in range(100, 180, 13)]
for i, el in enumerate(range(-62, 77, 11)):
    for k, (z, ph) in enumerate(cols):
        if el < -44 and k % 2 != i % 2: continue
        ph = ph + (5 if ph > 95 else 0) * (i % 2); z = z - .02 * (i % 2)
        if ph > 179 or (ph < 82 and el > 44): continue
        q = np.radians(ph + rr.uniform(-3, 3)); g = np.radians(el + rr.uniform(-3, 3)); p, n = K.hit(V(0, .84, z), V(np.sin(q) * np.cos(g), np.sin(g), np.cos(q) * np.cos(g)), 1.0)
        if p[0] < .015: continue
        s_ = np.interp(el, [-60, -42, 0, 40, 66], [.50, .72, 1., 1.05, .8]) * (rr.uniform(.8, 1.5) if el < -20 else 1.) * (1 + .15 * (ph > 110)); front = ph < 82; lock(p, n, fall(n), .40 * s_ * rr.uniform(.80, 1.22) * (.72 if front else 1.), (.030 if front else .038) * rr.uniform(.85, 1.25), tone(), 'chest' if p[1] > .98 else 'spine' if p[1] > .68 else 'hips', True, rr.uniform(-1, 1), .22, .038 if not front else .014)
for i, el in enumerate(range(74, -40, -11)): g = np.radians(el); p, n = K.hit(V(0, .84, -.12), V(0, np.sin(g), -np.cos(g)), 1.); p[0] = 0; n[0] = 0; lock(p, unit(n), V(0, -1., -.15), .40, .038, ('orange', 'red', 'gold')[i % 3], 'chest' if p[1] > .98 else 'spine' if p[1] > .68 else 'hips', False, 0., .22, .042)
DOWN = {q + c: unit(G[q + c][:3, :3].T @ V(0, -1, 0)) * V(1 if c == 'R' else -1, 1, 1) for q in ('fa', 'fb') for c in 'RL'}
def sleeve(a, c_, ts, na, L_, w, bone, side, along, lift=.034, pal=None, trail=0.):
    """Hair of one limb. side 1: both limbs alike. 'R' or 'L': that arm alone, and its hair hangs in the direction that is down once the arm is posed."""
    T = unit(c_ - a); u = unit(np.cross(T, V(0, 0, 1.))); u = u if u[0] > 0 else -u; f_ = np.cross(u, T); f_ = f_ if f_[2] > 0 else -f_; g = V(0, -1, 0) if side == 1 else DOWN[bone + side]
    for i, t in enumerate(ts):
        for k in range(na):
            an = (k + .5 * (i % 2)) / na * 2 * pi + rr.uniform(-.12, .12); d = u * np.cos(an) + f_ * np.sin(an); o = lerp(a, c_, t); p, n = K.hit(o, d, .5)
            if np.linalg.norm(p - o) > .24: continue
            under_ = float(np.dot(n, g)); v = g + T * along + n * .10; l = 1. + trail * max(0, under_); lock(p, n, v if abs(under_) < .93 else v + u * .4, L_ * l * rr.uniform(.80, 1.22), w * rr.uniform(.85, 1.2), pal or tone(), bone + ('R' if side == 1 else side), True if side == 1 else side, rr.uniform(-1, 1), .22, lift, g=g)
sleeve(N_, F_, (.68, .46, .24, .04), 9, .20, .032, 'bb', 1, .5, .018); sleeve(A_, N_, (.96, .78, .60, .42, .24), 8, .25, .035, 'ba', 1, .4, .024)
TT = unit(N_ - A_)
for i, t in enumerate((.96, .74, .52, .30)):   # over the thigh, combed towards the knee
    for k in range(4): a = np.radians(lerp(15, 135, (k + .5 * (i % 2)) / 3.5)); o = lerp(A_, N_, t); p, n = K.hit(o, V(np.cos(a) * .8, np.sin(a), .35), .5); lock(p, n, TT + V(0, -.35, 0), .25 * rr.uniform(.8, 1.25), .036 * rr.uniform(.85, 1.2), tone(), 'ba' + 'R', True, rr.uniform(-.8, .8), .45, .028)
for sd in 'RL': sleeve(E_, W_, (.86, .70, .54, .38, .22, .04), 9, .25, .034, 'fb', sd, -.10, .024, None, 1.15); sleeve(S_, E_, (.94, .78, .62, .46, .30, .14), 8, .33, .038, 'fa', sd, .25, .032, None, .7)
for i, x in enumerate((.50, .44, .38, .32, .26, .20)):   # over the shoulders, from the collar outwards
    for z in np.arange(-.18, .20, .064) + (.032 if i % 2 else 0):
        if x > .42 and abs(z - .01) > .13: continue
        p, n = K.hit(V(x, 1.10, z + rr.uniform(-.012, .012)), V(.10, 1, 0), .8); lock(p, n, V(n[0] * .6 + .35, -.55, (z - .01) * 3.), .38 * rr.uniform(.80, 1.2), .040 * rr.uniform(.85, 1.25), tone(), 'chest' if x < .40 else 'faR', True, rr.uniform(-.7, .7), .30, .034)
for sz in (1, -1):
    for i, el in enumerate((2, 24, 46) if sz > 0 else (8, 27, 46, 64)):
        for x in np.arange(.19 if sz > 0 else .03, .50, .060) + (.030 if i % 2 else 0): e_ = np.radians(el); p, n = K.hit(V(x, 1.10, 0), V(.12, np.sin(e_), sz * np.cos(e_)), .8); lock(p, n, V(n[0] * .4 + .1 * (x > .3), -1., n[2] * .2), .35 * rr.uniform(.8, 1.2), .038 * rr.uniform(.85, 1.2), tone(), 'chest' if x < .38 else 'faR', True, rr.uniform(-.8, .8), .22, .030)
for i, el in enumerate((14, 34, 54, 74)):   # the raised shoulder keeps its cape
    for k in range(5): a, e_ = np.radians(lerp(-35, 75, (k + .5 * (i % 2)) / 4.5)), np.radians(el); p, n = K.hit(S_ - V(.05, .03, .02), V(np.sin(a) * np.cos(e_), np.sin(e_), np.cos(a) * np.cos(e_)), .5); lock(p, n, V(n[0] * .5 + .15, -1., n[2] * .5), .36 * rr.uniform(.8, 1.2), .040 * rr.uniform(.85, 1.2), tone(), 'chest', 'R', rr.uniform(-.8, .8), .25, .036)
# head: from a whorl on the crown the hair falls back and to the sides, behind the plates; a beard from cheek to cheek over the throat
for i, el in enumerate((-30, -10, 10, 30, 50, 70)):
    m = 8 if el < 60 else 5
    for k in range(m):
        a = np.radians((k + .5 * (i % 2)) / (m - 1) * 128); e_ = np.radians(el); d = V(np.sin(a) * np.cos(e_), np.sin(e_), -np.cos(a) * np.cos(e_)); p, n = K.hit(h(0, .06, -.04), d, .6); q = (p - K.hc) / H
        if q[2] > .055 and q[1] < .235: continue
        lock(p, n, V(d[0] * .9, -.8 if q[1] < .2 else -.1, d[2] * .8 - .35), np.interp(el, [-32, 20, 80], [.38, .32, .24]) * rr.uniform(.85, 1.2), .036 * rr.uniform(.85, 1.2), tone(), 'head', p[0] > .008, rr.uniform(-.6, .6), .22 if el < 20 else .04, .018 if el > 20 else .026, 'blade' if el > 40 else None, hug=el > 20)
for i, el in enumerate((82, 70, 58, 46, 34)):   # the crown: leaves that stand up from the forehead like a flame and fall back
    for k in range(8):
        a = np.radians(lerp(104 + 8 * i, 180, (k + .5 * (i % 2)) / 7.5)); e_ = np.radians(el); d = V(np.sin(a) * np.cos(e_), np.sin(e_), -np.cos(a) * np.cos(e_)); p, n = K.hit(h(0, .06, -.04), d, .6)
        if (p - K.hc)[1] / H < .175: continue
        lock(p, n + V(0, .3, 0), V(d[0] * 1.6 + rr.uniform(-.15, .15), 1.3, -.55 - .12 * i), (.30 - .018 * i) * rr.uniform(.80, 1.2), .030 * rr.uniform(.85, 1.2), tone(), 'head', p[0] > .006, rr.uniform(-.7, .7), .10, .012 + .004 * i, 'blade')
for k in range(15):   # a row of small leaves in front hides every root
    a = np.radians(lerp(112, 180, (k + .5) / 15)); d = V(np.sin(a), .52 + .10 * (k % 2), -np.cos(a)); p, n = K.hit(h(0, .06, -.04), d, .6); lock(p, n + V(0, .2, .1), V(d[0] * 1.2, 1., .10 + .25 * (k % 2)), rr.uniform(.12, .17), rr.uniform(.019, .025), tone(), 'head', True, rr.uniform(-.5, .5), .06, .016, 'blade')
for i, th in enumerate(np.radians(np.linspace(80, -58, 11))):   # a mane that comes out behind the plates and frames them
    for k in range(2): t_ = th + .06 * k; p, n = K.hit(h(np.cos(t_) * .20, -.03 + np.sin(t_) * .20, -.05), V(np.cos(t_), np.sin(t_), -.35 - .5 * k), .6); lock(p, n, V(np.cos(t_) * 1.1 + .25, .55 * np.sin(t_) - .45, -.25), np.interp(i, [0, 4, 10], [.30, .42, .28]) * rr.uniform(.8, 1.2), .034 * rr.uniform(.8, 1.2), tone(), 'head', True, rr.uniform(-.8, .8), .55, .020)

for i, (yq, zq, L_) in enumerate(((-.246, .040, .36), (-.244, .080, .38), (-.238, .120, .36), (-.232, .160, .32), (-.224, .196, .26))):   # the beard parts over the throat, so that the light can come out
    for k in range(8): x = .028 + (k + .5 * (i % 2)) * .0138; p, n = K.hit(h(x * .9, yq + .05, zq - .02), V(x * 2.2, -1, .28 + .15 * i), .3); lock(p - n * .010, unit(V(x * 4., .12, 1.)), V(.05 + x * 1.5, -1., .10), L_ * (.62 + 3.6 * x) * rr.uniform(.75, 1.2), .0205 * rr.uniform(.75, 1.25), 'beard', 'jaw', True, rr.uniform(-.75, .75), .10, .008 + .004 * i, 'beard', 7)   # every lock hangs straight down, none crosses another
for i in range(6): yq = lerp(-.25, -.19, i / 5); p, n = K.hit(h(.10, yq, .02), V(1, -.35, -.1), .4); lock(p, n, V(.25, -1., -.05), .28 * rr.uniform(.8, 1.2), .019, 'beard', 'head', True, rr.uniform(-.6, .6), .15, .016, 'beard')
lay()
# ------------------------------------------------------------------ the ring: a collar of three branches, woven over and under, closed by one ripe fig
RC = V(0, 1.22, .0); KEY = [(0, V(0, -.60, 1.)), (40, V(.52, -.28, .84)), (90, V(1., .62, .10)), (140, V(.62, .74, -.76)), (180, V(0, .70, -1.))]
def onbody(a):
    a = (a + 180) % 360 - 180; s_ = np.sign(a) or 1.; a = abs(a); w = np.array([np.interp(a, [k[0] for k in KEY], [k[1][j] for k in KEY]) for j in range(3)]); w[0] *= s_; return unit(w)
AA = np.linspace(-180, 180, 73)[:-1]; P0 = np.array([K.hit(RC, onbody(a), 1.2)[0] for a in AA]); N0 = np.array([onbody(a) for a in AA])
for _ in range(10): P0 = P0 * .5 + (np.roll(P0, 1, 0) + np.roll(P0, -1, 0)) * .25
P0 += N0 * np.interp(np.abs(AA), [0, 50, 90, 180], [.074, .098, .088, .084])[:, None]; T0_ = unit3(np.roll(P0, -1, 0) - np.roll(P0, 1, 0)); B0 = unit3(np.cross(T0_, N0)); N0 = unit3(np.cross(B0, T0_))
def ringpt(u): i = (u * 72) % 72; j = int(i); f_ = i - j; g = lambda Q: Q[j] * (1 - f_) + Q[(j + 1) % 72] * f_; return g(P0), g(N0), g(B0)
for s_ in range(3):
    q = []
    for u in np.linspace(0, 1, 145): p, n, e_ = ringpt(u); ph = 2 * pi * (u * 6 + s_ / 3); lo = 1 + .22 * np.sin(2 * pi * (u * 5 + s_ * .37)); q.append(p + e_ * .057 * lo * np.sin(ph) + n * .036 * lo * np.sin(2 * ph + .6))
    v0 = len(K.parts); tube(np.array(q), [.0265, .0250, .0275, .0255, .0265], ('twig', 'twig2', 'trunk')[s_], 'chest', 0, 8, False, .10, 9.)
for u, d in ((.40, (-.8, .5, .7)), (.44, (-.5, -.9, .6)), (.555, (.6, -.8, .6)), (.60, (.9, .4, .7)), (.30, (-.9, -.5, .5)), (.70, (.9, -.5, .5))): p, n, e_ = ringpt(u); K.hard2([p + n * .01, p + n * .03 + V(*d) * .03, p + n * .035 + V(*d) * .055], [.0095, .007, .003], 'twig2', 'chest', False, n=5, seg=6)   # cut ends that stand off
def blade(items, pal, bone, xf=None, nl=7, fold=.30, droop=.35):
    """Real leaves: a folded, drooping blade with a pointed tip."""
    vv, ff, tt, xx = [], [], [], []; base = 0
    for o, d, n, l, w in items:
        d = unit(V(*d)); n = np.asarray(n, float); n = unit(n - d * np.dot(n, d)); s_ = np.cross(d, n); t = np.linspace(0, 1, nl); W = w * np.interp(t, [0, .12, .35, .6, .82, 1], [.08, .55, 1., .86, .42, .0]); C = np.asarray(o, float) + d * (t * l)[:, None] - n * (droop * l * t ** 2)[:, None]; g = np.stack([C + s_ * W[:, None] * k + n * (abs(k) * W * fold)[:, None] for k in (-1, -.5, 0, .5, 1)], 1); v = np.vstack([g.reshape(-1, 3), (g - n * .003).reshape(-1, 3)]); F = []
        for i in range(nl - 1):
            for j in range(4): a, c_, e_, f_ = i * 5 + j, i * 5 + j + 1, i * 5 + 5 + j, i * 5 + 6 + j; F += [[a, c_, e_], [c_, f_, e_]]
        F = np.array(F); z = v[F[8 * 2]]; F = F if np.cross(z[1] - z[0], z[2] - z[0]) @ n > 0 else F[:, ::-1]; F = np.vstack([F, F[:, ::-1] + nl * 5]); vv.append(v); ff.append(F + base); base += len(v); tt.append(np.tile(np.repeat(t, 5), 2)); xx.append(np.tile([1, .5, 0, .5, 1.], nl * 2))
    v = np.vstack(vv); mesh(v if xf is None else xf(v), np.vstack(ff), np.concatenate(tt), np.concatenate(xx), pal, bone, False)
def fig(o, ax, r, bone, xf=None):  # a ripe fig: pear shape, short neck, a little crown at the eye
    ax = unit(V(*ax)); egg(o, V(r, r * 1.18, r), 'fig', bone, False, ax, 13, 16, [.30, .72, .96, 1.0, .90, .62, .36, .22], xf); egg(o - ax * r * 1.10, V(r * .22, r * .10, r * .22), 'ramb', bone, False, ax, 5, 8, None, xf)
pf, nf, ef = ringpt(.5); FT = pf + nf * .070 + V(0, -.175, .010); fig(FT, (0, 1, .10), .070, 'chest'); SB = FT + V(0, .078, .008); tube([pf + nf * .010, pf + nf * .050 + V(.010, -.020, 0), lerp(pf + nf * .060, SB, .6), SB + V(0, -.010, 0)], [.013, .010, .0085, .0110], 'vine', 'chest', 12, 7, False)   # it hangs on its stem from the collar
blade([(SB + V(sx * .006, .004, .004), (sx, -.10 - .25 * (sx > 0), .42), nf + V(0, .8, 0), .165 - .035 * (sx > 0), .044) for sx in (-1, 1)] + [(SB + V(0, .012, .004), (.35, .55, .7), nf + V(0, .3, 0), .090, .028)], 'leafg', 'chest')
blade([(ringpt(u)[0] + ringpt(u)[1] * .02, d, ringpt(u)[1] + V(0, .5, 0), .115, .030) for u, d in ((.375, (-.6, -.8, .5)), (.40, (-1., .2, .4)), (.625, (.6, -.8, .5)), (.60, (1., .2, .4)))], 'leafg', 'chest')
# ------------------------------------------------------------------ the staff: a stem that he once planted himself, worn smooth where the fist closes. It still grows and bears fruit
SF = 'fcR'; sp = lambda y, dx=0., dz=0.: SX + SY * y + V(dx, 0, dz)
STEM = [sp(.012, .012, .01), sp(.30, -.014, .008), sp(.62, .012, -.006), sp(.95, .002, .0), sp(1.13), sp(1.35, .0, .0), sp(1.62, .020, -.010), sp(1.86, -.004, .010), sp(2.02, -.07, .03), sp(2.11, -.19, .06), sp(2.08, -.31, .08), sp(1.98, -.36, .09), sp(1.925, -.31, .085)]
tube(STEM, [.040, .037, .034, .032, .031, .032, .034, .036, .034, .029, .023, .017, .010], 'trunk', SF, 64, 12, False, .07, 2.2, (0, 0, 1), STAFF); egg(sp(.02, .012, .01), V(.050, .034, .050), 'trunk', SF, False, (0, 1, 0), 7, 12, None, STAFF); egg(sp(1.80, .006, .004), V(.052, .060, .050), 'trunk', SF, False, (0, 1, 0), 9, 12, None, STAFF)
TW = [[sp(1.80, .01, 0), sp(1.92, .10, .03), sp(2.06, .17, .02), sp(2.17, .19, -.02)], [sp(1.98, -.045, .02), sp(2.12, -.02, .0), sp(2.24, .03, -.04), sp(2.32, .035, -.06)], [sp(2.10, -.19, .06), sp(2.19, -.24, .10), sp(2.25, -.33, .12)], [sp(1.55, .015, 0), sp(1.62, -.045, .06), sp(1.70, -.07, .10)]]
for q in TW: tube(q, [.020, .016, .012, .006], 'trunk', SF, 14, 7, False, .06, 3., (0, 0, 1), STAFF)
tube([sp(.62 + .30 * t, .043 * np.cos(9 * t + 1), .043 * np.sin(9 * t + 1)) for t in np.linspace(-.25, 1.02, 22)] + [sp(1.02 + .1, -.0, .05)][:0], [.006, .009, .009, .008, .005], 'vine', SF, 44, 6, False, 0., 3., (0, 0, 1), STAFF)
def leaves(q, m, l, w):
    C = catmull(q, 30); T = unit3(np.gradient(C, axis=0)); o = []
    for i in range(m): j = int(np.interp(i, [0, max(1, m - 1)], [11, 29])); a = i * 2.4 + rr.uniform(-.3, .3); d = V(np.cos(a), .25, np.sin(a)) + T[j] * (.5 if i < m - 1 else 2.5); o.append((C[j], d, V(0, 1, 0) - V(*d) * .2, l * rr.uniform(.8, 1.15), w * rr.uniform(.85, 1.1)))
    blade(o, 'leafg', SF, STAFF)
for q, m in zip(TW, (6, 7, 5, 3)): leaves(q, m, .165, .040)
def stalk(a, l, dx=0.): c_ = a + V(dx, -l, 0); tube([a, lerp(a, c_, .5) + V(dx * .3 + .006, 0, .004), c_], [.006, .005, .006], 'vine', SF, 7, 5, False, 0., 0., (0, 0, 1), STAFF); return c_
CT = catmull(STEM, 200); top = lambda x: CT[np.argmin(np.abs(CT[:, 0] - x) + 9 * (CT[:, 1] < 1.9))]
for a, l, dx, r in ((top(SX[0] + .115 - .32), .11, .0, .056), (top(SX[0] + .115 - .25), .19, .01, .052), (top(SX[0] + .115 - .17), .10, .02, .048)): c_ = stalk(a, l, dx); fig(c_ - V(0, r * 1.15, 0), (rr.uniform(-.1, .1), 1, .05), r, SF, STAFF)
for a, l, dx, sx in ((catmull(TW[0], 30)[17], .10, .02, .0), (catmull(TW[0], 30)[21], .19, .05, .0)): c_ = stalk(a, l, dx); egg(c_ - V(0, .078, 0), V(.050, .085, .044), 'mango', SF, False, (-.12, 1, 0), 11, 14, [.35, .80, 1., 1., .84, .58], STAFF)
def bloom(o, face, r, bone, xf=None, sp_=0.):
    face = unit(V(*face)); u = unit(np.cross(face, V(.3, 1, .2))); w_ = np.cross(face, u); blade([(np.asarray(o, float) + (u * np.cos(a) + w_ * np.sin(a)) * r * .10, u * np.cos(a) + w_ * np.sin(a) + face * .35, face, r, r * .40) for a in np.arange(5) / 5 * 2 * pi + sp_], 'bloom', bone, xf, 5, .22, .25)
for q, js in zip(TW, ((13, 19, 25), (12, 18, 24), (10, 20), (15,))):
    C_ = catmull(q, 30)
    for k, j in enumerate(js): bloom(C_[j] + V(0, .012, .02), V((-1) ** k * .5, .35, .9), .062 * rr.uniform(.85, 1.15), SF, STAFF, k * .7)
# leaves that fall off the autumn shoulder, turn young and fly up into the staff. In the game they turn round him on three bones
WAY = catmull([V(-.50, 1.42, .16), V(-.96, 1.22, .20), V(-1.18, .84, .46), V(-1.00, .44, .92), V(-.42, .24, 1.22), V(.26, .30, 1.26), V(.88, .62, 1.06), V(1.30, 1.12, .78), V(1.38, 1.66, .56), V(1.16, 2.12, .44), V(.84, 2.36, .40), V(.52, 2.42, .36)], 900); wl = np.r_[0, np.cumsum(np.linalg.norm(np.diff(WAY, axis=0), axis=1))]; WAY = np.stack([np.interp(np.linspace(0, wl[-1], 500), wl, WAY[:, i]) for i in range(3)], 1); WT = unit3(np.gradient(WAY, axis=0)); WKD = cKDTree(WAY); CAM = unit(V(np.sin(np.radians(30)), .08, np.cos(np.radians(30))))
for i in range(3): f = 2 * pi * i / 3; B(f'orb{i}', 'spine', V(np.sin(-f) * .7, .95, np.cos(-f) * .7))
sj, nf_ = 6., 0
while sj < 494:
    j = int(sj); T_ = WT[j]; o1 = unit(np.cross(T_, V(0, 1, .01))); o2 = np.cross(o1, T_); L_ = .185 * np.interp(sj, [0, 60, 250, 420, 494], [.75, .95, 1.25, .95, .60]) * rr.choice([.60, .85, 1.05, 1.3], p=[.22, .28, .3, .2]); seen = np.sqrt(max(0, 1 - (T_ @ CAM) ** 2)); sj += L_ * rr.uniform(.50, .68) / max(.45, seen) / (wl[-1] / 500); P_ = WAY[j] + o1 * rr.uniform(-1, 1) * .055 + o2 * rr.uniform(-1, 1) * .075; d = unit(T_ + o1 * rr.uniform(-.5, .5) + o2 * rr.uniform(-.55, .55)); an = rr.uniform(0, 2 * pi); nf_ += 1
    blade([(P_ - d * L_ * .5, d, o1 * np.cos(an) + o2 * np.sin(an), L_, L_ * rr.uniform(.20, .27))], 'fly', f'orb{nf_ % 3}', None, 8, .30, rr.uniform(-.15, .30))
# the ground answers: autumn lies at his left hand, spring comes up round the staff
SG = V(SX[0] * np.cos(.10) + SX[2] * np.sin(.10), 0, SX[2] * np.cos(.10) - SX[0] * np.sin(.10))
# ------------------------------------------------------------------ paint
hq = lambda q: np.c_[np.abs(q[:, 0]), q[:, 1:]]
def plate(q): a = hq(q) - PC; return np.hypot(a[:, 0], a[:, 1] * .98), a[:, 0], a[:, 1]
def onplate(q): r, x, y = plate(q); th = np.arctan2(y, x); lim = .186 + .010 * np.sin(th * 3.) ; return smooth(lim, lim + .012, r) * smooth(-.085, -.050, q[:, 2]) * smooth(1.52, 1.40, np.abs(th - .10)) * smooth(.62, .58, r)
def ringr(q, P): r, x, y = plate(q); return r + (noise3(P, 6., 3) - .5) * .035
def m_plate(A, N, q, P):  # a ginkgo leaf: fine veins fan out from the face, three year rings, a bright rim. One in autumn, one in spring
    r, x, y = plate(q); th = np.arctan2(y, x); u = np.clip((r - .185) / (.400 * fan(th) * .92 - .185 + .02), 0, 1.15); k = smooth(-.3, .3, q[:, 0]); gA, gS = ramp(['#5a2f94', '#a83a6a', '#f0602a', '#ffae34', '#ffe88a'], np.clip(u, 0, 1)), ramp(['#5a2f94', '#2a7a8a', '#2fb46a', '#9ae04a', '#f0ffa8'], np.clip(u, 0, 1)); c = mix(gA, gS, k); vn = smooth(.16, .04, np.abs(((th * 13 * (1 + (u > .45)) + .10 * np.sin(u * 9)) % 1) - .5)) * smooth(.02, .14, u); rg = np.max([smooth(.022, .006, np.abs(u - z + .02 * np.sin(th * 5 + z * 9))) for z in (.30, .55, .78)], axis=0); c = c * (.86 + .28 * noise3(P, 30., 3))[:, None]; c = mix(c, mix(X('#ffe6a0'), X('#eaffb4'), k), np.clip(vn * .45 + rg * .55, 0, 1)); return onplate(q), c, .16 * rg
    r = ringr(q, P); g = .5 + .5 * np.cos((r - .16) / .021 * 2 * pi); c = mix(X('#4a2f1e'), X('#a67f54'), np.clip(smooth(.15, .85, g) * .62 + .55 * (noise3(P * V(1, .6, 1), 26., 3) - .25), 0, 1)); c = mix(c, X('#7d5a3a'), smooth(.20, .15, r) * .6); rim = smooth(.268, .280, r); c = mix(c, mix(X('#2e1c11'), X('#6b4a30'), smooth(.25, .75, noise3(np.c_[P[:, 0] * 1.6, P[:, 1] * .8, P[:, 2]], 30., 3))), rim); c = mix(c, X('#76923a'), smooth(.55, .66, noise3(P, 11., 3) + .22 * smooth(.02, .22, q[:, 1]) - .06) * smooth(.20, .29, r) * .85); return onplate(q), c, 0.
def m_face(A, N, q, P): a = hq(q); d = np.linalg.norm((a - V(0, -.060, .15)) / V(.225, .255, .24), axis=1); return smooth(1.08, .94, d) * (q[:, 2] > .0), mix(X('#5a3a9a'), X('#7e5cc4'), noise3(P, 18., 3)), 0.
def m_lids(A, N, q, P): a = hq(q); d = np.linalg.norm((a - V(.098, .034, .17)) / V(.104, .078, .10), axis=1); return smooth(1.15, .75, d) * .25, '#b79cf0', 0.
def m_muz(A, N, q, P): a = hq(q); d = np.linalg.norm((a - V(0, -.145, .20)) / V(.120, .086, .13), axis=1); return smooth(1.12, .80, d) * .9, mix(X('#a58ae0'), X('#d4bff8'), smooth(.3, .8, noise3(P, 24., 3))), 0.
def lipline(A, N, q, P): a = np.abs(q[:, 0]); return smooth(.0080, .0022, np.abs(P[:, 1] - K.my(P)) / H / np.interp(a, [0, .04, .062, .078], [1., .95, .70, .20])) * smooth(.084, .070, a) * (q[:, 2] > .09), '#2c1650', 0.
def nostril(A, N, q, P): return smooth(1.15, .75, np.linalg.norm((hq(q) - V(.024, -.0735, .262)) / V(.0125, .0088, .024), axis=1)), '#241040', 0.
def wrinkle(A, N, q, P):  # fine lines under the eyes and beside the nose: a face that has smiled a lot
    a = hq(q); o = np.zeros(len(A))
    for y0, k, w in ((-.040, .50, .0022),): d = np.abs(a[:, 1] - (y0 + k * (a[:, 0] - .096) ** 2 * 6)); o = np.maximum(o, smooth(w, w * .35, d) * smooth(.050, .072, a[:, 0]) * smooth(.150, .128, a[:, 0]))
    return o * (q[:, 2] > .08) * .5, '#3f2a7c', 0.
def fold(A, N, q, P): d, i = K._fo.query(hq(q), workers=-1); return smooth(.0055, .0012, d) * .5, '#3f2a7c', 0.
K._fo = cKDTree(catmull([(K.hit(h(x, y, .0), V(0, 0, 1), .8)[0] - K.hc) / H for x, y in ((.054, -.068), (.084, -.094), (.108, -.132), (.118, -.172))], 90))
def lip2(A, N, q, P): a = np.abs(q[:, 0]); dy = (P[:, 1] - K.my(P)) / H; return smooth(.026, .012, np.abs(dy + .014)) * (dy < 0) * smooth(.090, .04, a) * (q[:, 2] > .11) * .6, '#e4a8e8', 0.
def m_skin(A, N, q, P): return smooth(.34, .24, A[:, 1]) * .92, mix(X('#3a2470'), X('#6a4cb0'), smooth(.2, .8, noise3(P, 16., 3))), 0.
TH_ = V(0, 1.33, .275)
def m_chest(A, N, q, P):  # the throat: skin as thin as a lampshade, the light of the call stands in it
    r_ = (A - TH_) / V(.178, .176, .160); d = np.linalg.norm(r_, axis=1); a_ = np.arctan2(A[:, 0], A[:, 2] - TH_[2] + .10); f = np.abs(((a_ * 5.5 + .18 * np.sin(r_[:, 1] * 4)) % 1) - .5); rb = smooth(.10, .02, f); nt = smooth(.05, .012, np.abs(noise3(P, 15., 2) - .5)); u = np.clip(np.hypot(r_[:, 0], r_[:, 1] + .10) * 1.05 + .18 * (noise3(P, 8., 2) - .5), 0, 1); c = ramp(['#fff2a8', '#ffcf4a', '#ff9a2a', '#e4502a', '#8a2a6a'], u); c = mix(c, X('#c83a1e'), np.maximum(rb * .55, nt * .35) * smooth(.08, .3, u)); return smooth(1.14, 1.0, d) * smooth(-.35, .05, r_[:, 2]) * (P[:, 1] < 1.52), c, .85 * smooth(.95, .15, u)
K.coat('#7a1a30', '#7a1a30', '#7a1a30', 'fur', .075, .9, tone=.26, gap=.55, nose=None, mouthc='#2c1650', marks=[m_skin, m_chest, m_face, m_muz, m_lids, m_plate, wrinkle, fold, lipline, nostril], sizef=lambda p: .075 * np.where(np.linalg.norm(p - K.hc, axis=1) < .42 * H, .40, 1.))
skin0, pal0 = K._skin, K._pal
def skin(P, N):
    c_, hm, ro, em = skin0(P, N); q = K.hp(P); m = onplate(q); A_ = np.c_[np.abs(P[:, 0]), P[:, 1:]]; b_ = np.maximum.reduce([m, m_face(A_, N, q, P)[0], m_muz(A_, N, q, P)[0], m_skin(A_, N, q, P)[0]]) > .3
    w_ = 1 - np.maximum.reduce([m, m_face(A_, N, q, P)[0], m_muz(A_, N, q, P)[0], m_skin(A_, N, q, P)[0], m_chest(A_, N, q, P)[0]]).clip(0, 1); c_ = mix(c_, yearc('red', .16 + .22 * noise3(P, 20., 3), season(P)), w_)
    if b_.any(): K.coatf['tex'] = 'bare'; c_[b_], hm[b_], ro[b_], em[b_] = skin0(P[b_], N[b_]); K.coatf['tex'] = 'fur'
    r, x_, y_ = plate(q); th = np.arctan2(y_, x_); hm = lerp(hm, .0016 * np.cos(th * 13 * 2 * pi) + .001 * (noise3(P, 40., 3) - .5), m)
    bare = np.maximum(m_face(None, N, q, P)[0], m_skin(np.c_[np.abs(P[:, 0]), P[:, 1:]], N, q, P)[0]) * (1 - m); g = noise3(P, 60., 3) - .5; cr = smooth(.10, .02, np.abs(noise3(P, 26., 2) - .5)); hm = lerp(hm, .0022 * g - .0014 * cr, bare); c_ = c_ * (1 - .10 * cr * bare)[:, None]; return c_, hm, lerp(ro, .62, bare), em
def pal(p, t, x, P, N, wob=0.):
    c_, hm, ro, em = pal0(p, t, x, P, N, wob); kind = KIND.get(next(k for k, v in K.pals.items() if v is p))
    nm = next(k for k, v in K.pals.items() if v is p)
    if nm in YEAR: se = season(P); c_ = yearc(nm, t + .10 * (noise3(P, 12., 2) - .5), se)
    if kind in ('hair', 'leafhair'):  # four clear strands per lock with dark gaps; the last third of a leaf strand is a leaf with a pale rib
        u = x * 4.4 + 1.3 * (noise3(P, 3.2, 2) - .5) + .35 * np.sin(t * 5 + P[:, 0] * 9); k_ = np.floor(u); f_ = np.abs(u - k_ - .5) * 2; st = np.sqrt(np.clip(1 - f_ ** 2, 0, 1)); id_ = smooth(.30, .70, noise3(np.c_[k_ * 3.71, P[:, 0] * 1.3 + k_ * 1.9, P[:, 2] * 1.3], 1.7, 2)); lf = smooth(.60, .66, t) if kind == 'leafhair' else 0 * t
        h_ = (.52 + .56 * st) * (.80 + .42 * id_) * (1 - .30 * smooth(.28, .50, np.abs(x - .5)) * (1 - t)); s_ = np.abs(x - .5) * 2; rib = smooth(.13, .04, s_); v = (t * 26 - s_ * 1.3) % 1; vn = smooth(.20, .06, np.abs(v - .5)) * smooth(1., .8, s_); q = c_ * (.96 + .20 * noise3(P, 40., 2))[:, None]; q = mix(q, mix(X('#fff0b0'), X('#f4ffc8'), season(P)) if nm in YEAR else X('#fff4e0'), np.clip(rib * .55 + vn * .18, 0, 1)); q = q * (1 - .35 * smooth(.62, 1., s_))[:, None]; c_ = mix(c_ * h_[:, None], q, lf); hm = hm + lerp(.0044 * st * (1 - .75 * t), .0016 * (1 - rib) - .0010 * vn, lf)
    elif kind == 'fly':   # crimson when it lets go, green when it arrives
        j = WKD.query(P, workers=-1); k = np.where(j[0] < .30, j[1] / 499, .02 + .10 * noise3(P, 4., 2)); a_ = np.where(x > 1, 1, x); g_ = noise3(P, 40., 2); c_ = ramp(['#a01440', '#e8322a', '#ff7a24', '#ffc438', '#e4f04a', '#8ce04a', '#2fbf6a', '#1f9a6a'], np.clip(k * 1.03 + .06 * (g_ - .5) + .04 * a_, 0, 1)) * (.88 + .24 * g_)[:, None]; mid = smooth(.16, .04, a_); vn = smooth(.16, .05, np.abs(((t * 6 - a_ * 1.2) % 1) - .5)) * smooth(1., .7, a_); lt = mix(c_, X('#fff6c0'), .7); c_ = mix(c_, lt, np.clip(mid * .8 + vn * .35 + .4 * smooth(.8, 1., a_), 0, 1)); em = c_ * (.10 + .22 * mid)[:, None]
    elif kind == 'leaf': v = (t * 7 - x * 1.5) % 1; ln = smooth(.18, .05, np.abs(v - .5)) * smooth(1., .7, x) * smooth(.05, .15, t); c_ = mix(c_, X(p['rib']), ln * .30 + smooth(.10, .03, x) * .55); c_ = c_ * (1 - .25 * smooth(.75, 1., x))[:, None]; hm = hm - .0008 * ln
    elif kind == 'bark': a = x * 2 * pi; Q = np.c_[np.cos(a) * 1.1, np.sin(a) * 1.1, t * (26. if p is not K.pals['trunk'] else 12.)]; g = noise3(Q, 2.6, 3); q = np.abs(noise3(Q * V(1, 1, .4) + 9, 3.6, 2) - .5); cr = smooth(.06, .010, q); c_ = c_ * (.76 + .48 * smooth(.3, .7, g))[:, None] * (1 - .50 * cr)[:, None]; hm = hm - .0026 * cr + .0014 * (g - .5)
    elif kind == 'fig': s_ = smooth(.14, .02, np.abs(((x * 3.2 + noise3(P, 14., 2) * .8) % 1) - .5)); c_ = mix(c_, X('#b46a8c'), s_ * .28) * (.86 + .26 * noise3(P, 30., 3))[:, None]; c_ = mix(c_, X('#7f9040'), smooth(.86, 1., t) * .8)
    return c_, hm, ro, em
K._skin, K._pal = skin, pal; K.shade = (.58, .56, .46); K.alive = .08
# ------------------------------------------------------------------ texture space: every strand of hair one straight strip, its hidden underside only a sliver, left and right share it
import kit
unwrap0, raster0, KEEP = kit.unwrap, kit.raster, []
def strips(v, f, n, size):
    if os.environ.get('DRAFT'): return unwrap0(v, f, n, size)
    lens = [len(q[0][0]) * (2 if q[3] else 1) for q in K.parts]; off = len(v) - sum(lens) + np.cumsum([0] + lens[:-1]); own = np.zeros(len(v), bool); L_ = []
    for i, (m, w) in HAIR.items():
        own[off[i]:off[i] + lens[i]] = True; q = v[off[i]:off[i] + m * w].reshape(m, w, 3); L_.append((i, m, w, np.linalg.norm(np.diff(q.mean(1), axis=0), axis=1).sum(), np.linalg.norm(np.diff(q, axis=1), axis=2).sum(1).max()))
    g = f[~own[f].any(1)]; ids, inv = np.unique(g, return_inverse=True); g = inv.reshape(-1, 3); ar = lambda v_, f_: np.linalg.norm(np.cross(v_[f_[:, 1]] - v_[f_[:, 0]], v_[f_[:, 2]] - v_[f_[:, 0]]), axis=1).sum() / 2
    An, Ah = ar(v[ids], g) / .45, sum(l * w for _, _, _, l, w in L_) / .85; Q = float(np.clip(np.sqrt(An / (An + 1.3 * Ah)), .45, .78)); mi, f2, uv = unwrap0(v[ids], g, n[ids], int(size * Q)); mi = ids[mi]; uv = uv * (Q - 4 / size); q0 = int(size * Q) + 2
    L_.sort(key=lambda q: -q[3])
    def pack(d):
        out, regs = {}, [[q0, 0, size, size], [0, q0, q0, size]]; r = 0; x, y, y1 = regs[0][0], regs[0][1], 0
        for (i, m, w, l, wd) in L_:
            a, h_ = max(4, int(np.ceil(wd * d))), max(6, int(np.ceil(l * d))); W = a + 10
            while True:
                X0, Y0, X1, Y1 = regs[r]; y1 = y1 or h_ + 4
                if x + W > X1: x, y, y1 = X0, y + y1, 0; continue
                if y + h_ + 4 > Y1:
                    r += 1
                    if r > 1: return None
                    x, y, y1 = regs[r][0], regs[r][1], 0; continue
                break
            out[i] = (x + 2, y + 2, a, h_); x += W
        return out
    lo, hi = 20., 3000.
    for _ in range(26): d = (lo * hi) ** .5; lo, hi = (d, hi) if pack(d) else (lo, d)
    pos = pack(lo); M_, F_, U_ = [mi], [f2], [uv]; base = len(mi); keep = [np.ones(len(f2), bool)]
    for (i, m, w, l, wd) in L_:
        x, y, a, h_ = pos[i]; X_ = np.asarray(K.parts[i][0][2])[:w, 1]; fr = np.asarray(K.parts[i][0][1]); t = np.linspace(0, 1, m); un = np.repeat((np.arange(len(fr)) // 2) % w == w - 1, 1); fr = fr.copy()
        u1 = np.stack([np.tile(x + X_ * a, m), np.repeat(y + t * h_, w)], 1); u2 = np.stack([np.tile([x + a + 6., x + a + 3.], m), np.repeat(y + t * h_, 2)], 1); src = np.r_[np.arange(m * w), (np.arange(m)[:, None] * w + [0, w - 1]).ravel()]; rd = np.full(m * w, -1); rd[np.arange(m) * w] = m * w + np.arange(m) * 2; rd[np.arange(m) * w + w - 1] = m * w + np.arange(m) * 2 + 1; fr[un] = rd[fr[un]]
        for c in range(2 if K.parts[i][3] else 1): M_.append(off[i] + c * m * w + src); U_.append(np.vstack([u1, u2]) / size); F_.append((fr[:, ::-1] if c else fr) + base); base += len(src); keep.append(np.full(len(fr), c == 0))
    KEEP[:] = [np.concatenate(keep)]; print('hair strips', len(L_), 'texels per metre', round(lo), 'rest of the picture', round(Q, 2)); return np.concatenate(M_), np.vstack(F_), np.vstack(U_)
kit.unwrap = strips; kit.raster = lambda uv, f, a, S: raster0(uv, f[KEEP[0]] if KEEP and len(f) == len(KEEP[0]) else f, a, S)
# ------------------------------------------------------------------ pose: it has just woken up and turned its head to see who is there. All its weight stays on haunches, tail and arms
if os.environ.get('COUNT'):
    from collections import Counter
    C_ = Counter()
    for (q, g, sl), mt, bn, mi in K.parts: C_[list(K.pi)[int(np.asarray(sl)[0, 0] // 2)]] += len(g) * (2 if mi else 1)
    print(C_, sum(C_.values()), len(b.p))
from wonder import wonder
wonder(K, shed=[('orange', .6), ('red', .6), ('gold', .6)], into='leaves', flow=[('orange', .45), ('red', .45), ('gold', .45), ('hair', .5), ('beard', .5)], trace='leaves', power=(0, 1.33, .46), reach=.40)
K.save(res=.0085, tris=25500, head_tex=2.6)
