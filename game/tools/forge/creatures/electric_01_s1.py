"""ELECTRIC 1, stage 1. THRUMPAT, the smallest thunder.
Power: one pale spark on its chest. It slaps its tummy, the spark answers with a pop, and nobody is more surprised than Thrumpat.
ONE IDEA: a little cloud that has only just found out that it can thunder.
CLEAR MARK of the family: the storm eye, a small dark whirl with an amber heart. Here it sits on the chest, one stage later on two drums, grown up on six. And the amber eyes.
SHAPE MOTIF: round puffs, the head bigger than the body. It loses a few drops of rain when it is frightened.
COLOUR: warm indigo and violet, one amber light."""
import os; os.environ['STAGE'] = '1'
import sys, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from forge import _field, _prim, field; from numba import njit, prange
from fairykit import borrow
from eyes import alive
G_ = globals(); GP = 'electric_01'
GLOW = '#6a78d8'
borrow(G_, GP, '_ray', 'owner', 'cells', 'billow'); _ray = njit(fastmath=True)(_ray); owner = njit(parallel=True, fastmath=True)(owner); cells = njit(parallel=True, fastmath=True)(cells)
K = Beast('electric_01_s1'); b = K.b; B = b.bone; rnd = np.random.default_rng(3); BUN = np.random.default_rng(5); WG = np.random.default_rng(9); UP = V(0, 1, 0); K.shade = (.76, .68, .92)
K.pal('core', ['#fffbe8', '#ffffff', '#ffffff'], glow=1.); K.pal('halo', ['#fff0d8', '#ffc98a', '#a97cff'], glow=.95); K.pal('rain', ['#8fa4e8', '#dfe9ff', '#9fb4f0'], glow=.30, rough=.3)
CLOUD = ['#1d1b5e', '#38349a', '#5a4cc0', '#8272d8', '#a9a0ea', '#d2d2f6']
# ------------------------------------------------------------ bones: the grown one's, very short
K.S, K.L, K.H = .5, .2, 1.22; H = K.H; K.hc = V(0, .700, .150); h = K.h; NK = V(0, .535, .075); K.nk = [NK, K.hc]; K.nb = NK
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .34, -.13]); B('spine', 'hips', [0, .38, -.05]); B('chest', 'spine', [0, .43, .03]); B('neck', 'chest', NK); B('head', 'neck', K.hc + V(0, -.10, -.09)); B('jaw', 'head', K.hc + V(0, -.12, .04)); B('tail0', 'hips', [0, .36, -.32])
S_, E_, W_ = V(.195, .455, .085), V(.300, .300, .070), V(.285, .135, .130); A_, N_, F_ = V(.120, .285, -.130), V(.190, .175, -.055), V(.175, .070, -.120)
K.pair('fa', 'chest', S_); K.pair('fb', 'fa', E_); K.pair('ba', 'hips', A_); K.pair('bb', 'ba', N_); K.pair('bc', 'bb', F_); GR = {}; mark = lambda n, i0: GR.setdefault(n, []).extend(range(i0, len(b.p)))
borrow(G_, GP, 'bunch')
# ------------------------------------------------------------ body: a pot belly made of cloud
i0 = len(b.p); b.ell('hips', [0, .335, -.130], [.215, .200, .200], .12); b.ell('spine', [0, .350, -.010], [.225, .205, .205], .12); b.ell('chest', [0, .425, .045], [.200, .180, .175], .12); b.cap('neck', [0, .48, .06], K.hc + V(0, -.08, -.05), .165, .150, .10)
b.ell('faR', S_ + V(-.01, 0, 0), [.095, .100, .095], .07); b.cap('faR', S_, E_, .080, .066, .05); b.cap('fbR', E_, W_, .066, .056, .04); b.ell('fbR', W_ + V(0, -.012, .010), [.066, .060, .066], .035)
b.ell('baR', A_ + V(.02, -.01, .01), [.115, .115, .115], .08); b.cap('baR', A_, N_, .092, .080, .05); b.cap('bbR', N_, F_, .078, .070, .04)
for x, y, z, r in ((0, .052, .035, .088), (.050, .044, .100, .058), (-.045, .040, .105, .054), (.085, .040, .030, .056), (-.070, .040, .010, .052), (.010, .040, -.060, .062), (.005, .038, .135, .048)): b.ell('bcR', V(F_[0], 0, F_[2]) + V(x, y, z), V(1.15, .72, 1.15) * r, .030)  # feet of soft mist
for i, (x, z, r) in enumerate(((-.036, .052, .026), (.004, .064, .028), (.044, .050, .026))): b.ell('fbR', W_ + V(x, -.030, z), [r, r * .95, r * 1.1], .012)  # three round fingers
b.ell('fbR', W_ + V(-.066, -.004, .022), [.024, .026, .026], .014)
for bn_, c_, r_, d_, n_ in (('spine', (0, .38, -.12), .235, (.45, .85, -.55), 6), ('hips', (0, .335, -.13), .215, (.70, .10, -.75), 6), ('chest', S_, .108, (.80, .60, -.1), 6), ('faR', lerp(S_, E_, .7), .080, (.95, .1, -.3), 5), ('baR', A_ + V(.03, 0, 0), .122, (.90, .0, -.45), 6), ('spine', (0, .350, -.010), .222, (.95, .05, .15), 7), ('chest', (0, .425, .045), .185, (.75, .75, .30), 7), ('hips', (0, .335, -.13), .212, (.15, .45, -.95), 6), ('fbR', lerp(E_, W_, .4), .060, (.8, .1, -.5), 5), ('chest', (0, .43, .045), .185, (.45, .35, .80), 5), ('bbR', lerp(N_, F_, .3), .074, (.9, .0, .1), 4)): bunch(bn_, c_, r_, d_, n_)
b.ell('tail0', [0, .375, -.345], [.062, .058, .060], .03); b.ell('tail0', [.022, .410, -.375], [.034, .032, .034], .014); mark('body', i0)
od_ = sorted(range(len(b.p)), key=lambda i: -b.p[i][-2]); b.p[:] = [b.p[i] for i in od_]
# ------------------------------------------------------------ head: a big soft ball, the face small and low in it
c, e = K._c, K._e; K.nz = .25; K.nos = []; i0 = len(b.p)
e('head', (0, .055, -.030), (.232, .222, .225), .07); e('head', (.115, -.070, .060), (.112, .096, .120), .07); e('head', (0, -.074, .165), (.094, .066, .092), .060); e('head', (.040, -.086, .205), (.046, .040, .050), .035); e('jaw', (0, -.140, .130), (.090, .044, .092), .045); c('head', (.0, .078, .168), (.090, .106, .176), .026, .034, .030); c('head', (.090, .106, .176), (.182, .070, .104), .034, .024, .028)
e('head', (.232, .030, -.030), (.052, .058, .034), .024); mark('face', i0); i1 = len(b.p)
EY, ER = V(.1030, .0180, .1420), .0760; D0 = unit(V(.30, .03, .95)); LK = ER / .0585; U0 = unit(np.cross(UP, D0)); V0 = np.cross(D0, U0)
b.cut('head', h(*(EY + D0 * .058)), V(.066, .062, .046) * H, .024 * H, np.stack([U0, V0, D0], 1)); b.ell('head', h(*EY), V(1, 1, 1) * ER * H, .004 * H); borrow(G_, GP, 'onball', 'lid', change={'lid': [('for x, y in pts], 13)', 'for x, y in pts], 25)'), ('range(12)', 'range(24)'), ('/ 12)', '/ 24)')]})
UPL, LOL = [(-.0530, .0020), (-.038, .0290), (-.004, .0420), (.030, .0350), (.0540, .0060)], [(-.0530, -.0050), (-.034, -.0290), (.000, -.0370), (.033, -.0290), (.0540, -.0040)]  # wide open: it has just heard itself
lid([(x, y + .0080) for x, y in UPL], .0120, 1.03, .014); lid([(x, y - .0080) for x, y in LOL], .0100, 1.0, .014)
A1 = b.arrays(); fz = lambda x, y: float((_ray(A1, h(x, y, .06), V(0, 0, 1.), .6)[0][2] - K.hc[2]) / H)
e('head', (0, -.052, fz(0, -.052) - .003), (.040, .017, .012), .014); b.cut('head', h(.0215, -.0545, fz(.0215, -.0545) + .008), V(.0115, .0066, .016) * H, .005 * H, rot(14, 0, 18))
MO = V(0, -.1165, fz(0, -.1165)); b.cut('jaw', h(*(MO + V(0, 0, .004))), V(.0330, .0190, .030) * H, .010 * H)  # a small round 'oh'
i2 = len(b.p); hq_ = lambda *q: (h(*q[:3]), q[3] * H)
for (c_, r_), d_, n_ in ((hq_(0, .055, -.030, .226), (.18, 1., -.12), 7), (hq_(0, .055, -.030, .230), (.75, .62, -.10), 7), (hq_(0, .055, -.030, .228), (.98, -.05, -.45), 6), (hq_(0, .055, -.030, .225), (.45, .45, -.90), 7), (hq_(.115, -.070, .040, .118), (.92, -.35, .05), 6)): bunch('head', c_, r_, d_, n_)
for x, y, z, r in ((0, .300, -.020, .060), (.018, .350, -.030, .044), (.002, .388, -.052, .030), (-.0, .414, -.080, .018)): e('head', (x, y, z), (r, r, r), .018)  # one curl of cloud stands on end
mark('fluff', i2); mark('face', i1); GR['face'] = [i for i in GR['face'] if i < i2]
K.my = lambda P: np.full(len(P), K.hc[1] - .1165 * H); K.mz = (.02, .40); K.dec.append(dict(o=h(*(EY + D0 * ER)), d=D0, z=.056 * H))
borrow(G_, GP, 'eyeballs', change={'eyeballs': [("RI, PU = 78., 15.", "RI, PU = 74., 31."), ("g = unit(V(.12 * m + .05, -.10, 1.))", "g = unit(V(.20 * m + .06, -.06, 1.))"), ("calm=.6, fibre=.7, glow=1.25, top=.34", "calm=.6, fibre=.7, glow=1., top=.62"), ("pu = smooth(PU + 2., PU - 2., np.hypot(x, y / 1.2) * 80.)", "pu = smooth(PU + 2., PU - 2., ro)"), ("/ .80 * 1.2), calm", "/ .80), calm")]})
K._eyes = eyeballs; NP0 = len(b.p); K.freeze(); K.hit = lambda o, d, far=.6: _ray(K.base, np.asarray(o, float), np.asarray(unit(d), float), float(far)); BASE = b.arrays()[:NP0]; LAB = np.zeros(NP0, int); LAB[GR['face']] = 1; LAB[GR['fluff']] = 2
# ------------------------------------------------------------ torn, soft edge
K.pal('fang', ['#6a5fb0', '#d8d0f4'], glow=.03, rough=.6); q_ = h(.0190, -.1330, float(MO[2]) - .004); K.hard2([q_ + UP * -.006, q_ + UP * .006, q_ + UP * .017], [.0058, .0050, .0006], 'fang', 'jaw', True, n=6, seg=7)  # two milk tusks
from skywind import Air
air = Air(K); WF = unit(V(.42, .10, 1.)); borrow(G_, GP, 'wisp')
for a, z, l, w in ((14, -.03, .10, .026), (44, -.05, .11, .028), (72, -.05, .11, .028), (104, -.04, .10, .026), (140, -.02, .09, .024)): f = np.radians(a); wisp(h(0, .04, z), (np.sin(f), np.cos(f), -.05), 'head', l, w, n=2)
for o, d, bn, l, w in (((0, .35, .02), (1, -.2, .3), 'spine', .09, .026), ((0, .35, .0), (1, .25, .1), 'spine', .10, .026), ((0, .34, -.12), (.6, .3, -1), 'hips', .10, .030), ((0, .40, .0), (.8, .6, .1), 'chest', .09, .026), (lerp(E_, W_, .5), (1, .1, -.2), 'fbR', .07, .020), (lerp(A_, N_, .6), (1, .0, .1), 'baR', .08, .024), ((0, .38, -.08), (.9, .5, -.2), 'spine', .11, .030), ((0, .335, -.13), (.9, -.1, -.4), 'hips', .10, .030), (lerp(S_, E_, .4), (1, .3, -.2), 'faR', .09, .024), ((0, .36, -.30), (.3, .5, -1), 'tail0', .10, .028)): wisp(o, d, bn, l, w, n=2)
# ------------------------------------------------------------ the spark, and the few drops it loses in fright
SP, SN = K.hit(V(0, .385, .02), V(0, -.06, 1.)); borrow(G_, GP, 'strike', 'lightning')
g_ = np.random.default_rng(6); K.pair('veil0', 'hips', V(.08, .20, -.16))
for j in range(7): u = ((j * .618) % 1) ** 1.2; x, z = g_.uniform(.02, .13), -.14 + g_.uniform(-.09, .09); y = .175 - u * .11; l = .055 * (1 - .5 * u); K.hard2([V(x, y, z), V(x, y - l * .5, z), V(x, y - l, z)], [.0003, .0022, .0034], 'rain', 'veil0R', n=5, seg=4)
# ------------------------------------------------------------ paint
AMB, PINK, CORE = hexc('#ffbe6a'), hexc('#b06cff'), hexc('#fff6d0')
def storm_eye(P, c0, n0, r, seed=0.):
    """The mark of the family: a dark whirl of cloud with an amber heart. Returns how much, colour, light."""
    e1 = unit(np.cross(UP, n0)); e2 = np.cross(n0, e1); d = P - c0; x, y = d @ e1 / r, d @ e2 / r; re = np.hypot(x, y); tw = np.arctan2(y, x) + 5.2 * np.log(re + .22); U_ = np.c_[re * np.cos(tw), re * np.sin(tw), np.full(len(re), 3. + seed)]; d1 = noise3(U_, 3., 4); d2 = noise3(U_ + 5., 8., 3); on = smooth(1.05, .72, re + .30 * (d2 - .5)) * (np.abs(d @ n0) < r * .9); cl = np.clip(.16 + .58 * smooth(.26, .76, .72 * d1 + .28 * d2) * smooth(.05, .30, re), 0, 1); D = ramp(['#141040', '#2a2470', '#4f42b0', '#8a78e0'], cl); ey = np.exp(-(re / .30) ** 2); D = mix(D, hexc('#ffd9a0'), smooth(.15, .75, ey)); D = mix(D, hexc('#fffbe6'), smooth(.70, .98, ey)); hz = np.exp(-(np.clip(re - .8, 0, None) / .55) ** 2) * (np.abs(d @ n0) < r * 1.6); return on, D, hexc('#ffb85a') * (ey * .95 * on)[:, None] + hexc('#7a5cff') * (np.exp(-((re - .55) / .25) ** 2) * .20 * on)[:, None], hz
K.coat('#3a3596', '#2a2674', '#6f5fd0', 'fur', .016, nose=None, mouthc='#2a1550', rough=.95); skin0 = K._skin
def skin(P, N):
    c_, hm, ro, em = skin0(P, N); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); X = np.abs(q[:, 0]); O = owner(BASE, P); lb = LAB[O[:, 0].astype(int)]; n1, n2 = noise3(P, 8., 4) - .5, noise3(P, 34., 3) - .5; Nm = np.c_[N[:, 0] * np.sign(P[:, 0] + 1e-9), N[:, 1:]]; ao = np.clip(field(BASE, A + Nm * .035) / .035, 0, 1); bh, bh2 = billow(P, .055), billow(P, .024); m_ = smooth(-.10, .16, n1 + .10 * bh)
    li = np.clip(.10 + .26 * N[:, 1] + .22 * (P[:, 1] - .45) + .30 * ao + .30 * n1 + .05 * n2 + .12 * (bh - .5) + m_ * .04 * (bh2 - .6), 0, 1); fz_ = c_.mean(1, keepdims=True); c_ = ramp(CLOUD, li) * np.clip(.82 + .18 * fz_ / (fz_.mean() + 1e-6), .6, 1.35); hm = hm * .3 + .0036 * bh + .0007 * bh2 * m_; ro = np.ones(len(P)); em = np.zeros((len(P), 3))
    th = smooth(-.026, -.008, field(BASE, A - Nm * .042)) * smooth(.1, .5, ao); c_ = mix(c_, hexc('#9f8cff'), th * .16); em = em + hexc('#8f7cff') * (th * .07)[:, None]
    # tummy, palms and soles are paler and softer
    be = np.exp(-(np.linalg.norm((A - V(0, .335, .19)) / V(.150, .120, .16), axis=1)) ** 4) * (lb == 0); c_ = mix(c_, hexc('#8d80dc') * (1 + .5 * n1)[:, None], be * .62)
    # face: a heart of lilac skin in the fluff
    xx = X / .172; hy = q[:, 1] - .020; hl = np.hypot(xx, np.where(hy > 0, (hy + .030 * np.exp(-(X / .045) ** 2)) / .118, hy / .190)); z = (lb == 1) * smooth(1.06, .90, hl + .22 * n1 + .10 * n2) * smooth(.04, .11, q[:, 2]); fc = mix(hexc('#4a3f9e'), hexc('#8073cc'), np.clip(.40 + .45 * N[:, 1] + .9 * n1, 0, 1)); mz = smooth(1.2, .5, np.hypot(X / .088, (q[:, 1] + .088) / .055)); fc = mix(fc, hexc('#9a8cdc'), mz * .50); ck = np.exp(-(np.hypot((X - .135) / .034, (q[:, 1] + .070) / .026)) ** 2); fc = fc * (1 + 0 * ck)[:, None]
    sd_ = np.linalg.norm(np.c_[X, q[:, 1:]] - EY, axis=1) - ER; fc = fc * (1 - .60 * np.exp(-np.clip(sd_, 0, None) / .010))[:, None]; ns = smooth(1.15, .80, np.hypot(X / .046, (q[:, 1] + .052) / .019)) * (q[:, 2] > .20); fc = mix(fc, hexc('#352a7a'), ns * .85); gro = lambda u, w=.34: smooth(w, 0., np.abs((u % 1) - .5) * 2); fo = gro(sd_ / .0110 + n1) * smooth(.034, .018, sd_) * smooth(.002, .008, sd_); fc = fc * (1 - .06 * fo + .22 * n2)[:, None]
    mo = np.linalg.norm((q - (MO + V(0, 0, -.004))) / V(.0335, .0197, .036), axis=1); fc = mix(fc, hexc('#3a1a5e'), smooth(1.12, .92, mo)); fc = mix(fc, hexc('#160a30'), smooth(.95, .75, mo)); c_ = mix(c_, fc, z); hm = hm * (1 - z) + z * (.0008 * n2 - .0012 * fo); em = em * (1 - z)[:, None]
    ea = np.exp(-(np.linalg.norm((np.c_[X, q[:, 1:]] - V(.236, .026, -.004)) / V(.034, .036, .030), axis=1)) ** 2); c_ = mix(c_, hexc('#c7a2ea'), ea * .6)
    on, D, G, hz = storm_eye(P, SP, SN, .078); c_ = mix(c_, hexc('#ffd0a0'), hz * .38 * (1 - on)); em = em + hexc('#ff9a4a') * (hz * .16 * (1 - on))[:, None]; c_ = mix(c_, D, on); em = mix(em, G, on); hm = hm * (1 - .8 * on); return c_, hm, ro, em
K._skin = skin; _pal = K._pal
def palpaint(p, t, x, P, N, wob=0.):
    if p is K.pals['puff_']: n1 = noise3(P, 14., 3) - .5; c_ = ramp(['#c9c6f6', '#8f82de', '#5a4cc0', '#38349a'], np.clip(t + .4 * n1, 0, 1)); return c_, 0 * n1, np.ones(len(P)), hexc('#8f7cff') * np.full(len(P), .06)[:, None]
    return _pal(p, t, x, P, N, wob)
K._pal = palpaint
# ------------------------------------------------------------ pose: up on its hind legs. One hand still on the tummy, the other thrown up, and it stares at you
borrow(G_, GP, 'rm', 'eul', 'Rig'); G = Rig()
for n, v in dict(hips=[-.62, .10, .03], spine=[-.10, .02, .02], chest=[-.08, .02, .02], neck=[.26, .08, .0], head=[.40, .16, .10], jaw=[0, 0, 0], tail0=[.3, .2, 0]).items(): G.set(n, v)
HIP = {c_: G.at_('hips', A_ * V(m, 1, 1)) for c_, m in (('R', 1), ('L', -1))}
for c_, m, dz, dx in (('R', 1, .10, .05), ('L', -1, .06, .06)):
    G.ik('ba', 'bb', c_, (A_, N_, F_), 'hips', (HIP[c_][0] + dx * m, .070, HIP[c_][2] + dz), (.5 * m, 0, 1.), (.4, 0, 1)); G.turn('bc' + c_, rot(0, 18 * m))
def reach(c_, tgt, pole, dors): m = V(1 if c_ == 'R' else -1, 1, 1); G.ik('fa', 'fb', c_, (S_, E_, W_), 'chest', tgt, pole, (1, 0, -.35)); G.turn('fb' + c_, G.fr(G.end - G.mid, V(*dors)) @ G.fr((W_ - E_) * m, V(0, .1, 1.)).T)
TM = G.at_('chest', K.hit(V(.0, .350, .0), V(.62, -.10, 1.))[0]); reach('R', TM + V(.050, -.005, .062), (1, -.5, .0), (.35, .1, 1.)); SH = G.at_('chest', S_ * V(-1, 1, 1)); reach('L', SH + V(-.200, .185, .085), (-1, -.9, -.1), (-.2, -.3, 1.))
K.pose = {n: list(map(float, v)) for n, v in G.p.items()}
borrow(G_, GP, 'back'); b.bone('perch', 'root', V(0, 0, 0)); SW_ = G.at_('chest', SP); SWN = G.g('chest')[0] @ SN
for j, (dx, dy, l) in enumerate(((-.9, .35, .20), (.9, .45, .17), (-.95, -.40, .15), (-.15, -1.0, .15), (.55, -.85, .13))): d = unit(V(dx, dy, .75)); a = SW_ + d * .050 + SWN * .014; lightning(strike(a, a + d * l, (0, 0, 0), .11, .0034, 41 + j, 1 if j < 2 else 0, 0, (1., .05)), 'chest', back('chest'))  # pop
CT_ = G.at_('head', h(0, .414, -.080))
for j, an in enumerate((-50, 5, 60)): d = unit(V(np.sin(np.radians(an)), np.cos(np.radians(an)), .15)); lightning(strike(CT_ + d * .02, CT_ + d * .10, (0, 0, 0), .13, .0022, 61 + j, 0, 0, (1., .05)), 'head', back('head'))
from wonder import wonder
wonder(K, ends=[air.fade, ('halo', -.10, 1.)], into='mist', trace='sparks', colors=['#1d1b5e', '#8272d8', '#ffbe6a'], heart=(0, .40, .0), power='chest', reach=.22)
borrow(G_, GP, 'relax'); _dn = K.done
def done_(out, *a, **k): import wonder as W_n; r = _dn(out, *a, **k); g, V_b = W_n.load(out); relax(g, V_b, 5); W_n.store(out, g, V_b); return r
K.done = done_
K.save(res=.0045, tris=44000)
