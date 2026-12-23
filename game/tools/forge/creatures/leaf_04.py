"""LEAF 4. HUTANOR, the elder in the treetops.

One idea: the old red ape who has built a new bed of branches every evening of a very long life, until the forest began to grow back on him. A teacher who never hurries.

Why each part is there (real animal -> what it became)
  cheek plates   grown male orangutans carry broad cheek flanges. His are two plates of living bark with growth rings, the frame of a kind face.
  the hair       orangutan hair is the longest of all apes and hangs from arms and back like a cloak. His strands end in slender autumn leaves: brown root, orange strand, gold and red leaf.
  the forearms   their hair points to the elbow in real life, so that the rain runs off when the arms are up. It hangs from his raised arm like a curtain.
  long arms      a third longer than the legs. Built to climb, so on the ground he rests on one closed fist.
  hand feet      four hands: the feet have thumbs and curl round branches.
  the ring       a collar he wove himself, three branches over and under, with one ripe fig as its stone. Nest builders weave every night.
  the staff      wild orangutans hold on to a stem when they stand up and use sticks as tools. His stick still bears fruit: fig, mango and rambutan, the things he plants wherever he goes.
Motif: the pointed autumn leaf, big (cloak of arms and back), medium (beard), small (sprigs on collar and staff).
Colour: 60 orange and gold, 30 bark brown, 10 leaf green and one purple fig. Nothing glows but the eyes, a little."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.spatial.transform import Rotation
import hero, kit
K = Beast('leaf_04'); GLOW = '#e2b45c'; b = K.b; B = b.bone; X = hexc; pi = np.pi; rr = np.random.default_rng(44)
# ------------------------------------------------------------------ colours
K.pal('orange', ['#4a1f10', '#93401a', '#c9601f', '#e07f28', '#f0a040'], rough=.75); K.pal('red', ['#3f180e', '#7c2c14', '#b5421b', '#cf4a26', '#8f2318'], rough=.75); K.pal('gold', ['#4c2611', '#a0561c', '#d58628', '#eab045', '#f2cf6a'], rough=.75)
K.pal('hair', ['#43200f', '#833a17', '#bd5a22', '#dd8a3c', '#eeb877'], rough=.8); K.pal('beard', ['#8a4418', '#bb6a2a', '#cf8640', '#dc9c5a', '#e8b67c'], rough=.8)
K.pal('twig', ['#5a4028', '#94703f', '#c4a070', '#94703f'], rough=.8); K.pal('twig2', ['#644628', '#9c7848', '#c8a470', '#9c7848'], rough=.8); K.pal('trunk', ['#3e2a1b', '#64482e', '#8d6c47', '#a98a5e'], rough=.85); K.pal('vine', ['#4d6428', '#7f9f3c', '#4d6428'], rough=.7)
K.pal('leafg', ['#2f6a26', '#5c9a34', '#a6cc52'], rib='#dcec9c', rough=.65); K.pal('fig', ['#3a1840', '#5a2458', '#7c3468', '#a8527c'], rough=.45); K.pal('mango', ['#c23a22', '#ec8a2c', '#f6c84a'], rough=.4); K.pal('ramb', ['#8f1f22', '#c8382e', '#e8683a'], rough=.5); K.pal('spine', ['#c8382e', '#e6a04a', '#c8d060'], rough=.6)
K.pal('nail', ['#3a2a22', '#6b5344', '#8f7762'], rough=.45)
KIND = dict(orange='leafhair', red='leafhair', gold='leafhair', hair='hair', beard='hair', twig='bark', twig2='bark', trunk='bark', leafg='leaf', fig='fig')
# ------------------------------------------------------------------ body: a pot belly on short bent legs, wide shoulders, very long arms
K.S, K.L, K.H = 1.35, .4, 1.06; H = K.H; K.hc = V(0, 1.63, .34); NK = V(0, 1.42, .08); K.nk = [NK, K.hc]; K.nb = NK
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .58, -.28]); B('spine', 'hips', [0, .80, -.18]); B('chest', 'spine', [0, 1.06, -.06]); B('neck', 'chest', NK); B('head', 'neck', K.hc + V(0, -.08, -.16)); B('jaw', 'head', K.hc + V(0, -.12, .02))
K.tail = [V(0, .50, -.50), V(0, .46, -.54)]
b.ell('hips', [0, .56, -.27], [.27, .23, .24], .10); b.ell('hips', [.14, .52, -.30], [.16, .18, .19], .08); b.ell('spine', [0, .80, -.07], [.355, .32, .335], .12, rot(10)); b.ell('chest', [0, 1.08, -.02], [.375, .30, .285], .12, rot(12)); b.ell('chest', [0, 1.29, -.05], [.33, .19, .22], .12); b.ell('chest', [.17, 1.17, .14], [.19, .14, .13], .07, rot(-6, 20, -8))
b.cap('neck', [0, 1.36, .04], K.hc + V(0, -.05, -.12), .215, .180, .10); b.ell('neck', [0, 1.36, .26], [.135, .150, .130], .07)   # the throat pouch of the long call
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
e('head', (0, .105, -.045), (.180, .205, .205), .06); e('head', (0, .030, .090), (.140, .150, .115), .06); c('head', (.020, .095, .178), (.112, .080, .138), .028, .030, .035); e('head', (.098, -.040, .120), (.056, .060, .060), .04)
e('head', (0, -.020, .196), (.022, .050, .024), .025); e('head', (.029, -.066, .254), (.027, .021, .028), .012); e('head', (0, -.058, .262), (.021, .020, .028), .012)
e('head', (0, -.136, .172), (.144, .088, .128), .045); e('head', (0, -.152, .250), (.112, .052, .076), .04); e('jaw', (0, -.224, .165), (.114, .048, .112), .045); e('jaw', (0, -.217, .245), (.078, .030, .050), .025); c('head', (.040, -.060, .216), (.118, -.138, .200), .012, .022, .022)
b.cut('head', h(.026, -.076, .284), V(.0115, .0062, .018) * H, .006 * H, rot(20, 0, 26)); b.cut('head', h(.074, .040, .226), V(.050, .036, .034) * H, .026 * H, rot(0, 16)); b.ell('head', h(.072, .038, .150), V(.044, .040, .042) * H, .012 * H)
K.mouth(-.188, .06, .34, .0015, .15, 0., -.024); b.p[-5:] = []
PC = V(0, -.030, 0)   # the cheek plates: two crescents of bark round the face, as growth rings go round the heart of a tree
for th in np.radians(np.linspace(64, -66, 8)):
    ra = V(np.cos(th), np.sin(th), 0); nn = unit(V(-.42 * np.cos(th), -.15 * np.sin(th), 1)); ra = unit(ra - nn * np.dot(ra, nn)); Rm = np.stack([ra, np.cross(nn, ra), nn], 1); w = np.cos(th * .92) ** .6; wob = 1 + .07 * np.sin(th * 9.) + .05 * np.sin(th * 16 + 1)
    b.ell('head', h(*(PC + V(np.cos(th) * .225, np.sin(th) * .222, .070 - .05 * (1 - w)))), V(.098 * w * wob, .070, .036) * H, .040 * H, Rm)
for th in np.radians(np.linspace(52, -56, 7)):
    ra = V(np.cos(th), np.sin(th), 0); nn = unit(V(-.42 * np.cos(th), -.15 * np.sin(th), 1)); ra = unit(ra - nn * np.dot(ra, nn)); Rm = np.stack([ra, np.cross(nn, ra), nn], 1); w = np.cos(th * .95) ** .6; wob = 1 + .08 * np.sin(th * 7. + 1)
    b.ell('head', h(*(PC + V(np.cos(th) * .200, np.sin(th) * .205, .094 - .05 * (1 - w)))), V(.076 * w * wob, .064, .030) * H, .006 * H, Rm)
EY_ = [(-1.00, -.14), (-.62, .15), (-.05, .26), (.52, .19), (1.04, -.08), (.78, -.34), (.30, -.49), (-.26, -.50), (-.76, -.36)]
K.decal((.074, .036, .190), (.22, -.03, .97), .056, EY_, -5, .012, dict(top='#25120a', low='#8a4c1c', pupil='#150a05', lash='#2a170d', slit=.54, tall=.52, iris=(-.06, -.12, .58), edge=.05, glow=.05))
def soft_eye(x, y, shape, base=hero.eye_paint, **k):  # an old warm eye under a heavy lid, one small soft light
    c, e = base(x, y, shape, **dict(k, spark=0., pupil=k['low'], slit=.01)); ins = smooth(.0, -.12, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape)); ix, iy, ir = k['iris']; r = np.hypot((x - ix) / ir, (y - iy) / ir)
    I = mix(hexc(k['low']), hexc(k['top']), smooth(-.36, .16, y)); I = I * (1 + .18 * np.sin(np.arctan2(y - iy, x - ix) * 30) * smooth(.45, .8, r) * smooth(1.1, .9, r))[..., None]; I = mix(I, hexc('#c4843a'), smooth(.45, .85, r) * smooth(-.04, -.34, y) * .6); I = mix(I, hexc('#38200f'), smooth(.90, 1.14, r) * .85); I = mix(I, hexc(k['pupil']), smooth(1.16, .80, np.hypot((x - ix) / (k['slit'] * ir), (y - iy) / (k['tall'] * ir)))); I = I * (1 - .55 * smooth(-.14, .10, y))[..., None]; rgb = mix(c[..., :3], I, ins)
    g = smooth(1.45, .35, np.hypot((x - ix + .20) / .075, (y - iy - .13) / .060)) * .80 * ins; rgb = mix(rgb, V(1, .95, .86), g); return np.dstack([rgb, c[..., 3:]]), mix(e * .5, V(.55, .52, .47), g)
hero.eye_paint = soft_eye; eyes0 = K._eyes; 
def eyes(*a, **k): o = eyes0(*a, **k); e_ = K.dec[0]; return dict(o, v=o['v'] + e_['d'] * np.where(o['v'][:, :1] < 0, V(-1, 1, 1), V(1, 1, 1)) * .0042, rough=.55)   # a hair further out, so that the lid does not break through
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
PROF = dict(hair=([0, .16, .40, .66, .86, 1], [.70, 1., 1., .74, .38, .015]), leaf=([0, .14, .34, .50, .60, .72, .84, 1], [.66, .92, .88, .62, .56, 1.08, .88, .012]))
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
        lf = mir == 'L'; mesh(v * V(-1, 1, 1) if lf else v, f_[:, ::-1] if lf else f_, np.repeat(tt, 3), np.tile([0., .5, 1.], m), pal, bone, not isinstance(mir, str) and bool(mir)); HAIR[len(K.parts) - 1] = (m, 3)
def tone(): return rr.choice(['orange', 'red', 'gold', 'hair'], p=[.40, .24, .11, .25])
# ------------------------------------------------------------------ the cloak. Rows from the hem upwards, every row covers the roots of the one below
def fall(n, back=.10): return V(0, -1., -back) + V(n[0], 0, n[2]) * .22
cols = [(.10, 9.), (.10, 21.), (.12, 33.), (.12, 45.), (.12, 57.), (.10, 69.), (.10, 80.)] + [(z, 90.) for z in np.linspace(.09, -.24, 8)] + [(-.20, a) for a in range(98, 180, 10)]
for i, el in enumerate(range(-62, 77, 9)):
    for k, (z, ph) in enumerate(cols):
        if el < -44 and k % 2 != i % 2: continue
        ph = ph + (5 if ph > 95 else 0) * (i % 2); z = z - .02 * (i % 2)
        if ph > 179 or (ph < 82 and el > 44): continue
        q = np.radians(ph + rr.uniform(-3, 3)); g = np.radians(el + rr.uniform(-3, 3)); p, n = K.hit(V(0, .84, z), V(np.sin(q) * np.cos(g), np.sin(g), np.cos(q) * np.cos(g)), 1.0)
        if p[0] < .015: continue
        s_ = np.interp(el, [-60, -42, 0, 40, 66], [.50, .72, 1., 1.05, .8]) * (rr.uniform(.8, 1.5) if el < -20 else 1.) * (1 + .15 * (ph > 110)); front = ph < 82; lock(p, n, fall(n), .32 * s_ * rr.uniform(.80, 1.22) * (.72 if front else 1.), (.019 if front else .026) * rr.uniform(.85, 1.25), 'hair' if front else tone(), 'chest' if p[1] > .98 else 'spine' if p[1] > .68 else 'hips', True, rr.uniform(-1, 1), .22, .038 if not front else .014)
for i, el in enumerate(range(74, -40, -11)): g = np.radians(el); p, n = K.hit(V(0, .84, -.12), V(0, np.sin(g), -np.cos(g)), 1.); p[0] = 0; n[0] = 0; lock(p, unit(n), V(0, -1., -.15), .34, .026, ('orange', 'red', 'gold')[i % 3], 'chest' if p[1] > .98 else 'spine' if p[1] > .68 else 'hips', False, 0., .22, .042)
DOWN = {q + c: unit(G[q + c][:3, :3].T @ V(0, -1, 0)) * V(1 if c == 'R' else -1, 1, 1) for q in ('fa', 'fb') for c in 'RL'}
def sleeve(a, c_, ts, na, L_, w, bone, side, along, lift=.034, pal=None, trail=0.):
    """Hair of one limb. side 1: both limbs alike. 'R' or 'L': that arm alone, and its hair hangs in the direction that is down once the arm is posed."""
    T = unit(c_ - a); u = unit(np.cross(T, V(0, 0, 1.))); u = u if u[0] > 0 else -u; f_ = np.cross(u, T); f_ = f_ if f_[2] > 0 else -f_; g = V(0, -1, 0) if side == 1 else DOWN[bone + side]
    for i, t in enumerate(ts):
        for k in range(na):
            an = (k + .5 * (i % 2)) / na * 2 * pi + rr.uniform(-.12, .12); d = u * np.cos(an) + f_ * np.sin(an); o = lerp(a, c_, t); p, n = K.hit(o, d, .5)
            if np.linalg.norm(p - o) > .24: continue
            under_ = float(np.dot(n, g)); v = g + T * along + n * .10; l = 1. + trail * max(0, under_); lock(p, n, v if abs(under_) < .93 else v + u * .4, L_ * l * rr.uniform(.80, 1.22), w * rr.uniform(.85, 1.2), pal or tone(), bone + ('R' if side == 1 else side), True if side == 1 else side, rr.uniform(-1, 1), .22, lift, g=g)
sleeve(N_, F_, (.72, .54, .36, .18, .04), 12, .17, .022, 'bb', 1, .5, .018, 'hair'); sleeve(A_, N_, (.98, .84, .70, .56, .42, .28, .16), 11, .21, .024, 'ba', 1, .4, .024)
TT = unit(N_ - A_)
for i, t in enumerate((.98, .82, .66, .50, .34, .18)):   # over the thigh, combed towards the knee
    for k in range(5): a = np.radians(lerp(15, 135, (k + .5 * (i % 2)) / 4.5)); o = lerp(A_, N_, t); p, n = K.hit(o, V(np.cos(a) * .8, np.sin(a), .35), .5); lock(p, n, TT + V(0, -.35, 0), .20 * rr.uniform(.8, 1.25), .025 * rr.uniform(.85, 1.2), tone(), 'ba' + 'R', True, rr.uniform(-.8, .8), .45, .028)
for sd in 'RL': sleeve(E_, W_, (.88, .76, .64, .52, .40, .28, .16, .02), 12, .19, .024, 'fb', sd, -.10, .024, None, 1.0); sleeve(S_, E_, (.96, .84, .72, .60, .48, .36, .24, .12), 11, .25, .026, 'fa', sd, .25, .030, None, .5)
for i, x in enumerate((.50, .455, .41, .365, .32, .275, .23, .19)):   # over the shoulders, from the collar outwards
    for z in np.arange(-.18, .20, .046) + (.023 if i % 2 else 0):
        if x > .42 and abs(z - .01) > .13: continue
        p, n = K.hit(V(x, 1.10, z + rr.uniform(-.012, .012)), V(.10, 1, 0), .8); lock(p, n, V(n[0] * .6 + .35, -.55, (z - .01) * 3.), .28 * rr.uniform(.80, 1.2), .026 * rr.uniform(.85, 1.25), tone(), 'chest' if x < .40 else 'faR', True, rr.uniform(-.7, .7), .30, .034)
for sz in (1, -1):
    for i, el in enumerate((2, 18, 34, 50) if sz > 0 else (8, 22, 36, 50, 64)):
        for x in np.arange(.17 if sz > 0 else .02, .50, .042) + (.020 if i % 2 else 0): e_ = np.radians(el); p, n = K.hit(V(x, 1.10, 0), V(.12, np.sin(e_), sz * np.cos(e_)), .8); lock(p, n, V(n[0] * .4 + .1 * (x > .3), -1., n[2] * .2), .27 * rr.uniform(.8, 1.2), .025 * rr.uniform(.85, 1.2), tone(), 'chest' if x < .38 else 'faR', True, rr.uniform(-.8, .8), .22, .030)
for i, el in enumerate((14, 34, 54, 74)):   # the raised shoulder keeps its cape
    for k in range(7): a, e_ = np.radians(lerp(-35, 75, (k + .5 * (i % 2)) / 6.5)), np.radians(el); p, n = K.hit(S_ - V(.05, .03, .02), V(np.sin(a) * np.cos(e_), np.sin(e_), np.cos(a) * np.cos(e_)), .5); lock(p, n, V(n[0] * .5 + .15, -1., n[2] * .5), .27 * rr.uniform(.8, 1.2), .026 * rr.uniform(.85, 1.2), tone(), 'chest', 'R', rr.uniform(-.8, .8), .25, .036)
# head: from a whorl on the crown the hair falls back and to the sides, behind the plates; a beard from cheek to cheek over the throat
for i, el in enumerate((-32, -18, -4, 10, 24, 38, 52, 66, 80)):
    m = 11 if el < 60 else 7
    for k in range(m):
        a = np.radians((k + .5 * (i % 2)) / (m - 1) * 128); e_ = np.radians(el); d = V(np.sin(a) * np.cos(e_), np.sin(e_), -np.cos(a) * np.cos(e_)); p, n = K.hit(h(0, .06, -.04), d, .6); q = (p - K.hc) / H
        if q[2] > .055 and q[1] < .235: continue
        lock(p, n, V(d[0] * .9, -.8 if q[1] < .2 else -.1, d[2] * .8 - .35), np.interp(el, [-32, 20, 80], [.30, .25, .17]) * rr.uniform(.85, 1.2), .022 * rr.uniform(.85, 1.2), 'hair' if el > 45 or rr.random() < .4 else tone(), 'head', p[0] > .008, rr.uniform(-.6, .6), .22 if el < 20 else .04, .018 if el > 20 else .026, 'hair' if el > 45 else None, hug=el > 20)
for i, el in enumerate((84, 77, 70, 63, 56, 49, 42, 35, 29)):   # combed back from the forehead
    for k in range(9):
        a = np.radians(lerp(100 + 6.5 * i, 180, (k + .5 * (i % 2)) / 8.5)); e_ = np.radians(el); d = V(np.sin(a) * np.cos(e_), np.sin(e_), -np.cos(a) * np.cos(e_)); p, n = K.hit(h(0, .06, -.04), d, .6)
        if (p - K.hc)[1] / H < .160: continue
        lock(p, n, V(d[0] * 1.2 + rr.uniform(-.15, .15), .8, -1.), (.13 + .014 * i) * rr.uniform(.80, 1.25), .0135 * rr.uniform(.8, 1.25), 'hair' if (i + k) % 3 else 'orange', 'head', p[0] > .006, rr.uniform(-.9, .9), .02, .010 + .0025 * i, 'hair', 6, hug=True)
for k in range(26): x = lerp(.022, .128, k / 25); p, n = K.hit(h(x, .086 - .9 * (x - .07) ** 2 * 4 + rr.uniform(-.006, .008), .05), V(0, .06, 1), .4); lock(p, n, V(.7 + 2. * x + rr.uniform(-.3, .3), .60 - 3.6 * x + rr.uniform(-.25, .25), .15), lerp(.048, .082, k / 25) * rr.uniform(.8, 1.15), .0036, 'beard', 'head', True, .8, .35, .008, 'hair', 5)   # the brows of a grandfather
for i, th in enumerate(np.radians(np.linspace(84, -58, 17))):   # a mane that comes out behind the plates and frames them
    for k in range(2): t_ = th + .06 * k; p, n = K.hit(h(np.cos(t_) * .20, -.03 + np.sin(t_) * .20, -.02), V(np.cos(t_), np.sin(t_), -.35 - .5 * k), .6); lock(p, n, V(np.cos(t_) * 1.1 + .25, .55 * np.sin(t_) - .45, -.25), np.interp(i, [0, 5, 16], [.20, .28, .16]) * rr.uniform(.8, 1.2), .020 * rr.uniform(.8, 1.2), tone(), 'head', True, rr.uniform(-.8, .8), .55, .020)
for k in range(11): t_ = k / 10; p, n = K.hit(h(lerp(.098, .122, t_ ** .7), lerp(-.100, -.200, t_), .02), V(.10, 0, 1), .6); lock(p, n, V(.75 - .5 * t_, -1., .1), lerp(.075, .12, t_) * rr.uniform(.8, 1.2), .0058, 'beard', 'head', True, rr.uniform(-.8, .8), .2, .008, 'hair', 6)   # thin whiskers beside the long lip
for i, (yq, zq, L_) in enumerate(((-.252, .040, .27), (-.250, .075, .28), (-.246, .110, .28), (-.242, .145, .27), (-.236, .180, .25), (-.232, .212, .22), (-.226, .242, .18))):
    for k in range(9): x = (k + .5 * (i % 2)) * .0205; p, n = K.hit(h(x * .9, yq + .05, zq - .02), V(x * 2.2, -1, .28 + .15 * i), .3); lock(p, n, V(x * 1.9, -1., .06), L_ * (1 - 1.5 * x) * rr.uniform(.62, 1.18), .0125 * rr.uniform(.8, 1.2), 'beard', 'jaw', p[0] > .006, rr.uniform(-.5, .5) * (k > 0), .10, .008 + .004 * i, 'hair', 6)
for i in range(8): yq = lerp(-.25, -.19, i / 7); p, n = K.hit(h(.10, yq, .02), V(1, -.35, -.1), .4); lock(p, n, V(.25, -1., -.05), .20 * rr.uniform(.8, 1.2), .017, 'beard' if i % 2 else 'hair', 'head', True, rr.uniform(-.6, .6), .15, .016, 'hair')
lay()
# ------------------------------------------------------------------ the ring: a collar of three branches, woven over and under, closed by one ripe fig
RC = V(0, 1.22, .0); KEY = [(0, V(0, -.60, 1.)), (40, V(.52, -.28, .84)), (90, V(1., .62, .10)), (140, V(.62, .74, -.76)), (180, V(0, .70, -1.))]
def onbody(a):
    a = (a + 180) % 360 - 180; s_ = np.sign(a) or 1.; a = abs(a); w = np.array([np.interp(a, [k[0] for k in KEY], [k[1][j] for k in KEY]) for j in range(3)]); w[0] *= s_; return unit(w)
AA = np.linspace(-180, 180, 73)[:-1]; P0 = np.array([K.hit(RC, onbody(a), 1.2)[0] for a in AA]); N0 = np.array([onbody(a) for a in AA])
for _ in range(10): P0 = P0 * .5 + (np.roll(P0, 1, 0) + np.roll(P0, -1, 0)) * .25
P0 += N0 * np.interp(np.abs(AA), [0, 50, 90, 180], [.066, .086, .078, .076])[:, None]; T0_ = unit3(np.roll(P0, -1, 0) - np.roll(P0, 1, 0)); B0 = unit3(np.cross(T0_, N0)); N0 = unit3(np.cross(B0, T0_))
def ringpt(u): i = (u * 72) % 72; j = int(i); f_ = i - j; g = lambda Q: Q[j] * (1 - f_) + Q[(j + 1) % 72] * f_; return g(P0), g(N0), g(B0)
for s_ in range(3):
    q = []
    for u in np.linspace(0, 1, 145): p, n, e_ = ringpt(u); ph = 2 * pi * (u * 7 + s_ / 3); q.append(p + e_ * .043 * np.sin(ph) + n * .025 * np.sin(2 * ph + .6))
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
pf, nf, ef = ringpt(.5); fig(pf + nf * .052 + V(0, -.030, 0), (0, 1, .10), .080, 'chest'); blade([(pf + nf * .045 + V(sx * .012, .072, 0), (sx, .30, .45), nf + V(0, .6, 0), .135, .036) for sx in (-1, 1)] + [(pf + nf * .03 + V(0, .075, 0), (.15, 1., .5), nf, .085, .024)], 'leafg', 'chest')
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
# ------------------------------------------------------------------ paint
hq = lambda q: np.c_[np.abs(q[:, 0]), q[:, 1:]]
def plate(q): a = hq(q) - PC; return np.hypot(a[:, 0], a[:, 1] * .98), a[:, 0], a[:, 1]
def onplate(q): r, x, y = plate(q); th = np.arctan2(y, x); lim = .150 + .018 * np.sin(th * 3.) ; return smooth(lim, lim + .012, r) * smooth(-.085, -.050, q[:, 2]) * smooth(1.30, 1.18, np.abs(th)) * smooth(.37, .35, r)
def ringr(q, P): r, x, y = plate(q); return r + (noise3(P, 6., 3) - .5) * .035
def m_plate(A, N, q, P):  # one growth ring for every year in the crowns, dark cracks at the rim, a little moss
    r = ringr(q, P); g = .5 + .5 * np.cos((r - .16) / .021 * 2 * pi); c = mix(X('#4a2f1e'), X('#a67f54'), np.clip(smooth(.15, .85, g) * .62 + .55 * (noise3(P * V(1, .6, 1), 26., 3) - .25), 0, 1)); c = mix(c, X('#7d5a3a'), smooth(.20, .15, r) * .6); rim = smooth(.268, .280, r); c = mix(c, mix(X('#2e1c11'), X('#6b4a30'), smooth(.25, .75, noise3(np.c_[P[:, 0] * 1.6, P[:, 1] * .8, P[:, 2]], 30., 3))), rim); c = mix(c, X('#76923a'), smooth(.55, .66, noise3(P, 11., 3) + .22 * smooth(.02, .22, q[:, 1]) - .06) * smooth(.20, .29, r) * .85); return onplate(q), c, 0.
def m_face(A, N, q, P): a = hq(q); d = np.linalg.norm((a - V(0, -.060, .15)) / V(.20, .250, .24), axis=1); return smooth(1.08, .94, d) * (q[:, 2] > .0), mix(X('#6e4a35'), X('#8d6448'), noise3(P, 18., 3)), 0.
def m_lids(A, N, q, P): a = hq(q); d = np.linalg.norm((a - V(.070, .030, .19)) / V(.072, .058, .09), axis=1); return smooth(1.15, .75, d) * .85, '#c39a72', 0.
def m_muz(A, N, q, P): a = hq(q); d = np.linalg.norm((a - V(0, -.145, .20)) / V(.135, .092, .13), axis=1); return smooth(1.12, .80, d) * .9, mix(X('#a87d59'), X('#cba37a'), smooth(.3, .8, noise3(P, 24., 3))), 0.
def lipline(A, N, q, P): a = np.abs(q[:, 0]); return smooth(.0080, .0022, np.abs(P[:, 1] - K.my(P)) / H / np.interp(a, [0, .07, .11, .128], [1., .95, .75, .25])) * smooth(.138, .124, a) * (q[:, 2] > .10), '#3b2015', 0.
def nostril(A, N, q, P): return smooth(1.15, .75, np.linalg.norm((hq(q) - V(.026, -.075, .276)) / V(.0125, .0078, .024), axis=1)), '#2a1710', 0.
def wrinkle(A, N, q, P):  # fine lines under the eyes and beside the nose: a face that has smiled a lot
    a = hq(q); o = np.zeros(len(A))
    for y0, k, w in ((-.026, .55, .0022), (-.040, .50, .0018)): d = np.abs(a[:, 1] - (y0 + k * (a[:, 0] - .068) ** 2 * 6)); o = np.maximum(o, smooth(w, w * .35, d) * smooth(.036, .055, a[:, 0]) * smooth(.118, .095, a[:, 0]))
    return o * (q[:, 2] > .08) * .6, '#5a3824', 0.
def fold(A, N, q, P): d, i = K._fo.query(hq(q), workers=-1); return smooth(.0055, .0012, d) * .65, '#4e3020', 0.
K._fo = cKDTree(catmull([(K.hit(h(x, y, .0), V(0, 0, 1), .8)[0] - K.hc) / H for x, y in ((.058, -.066), (.092, -.094), (.122, -.134), (.136, -.176))], 90))
def lip2(A, N, q, P): a = np.abs(q[:, 0]); dy = (P[:, 1] - K.my(P)) / H; return smooth(.026, .012, np.abs(dy + .014)) * (dy < 0) * smooth(.105, .05, a) * (q[:, 2] > .12) * .7, '#c08a68', 0.
def m_skin(A, N, q, P): return smooth(.34, .24, A[:, 1]) * .92, mix(X('#4a3126'), X('#6b4a38'), smooth(.2, .8, noise3(P, 16., 3))), 0.
def m_chest(A, N, q, P): d = np.linalg.norm((A - V(0, .92, .30)) / V(.24, .34, .22), axis=1); return smooth(1.15, .7, d) * .75, mix(X('#8f5a38'), X('#b57a4c'), noise3(P, 8., 3)), 0.
K.coat('#6a2a12', '#7e3515', '#94501f', 'fur', .075, .9, tone=.26, gap=.55, nose=None, mouthc='#3b2015', marks=[m_skin, m_chest, m_face, m_muz, m_lids, m_plate, wrinkle, fold, lip2, lipline, nostril], sizef=lambda p: .075 * np.where(np.linalg.norm(p - K.hc, axis=1) < .42 * H, .40, 1.))
skin0, pal0 = K._skin, K._pal
def skin(P, N):
    c_, hm, ro, em = skin0(P, N); q = K.hp(P); m = onplate(q); A_ = np.c_[np.abs(P[:, 0]), P[:, 1:]]; b_ = np.maximum.reduce([m, m_face(A_, N, q, P)[0], m_muz(A_, N, q, P)[0], m_skin(A_, N, q, P)[0]]) > .3
    if b_.any(): K.coatf['tex'] = 'bare'; c_[b_], hm[b_], ro[b_], em[b_] = skin0(P[b_], N[b_]); K.coatf['tex'] = 'fur'
    r = ringr(q, P); _, x_, y_ = plate(q); th = np.arctan2(y_, x_); ck = smooth(.055, .010, np.abs(noise3(np.c_[th * 3.2, r * 2.2, 0 * r], 3.2, 3) - .5)) * smooth(.19, .27, r); hm = lerp(hm, .0030 * np.cos((r - .16) / .021 * 2 * pi) - .008 * ck + .003 * (noise3(P, 40., 3) - .5) + smooth(.268, .280, r) * (.007 + .012 * (noise3(P * V(1.4, .7, 1), 24., 3) - .5)), m); c_ = c_ * (1 - .50 * ck * m)[:, None]
    bare = np.maximum(m_face(None, N, q, P)[0], m_skin(np.c_[np.abs(P[:, 0]), P[:, 1:]], N, q, P)[0]) * (1 - m); g = noise3(P, 60., 3) - .5; cr = smooth(.10, .02, np.abs(noise3(P, 26., 2) - .5)); hm = lerp(hm, .0022 * g - .0014 * cr, bare); c_ = c_ * (1 - .10 * cr * bare)[:, None]; return c_, hm, lerp(ro, .62, bare), em
def pal(p, t, x, P, N, wob=0.):
    c_, hm, ro, em = pal0(p, t, x, P, N, wob); kind = KIND.get(next(k for k, v in K.pals.items() if v is p))
    if kind in ('hair', 'leafhair'):  # four clear strands per lock with dark gaps; the last third of a leaf strand is a leaf with a pale rib
        u = x * 4.4 + 1.3 * (noise3(P, 3.2, 2) - .5) + .35 * np.sin(t * 5 + P[:, 0] * 9); k_ = np.floor(u); f_ = np.abs(u - k_ - .5) * 2; st = np.sqrt(np.clip(1 - f_ ** 2, 0, 1)); id_ = smooth(.30, .70, noise3(np.c_[k_ * 3.71, P[:, 0] * 1.3 + k_ * 1.9, P[:, 2] * 1.3], 1.7, 2)); lf = smooth(.60, .66, t) if kind == 'leafhair' else 0 * t
        h_ = (.52 + .56 * st) * (.80 + .42 * id_) * (1 - .30 * smooth(.28, .50, np.abs(x - .5)) * (1 - t)); s_ = np.abs(x - .5) * 2; rib = smooth(.13, .04, s_); v = (t * 26 - s_ * 1.3) % 1; vn = smooth(.20, .06, np.abs(v - .5)) * smooth(1., .8, s_); q = c_ * (.90 + .22 * noise3(P, 40., 2))[:, None]; q = mix(q, X('#ffe0a0'), np.clip(rib * .40 + vn * .12, 0, 1)); q = q * (1 - .35 * smooth(.62, 1., s_))[:, None]; c_ = mix(c_ * h_[:, None], q, lf); hm = hm + lerp(.0044 * st * (1 - .75 * t), .0016 * (1 - rib) - .0010 * vn, lf)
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
K.save(res=.0085, tris=25500, head_tex=2.6)
