"""ELECTRIC 1. SILVERTHRUM, the thunder drummer.
One idea: a mountain gorilla from the eastern Congo, the most lightning-struck land on Earth, whose chest beat IS the thunder. Calm and heavy as a storm front, until the beat starts.
Real animal: barrel chest, sagittal crest, arms longer than legs, one arm planted in the knuckle walk, the other fist coming down on the chest. Exaggerated: the arms and shoulders.
Silver back = the lit top of a storm cloud, a front of locks that streams from the temples over the shoulders to the hips. Its cloud goes on into the ring.
Ring: nine Congo ngoma drums, each cradled in a tuft of his own storm cloud and strung on crackling lightning. The biggest hangs over his head, they shrink down both sides, and the last pair is rooted in the silver fur of his back: the ring grows out of him. Heads = his chest hide, ropes = his braided hair, hoops = horn like his nails.
Chest: bare hide like a real silverback, with the fern-shaped scar that lightning leaves on skin (a Lichtenberg figure). It runs on down both arms to the knuckles that do the drumming.
Forearms: ape forearm hair really grows from the wrist to the elbow; his is long and shaggy and hides rows of bolts that point at the elbow.
Motif: the bolt wedge, big (forearms), medium (locks), small (lacing, scar). 60 storm indigo, 30 silver, 10 electric yellow, the only thing that glows."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from forge import _field; from numba import njit
@njit(fastmath=True)
def _ray(A, o, d, far):
    """First skin point from o along d, and its normal. One thread: thousands of tiny parallel jobs crawl on a busy machine."""
    t = far
    for i in range(240):
        q = far * i / 239.
        if _field(A, o[0] + d[0] * q, o[1] + d[1] * q, o[2] + d[2] * q) > 0: t = q; break
    p = o + d * t; e = .0015; n = np.array([_field(A, p[0] + e, p[1], p[2]) - _field(A, p[0] - e, p[1], p[2]), _field(A, p[0], p[1] + e, p[2]) - _field(A, p[0], p[1] - e, p[2]), _field(A, p[0], p[1], p[2] + e) - _field(A, p[0], p[1], p[2] - e)]); return p, n / (math.sqrt((n * n).sum()) + 1e-12)
K = Beast('electric_01'); GLOW = '#6a78d8'; b = K.b; B = b.bone; rnd = np.random.default_rng(11)
K.shade = (.60, .58, .66); K.pal('fur', ['#20244a', '#424a80', '#8f9acb']); K.pal('dark', ['#1d2144', '#383f6e', '#6873a8']); K.pal('mid', ['#2f3664', '#8290c2', '#d2daf2']); K.pal('silver', ['#666f9c', '#c2cce8', '#ffffff']); K.pal('cap', ['#2a2f5a', '#363d70', '#475189']); K.pal('cap2', ['#30366a', '#454e88', '#6773ac']); FURS = [K.pals[q] for q in ('fur', 'dark', 'mid', 'silver', 'cap', 'cap2')]
K.pal('bolt', ['#d86a06', '#ffb814', '#fff0a0'], glow=(.10, .60)); K.pal('arc', ['#ffd84a', '#fff6c4', '#ffd84a'], glow=.85); K.pal('nail', ['#3a3f68', '#7f88b8', '#b8c2e6']); K.pal('tooth', ['#cfc6b0', '#fff9ea']); K.pal('drum', ['#ffffff'])
# ------------------------------------------------------------ body: barrel on short legs, resting on the knuckles
K.S, K.L, K.H = 1.5, .4, 1.18; H = K.H; K.hc = V(0, 1.72, .49); NK = V(0, 1.52, .16); K.nk = [NK, K.hc]; K.nb = NK
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .82, -.44]); B('spine', 'hips', [0, 1.02, -.28]); B('chest', 'spine', [0, 1.22, -.12]); B('neck', 'chest', NK); B('head', 'neck', K.hc + V(0, -.12, -.14)); B('jaw', 'head', K.hc + V(0, -.12, .02))
b.ell('hips', [0, .82, -.42], [.285, .23, .25], .10); b.ell('hips', [.15, .78, -.46], [.165, .19, .19], .08)
b.ell('spine', [0, 1.00, -.16], [.415, .30, .38], .12, rot(28)); b.ell('chest', [0, 1.26, -.02], [.455, .34, .365], .10, rot(20)); b.ell('chest', [0, 1.44, .00], [.46, .22, .29], .10); b.ell('chest', [0, 1.60, -.05], [.27, .19, .23], .12)
b.ell('chest', [.205, 1.34, .235], [.235, .160, .135], .035, rot(-6, 24, -8)); b.cap('neck', [0, 1.50, .05], K.hc + V(0, -.03, -.13), .25, .19, .10)
S_, E_, W_ = V(.53, 1.45, .02), V(.82, .90, -.02), V(.715, .300, .235)
K.pair('fa', 'chest', S_); K.pair('fb', 'fa', E_); P_ = lambda t, a, c: lerp(a, c, t)
b.ell('faR', S_ + V(.02, -.02, 0), [.205, .225, .215], .07); b.cap('faR', S_, E_, .160, .125, .06); b.ell('faR', P_(.48, S_, E_) + V(.0, 0, .035), [.145, .22, .150], .05, align(E_ - S_)); b.ell('faR', P_(.55, S_, E_) + V(.03, 0, -.04), [.12, .20, .13], .05, align(E_ - S_))
b.cap('fbR', E_, W_, .125, .098, .05); b.ell('fbR', P_(.30, E_, W_) + V(.01, 0, .01), [.170, .25, .172], .05, align(W_ - E_)); b.ell('fbR', E_ + V(.01, -.01, -.03), [.115, .12, .115], .04)
# fist: broad back of the hand, a row of knuckles, fingers folded under so the middle joints carry the weight
def fist(bn, w, d, dors, k=1.):
    d = unit(d); f = unit(dors - d * np.dot(dors, d)); s = np.cross(f, -d) * 1.; s = s if s[0] > 0 else -s; q = lambda x, u, z: w + (s * x + d * u + f * z) * k; b.ell(bn, q(0, .075, .012), V(.128, .098, .082) * k, .04, np.stack([s, d, f], 1))
    for i, (x, r, dn) in enumerate(((-.090, .044, .0), (-.031, .047, .010), (.031, .046, .006), (.088, .040, -.006))):
        a, c, e, g_ = q(x, .125 + dn, .070), q(x * 1.04, .232 + dn, .072), q(x * 1.0, .250 + dn * .6, -.018), q(x * .92, .165, -.060)
        K.fpt += [(c, r * .92 * k), (e, r * .84 * k)]; b.cap(bn, a, c, r * .94 * k, r * .88 * k, .008); b.ell(bn, a + f * .008 * k, V(.050, .046, .046) * k * (r / .045), .014, np.stack([s, d, f], 1)); b.cap(bn, c, e, r * .88 * k, r * .82 * k, .006); b.cap(bn, e, g_, r * .84 * k, r * .72 * k, .008); K.kn.append(a)
    t0, t1, t2 = q(-.095, .040, .0), q(-.158, .110, .040), q(-.140, .185, .062); b.cap(bn, t0, t1, .046 * k, .042 * k, .03); b.cap(bn, t1, t2, .040 * k, .033 * k, .010); K.nail.append((bn, t2 + d * .020 * k - s * .012 * k, unit(d + f * .3), unit(-s + f * .5), .024 * k))
K.kn, K.nail, K.fpt = [], [], []; HD = unit(V(-.02, -1, .10)); fist('fbR', W_, HD, V(.10, .1, 1.))
# short bent legs with real ape feet: flat sole, long toes and a grasping big toe
A_, N_, F_ = V(.190, .80, -.42), V(.395, .47, -.17), V(.365, .130, -.38)
K.pair('ba', 'hips', A_); K.pair('bb', 'ba', N_); b.cap('baR', A_, N_, .185, .125, .08); b.ell('baR', P_(.45, A_, N_) + V(.01, 0, .02), [.165, .24, .175], .06, align(N_ - A_)); b.cap('bbR', N_, F_, .126, .076, .05); b.ell('bbR', P_(.36, N_, F_) + V(.005, 0, -.035), [.122, .165, .130], .05, align(F_ - N_))
K.pair('bc', 'bb', F_); fd = unit(V(.36, 0, 1.)); fs_ = V(fd[2], 0, -fd[0]); ft = lambda x, y, z: V(F_[0], 0, F_[2]) + fs_ * x + fd * z + V(0, y, 0)
b.ell('bcR', ft(0, .055, -.055), [.070, .058, .075], .04); b.cap('bcR', ft(0, .085, .0), ft(.005, .055, .16), .078, .062, .04); b.ell('bcR', ft(.005, .048, .165), [.102, .048, .085], .03, rot(0, 20))
for i, (x, l, r) in enumerate(((-.055, .090, .033), (-.012, .100, .033), (.031, .092, .031), (.070, .074, .028))): a, c = ft(x, .042, .215), ft(x * 1.18, .034, .215 + l); b.cap('bcR', a, lerp(a, c, .5) + V(0, .016, 0), r, r, .012); b.cap('bcR', lerp(a, c, .5) + V(0, .016, 0), c, r, r * .86, .006); K.nail.append(('bcR', c + V(0, .010, 0) + fd * .014, unit(fd - V(0, .35, 0)), unit(V(0, 1, 0) + fd * .5), .019))
a, m_, c = ft(-.060, .045, .070), ft(-.128, .046, .135), ft(-.150, .036, .210); b.cap('bcR', a, m_, .044, .040, .03); b.cap('bcR', m_, c, .039, .033, .010); K.nail.append(('bcR', c + V(0, .010, 0) + fd * .016, unit(fd - V(0, .35, 0)), unit(V(0, 1, 0) + fd * .5), .023))
# ------------------------------------------------------------ head of a real silverback: high crest, one heavy brow ridge, small deep eyes close together, heart-shaped nose, long closed muzzle
c, e = K._c, K._e; K.nz = .27; K.nos = []; h = K.h
e('head', (0, .06, -.04), (.186, .196, .222), .06); e('head', (0, .215, -.105), (.100, .115, .200), .11); e('head', (.112, -.040, .055), (.088, .125, .125), .07); e('head', (0, -.128, .148), (.140, .098, .126), .05)
c('head', (.0, .088, .232), (.072, .096, .226), .040, .043, .026); c('head', (.072, .096, .226), (.132, .080, .166), .043, .037, .022); c('head', (.132, .080, .166), (.170, .040, .085), .036, .028, .035); c('head', (.080, -.034, .190), (.138, -.036, .118), .026, .030, .035)
c('head', (0, .052, .222), (0, -.030, .250), .021, .027, .026)
EY, ER = V(.064, .020, .186), .0370; b.cut('head', h(.070, .020, .262), V(.043, .030, .047) * H, .020 * H, rot(0, 14, 4)); b.ell('head', h(*EY), V(1, 1, 1) * ER * H, .004 * H)
def onball(x, y, k=1.): x, y = x / ER, y / ER; return EY + V(x, y, np.sqrt(max(0., 1 - x * x - y * y))) * ER * k
def lid(pts, rad, k, sm):
    Q = catmull([onball(x, y, k) for x, y in pts], 9)
    for i in range(8): t = np.sin(np.pi * (i + .5) / 8) ** .5; c('head', Q[i], Q[i + 1], rad * (.40 + .60 * t), rad * (.40 + .60 * t), sm)
lid([(-.0335, -.0055), (-.019, .0095), (.001, .0142), (.020, .0110), (.0345, .0000)], .0078, 1.03, .0045); lid([(-.034, .006), (-.019, .0215), (.001, .0285), (.022, .0245), (.0360, .009)], .0112, 1.02, .014)
lid([(-.0335, -.0065), (-.018, -.0150), (.002, -.0185), (.020, -.0140), (.0345, -.0005)], .0060, 1.02, .0045); lid([(-.030, -.016), (-.014, -.0290), (.005, -.0325), (.024, -.0270), (.0360, -.012)], .0085, 1.03, .012)
# nose: two thick wings curl round the nostrils and grow out of the bridge, a shallow groove between them: a heart
e('head', (0, -.050, .262), (.030, .028, .026), .014)
NW = catmull([V(*q) for q in ((.012, -.026, .266), (.042, -.028, .263), (.070, -.048, .246), (.077, -.074, .230), (.062, -.094, .232))], 9); NR = np.interp(np.arange(9), [0, 3, 5, 8], [.015, .0205, .0205, .0130])
for i in range(8): c('head', NW[i], NW[i + 1], NR[i], NR[i + 1], .009)
c('head', (0, -.066, .268), (0, -.088, .258), .0120, .0100, .010); b.cut('head', h(.036, -.0755, .272), V(.0190, .0140, .046) * H, .005 * H, rot(14, 4, 20)); b.cut('head', h(0, -.030, .300), V(.0040, .024, .014) * H, .014 * H)
# closed mouth: the upper lip rests on the lower one along a flat M; no slit, so the lips keep their volume
e('jaw', (0, -.226, .098), (.130, .060, .134), .05); e('jaw', (0, -.240, .160), (.082, .040, .060), .04)
MY = lambda x: -.1860 - .0045 * np.exp(-(x / .016) ** 2) + .0045 * np.exp(-((x - .050) / .028) ** 2) - .0055 * (x / .13) ** 2
A0 = b.arrays(); UL, LL_ = [], []
for a in np.radians(np.linspace(0, 76, 11)):
    q, n = _ray(A0, h(0, -.180, .09), V(np.sin(a), 0, np.cos(a)), .5); x = (q[0]) / H; y = MY(x); k = smooth(76, 50, np.degrees(a)); z = (q - K.hc) / H; n = unit(V(n[0], 0, n[2])); UL.append((V(z[0], y + .0165, z[2]) - n * (.0095 - .0030 * k), .0165 * (.60 + .40 * k))); LL_.append((V(z[0], y - .0160, z[2]) - n * (.0135 - .0035 * k), .0160 * (.55 + .45 * k)))
for i in range(10): c('head', UL[i][0], UL[i + 1][0], UL[i][1], UL[i + 1][1], .0110)
for i in range(10): c('jaw', LL_[i][0], LL_[i + 1][0], LL_[i][1], LL_[i + 1][1], .0025 if i < 8 else .008)
K.my = lambda P: K.hc[1] + MY(np.abs(P[:, 0]) / H) * H; K.mz = (.03, .40)
e('head', (.205, .055, -.055), (.024, .056, .042), .016, rot(0, -22, -8)); b.cut('head', h(.226, .052, -.040), V(.013, .036, .024) * H, .010 * H, rot(0, -22, -8))
# eyes: real round eyeballs behind sculpted lids, so the lids draw the outline. Amber, large pupil, dark white of the eye, light that comes from inside
K.dec.append(dict(o=h(*(EY + V(0, 0, ER))), d=V(0, 0, 1), z=.030 * H))
def eyeballs(iris, one, S=384):
    from PIL import Image; VV, NN, UU, FF, cols, ems, n = [], [], [], [], [], [], 0; na, nr, TM = 48, 14, np.radians(74)
    for k, m in enumerate((1, -1)):
        g = unit(V(.05 * m + .06, -.015, 1.)); u = unit(np.cross(V(0, 1, 0), g)); v = np.cross(g, u); th = np.linspace(0, 1, nr) ** .9 * TM; P, T_ = [], []
        for t in th:
            for a in np.arange(na) / na * 2 * np.pi: d = g * np.cos(t) + (u * np.cos(a) + v * np.sin(a)) * np.sin(t); P.append(d); T_.append((.5 + .49 * t / TM * np.cos(a), .5 - .49 * t / TM * np.sin(a)))
        P = np.array(P); C = h(*(EY * V(m, 1, 1))); f = []
        for i in range(nr - 1):
            for j in range(na): q = (j + 1) % na; f += [[i * na + j, (i + 1) * na + j, i * na + q], [i * na + q, (i + 1) * na + j, (i + 1) * na + q]]
        f = np.array(f); w = f[na * 4]; f = f if np.cross(P[w[1]] - P[w[0]], P[w[2]] - P[w[0]]) @ P[w[0]] > 0 else f[:, ::-1]
        VV.append(C + P * (ER * H + .0022)); NN.append(P); UU.append(np.array(T_) * V(1, .5) + V(0, .5 * k)); FF.append(f + n); n += len(P)
        y, x = np.mgrid[0:S, 0:S] / (S - 1); x, y = (x - .5) / .49, (.5 - y) / .49; ro = np.hypot(x, y) * 74.; an = np.arctan2(y, x); fib = noise3(np.c_[(np.cos(an) * 9).ravel(), (np.sin(an) * 9).ravel(), (ro * .05).ravel()], 1., 3).reshape(S, S)
        R_, PU = 28.5, 12.5; ir = smooth(R_ + 1.2, R_ - 1.2, ro); pu = smooth(PU + 1.0, PU - 1.0, ro); u_ = np.clip((ro - PU) / (R_ - PU), 0, 1)
        A_ = mix(hexc('#f7a526'), hexc('#a84606'), smooth(.10, .95, u_)) * (.72 + .56 * fib)[..., None]; A_ = A_ * (1 - .72 * smooth(.74, 1., u_))[..., None]; up = smooth(-.02, .36, y); c_ = mix(np.broadcast_to(hexc('#2a1d22'), A_.shape), A_, ir); c_ = mix(c_, np.broadcast_to(hexc('#070409'), c_.shape), pu)
        em = A_ * ((ir * (1 - pu)) * (.50 - .40 * up) * (1 - .55 * smooth(.45, 1., u_)))[..., None]; c_ = c_ * (1 - .62 * up)[..., None]; hx, hy = -.13, .100
        sp = smooth(1.15, .80, np.hypot((x - hx) / .050, (y - hy) / .044)) + .10 * smooth(1.2, .5, np.hypot((x - .15) / .07, (y + .17) / .045)); c_ = mix(c_, np.ones_like(c_), sp); em = mix(em, np.ones_like(em) * .8, sp); cols.append(c_); ems.append(em)
    im = lambda q: Image.fromarray((srgb(np.concatenate(q)).clip(0, 1) * 255 + .5).astype(np.uint8)); a = im(cols).convert('RGBA'); return dict(name='eye', v=np.vstack(VV), n=np.vstack(NN), uv=np.vstack(UU), f=np.vstack(FF), w=one(n, 'head'), color=a, emit=im(ems), rough=.22)
K._eyes = eyeballs; K.freeze(); K.hit = lambda o, d, far=.7: _ray(K.base, np.asarray(o, float), np.asarray(unit(d), float), float(far))
# ------------------------------------------------------------ the ring: nine drums, biggest over the head, the last pair rooted in the back
B('ring', 'chest', V(0, 1.75, -.45)); DC = []; q4, n4 = K.hit(V(.20, 1.10, -.20), V(.25, .10, -1)); UP = V(0, 1, 0)
for p, ax, r in ((V(0, 2.50, -.40), V(0, -.05, 1), .245), (V(.575, 2.28, -.43), V(.22, .02, 1), .200), (V(.895, 1.84, -.45), V(.36, -.02, 1), .160), (V(.80, 1.37, -.50), V(.75, -.05, .9), .124), (q4 + n4 * .085, n4, .105)): DC.append((p, unit(ax), r))
def lathe(p, ax, prof, pal, bone, mirror, seg=30):
    R = align(ax); a = np.arange(seg) / seg * 6.2832; v = np.array([p + R @ V(q[1] * np.cos(t), q[0], q[1] * np.sin(t)) for q in prof for t in a]); n = len(prof); f = []
    for i in range(n - 1):
        for j in range(seg): k = (j + 1) % seg; f += [[i * seg + j, (i + 1) * seg + j, i * seg + k], [i * seg + k, (i + 1) * seg + j, (i + 1) * seg + k]]
    K.parts.append(((v, np.array(f), np.c_[np.full(len(v), 2 * K.T(pal) + .5), np.zeros(len(v))]), 8, bone, mirror))
PR = [(-.60, .001), (-.60, .76), (-.66, .83), (-.68, .91), (-.60, .955), (-.50, .92), (-.28, 1.00), (0, 1.05), (.28, 1.00), (.50, .92), (.60, .955), (.68, .91), (.66, .83), (.60, .76), (.60, .001)]
for i, (p, ax, r) in enumerate(DC): lathe(p, ax, [(q * r, w * r) for q, w in PR], 'drum', 'ring', i > 0)
def drumpaint(P):
    """Heads of dark hide, worn darker in the middle, with a three-armed thunder swirl; horn hoops; barrel laced with braided silver hair that zigzags like lightning."""
    X = np.c_[np.abs(P[:, 0]), P[:, 1:]]; i = np.argmin([np.linalg.norm(X - d[0], axis=1) / d[2] for d in DC], 0); X[i == 0] = P[i == 0]; c, g, hm = np.zeros((len(P), 3)), np.zeros((len(P), 3)), np.zeros(len(P)); gold = hexc('#ffbe1c')
    for j, (p, ax, r) in enumerate(DC):
        z = i == j; Q = (X[z] - p) @ align(ax) / r; u, ro, an = Q[:, 1], np.hypot(Q[:, 0], Q[:, 2]), np.arctan2(Q[:, 2], Q[:, 0]); hd = (np.abs(u) > .56) & (ro < .81); nz = noise3(X[z], 40., 3) - .5
        C = mix(hexc('#171b48'), hexc('#34409a'), smooth(.6, .0, np.abs(u))) * (1 + .5 * nz)[:, None]; zz = np.abs(((an * 8 / 6.2832) % 1) - .5) * 4 - 1; L_ = smooth(.115, .065, np.abs(u - zz * .44) * .55); tw = .5 + .5 * np.sin((an * 8 + u * 9) * 5); C = mix(C, mix(hexc('#8f9dd2'), hexc('#e6ecff'), tw), L_); hh = .005 * L_ * (.7 + .3 * tw)
        hoop = (np.abs(u) > .485) & ~hd; C = np.where(hoop[:, None], mix(hexc('#4c5482'), hexc('#a9b2d8'), smooth(.5, .68, np.abs(u))) * (1 + .35 * nz)[:, None] * (1 - .55 * smooth(.30, .42, np.abs((an * 22 / 6.2832) % 1 - .5)))[:, None], C); hh[hoop] = 0
        t = (an * np.sign(u) * 3 / 6.2832 - ro * 1.25) % 1; w_ = .52 * smooth(.70, .18, ro) + .08; sw = smooth(w_ / 2 + .06, w_ / 2 - .06, np.abs(t - .5)) * smooth(.66, .58, ro); sw = np.maximum(sw, smooth(.20, .15, ro))
        D = mix(hexc('#5a5c8c'), hexc('#3a3b66'), smooth(.15, .60, ro)); D = mix(D, hexc('#1c1d3c'), smooth(.66, .80, ro)) * (1 + .5 * nz)[:, None]; D = mix(D, mix(hexc('#ffe884'), gold, smooth(.0, .5, ro)), sw); G = np.where(hd[:, None], gold * (sw * .42)[:, None], 0.)
        c[z], g[z], hm[z] = np.where(hd[:, None], D, C), G, np.where(hd, .0015 * nz, hh)
    return c, hm, np.full(len(P), .6), g
def strands(p, t, x, P, N, wob):
    """Fur: fine hairs that run along every lock and meet in its tip."""
    c, hm, ro, em = _pal(p, t, x, P, N, wob); a = x * 21 + (noise3(P, 6., 2) - .5) * 4; f = .5 + .5 * np.sin(a); g = .5 + .5 * np.sin(a * 2.3 + 1.); k = (.62 * f + .38 * g) * smooth(1.02, .85, t); return c * (1.10 - .26 * k)[:, None], hm - .0009 * k, np.full(len(t), .72), em
_pal = K._pal; K._pal = lambda p, t, x, P, N, wob=0.: drumpaint(P) if p is K.pals['drum'] else strands(p, t, x, P, N, wob) if any(p is q for q in FURS) else _pal(p, t, x, P, N, wob)
def bare(P, N):
    q = K.hp(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = np.c_[np.abs(q[:, 0]), q[:, 1:]]
    w_ = noise3(P * V(1, .35, 1), 34., 2) - .5; face = smooth(1.05, .95, np.linalg.norm((q - V(0, -.075, .215)) / V(.160, .205, .175), axis=1) + .16 * w_) * smooth(.140, .118, q[:, 1] + .35 * np.clip(q[:, 0] - .05, 0, 1) + .030 * w_) * smooth(-.262, -.240, q[:, 1]); ch = smooth(1.05, .95, np.linalg.norm((A - V(0, 1.27, .34)) / V(.36, .25, .26), axis=1)); hand = smooth(.02, -.02, (A - W_) @ -HD) * (A[:, 0] > .45) * (A[:, 1] < .5); foot = smooth(.15, .11, A[:, 1])
    return np.maximum.reduce([face, ch, hand, foot])
# ------------------------------------------------------------ the storm front: long hair that streams from the brow over the shoulders to the hips
def hank(p, d, n, L_, w, bn, pal, lift=.07, tip=.05, sag=.10, curl=0., flat=.42):
    """One long, slim, slightly waved strand of shaggy hair, rooted under the skin, ending in a hair-fine point."""
    f = unit(V(*d)); n = unit(n - f * np.dot(n, f)); sd = np.cross(f, n); g = rnd.uniform(.86, 1.14); L_ *= g; k = curl + rnd.uniform(-.9, .9) * (abs(p[0]) > .01)
    for _ in range(5):
        P = [p - n * w * .8 - f * w * .8, p + f * L_ * .28 + n * L_ * lift * .75 + sd * k * L_ * .05, p + f * L_ * .62 + n * L_ * lift * .95 - sd * k * L_ * .04 - V(0, sag * .4 * L_, 0), p + f * L_ + n * L_ * tip + sd * k * L_ * .16 - V(0, sag * L_, 0)]; C = catmull(P, 8)
        if bn[:2] not in ('fa', 'fb', 'ba', 'bb') or bn == 'faR' or (C[:, 0].min() > .085 and (bn == 'baR' or field(TORSO, C[2:]).min() > .035)): break
        L_ *= .66
    else: return
    R = np.interp(np.linspace(0, 1, 8), [0, .2, .42, .62, .82, .94, 1], [.75, 1., 1., .80, .42, .16, .01]) * w * rnd.uniform(.9, 1.12); T = np.gradient(C, axis=0)
    for i in range(7): m = unit(n - unit(T[i]) * np.dot(n, unit(T[i]))); b.slab(bn, C[i], C[i + 1], R[i], R[i + 1], m, flat, .016 if i == 0 else .003, 1, 1)
    K.locks.append((catmull(C, 26), np.interp(np.linspace(0, 1, 26), np.linspace(0, 1, 8), R), sd, K.T(pal)))
part = lambda *q: K.base[np.isin(K.base[:, 1], [b.names[z] for z in q])]; TORSO, ARMS, LEGS = part('hips', 'spine', 'chest', 'neck'), part('faR', 'fbR'), part('baR', 'bbR', 'bcR')
def coatrows(C, ts, a0, a1, step, L_, w, bn, pal, back=False, out=(0, 0, 0), on=None, **k):
    """Staggered rows of hair around a line. step: angle between hairs; pal, L_, bn may be f(t, a) / f(t)."""
    for i, t in enumerate(ts):
        for a in np.arange(a0 + (step / 2 if i % 2 else 0), a1 + .01, step):
            a_ = a + (rnd.uniform(-.16, .16) * step if a > .01 else 0); j = int(np.clip(t + rnd.uniform(-.012, .012), 0, 1) * 59); T = unit(C[min(59, j + 1)] - C[max(0, j - 1)]); u = unit(np.cross(T, V(1, 0, 0))); u = u if u[1] > .05 or (abs(u[1]) <= .05 and u[2] < 0) else -u; q, n = _ray(on, C[j], unit(u * np.cos(a_) + V(np.sin(a_), 0, 0)), .7)
            if abs(np.sin(a_)) < .03: q[0] = 0; n = unit(n * V(0, 1, 1))
            if _field(K.base, *q) < -.025 or (on is TORSO and bare(q[None], n[None])[0] > .2): continue
            v = lambda z: z(t, a) if callable(z) else z; hank(q, (-T if back else T) + V(*out) * V(np.sin(a) if a > .01 else 0, 1, 1), n, v(L_), v(w), bn(t) if callable(bn) else bn, v(pal), **k)
lin = lambda *q: catmull([V(*p) for p in q], 60)
BL = lin((0, .84, -.44), (0, 1.04, -.30), (0, 1.24, -.10), (0, 1.42, .00), (0, 1.56, .12)); bb_ = lambda t: 'hips' if t < .18 else 'spine' if t < .45 else 'chest'
coatrows(BL, on=TORSO, ts=np.linspace(.04, .96, 12), a0=0, a1=1.36, step=.15, L_=lambda t, a: .36 + .04 * np.cos(a * 2), w=.034, bn=bb_, pal=lambda t, a: 'silver' if a < 1.12 - .25 * abs(t - .5) else 'mid', back=True, out=(.25, 0, 0), lift=.07, tip=.06, sag=.12)
coatrows(BL, on=TORSO, ts=(.88, .62, .36), a0=0, a1=1.05, step=.26, L_=lambda t, a: .52 - .06 * a, w=.043, bn=bb_, pal='silver', back=True, out=(.22, 0, 0), lift=.10, tip=.09, sag=.10)
coatrows(BL, on=TORSO, ts=np.linspace(.12, .62, 7), a0=1.46, a1=3.05, step=.17, L_=lambda t, a: .24 - .05 * smooth(1.6, 2.4, a), w=.028, bn=bb_, pal=lambda t, a: 'mid' if a < 1.6 else 'fur' if a < 1.95 else 'dark', back=True, sag=.10, lift=.035, tip=.03)
coatrows(lin((0, 1.50, .04), (0, 1.60, .24)), on=TORSO, ts=(.10, .42, .74), a0=0, a1=1.5, step=.22, L_=.27, w=.031, bn='neck', pal=lambda t, a: 'silver' if a < 1.1 else 'mid', back=True, lift=.07, tip=.06, sag=.12)
# the cloud rolls over the shoulders
for i, x in enumerate((.20, .29, .38, .47, .56)):
    for k, ph in enumerate(np.linspace(-62, 88, 12) + 7 * (i % 2)):
        F = np.radians(ph); q, n = K.hit(V(x, 1.42, .0), V(.12, np.cos(F), np.sin(F))); hank(q, (1., -.30 - .5 * abs(np.sin(F)), -.35 + .25 * np.sin(F)), n, .32, .036, 'chest' if x < .46 else 'faR', 'silver' if ph < 38 else 'mid' if ph < 66 else 'fur', .08, .07, .14)
AL, FL, LL = lin(S_, E_), lin(E_, W_), lin(A_, N_)
coatrows(AL, on=ARMS, ts=np.linspace(.0, .94, 9), a0=-.3, a1=3.7, step=.24, L_=lambda t, a: .32 - .06 * t, w=.032, bn='faR', pal=lambda t, a: 'silver' if t < .10 and a < 2.0 else 'mid' if (t < .22 and a < 2.6) or (t < .42 and a < 1.6) else 'fur' if a < 2.9 else 'dark', lift=.07, tip=.07, sag=.05)
coatrows(LL, on=LEGS, ts=np.linspace(.22, .88, 6), a0=-.2, a1=3.3, step=.28, L_=.22, w=.030, bn='baR', pal=lambda t, a: 'fur' if a < 1.7 else 'dark', lift=.05, tip=.05, sag=.08)
coatrows(lin(N_, F_), on=LEGS, ts=np.linspace(.08, .72, 5), a0=-.3, a1=3.4, step=.36, L_=.16, w=.024, bn='bbR', pal=lambda t, a: 'fur' if a < 1.7 else 'dark', lift=.05, tip=.06, sag=.06)
# head: short hair combed back from the brow over a high crest, longer and silver towards the nape, and a silver ruff that frames the bare face
O_ = K.h(0, .06, -.03)
def tuft(T_, F, L_, w, pal, lift, tip, turn, bk=0.):
    """One short tuft on the skull. T_: 0 forehead, 90 crown, 180 nape; F: angle out to the side. turn: how far it leaves the combed direction."""
    if (T_ < 50 and F > 48) or (T_ < 36 and F > 20): turn *= .3; tip = -.05; lift = .02; L_ *= .75  # the temples lie flat
    if T_ > 95 and F > 64: return
    T_, F = np.radians(T_), np.radians(F); d = V(np.sin(F), np.cos(F) * np.sin(T_), np.cos(F) * np.cos(T_)); q, n = K.hit(O_, d); f = V(0, np.cos(T_), -np.sin(T_)) + V(.35, -.55, -.35) * np.sin(F) ** 2 + V(0, 0, -bk); f = unit(f - n * np.dot(f, n)); f = f * np.cos(turn) + np.cross(n, f) * np.sin(turn)
    if F < .02: q[0] = 0; n = unit(n * V(0, 1, 1)); f = unit(f * V(0, 1, 1))
    if bare(q[None], n[None])[0] > (.45 if T_ < .6 else .25): return
    hank(q, f, n, L_, w, 'head', pal, lift, tip, .06, rnd.uniform(-1.1, 1.1) if F > .02 else 0., .40)
for i, T_ in enumerate(np.arange(9, 178, 7.)):  # many short layers, each a little different, longer and lighter towards the nape
    u = T_ / 178.; st_ = 7.6 + 1.2 * u
    for F in np.arange(0 if i % 2 else st_ / 2, 80, st_):
        z = rnd.uniform(); col = ('cap' if z < .75 - 1.1 * u else 'cap2') if u < .58 else ('cap2' if z < .55 else 'mid') if u < .74 else ('mid' if z < .5 else 'silver'); tuft(T_ + rnd.uniform(-4, 4), F + (rnd.uniform(-3, 3) if F > 1 else 0), lerp(.125, .250, u ** 1.4) * rnd.uniform(.7, 1.35), lerp(.0100, .0190, u) * rnd.uniform(.85, 1.2), col, .05, lerp(.01, .12, u) + rnd.uniform(-.02, .05), rnd.uniform(-.55, .55) * (1 - .4 * u))
# sideburns: from the temple down in front of the ear into a full beard under the jaw, silver at the outer layer
for z, col, L_, w, y0, y1, m in ((.150, 'dark', .080, .0110, .105, -.080, 10), (.120, 'fur', .110, .0130, .110, -.215, 17), (.085, 'fur', .145, .0165, .08, -.235, 14), (.035, 'mid', .20, .024, .03, -.240, 9), (-.030, 'silver', .28, .030, -.01, -.24, 7), (-.085, 'silver', .34, .034, .0, -.24, 6)):
    for k in range(m):
        u = (k + rnd.uniform(-.25, .25) * (0 < k < m - 1)) / (m - 1); y = lerp(y0, y1, u); q, n = K.hit(K.h(.02, y, z + rnd.uniform(-.008, .008)), V(1, 0, -.05))
        if bare(q[None], n[None])[0] < .4: hank(q, (.22, -.10 - .85 * smooth(-.05, .9, u) + rnd.uniform(-.2, .2), -.85 + rnd.uniform(-.2, .2)), n, L_ * rnd.uniform(.85, 1.2), w, 'head', col, .09, .13, .14)
for row, (lo_, L_, w, col) in enumerate(((-.32, .085, .0115, 'dark'), (-.60, .12, .0140, 'fur'), (-.95, .15, .0165, 'fur'), (-1.5, .18, .019, 'mid'))):
    for a in np.radians(np.arange(0 if row % 2 else 4.5, 88, 9)):
        q, n = K.hit(K.h(0, -.215, .085), V(np.sin(a), lo_, np.cos(a)))
        if a < .01: q[0] = 0; n = unit(n * V(0, 1, 1))
        if bare(q[None], n[None])[0] < .4: hank(q, (np.sin(a) * .35, -.75, -.55 + .2 * np.cos(a)), n, L_ * rnd.uniform(.7, 1.3), w, 'jaw', col, .06, .10, .10)
# forearms: long shaggy hair from the wrist up to the elbow, the way ape hair really lies, with bolts growing out from under it
coatrows(FL, on=ARMS, ts=np.linspace(.92, .02, 9), a0=-.3, a1=3.7, step=.27, L_=lambda t, a: .32 - .10 * t, w=.029, bn='fbR', pal=lambda t, a: 'fur' if a < 2.2 else 'dark', back=True, lift=.10, tip=.16, sag=.12)
for a, ts, L0 in ((1.50, (.84, .65, .46, .27, .08), .22), (.78, (.74, .54, .34, .14), .18), (2.22, (.74, .54, .34, .14), .18)):
    for i, t in enumerate(ts): q, T_, n = K.aim(FL, t, a); L_ = L0 * (1 + .26 * i); K.leaf(q + n * .006 + T_ * .03, -T_ + n * .42, n, L_, .026 + .055 * L_, 'bolt', 'fbR', 'bolt', .04, thick=.013, fold=.42, zig=.55)
# cloud streams from drum to drum, parted under the big one like hair, and pours into the silver of his back; lightning runs along it
for i, (p, ax, r) in enumerate(DC):
    R = align(ax); fl = (DC[i + 1][0] - p) if i < 4 else V(.02, -.34, -.02); D = np.linalg.norm(fl); fl = fl / D
    for ring_, z0 in enumerate((.05, -.18, -.40)):
        for k in range(16):
            a = (k + .5 * (ring_ % 2)) / 16 * 6.2832; d = R @ V(np.cos(a), 0, np.sin(a)); g = d @ fl
            if g < -.45 or (i == 0 and d[0] < -.01): continue
            hank(p + ax * r * z0 + d * r * .93, fl + d * .10, d, (D * (.78 + .20 * g) - .30 * r if i < 4 else .34) * rnd.uniform(.88, 1.08), .022 + r * .10, 'ring', 'silver' if (k + ring_) % 3 else 'mid', .10, .0, -.02, .5)
def arc(P, r, pal, bone):
    P = np.array(P); n = len(P); T = unit3(np.gradient(P, axis=0)); X = unit3(np.cross(T, V(.1, .05, 1.))); Y = np.cross(X, T); rr = r * np.interp(np.linspace(0, 1, n), [0, .22, .78, 1], [.12, 1., 1., .12]); a = np.arange(6) / 6 * 6.2832; v = (P[:, None] + (X[:, None] * np.cos(a)[None, :, None] + Y[:, None] * np.sin(a)[None, :, None]) * rr[:, None, None]).reshape(-1, 3); f = []
    for i in range(n - 1):
        for j in range(6): k = (j + 1) % 6; f += [[i * 6 + j, i * 6 + k, (i + 1) * 6 + j], [i * 6 + k, (i + 1) * 6 + k, (i + 1) * 6 + j]]
    f = np.array(f); t0 = v[f[0]]; f = f if np.dot(np.cross(t0[1] - t0[0], t0[2] - t0[0]), t0.mean(0) - P[0]) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(np.linspace(0, 1, n), 6) + 2 * K.T(pal), np.zeros(n * 6)]), 8, bone, True))
for (p, _, r0), (q, _, r1) in zip(DC[:-1], DC[1:]):
    d = unit(q - p); a, c_ = p + d * r0 * .9, q - d * r1 * .9; s_ = unit(np.cross(d, V(0, 0, 1)))
    X_ = [lerp(a, c_, u) + s_ * w_ + V(0, 0, .10) for u, w_ in ((-.06, .0), (.20, .036), (.36, -.040), (.64, .040), (.80, -.036), (1.06, .0))]; arc(X_, .0170, 'arc', 'ring')
    for i_, sg in ((2, -1), (3, 1)): arc([X_[i_], X_[i_] + s_ * sg * .052 + d * sg * -.020, X_[i_] + s_ * sg * .078 + d * sg * .030], .0080, 'arc', 'ring')
# ------------------------------------------------------------ the scar lightning leaves on skin
SP, SW = [], []
def trace(pts, w0, w1, n=60):
    C = np.array(pts); t = np.linspace(0, len(C) - 1, n); i = np.minimum(t.astype(int), len(C) - 2); C = C[i] + (C[i + 1] - C[i]) * (t - i)[:, None]; SP.append(C); SW.append(np.linspace(w0, w1, n)); return C
def grow(p, d, L_, w, g, sgn=1):
    """One zigzag branch on the chest, seen from the front, with smaller branches off it."""
    d = d / np.linalg.norm(d); s_ = V(-d[1], d[0]); m = 5; q = [p + d * L_ * i / m + s_ * L_ * (.075 * (-1) ** i + rnd.uniform(-.03, .03)) * (0 < i < m) for i in range(m + 1)]; Q = [K.hit(V(max(x, 0), y, -.02), V(0, 0, 1))[0] for t in np.linspace(0, m, 26) for x, y in [q[min(int(t), m - 1)] + (q[min(int(t), m - 1) + 1] - q[min(int(t), m - 1)]) * (t - min(int(t), m - 1))]]; trace(Q, w, max(w * .32, .0030), 80)
    if g:
        for k, i in enumerate((1, 2, 3, 4) if g > 1 else (2, 3)): a = (.70 - .06 * i) * (1 if (k + (sgn > 0)) % 2 else -1); c_, s2 = np.cos(a), np.sin(a); grow(q[i], V(d[0] * c_ - d[1] * s2, d[0] * s2 + d[1] * c_), L_ * (.52 - .06 * i), w * .55, g - 1, -sgn)
for d, L_, w in ((V(1, .40), .36, .014), (V(1, -.30), .34, .014), (V(.42, -1), .30, .013)): grow(V(.0, 1.36), d, L_, w, 2)
trace([K.hit(V(0, y, -.02), V(0, 0, 1))[0] for y in (1.375, 1.34, 1.30)], .020, .012, 40)
# power runs from the drums over the back and the shoulders down both arms into the fists. Drawn flat (along the arm, round the arm) and laid on whatever hair is there
def net(paths, w, side=.5, gens=1):
    """A lightning net in 2D: zigzag main lines with short forked side branches. Returns a tree of points and their widths."""
    X, W = [], []
    def seg(a, c_, w0, w1): n = max(2, int(np.linalg.norm(c_ - a) / .003)); t = np.linspace(0, 1, n)[:, None]; X.append(a + (c_ - a) * t); W.append(lerp(w0, w1, t[:, 0]))
    for pts, w0, w1, br in paths:
        pts = [V(*q) for q in pts]; n = len(pts) - 1
        for i in range(n):
            a, c_ = pts[i], pts[i + 1]; u, v = lerp(w0, w1, i / n), lerp(w0, w1, (i + 1) / n); seg(a, c_, u, v)
            if br and 0 < i and abs(pts[i][0] - ELBOW) > .09: d = unit(a - pts[i - 1]); e_ = a + d * br * rnd.uniform(.75, 1.2); m_ = lerp(a, e_, .5) + V(-d[1], d[0]) * br * .10 * (-1) ** i; seg(a, m_, u * .55, u * .38); seg(m_, e_, u * .38, .0028); f_ = m_ + unit(d + V(-d[1], d[0]) * .9 * (-1) ** (i + 1)) * br * .42; seg(m_, f_, u * .34, .0026)
    X, W = np.vstack(X), np.concatenate(W); return cKDTree(X), W
AXS = [S_, E_, W_, W_ + HD * .30]; ELBOW = float(np.linalg.norm(E_ - S_)); AS = np.r_[0, np.cumsum([np.linalg.norm(q - p) for p, q in zip(AXS[:-1], AXS[1:])])]; m = 19; ss = np.linspace(-.02, AS[2] + .015, m)
ARM = net([([(q + rnd.uniform(-.012, .012), .10 * np.cos(q * 2.2) - .055 + rnd.uniform(.014, .036) * (-1) ** i) for i, q in enumerate(ss)], .0100, .0076, .070)], 0)
BACK = net([([(.24, 1.13), (.31, 1.20), (.27, 1.27), (.37, 1.33), (.35, 1.40), (.45, 1.44), (.47, 1.50), (.55, 1.49), (.60, 1.44), (.66, 1.42)], .0095, .0090, .065), ([(.31, 1.20), (.20, 1.29), (.22, 1.37), (.12, 1.44)], .008, .004, .05)], 0)
def armcoord(A):
    """Along the arm (metres from the shoulder) and round it (metres, 0 = front, + = outside)."""
    best = np.full(len(A), 9.); o = np.zeros((len(A), 2))
    for i, (p, q) in enumerate(zip(AXS[:-1], AXS[1:])):
        d = unit(q - p); L_ = np.linalg.norm(q - p); t = (A - p) @ d; tc = np.clip(t, 0, L_); D = np.linalg.norm(A - p - tc[:, None] * d, axis=1); e1 = unit(V(1, 0, 0) - d * d[0]); e2 = unit(V(0, 0, 1) - d * d[2]); R_ = A - p; z = D < best; best = np.where(z, D, best); o[z] = np.c_[AS[i] + (t if i == 0 else tc)[z], np.arctan2(R_[z] @ e1, R_[z] @ e2) * .15]
    return o, best
hq = lambda x, u: K.hit(W_ + V(x, 0, 0) + HD * u, V(.0, .1, 1.), .3)[0]
for x in (-.090, -.031, .031, .088): trace([hq(0, -.05), hq(x * .30 - .006, .015), hq(x * .55 + .010, .060), hq(x * .95 - .004, .100), hq(x, .135), hq(x, .195)], .0080, .0052, 90)
CREASE = cKDTree(np.vstack([catmull([hq(x * k, u) for u, k in ((.105, .95), (.150, 1.), (.200, 1.03), (.250, 1.03), (.285, 1.))], 60) for x in (-.0605, .0, .0600)]))
SP, SW = np.vstack(SP), np.concatenate(SW); ST = cKDTree(SP); CORE, GOLD, LAMP = hexc('#fff0a0'), hexc('#ffa414'), hexc('#ffc458')
def power(P, N):
    """0..1 how close to the middle of a lightning line, and the soft light it throws on hair and skin beside it."""
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d, j = ST.query(A, workers=-1); r_ = d / SW[j]; gl = np.exp(-(d / .032) ** 2)
    (o, D) = armcoord(A); z = (D < .34) & (A[:, 0] > .40) & (P[:, 1] > .25); d2, j2 = ARM[0].query(o, workers=-1); q = np.where(z, d2 / ARM[1][j2], 99.); r_ = np.minimum(r_, q); gl = np.maximum(gl, np.where(z, np.exp(-(d2 / .036) ** 2), 0))
    z = (N[:, 2] < .55) & (A[:, 2] < .06) & (A[:, 1] > 1.0) & (A[:, 1] < 1.62) & (A[:, 0] < .72) & (A[:, 2] > -.80); d3, j3 = BACK[0].query(A[:, :2], workers=-1); q = np.where(z, d3 / BACK[1][j3], 99.); r_ = np.minimum(r_, q); gl = np.maximum(gl, np.where(z, np.exp(-(d3 / .040) ** 2), 0)); return r_, gl
# ------------------------------------------------------------ skin
skin0 = K._skin
def skin(P, N):
    o = K.coatf; m = bare(P, N); o.update(tex='fur', size=.045, tone=.26, gap=.45, relief=1.0); a = skin0(P, N); o.update(tex='hide', size=.030, tone=.12, gap=.13, relief=.34); d = skin0(P, N); c, hm, ro, em = [x + (y - x) * (m[:, None] if x.ndim > 1 else m) for x, y in zip(a, d)]
    cr = np.exp(-(CREASE.query(np.c_[np.abs(P[:, 0]), P[:, 1:]], workers=-1)[0] / .0085) ** 2); c = c * (1 - .62 * cr)[:, None]; hm = hm - .004 * cr
    c, hm, ro, em = face(P, N, c, hm, ro, em); r_, gl = power(P, N); ln = smooth(1.15, .85, r_); col = mix(GOLD, CORE, smooth(1.0, .45, r_)); em = em + LAMP * (gl * .075)[:, None]; return mix(c, col, ln), hm * (1 - ln), ro, em * (1 - ln)[:, None] + col * (ln * .62)[:, None]
K._skin = skin
WP, WD = [], []
def wr(pts, w, dep): Q = catmull([V(*q, 0) for q in pts], 70)[:, :2]; t = np.sin(np.pi * np.linspace(0, 1, 70)) ** .6; WP.append(np.c_[Q, w * (.35 + .65 * t), dep * t])
for k in range(3): o_ = .0085 * k; wr([(.030 - o_ * .2, -.012 - o_ * .7), (.052, -.0245 - o_), (.076, -.0225 - o_ * 1.05), (.103 + o_ * .3, -.004 - o_)], .0022, .95 - .22 * k)  # bags under the eyes
for k in range(3): y = .012 + .0135 * k; wr([(-.001, y - .0035), (.012, y), (.026, y + .0045)], .0021, .85)  # across the bridge of the nose
for k in range(4): a = -.42 + .30 * k; wr([(.106, .012 + .006 * k), (.120, .012 + .006 * k + .016 * a), (.136, .010 + .006 * k + .040 * a)], .0019, .75)  # corners of the eyes
for k, y in enumerate((.083, .098, .112)): wr([(.0, y - .003), (.034, y + .002), (.070, y + .007), (.110, y - .002)], .0018, .55)  # brow ridge
wr([(.052, .066), (.030, .072), (.018, .096)], .0026, .7); wr([(.090, -.048), (.104, -.078), (.118, -.118), (.128, -.160)], .0034, .95); wr([(.108, -.052), (.122, -.080), (.136, -.112)], .0024, .65); wr([(.128, -.166), (.137, -.186), (.134, -.210)], .0026, .7)  # frown, cheeks, corners of the mouth
wr([(.080, -.100), (.052, -.112), (.020, -.108), (.0, -.104)], .0024, .6); wr([(.0, -.112), (.0, -.140), (.0, -.162)], .0030, .55)  # under the nose, the middle of the lip
WP = np.vstack(WP); WT = cKDTree(WP[:, :2])
BM = [[(.062, .062), (.071, .076), (.063, .088), (.079, .101), (.071, .114), (.086, .134)], [(.079, .101), (.089, .100)], [(.063, .088), (.051, .094), (.049, .103)]]; BP = np.vstack([np.c_[np.linspace(V(*a), V(*b_), 24), np.full(24, w)] for l, w in zip(BM, (.0021, .0013, .0011)) for a, b_ in zip(l[:-1], l[1:])]); BT_ = cKDTree(BP[:, :2])
def face(P, N, c, hm, ro, em):
    """Leather of the face: folds and pores with real depth, the soft M of the closed lips, and his own mark: a thin crack of lightning over one brow."""
    q = K.hp(P); f = (q[:, 2] > .02) * (np.linalg.norm(q - V(0, -.05, .12), axis=1) < .36) * bare(P, N) * smooth(-.15, .25, N[:, 2] + np.abs(N[:, 0]) * .6); i = f > .01
    if not i.any(): return c, hm, ro, em
    Q, g = q[i], f[i]; X = np.c_[np.abs(Q[:, 0]), Q[:, 1]]; J = (noise3(P[i], 26., 2) - .5); d, j = WT.query(X + np.c_[J, J[::-1] * 0 + J] * .004, workers=-1); fo = np.exp(-(d / WP[j, 2]) ** 2) * WP[j, 3] * g; wide = np.exp(-(d / (WP[j, 2] * 3.2)) ** 2) * WP[j, 3] * g
    nose = smooth(1.15, .9, np.hypot(X[:, 0] / .088, (X[:, 1] + .058) / .050)) * (Q[:, 2] > .2); po = noise3(P[i], 150., 2) - .5; cr = np.abs(noise3(P[i] * V(1, 1.25, 1), 58., 3) - .5) * 2; cr = smooth(.13, .0, cr) * (.45 + .55 * nose)
    dy = Q[:, 1] - MY(X[:, 0]); mw = smooth(.142, .120, X[:, 0]) * (Q[:, 2] > .05); li = np.exp(-(dy / (.0026 + .0012 * smooth(.0, .1, X[:, 0]))) ** 2) * mw * g; lp = np.exp(-(dy / .021) ** 2) * mw * g; ve = smooth(.30, .0, np.abs(noise3(np.c_[X[:, 0] * 95, dy * 9, np.zeros(len(X))], 1., 2) - .5) * 2) * lp * smooth(.004, .010, np.abs(dy))
    k = (1 - .50 * fo) * (1 - .16 * wide) * (1 - .22 * cr * g) * (1 + .16 * po * g) * (1 - .30 * ve) * (1 - .62 * li); c[i] = c[i] * k[:, None]; hm[i] = hm[i] - .0030 * fo - .0011 * wide - .0009 * cr * g + .0006 * po * g - .0011 * ve - .0035 * li; ro[i] = lerp(ro[i], .50 - .10 * nose, g * .8)
    d, j = BT_.query(Q[:, :2], workers=-1); b_ = BP[j, 2]; on = g * (Q[:, 1] > .05); l = smooth(1.2, .8, d / b_) * on; hal = np.exp(-(d / .0075) ** 2) * on; em[i] = em[i] + LAMP * (hal * .06)[:, None]; em[i] = mix(em[i], mix(GOLD, CORE, smooth(1., .3, d / b_)) * .75, l); c[i] = mix(c[i], GOLD, l); return c, hm, ro, em
HIDE = '#665f7c'
def fold(col, pts, w):
    """A soft crease: a line with a blurred edge, so it reads as a fold in skin and not as a drawn stroke."""
    T_ = cKDTree(catmull([V(*q) for q in pts], 200)); return lambda A, N, q, P: ((lambda d, j: np.exp(-(d / (w * (.35 + .65 * np.sin(np.pi * j / 199.)))) ** 2) * .85)(*T_.query(np.c_[np.abs(q[:, 0]), q[:, 1:]], workers=-1)), col, 0.)
LIT, WARM, DEEP, NOSE, FACE = '#6f688a', '#4d4560', '#262138', '#332e46', '#4a4562'
K.coat('#3c4478', '#303762', '#262b4e', 'fur', .050, 1.2, nose=None, mouthc='#2a2234', legs='#232847', under=lambda A, N: smooth(.3, .8, N[:, 2]), marks=[lambda A, N, q, P: (bare(P, N), HIDE, 0.),
    lambda A, N, q, P: (bare(P, N) * (np.linalg.norm(q - V(0, -.05, .12), axis=1) < .36), FACE, 0.),
    K.m_head(LIT, (.050, .118, .245), (.100, .022, .060), .7), K.m_head(LIT, (.115, -.040, .175), (.045, .030, .06), .9), K.m_head(LIT, (.0, -.135, .275), (.095, .026, .05), .9), K.m_head(LIT, (.0, .020, .270), (.014, .050, .03), .9), K.m_head(DEEP, (.066, .022, .215), (.050, .032, .05), .35),
    K.m_head(NOSE, (0, -.048, .275), (.040, .036, .05), .25), K.m_head(NOSE, (.052, -.056, .258), (.042, .046, .05), .22), K.m_head('#0d0a14', (.036, -.0735, .255), (.0195, .0135, .075), .24), K.m_head(NOSE, (.212, .055, -.050), (.03, .06, .05), .5), K.m_head(WARM, (0, -.206, .262), (.100, .016, .06), .6),
    lambda A, N, q, P: (smooth(.35, 1., N[:, 2]) * bare(P, N) * (A[:, 1] < 1.52) * (A[:, 1] > .6) * smooth(.15, .30, A[:, 0] + (A[:, 1] - 1.2)) * .85, '#a29ab6', 0.)])
for bn, p, d, n, r in K.nail: K.ball(p, r, 'nail', bn, True, sq=(.92, 1.15, .36), R=np.stack([np.cross(d, n), d, n], 1))
# ------------------------------------------------------------ pose: solved, so the planted fist stays on the ground and the other lands on the chest
def rm(v): return rot(*[0, 0, np.degrees(v[2])]) @ rot(0, np.degrees(v[1]), 0) @ rot(np.degrees(v[0]), 0, 0)
def eul(R): y = -np.arcsin(np.clip(R[2, 0], -1, 1)); return [float(np.arctan2(R[2, 1], R[2, 2])), float(y), float(np.arctan2(R[1, 0], R[0, 0]))]
class Rig:
    def __init__(s): s.D = {}; s.p = {}; s.par = {n: q for n, q, _ in b.bones}; s.at = {n: a for n, _, a in b.bones}
    def g(s, n):
        if n is None: return np.eye(3), V(0, 0, 0)
        if n not in s.D: R, t = s.g(s.par[n]); q = R @ s.at[n] + t; r = rm(s.p.get(n, [0, 0, 0])); s.D[n] = (r @ R, r @ (t - q) + q)
        return s.D[n]
    def set(s, n, v): s.p[n] = v; s.D = {}
    def at_(s, n, x): R, t = s.g(n); return R @ V(*x) + t
    def turn(s, n, G): s.set(n, eul(G @ s.g(s.par[n])[0].T))
    def ik(s, a, bn, c, rest, par, tgt, pole, rp):
        """Two-bone reach: the middle joint bends towards `pole`. rest: the three joints on the right side, rp: where the rest pose bends to."""
        m = V(1 if c == 'R' else -1, 1, 1); J = [q * m for q in rest]; Q = s.at_(par, J[0]); l1, l2 = np.linalg.norm(J[1] - J[0]), np.linalg.norm(J[2] - J[1]); v = V(*tgt) - Q; L_ = min(np.linalg.norm(v), (l1 + l2) * .995); u = unit(v); x = (l1 * l1 - l2 * l2 + L_ * L_) / 2 / L_; pl = V(*pole); pl = unit(pl - u * np.dot(pl, u)); M = Q + u * x + pl * np.sqrt(max(l1 * l1 - x * x, 0)); s.end = Q + u * L_; s.mid = M
        s.turn(a + c, s.fr(M - Q, pl) @ s.fr(J[1] - J[0], V(*rp) * m).T)
    fr = staticmethod(lambda a, n: (lambda a, n: np.stack([a, n, np.cross(a, n)], 1))(unit(a), unit(n - unit(a) * np.dot(n, unit(a)))))
    def arm(s, c, wr, pole, dors):
        m = V(1 if c == 'R' else -1, 1, 1); wr = V(*wr)
        for _ in range(6): s.ik('fa', 'fb', c, (S_, E_, W_), 'chest', wr, pole, (1, 0, -.35)); s.turn('fb' + c, s.fr(s.end - s.mid, V(*dors)) @ s.fr((W_ - E_) * m, V(0, .1, 1.)).T); low = min(s.at_('fb' + c, q * m)[1] - r for q, r in K.fpt); wr[1] -= low + .004
    def leg(s, c, an, pole, yaw):
        m = V(1 if c == 'R' else -1, 1, 1); s.ik('ba', 'bb', c, (A_, N_, F_), 'hips', an, pole, (.4, 0, 1)); s.turn('bb' + c, s.fr(s.end - s.mid, V(0, 0, 1.)) @ s.fr((F_ - N_) * m, V(0, 0, 1.)).T); s.turn('bc' + c, rot(0, yaw))
G = Rig()  # knuckle walk: right fist forward and loaded, left foot stepping up behind it, head up and turned to you
for n, v in dict(hips=[.02, -.08, .02], spine=[.04, .04, .0], chest=[.05, .08, -.05], neck=[.10, .10, 0], head=[-.14, .24, .06], jaw=[0, 0, 0]).items(): G.set(n, v)
G.arm('R', (.64, .300, .60), (1, 0, -.8), (.15, .1, 1.)); G.arm('L', (-.70, .300, .12), (-1, 0, -.6), (-.15, .15, 1.)); G.leg('R', (.40, .130, -.62), (.55, 0, 1.), 0); G.leg('L', (-.37, .130, -.18), (-.55, 0, 1.), 0)
K.pose = {n: list(map(float, v)) for n, v in G.p.items()}
K.save(tris=98000)
