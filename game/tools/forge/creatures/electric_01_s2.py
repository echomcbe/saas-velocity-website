"""ELECTRIC 1, stage 2. THRUMBACK, the drummer with only two drums.
Power: one arm. The bolts have grown down it as far as the fist, the other arm is still only fluff. It beats its chest and waits for the thunder, which comes late.
ONE IDEA: half grown thunder. Arms far too long, legs far too short, and very proud of the first silver stripe down its back.
CLEAR MARK of the family: the storm eye, now on two drums. One floats much too low, the other much too high and rains on its shoulder.
SHAPE MOTIF: round cloud above, a long hard bolt below. COLOUR: indigo and violet, one silver stripe, amber hearts."""
import os; os.environ['STAGE'] = '2'
import sys, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from forge import _field, _prim, field; from numba import njit, prange
from fairykit import borrow
from eyes import alive
G_ = globals(); GP, CH = 'electric_01', 'electric_01_s1'
GLOW = '#6a78d8'
borrow(G_, GP, '_ray', 'owner', 'cells', 'billow', 'CLOUD'); _ray = njit(fastmath=True)(_ray); owner = njit(parallel=True, fastmath=True)(owner); cells = njit(parallel=True, fastmath=True)(cells)
K = Beast('electric_01_s2'); b = K.b; B = b.bone; rnd = np.random.default_rng(11); BUN = np.random.default_rng(15); WG = np.random.default_rng(9); UP = V(0, 1, 0); K.shade = (.75, .67, .91); TM_ = 1.
K.pal('core', ['#fff6d8', '#ffffff', '#ffffff'], glow=1.); K.pal('halo', ['#f0e4ff', '#a97cff', '#6a3cf0'], glow=.95); K.pal('rain', ['#8fa4e8', '#dfe9ff', '#9fb4f0'], glow=.34, rough=.25); K.pal('puff', ['#ffffff']); K.pal('skinD', ['#ffffff']); K.pal('band', ['#ffffff']); K.pal('fang', ['#d9d0ff', '#fffbe6'], glow=.12, rough=.3)
# ------------------------------------------------------------ bones: long arms, short legs
K.S, K.L, K.H = 1., .3, 1.16; H = K.H; K.hc = V(0, 1.270, .275); h = K.h; NK = V(0, 1.09, .09); K.nk = [NK, K.hc]; K.nb = NK
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .60, -.27]); B('spine', 'hips', [0, .74, -.16]); B('chest', 'spine', [0, .89, -.05]); B('neck', 'chest', NK); B('head', 'neck', K.hc + V(0, -.11, -.12)); B('jaw', 'head', K.hc + V(0, -.13, .03)); B('tail0', 'hips', [0, .68, -.47])
S_, E_, W_ = V(.350, 1.03, .02), V(.545, .640, .00), V(.490, .245, .150); A_, N_, F_ = V(.155, .56, -.25), V(.280, .330, -.11), V(.255, .090, -.24)
K.pair('fa', 'chest', S_); K.pair('fb', 'fa', E_); K.pair('ba', 'hips', A_); K.pair('bb', 'ba', N_); K.pair('bc', 'bb', F_); GR = {}; mark = lambda n, i0: GR.setdefault(n, []).extend(range(i0, len(b.p)))
borrow(G_, GP, 'bunch', 'fist')
# ------------------------------------------------------------ body: a chest it is very proud of, a narrow waist
i0 = len(b.p); b.ell('chest', [0, .925, .000], [.330, .250, .250], .12, rot(14)); b.ell('spine', [0, .740, -.130], [.250, .210, .215], .12); b.ell('hips', [0, .590, -.270], [.225, .175, .200], .11); b.cap('neck', [0, 1.04, .05], K.hc + V(0, -.05, -.09), .200, .165, .10)
b.ell('chest', [.31, 1.075, -.01], [.170, .165, .170], .09); b.ell('faR', S_ + V(.03, .01, 0), [.150, .160, .150], .09); b.cap('faR', S_, E_, .118, .098, .06)
b.ell('baR', A_ + V(.03, -.01, .02), [.150, .155, .160], .09); b.cap('baR', A_, N_, .125, .108, .06); b.cap('bbR', N_, F_, .102, .086, .05); b.ell('tail0', [0, .700, -.500], [.092, .085, .090], .05)
FT = V(F_[0], 0, F_[2])
for x, y, z, r in ((0, .062, .02, .100), (.050, .048, .120, .074), (-.075, .042, .080, .068), (.115, .040, .030, .070), (.0, .042, -.105, .070), (.075, .030, .185, .046), (-.050, .030, .180, .044), (.175, .026, .090, .038)): b.ell('bcR', FT + V(x, y, z), V(1.25, .60, 1.25) * r, .030)
for bn_, c_, r_, d_, n_ in (('chest', (.31, 1.075, -.01), .180, (.75, .60, .30), 8), ('chest', (0, .925, 0), .330, (.55, .10, .85), 6), ('faR', S_ + V(.03, .01, 0), .160, (.95, -.1, .2), 8), ('faR', lerp(S_, E_, .60), .114, (.85, .0, -.55), 6), ('spine', (0, .74, -.13), .245, (.90, .05, .15), 7), ('hips', (0, .59, -.27), .215, (.80, .10, -.55), 7), ('baR', A_ + V(.03, 0, .02), .165, (.85, .05, .45), 7), ('bbR', lerp(N_, F_, .3), .108, (.9, 0, .2), 5), ('tail0', (0, .70, -.50), .092, (.3, .4, -.9), 5)): bunch(bn_, c_, r_, d_, n_)
mark('cloud', i0); i0 = len(b.p)  # the first silver stripe: from the crown over the back down to the tail
for bn_, y, z, r in (('neck', 1.215, -.055, .125), ('chest', 1.120, -.175, .150), ('chest', .985, -.255, .140), ('spine', .845, -.325, .130), ('hips', .715, -.395, .115), ('tail0', .755, -.505, .070)): b.ell(bn_, V(0, y, z), V(.82, 1., 1.) * r, .045); bunch(bn_, V(0, y, z), r, (.20, .65, -.70), 5)
mark('silver', i0); i0 = len(b.p); K.kn, K.nail, K.fpt = [], [], []
b.cap('fbR', E_, W_, .104, .088, .05); b.ell('fbR', lerp(E_, W_, .36) + V(.010, 0, .008), [.130, .175, .130], .05, align(W_ - E_)); fist('fbR', W_, unit(V(-.02, -1, .10)), V(.10, .1, 1.), .92); mark('arm', i0)
od_ = sorted(range(len(b.p)), key=lambda i: -b.p[i][-2]); inv_ = {o: n for n, o in enumerate(od_)}; b.p[:] = [b.p[i] for i in od_]; GR = {n: [inv_[i] for i in v] for n, v in GR.items()}
# ------------------------------------------------------------ head: the grown one's face is on its way, the first ledge over the eyes, the muzzle still short, the chin held high
c, e = K._c, K._e; K.nz = .27; K.nos = []; i0 = len(b.p)
e('head', (0, .056, -.035), (.200, .192, .205), .06); e('head', (.106, -.052, .062), (.094, .108, .110), .07); e('head', (0, -.074, .190), (.108, .072, .138), .055); e('head', (.054, -.090, .232), (.058, .048, .080), .042); e('jaw', (0, -.158, .150), (.104, .050, .130), .045)
c('head', (.0, .086, .190), (.080, .104, .186), .030, .033, .030); c('head', (.080, .104, .186), (.158, .076, .134), .033, .024, .028); c('head', (0, .052, .185), (0, -.022, .290), .026, .034, .040)
EY, ER = V(.0920, .0240, .1330), .0620; D0 = unit(V(.22, .0, .975)); LK = ER / .0585; U0 = unit(np.cross(UP, D0)); V0 = np.cross(D0, U0)
b.cut('head', h(*(EY + D0 * .056)), V(.062, .046, .046) * H, .024 * H, np.stack([U0, V0, D0], 1)); b.ell('head', h(*EY), V(1, 1, 1) * ER * H, .004 * H); borrow(G_, GP, 'onball', 'lid', change={'lid': [('for x, y in pts], 13)', 'for x, y in pts], 25)'), ('range(12)', 'range(24)'), ('/ 12)', '/ 24)')]})
UPL, LOL = [(-.0540, -.0070), (-.036, .0130), (-.004, .0230), (.031, .0230), (.0555, .0060)], [(-.0540, -.0110), (-.032, -.0290), (.002, -.0350), (.032, -.0265), (.0550, -.0020)]
lid([(x, y + .0270) for x, y in UPL], .0130, 1.02, .012); lid([(x, y + .0135) for x, y in UPL], .0105, 1.05, .008); lid(UPL, .0060, 1.08, .005); lid([(x, y - .0200) for x, y in LOL], .0095, 1.0, .012); lid(LOL, .0050, 1.05, .005)
A1 = b.arrays(); fz = lambda x, y: float((_ray(A1, h(x, y, .08), V(0, 0, 1.), .6)[0][2] - K.hc[2]) / H)
e('head', (0, -.036, fz(0, -.036) - .004), (.034, .021, .017), .016); c('head', (.030, -.026, fz(.030, -.026) - .003), (.046, -.048, fz(.046, -.048) - .005), .0115, .0100, .014); b.cut('head', h(.0250, -.0440, fz(.025, -.044) + .008), V(.0125, .0085, .024) * H, .006 * H, rot(14, 4, 18))
MYF = lambda x: -.1230 + .0040 * np.exp(-(x / .02) ** 2) - .0035 * np.sin(np.pi * np.clip(x / .10, 0, 1)) + .0150 * smooth(.060, .125, x); K.my = lambda P: K.hc[1] + MYF(np.abs(P[:, 0]) / H) * H; K.mz = (.02, .40); mark('face', i0); i0 = len(b.p)
hq_ = lambda *q: (h(*q[:3]), q[3] * H)
for x, y, z, r in ((.198, .060, .020, .062), (.208, -.030, .010, .066), (.188, -.112, .040, .062), (.150, -.172, .070, .058), (.080, -.206, .110, .050), (0, -.216, .130, .050)): b.ell('jaw' if y < -.15 else 'head', h(x, y, z), V(.95, 1.1, .95) * r * H, .045)
for (c_, r_), d_, n_ in ((hq_(.205, -.020, -.01, .075), (.95, -.1, .15), 6), (hq_(.10, .16, -.05, .150), (.75, .65, .0), 7), (hq_(.150, -.172, .06, .062), (.85, -.4, .3), 5), (hq_(0, .056, -.035, .205), (.75, .1, -.75), 7)): bunch('head', c_, r_, d_, n_)
mark('hair', i0); i0 = len(b.p)
for x, y, z, r in ((0, .196, .110, .052), (0, .238, .060, .068), (.0, .266, -.010, .080), (0, .250, -.100, .092), (0, .180, -.180, .085)): e('head', (x, y, z), (r * .82, r, r), .030)
for (c_, r_), d_, n_ in ((hq_(0, .266, -.010, .080), (.25, .95, .3), 6), (hq_(0, .240, -.110, .092), (.25, .75, -.6), 6)): bunch('head', c_, r_, d_, n_)
mark('silver', i0); K.dec.append(dict(o=h(*(EY + D0 * ER)), d=D0, z=.048 * H))
borrow(G_, GP, 'eyeballs', change={'eyeballs': [("RI, PU = 78., 15.", "RI, PU = 76., 23."), ("g = unit(V(.12 * m + .05, -.10, 1.))", "g = unit(V(.15 * m + .06, -.12, 1.))"), ("pu = smooth(PU + 2., PU - 2., np.hypot(x, y / 1.2) * 80.)", "pu = smooth(PU + 2., PU - 2., np.hypot(x, y / 1.1) * 80.)"), ("/ .80 * 1.2), calm", "/ .80 * 1.1), calm")]})
K._eyes = eyeballs; NP0 = len(b.p); K.freeze(); K.hit = lambda o, d, far=.7: _ray(K.base, np.asarray(o, float), np.asarray(unit(d), float), float(far)); BASE = b.arrays()[:NP0]; LAB = np.zeros(NP0, int)
for n_, k_ in (('face', 1), ('hair', 2), ('silver', 3), ('arm', 4)): LAB[GR[n_]] = k_
A2 = b.arrays(); K.pal('mline', ['#1a1244', '#241a58'], rough=.8); ML = []
for a in np.radians(np.linspace(0, 74, 26)): q, n = _ray(A2, h(0, -.110, .12), V(np.sin(a), 0, np.cos(a)), .5); x = q[0] / H; q, n = _ray(A2, V(0, K.hc[1] + float(MYF(x)) * H, K.hc[2] + .12 * H), V(np.sin(a), 0, np.cos(a)), .5); ML.append(q - n * .0010)
K.hard2(ML, np.interp(np.arange(26), [0, 4, 18, 25], [.0036, .0040, .0032, .0006]) * H, 'mline', 'head', True, n=30, seg=6); q_, n_ = ML[12], unit(ML[12] - h(0, -.12, .12)); K.hard2([q_ + UP * -.012 - n_ * .006, q_ + UP * .012 + n_ * .006, q_ + UP * .038 + n_ * .004], [.0100, .0085, .0008], 'fang', 'jaw', True, n=8, seg=8)  # two small tusks, it shows them on purpose
from skywind import Air
air = Air(K); WF = unit(V(.42, .10, 1.)); borrow(G_, GP, 'wisp')
for o, d, bn, l, w in (((.31, 1.075, -.01), (.7, .8, .1), 'chest', .15, .042), ((.31, 1.05, -.01), (1, .1, .0), 'chest', .13, .038), (lerp(S_, E_, .5), (1, .1, -.3), 'faR', .13, .036), ((0, .74, -.13), (1, .0, .0), 'spine', .12, .034), ((0, .59, -.27), (.9, .1, -.4), 'hips', .13, .038), (lerp(A_, N_, .5), (1, 0, .1), 'baR', .11, .032), (h(0, .20, -.05), (.7, .8, .0), 'head', .12, .036), (h(.18, .0, -.02), (1, .1, -.1), 'head', .11, .032), (h(0, .25, -.05), (.05, 1, .0), 'head', .13, .036)): wisp(o, d, bn, l, w, n=2)
for a_ in (20, 90, 160, 250, 320): f = np.radians(a_); d_ = unit(W_ - E_); e1_ = unit(V(1, 0, 0) - d_ * d_[0]); wisp(lerp(E_, W_, .14), e1_ * np.cos(f) + np.cross(d_, e1_) * np.sin(f), 'fbR', .12, .030, wind=tuple(d_ * 1.2), far=.4, n=2)
# ------------------------------------------------------------ two drums at the wrong height
SLOT = [(V(.70, 1.830, -.22), unit(V(.16, -.10, 1.)), .185), (V(-.98, .520, -.05), unit(V(-.34, .22, 1.)), .215)]; BEAT = [.45, 1.]; SC, SR = np.array([q[0] for q in SLOT]), np.array([q[2] for q in SLOT])
borrow(G_, GP, 'puffdrum', 'spin', 'DVS', 'DISC', 'BAND', 'drumpaint')
for i, (p, ax, r) in enumerate(SLOT):
    B(f'drumorb{i}', 'chest', p); R = align(ax); dn = R.T @ V(.25 * np.sign(p[0]), -1, -.1); TW = rot(0, -np.degrees(np.arctan2(dn[2], dn[0])), 0); DV, DF = DVS[i]
    for v, f, pal in ((DV @ TW.T, DF, 'puff'), (BAND, BDF, 'band'), (DISC, DSF, 'skinD')): K.parts.append(((p + (v * r) @ R.T, f, np.c_[np.full(len(v), 2 * K.T(pal) + .5), np.zeros(len(v))]), 8, f'drumorb{i}', False))
g_ = np.random.default_rng(6)
for j in range(12): u = ((j * .618) % 1) ** 1.1; a = j * 2.4; p = SLOT[0][0] + V(np.cos(a) * .125 * np.sqrt(g_.uniform(.1, 1)), -.20 - .30 * u, -.07 + np.sin(a) * .10); l = .115 * (1 - .6 * u); K.hard2([p, p - UP * l * .5, p - UP * l], [.0003, .0034, .0042], 'rain', 'drumorb0', False, n=6, seg=5)  # the high one rains on its shoulder
# ------------------------------------------------------------ the bolts have grown down one arm
borrow(G_, GP, 'strike', 'lightning'); ARM = []
def onarm(t, an):
    """The skin of the right arm: t 0 shoulder, 1 elbow, 2 wrist, an 0 = in front, 90 = outside."""
    a, d = (lerp(S_, E_, t), unit(E_ - S_)) if t < 1 else (lerp(E_, W_, t - 1), unit(W_ - E_)); f = unit(V(0, 0, 1) - d * d[2]); s_ = np.cross(d, f); s_ = s_ if s_[0] > 0 else -s_; v = f * np.cos(np.radians(an)) + s_ * np.sin(np.radians(an)); q, n = K.hit(a, v, .4); return q + n * .0015
for (t0, a0), (t1, a1), rad, sd, br in (((.10, 40), (2.25, 12), .0105, 1, 5), ((.45, 85), (2.05, 62), .0070, 2, 3), ((1.05, -20), (2.10, -40), .0055, 3, 2)):
    gr = np.random.default_rng(sd); n = int((t1 - t0) * 9); ts = np.linspace(t0, t1, n); an = np.interp(ts, [t0, t1], [a0, a1]) + gr.uniform(-20, 20, n) * np.sin(np.pi * np.linspace(.08, 1, n)) ** .4; Q = np.array([onarm(min(t, 2.28), a) for t, a in zip(ts, an)]); R_ = rad * np.interp(np.arange(n), [0, 2, n - 2, n - 1], [.15, 1, .75, .1]); ST = [(ts, Q, R_)]
    for k in range(br): i = int(n * (k + .8) / (br + .8)); m = 4; tb = ts[i] + np.linspace(0, .34, m); sg = 1 if k % 2 else -1; ab = an[i] + sg * np.linspace(0, 52, m) + gr.uniform(-8, 8, m); ST.append((tb, np.array([onarm(min(t, 2.28), a) for t, a in zip(tb, ab)]), rad * .55 * np.array([1, .9, .6, .08])))
    for ts_, Q_, Rr in ST:
        ARM.append(Q_); cut = int(np.searchsorted(ts_, 1.0))
        for lo_, hi_, bn in ((0, min(len(Q_), cut + 1), 'faR'), (max(0, cut), len(Q_), 'fbR')):
            if hi_ - lo_ >= 2: K.hard2(list(Q_[lo_:hi_]), Rr[lo_:hi_], 'core', bn, False, n=max(4, (hi_ - lo_) * 2), seg=6)
ATR = cKDTree(np.vstack([catmull(q, 60) for q in ARM]))
# ------------------------------------------------------------ paint
AMB, PINK, CORE = hexc('#ffbe6a'), hexc('#b06cff'), hexc('#fff6d0'); borrow(G_, CH, 'storm_eye'); SP, SN = K.hit(V(.0, .935, .02), V(0, -.05, 1.))
K.coat('#3a3596', '#2a2674', '#6f5fd0', 'fur', .018, nose=None, mouthc='#2a1550', rough=.95); skin0 = K._skin; SILV = ['#3b3a86', '#7274bd', '#a9b0e2', '#d6def6', '#f4f7ff']
def skin(P, N):
    c_, hm, ro, em = skin0(P, N); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); X = np.abs(q[:, 0]); O = owner(BASE, P); lb = LAB[O[:, 0].astype(int)]; n1, n2 = noise3(P, 7., 4) - .5, noise3(P, 30., 3) - .5; Nm = np.c_[N[:, 0] * np.sign(P[:, 0] + 1e-9), N[:, 1:]]; ao = np.clip(field(BASE, A + Nm * .045) / .045, 0, 1); bh, bh2 = billow(P, .075), billow(P, .033); m_ = smooth(-.10, .16, n1 + .10 * bh)
    li = np.clip(.02 + .27 * N[:, 1] + .19 * (P[:, 1] - .75) + .30 * ao + .28 * n1 + .16 * n2 + .12 * (bh - .5) + m_ * .12 * (bh2 - .6), 0, 1); fz_ = c_.mean(1, keepdims=True); fk = np.clip(.62 + .38 * fz_ / (fz_.mean() + 1e-6), .6, 1.35); c_ = ramp(CLOUD, li) * fk; hm = hm + .0055 * bh + .0030 * bh2 * m_; ro = np.ones(len(P)); em = np.zeros((len(P), 3))
    th = smooth(-.034, -.010, field(BASE, A - Nm * .055)) * smooth(.1, .5, ao); c_ = mix(c_, hexc('#9f8cff'), th * .14); em = em + hexc('#8f7cff') * (th * .06)[:, None]
    sv = smooth(1., .55, X * H / .115 + .9 * n1) * (lb == 3) + 0.; c_ = mix(c_, ramp(SILV, np.clip(li + .30, 0, 1)) * (.4 + .6 * fk), np.maximum(sv, (lb == 3) * .55)); em = em + hexc('#b9c6ff') * (sv * .06)[:, None]
    # chest: paler, a promise of the storm eye where it drums
    on, D, G, hz = storm_eye(P, SP, SN, .085); body = (lb == 0); c_ = mix(c_, hexc('#ffd0a0'), hz * .30 * (1 - on) * body); c_ = mix(c_, D, on * body); em = mix(em + hexc('#ff9a4a') * (hz * .13 * body)[:, None], G, on * body); hm = hm * (1 - .8 * on * body)
    # arms: dark heavy cloud from the elbow down. Bolts only on the right one
    ax = np.clip(((A - E_) @ unit(W_ - E_)) / np.linalg.norm(W_ - E_), -1, 2); ar = (lb == 4) * smooth(-.06, .34, ax + .25 * n1 + .10 * n2); rgt = P[:, 0] > 0; dk = ramp(['#141140', '#231d62', '#3a2f8c', '#5c4cb6'], np.clip(.30 + .34 * N[:, 1] + .30 * ao - .1 + .8 * n2 + .3 * n1, 0, 1)); pl = ramp(['#2f2a80', '#5648ae', '#8a7ad8', '#b4a8ee'], np.clip(.36 + .34 * N[:, 1] + .26 * ao + .8 * n2, 0, 1)); c_ = mix(c_, np.where(rgt[:, None], dk, pl), ar * .95); hm = hm * (1 - ar) + ar * (.0014 * n2 + .0012 * bh2); ro = ro * (1 - ar) + .86 * ar
    d = np.where(rgt, ATR.query(P, workers=-1)[0], 9.); al = np.isin(lb, (0, 4)); gl = np.exp(-(d / .055) ** 1.3) * al; c_ = mix(c_, hexc('#ffe0a8'), np.exp(-(d / .020) ** 2) * al * .85); c_ = mix(c_, hexc('#a98cff'), gl * .45); em = em + hexc('#8a5cff') * (gl * .40)[:, None] + hexc('#ffd48a') * (np.exp(-(d / .020) ** 2) * al * .55)[:, None]
    kn = np.min([np.linalg.norm(P - k_, axis=1) for k_ in K.kn], 0); kg = np.exp(-(kn / .040) ** 2) * (lb == 4); c_ = mix(c_, hexc('#ffe6b0'), kg * .8); em = em + hexc('#ffc27a') * (kg * .70)[:, None]
    # face: dark violet skin in a heart of cloud
    xx = X / .172; hy = q[:, 1] - .010; hl = np.hypot(xx, np.where(hy > 0, (hy + .030 * np.exp(-(X / .045) ** 2)) / .118, hy / .195)); z = (lb == 1) * smooth(1.06, .90, hl + .22 * n1 + .10 * n2) * smooth(.04, .11, q[:, 2]); fc = mix(hexc('#3f3590'), hexc('#7d6cc8'), np.clip(.42 + .42 * N[:, 1] + .9 * n1, 0, 1)); mz = smooth(1.2, .5, np.hypot(X / .105, (q[:, 1] + .100) / .066)); fc = mix(fc, hexc('#8f7fd6'), mz * .45)
    sd_ = np.linalg.norm(np.c_[X, q[:, 1:]] - EY, axis=1) - ER; fc = fc * (1 - .60 * np.exp(-np.clip(sd_, 0, None) / .012))[:, None]; ns = smooth(1.15, .80, np.hypot(X / .050, (q[:, 1] + .042) / .026)) * (q[:, 2] > .20); fc = mix(fc, hexc('#231b5e'), ns * .80); gro = lambda u, w=.34: smooth(w, 0., np.abs((u % 1) - .5) * 2); wy = q[:, 1] + .010 * n1; rn_ = np.hypot(X, (wy + .040) / .80); fo = np.maximum.reduce([gro(sd_ / .0110 + 1.2 * n1) * smooth(.050, .030, sd_) * smooth(.002, .008, sd_), gro((wy - .40 * X) / .0140) * smooth(.050, .030, X) * smooth(-.010, .004, q[:, 1]) * smooth(.090, .070, q[:, 1]) * .8, gro(rn_ / .0140 + .15) * smooth(.076, .088, rn_) * smooth(.135, .105, rn_) * smooth(-.115, -.095, q[:, 1]) * (q[:, 2] > .10) * .8]); fc = fc * (1 - .32 * fo + .25 * n2)[:, None]
    c_ = mix(c_, fc, z); hm = hm * (1 - z) + z * (.0010 * n2 - .0028 * fo); em = em * (1 - z)[:, None]; ro = ro * (1 - z) + .84 * z; return c_, hm, ro, em
K._skin = skin; _pal = K._pal; borrow(G_, CH, 'palpaint')
K._pal = lambda p, t, x, P, N, wob=0.: drumpaint(P, N, 1 if p is K.pals['skinD'] else 2 if p is K.pals['band'] else 0) if any(p is K.pals[q_] for q_ in ('skinD', 'puff', 'band')) else palpaint(p, t, x, P, N, wob)
# ------------------------------------------------------------ pose: chest out, chin up, the bolt arm planted like a pillar, the other fist beats the chest
borrow(G_, GP, 'rm', 'eul', 'Rig', 'back'); G = Rig()
for n, v in dict(hips=[-.36, .02, .02], spine=[-.08, .03, .0], chest=[-.10, .05, -.03], neck=[.12, .06, 0], head=[.22, .20, -.05], jaw=[0, 0, 0], tail0=[.2, .1, 0]).items(): G.set(n, v)
borrow(G_, CH, 'reach')
for c_, m, an in (('R', 1, (.300, .092, -.40)), ('L', -1, (-.290, .092, -.10))): G.ik('ba', 'bb', c_, (A_, N_, F_), 'hips', an, (.55 * m, 0, 1.), (.4, 0, 1)); G.turn('bb' + c_, G.fr(G.end - G.mid, V(0, 0, 1.)) @ G.fr((F_ - N_) * V(m, 1, 1), V(0, 0, 1.)).T); G.turn('bc' + c_, rot(0, 16 * m))
wr = V(.560, .27, .400)
for _ in range(6): reach('R', wr, (1, 0, -.6), (.15, .1, 1.)); low = min(G.at_('fbR', q)[1] - r for q, r in K.fpt); wr[1] -= low + .004
CP = G.at_('chest', SP); CN = G.g('chest')[0] @ SN; reach('L', CP + V(-.165, .035, .125), (-1, -.55, .15), (-.35, .55, .8))
G.set('drumorb0', [.10, -.12, .16]); G.set('drumorb1', [-.10, .10, -.22]); K.pose = {n: list(map(float, v)) for n, v in G.p.items()}
b.bone('perch', 'root', V(0, 0, 0)); PF = G.at_('fbR', W_ + V(0, -.16, .05)) * V(1, 0, 1)
for j in range(8): a = j * .785 + g_.uniform(-.25, .25); d = V(np.cos(a), 0, np.sin(a)); o = PF + V(0, .010, 0) + d * .11; q = strike(o, o + d * g_.uniform(.12, .26), (0, 0, 0), .10, .0042, 30 + j, 1 if j % 2 else 0, 0, (1., .1)); lightning([(np.c_[w[:, 0], np.full(len(w), .010), w[:, 2]], r_) for w, r_ in q], 'perch', None, True, 4.)  # the ground answers under one fist only
D1 = G.at_('drumorb1', SLOT[1][0]) + V(.02, .23, .05)
for j, (dx, dy, l) in enumerate(((.35, .9, .36), (-.25, .95, .24), (.75, .55, .20))): d = unit(V(dx, dy, .15)); lightning(strike(D1, D1 + d * l, (.02, 0, .03), .085, .0055 - .001 * j, 51 + j, 2 if j == 0 else 1, 0, (1., .05)), 'drumorb1', back('drumorb1'))  # the thunder looks for the way up and does not find it
for j, (dx, dy, l) in enumerate(((-.7, .7, .17), (.75, .7, .19), (.95, -.1, .15), (.2, -1, .14))): d = unit(V(dx, dy, .55)); a = CP + d * .055 + CN * .02; lightning(strike(a, a + d * l, (0, 0, 0), .11, .0042, 41 + j, 1, 0, (1., .05)), 'chest', back('chest'))
from wonder import wonder
wonder(K, ends=[air.fade, ('halo', -.10, 1.)], into='mist', trace='sparks', colors=['#1c1a55', '#7a63cc', '#ffbe6a'], heart=(0, .85, -.05), power='fbR', reach=.34)
borrow(G_, GP, 'relax'); _dn = K.done
def done_(out, *a, **k): import wonder as W_n; r = _dn(out, *a, **k); g, V_b = W_n.load(out); relax(g, V_b, 5); W_n.store(out, g, V_b); return r
K.done = done_
K.save(res=.0065, tris=58000)
