"""ELECTRIC 3, stage 1. CERVIGRUB, the spark that sleeps in the oak.
Power: one blue spark that goes round and round inside its belly. When it wakes up startled, the spark jumps out through the lit leaf on its cap.
ONE IDEA: the hollow oak left a night light burning, and the night light is a grub.
CLEAR MARK of the family: the oak leaf with a vein of lightning. Here it is one single leaf on an acorn cap, one stage later a few on crumpled wings, grown up a whole crown. And the two pincers.
Impossible body: skin like thin wax. A light circles in it, and every fold glows from inside where it passes.
Real animal behind it: the larva of the stag beetle, a fat pale C that eats rotten oak for years: golden head, six short legs in front, a row of breathing holes along the side.
SHAPE MOTIF: rolls, one after the other, biggest where it sits. COLOUR: wax and lilac, acorn gold, one cyan light."""
import os; os.environ['STAGE'] = '1'
import sys, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from forge import _field, _prim, field; from numba import njit, prange
from fairykit import borrow
from eyes import alive
G_ = globals(); GP = 'electric_03'; GLOW = '#8a7fd0'
borrow(G_, GP, '_ray', 'owner'); _ray = njit(fastmath=True)(_ray); owner = njit(parallel=True, fastmath=True)(owner)
K = Beast('electric_03_s1'); b = K.b; B = b.bone; rnd = np.random.default_rng(4); UP = V(0, 1, 0); K.shade = (.74, .70, .90)
K.pal('horn', ['#3a2220', '#8a5a26', '#d9a850', '#f6dfa0'], rough=.55); K.pal('leg', ['#7a4a2a', '#b98546', '#e8c98a'], rough=.6); K.pal('hair', ['#a8793a', '#e8c98a', '#fff0c8'], rough=.8); K.pal('stem', ['#5a3a20', '#8a6a34', '#a8954a'], rough=.8); K.pal('oak', ['#ffffff'])
K.pal('core', ['#d6fbff', '#f6ffff', '#f6ffff'], glow=1.); K.pal('halo', ['#9ff0ff', '#2fb8ff', '#2a4fe0'], glow=.85)
# ------------------------------------------------------------ a fat C that sits on its own behind. Rolls from the neck down to the tail
CR = catmull([V(0, y, z) for y, z in ((.735, .150), (.700, -.010), (.590, -.150), (.430, -.215), (.270, -.180), (.170, -.040), (.140, .130), (.165, .290))], 240); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(CR, axis=0), axis=1))]; NS = 10; RD = lambda u: float(np.interp(u, [0, .12, .30, .48, .64, .80, .92, 1.], [.150, .180, .228, .252, .240, .188, .125, .085]))
at = lambda u: np.array([np.interp(u * s_[-1], s_, CR[:, k]) for k in range(3)]); tn = lambda u: unit(at(min(1, u + .02)) - at(max(0, u - .02))); SG = [((i + .5) / NS) for i in range(NS)]; DY = -min(at(u)[1] - RD(u) for u in np.linspace(0, 1, 60)) - .012
at0 = at; at = lambda u: at0(u) + V(0, DY, 0); pit = lambda u: float(np.degrees(np.arctan2(-tn(u)[1], tn(u)[2]))); hl_ = s_[-1] / NS * .72
seg = lambda u: (tuple(at(u)), (RD(u) * 1.03, RD(u), hl_), pit(u))
HD = at(0.) + V(0, .055, .085); K.bug(head=(tuple(HD), (.120, .110, .110), 10), thorax=seg(SG[0]), abdomen=[seg(u) for u in SG[1:]], legs=[], H=.33, neck=.12, k=.03); GR = {}; mark = lambda n, i0: GR.setdefault(n, []).extend(range(i0, len(b.p)))
CV = np.array([at(u) for u in np.linspace(.02, .98, 60)]); b.chain('chest', [at(u) for u in (.02, .10)], [RD(.02) * .80, RD(.1) * .84], .05)
for i in range(1, NS): b.cap(f'tail{i - 1}', at(SG[i] - .05), at(SG[i] + .05), RD(SG[i] - .05) * .88, RD(SG[i] + .05) * .88, .02)  # the folds are not cut to the bone
GR['body'] = list(range(len(b.p))); H = K.H; h = K.h; c, e = K._c, K._e; K.nz = .30; K.nos = []
# ------------------------------------------------------------ head: a round golden capsule that wears an acorn cup, a small wedge of a mouth, two tiny pincers
i0 = len(b.p); e('head', (0, .020, .010), (.385, .350, .350), .05); e('head', (.200, -.110, .130), (.190, .180, .180), .07); e('head', (0, -.130, .270), (.170, .115, .130), .06); e('head', (.150, -.200, .270), (.075, .065, .080), .03); e('jaw', (0, -.225, .235), (.110, .055, .110), .03); mark('head', i0)
i0 = len(b.p); CU, CN = V(0, .200, -.110), unit(V(0, 1., -.45)); RC = align(CN); e('head', tuple(CU + CN * .030), (.350, .215, .350), .014, rot(-24)); mark('cup', i0); i0 = len(b.p)
EY, ER = V(.205, -.005, .235), .1300; LK = ER / .092; D0 = unit(V(.44, .0, .90)); U0 = unit(np.cross(UP, D0)); V0 = np.cross(D0, U0); borrow(G_, GP, 'onball')
def shell(cx, cy, rx, ry, out=1.10, tilt=0.):
    """Lids: a shell round the ball with one opening cut into it. cx, cy: middle of the opening, rx, ry: its half width and height, all in eye radii. tilt: degrees the outer corner stands higher."""
    a_ = np.radians(tilt); Q = np.stack([U0, V0, D0], 1); Q2 = np.stack([U0 * np.cos(a_) + V0 * np.sin(a_), V0 * np.cos(a_) - U0 * np.sin(a_), D0], 1); b.cut('head', h(*(EY + D0 * ER * .95)), V(1.0, .95, .70) * ER * H, .030 * H, Q); b.ell('head', h(*EY), V(1, 1, 1) * ER * out * H, .030 * H); b.cut('head', h(*(EY + (D0 * 1.05 + U0 * cx + V0 * cy) * ER)), V(rx, ry, .80) * ER * H, .012 * H, Q2); b.ell('head', h(*EY), V(1, 1, 1) * ER * H, .004 * H)
shell(0., -.28, .85, .56); mark('head', i0)
K.my = lambda P: np.full(len(P), K.hc[1] - .205 * H); K.mz = (.20, .50); K.dec.append(dict(o=h(*(EY + D0 * ER)), d=D0, z=.075 * H))
borrow(G_, GP, 'eyeballs', change={'eyeballs': [("RI, PU = 44., 15.", "RI, PU = 74., 36."), ("rough=.16", "rough=.5"), ("g = unit(V(.30 * m, -.05, .94))", "g = unit(V(.36 * m, -.20, .94))")]})
K._eyes = eyeballs; NP0 = len(b.p); K.freeze(); K.hit = lambda o, d, far=.7: _ray(K.base, np.asarray(o, float), np.asarray(unit(d), float), float(far)); BASE = b.arrays()[:NP0]; LAB = np.zeros(NP0, int); LAB[GR['head']] = 1; LAB[GR['cup']] = 2
# ------------------------------------------------------------ pincers, stub legs, thin gold bristles, the stalk with its one leaf
K.pair('pin', 'head', h(.130, -.200, .300)); K.hard2([h(.120, -.190, .270), h(.205, -.215, .400), h(.215, -.225, .520), h(.140, -.225, .630), h(.050, -.222, .665)], np.array([.058, .062, .050, .034, .004]) * H, 'horn', 'pinR', True, n=20, seg=10); K.hard2([h(.205, -.222, .500), h(.150, -.225, .520), h(.110, -.226, .545)], np.array([.030, .022, .003]) * H, 'horn', 'pinR', True, n=8, seg=8)
BEL = lambda u: unit(np.cross(V(1, 0, 0), tn(u)))
BEL_s = 1. if (at(.5) + BEL(.5) * .1)[2] > at(.5)[2] else -1.
for i, (u, bn) in enumerate(((.045, 'chest'), (.135, 'tail0'), (.225, 'tail1'))):  # six short legs with one hook each, folded on its chest
    d = unit(BEL(u) * BEL_s + V(.62, 0, 0)); p_, n_ = K.hit(at(u), d); q_ = p_ + d * .052 + V(.012, -.014, .0); t_ = q_ + unit(V(-.55, -.55, .35)) * .056; K.hard2([p_ - d * .020, p_ + d * .018, q_], [.030, .029, .021], 'leg', bn, True, n=16, seg=12); K.hard2([q_ - d * .006, lerp(q_, t_, .55) + d * .006, t_], [.0205, .0140, .0012], 'leg', bn, True, n=15, seg=12)
g_ = np.random.default_rng(3)
for i in range(26):
    u = g_.uniform(.06, .97); f = g_.uniform(.25, 1.25); d = unit(-BEL(u) * BEL_s * np.cos(f) + V(1, 0, 0) * np.sin(f)); p_, n_ = K.hit(at(u), d); l = g_.uniform(.022, .040); w_ = unit(n_ + tn(u) * .45 + V(0, -.2, 0)); bn = 'chest' if u < .1 else f'tail{min(NS - 2, int(u * NS) - 1)}'; K.hard2([p_ - n_ * .003, p_ + n_ * l * .5, p_ + n_ * l * .55 + w_ * l * .5], [.0026, .0018, .0002], 'hair', bn, p_[0] > .01, n=4, seg=4)
borrow(G_, GP, 'oakleaf', 'strike', 'lightning'); ST0, STN = K.hit(h(*CU), CN); B('veil0', 'head', ST0); ST1 = ST0 + CN * .070 + V(.012, 0, -.004); K.hard2([ST0 - CN * .012, ST0 + CN * .030 + V(.004, 0, .004), ST1], [.0150, .0100, .0085], 'stem', 'veil0', False, n=10, seg=8)
oakleaf(ST1 - CN * .006, unit(V(.52, .80, .10)), unit(V(-.35, .15, 1.)), .270, 'veil0', False, 25); LC = ST1 + unit(V(.52, .80, .10)) * .11
for j, (dx, dy, l) in enumerate(((-.9, .55, .070), (-.35, 1., .060))): d = unit(V(dx, dy, .35)); lightning(strike(ST1, ST1 + d * l, (0, 0, 0), .13, .0024, 70 + j, 1, 0, (1., .05)), 'veil0')
# ------------------------------------------------------------ the spark that goes round inside. Its way is a ring round the thickest roll
UC = .50; RC0, RT = at(UC), tn(UC); RX = V(1, 0, 0); RY = unit(np.cross(RT, RX)); RY = RY * (1 if RY[2] > 0 else -1); TH0 = np.radians(32)  # RY points to the front, the spark is just passing there
CY, ICE = hexc('#4fe6ff'), hexc('#eaffff'); hexr = lambda *q: ramp(list(q[:-1]), q[-1])
K.coat('#e8d8d0', '#b9a5cc', '#fff0dc', 'slick', .05, nose=None, mouthc='#2a1420', rough=.6); skin0 = K._skin
def skin(P, N):
    c0, hm, ro, em = skin0(P, N); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); X = np.abs(q[:, 0]); O = owner(BASE, P); lb = LAB[O[:, 0].astype(int)]; lb = np.where((lb == 0) & (q[:, 2] > .02) & (np.linalg.norm(q / V(.55, .52, .62), axis=1) < 1), 1, lb); n1, n2, n3 = noise3(P, 7., 4) - .5, noise3(P, 30., 3) - .5, noise3(P, 80., 2) - .5; Nm = np.c_[N[:, 0] * np.sign(P[:, 0] + 1e-9), N[:, 1:]]; ao = np.clip(field(BASE, A + Nm * .040) / .040, 0, 1); em = np.zeros((len(P), 3))
    # wax skin: cream on top, lilac in the folds, thin enough for the light behind it
    li = np.clip(.06 + .24 * N[:, 1] + .56 * ao + .40 * n1 + .05 * n2, 0, 1); c_ = ramp(['#3a2a6e', '#7058a6', '#a988bb', '#d9b0a8', '#f2cf9c'], li); hm = .0010 * n2 + .0006 * n3 - .0012 * smooth(.10, .02, np.abs(n1 + .3 * n2)) * smooth(.8, .3, ao); ro = np.full(len(P), .62)
    d_ = P - RC0; x_, y_, z_ = d_ @ RX, d_ @ RY, d_ @ RT; an = np.arctan2(x_, y_); back = (TH0 - an) % (2 * np.pi); tl = np.clip(1 - back / 4.6, 0, 1) * (back < 4.6); wv = z_ + .020 * np.sin(back * 2.3) * (1 - tl) + .012 * n2; bd = lb == 0
    w = .0050 + .024 * tl ** 2; tr = bd * smooth(1.2, .4, np.abs(wv) / w) * smooth(.0, .22, tl) * smooth(.02, .10, back); gl = bd * np.exp(-(np.abs(wv) / (.030 + .065 * tl)) ** 1.5) * tl ** 1.2; SPK = RC0 + (RX * np.sin(TH0) + RY * np.cos(TH0)) * RD(UC); ds = np.linalg.norm(P - SPK - 0 * RT, axis=1); sp = bd * smooth(.040, .018, ds); hs = bd * np.exp(-(ds / .085) ** 1.4); wide = bd * np.exp(-(np.linalg.norm(P - lerp(RC0, SPK, .55), axis=1) / .30) ** 3)
    fold = bd * smooth(.75, .25, ao); c_ = mix(c_, hexc('#7f9cf0'), wide * .28); c_ = mix(c_, hexc('#58c8ff'), np.clip(gl * .62 + hs * .80, 0, .92)); c_ = mix(c_, ICE, np.clip(tr * .85 + sp, 0, 1)); em = em + hexc('#4a7cff') * (wide * (.10 + .22 * fold))[:, None] + hexc('#2fb4ff') * (gl * .40 + hs * .55)[:, None] + ICE * (np.clip(tr * .45 + sp * .9, 0, 1))[:, None]
    # breathing holes: one small amber lamp on every roll
    for i in range(1, NS - 1): a_ = 1.32; pd = at(SG[i]) + (V(1, 0, 0) * np.sin(a_) - BEL(SG[i]) * BEL_s * np.cos(a_)) * RD(SG[i]); dd = np.linalg.norm(A - pd, axis=1); m = bd * smooth(.0165, .0120, dd); rg = bd * np.exp(-((dd - .019) / .0055) ** 2); c_ = mix(c_, hexc('#7a4a3a'), rg * .75); c_ = mix(c_, hexc('#ffc060'), m); em = mix(em, hexc('#ffa030') * .55, m) + hexc('#ff9a3a') * (bd * np.exp(-(dd / .034) ** 2) * .10)[:, None]; hm = hm + .0035 * rg
    # head capsule: polished acorn, dark round the eyes and the mouth
    z = lb == 1; gr = noise3(np.c_[q[:, 0] * 16, q[:, 1] * 3.5, q[:, 2] * 5], 1., 3) - .5; hc = ramp(['#5a2c22', '#9a5a2a', '#cf8f3e', '#efc877'], np.clip(.42 + .34 * N[:, 1] + .22 * ao - .14 + .55 * gr + .5 * n1, 0, 1)); sd_ = np.linalg.norm(np.c_[X, q[:, 1:]] - EY, axis=1) - ER; hc = hc * (1 - .62 * np.exp(-np.clip(sd_, 0, None) / .020))[:, None]; hc = mix(hc, hexc('#4a2320'), np.exp(-(np.clip(sd_ - .01, 0, None) / .045) ** 2) * .40); mz = smooth(-.10, -.20, q[:, 1]) * smooth(.24, .36, q[:, 2]); hc = mix(hc, hexc('#4a2320'), mz * .55); c_ = np.where(z[:, None], hc, c_); em = np.where(z[:, None], 0., em); hm = np.where(z, .0010 * gr, hm); ro = np.where(z, .52, ro)
    # the cup: rows of small overlapping scales
    z = lb == 2; r = q - CU; y2 = r @ CN; rv = r - y2[:, None] * CN; al = np.arctan2(np.linalg.norm(rv, axis=1) / .350, np.clip(y2 - .02, 0, None) / .235) + np.clip(.02 - y2, 0, None) / .20; rw = al / (np.pi / 2) * 6.0 + .55 * n1; ro_ = np.floor(rw); nn = np.maximum(5, np.round(6 + 5.2 * ro_)); a2 = np.arctan2(rv[:, 0], rv[:, 2]) / (2 * np.pi) * nn + .5 * (ro_ % 2); u_ = (a2 % 1) - .5; v_ = rw - ro_; sc = np.clip(1.10 - np.abs(u_) * (1.35 + 1.5 * v_) - .75 * v_, 0, 1); tpz = smooth(.55, .90, v_) * (sc > .05); cc = ramp(['#1c1230', '#3f2c4c', '#6e4c4a', '#a87c50', '#d8b27a'], np.clip(.06 + .52 * smooth(.0, .75, sc) + .20 * N[:, 1] + .9 * n1 + .35 * n2 + .18 * tpz, 0, 1)); c_ = np.where(z[:, None], cc, c_); em = np.where(z[:, None], 0., em); hm = np.where(z, .0085 * smooth(.0, .7, sc) + .0015 * n2, hm); ro = np.where(z, .85, ro)
    dl = np.linalg.norm(P - LC, axis=1); lt = np.exp(-(dl / .16) ** 1.5) * (lb > 0); c_ = mix(c_, hexc('#a8eaff'), lt * .26); em = em + hexc('#2fa8ff') * (lt * .14)[:, None]; return c_, hm, np.clip(ro, .3, 1.), em
K._skin = skin; _pal0 = K._pal
def palpaint(p, t, x, P, N, wob=0.):
    if p is K.pals['oak']: n = noise3(P, 14., 3) - .5; f = np.abs(((t * 5.2 - x * .9) % 1) - .5) * 2; vn = np.maximum(smooth(.16, .02, x), smooth(.80, .97, f) * (x < .8) * .8); c_ = ramp(['#ffe58a', '#f6b53f', '#e07a3a', '#b0447a'], np.clip(.05 + .75 * t + .4 * n + .20 * x, 0, 1)); c_ = mix(c_, hexc('#d6fbff'), vn * .80); return c_, .001 * vn, np.full(len(P), .75), c_ * .14 + CY * (vn * .50)[:, None]
    return _pal0(p, t, x, P, N, wob)
K._pal = palpaint
# ------------------------------------------------------------ pose: about to nod off, the head sinks to one side
K.pose = dict(chest=[.06, .10, .05], head=[.16, .14, .13], jaw=[0, 0, 0], tail0=[-.02, -.03, -.02], tail1=[-.02, -.03, -.02], tail6=[-.05, .10, 0], tail7=[-.08, .12, 0], tail8=[-.10, .14, 0], veil0=[.0, .1, -.08])
from wonder import wonder
wonder(K, colors=['#1a1038', '#6a4bb0', '#7df0ff'], ends=[('halo', -.10, 1.)], into='sparks', trace='sparks', heart=tuple(map(float, lerp(RC0, SPK if 'SPK' in G_ else RC0 + RY * .15, .5))), power=tuple(map(float, RC0 + (RX * np.sin(TH0) + RY * np.cos(TH0)) * RD(UC))), reach=.20)
K.save(res=.0045, tris=40000)
