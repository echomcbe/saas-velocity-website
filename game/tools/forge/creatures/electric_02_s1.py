"""ELECTRIC 2, stage 1 (and the body plan of stage 2, electric_02_s2.py runs this file with STAGE 2).
RIBLIT, the smallest light on the river.
Power: one yellow lamp in the tip of its tail. When it is startled the lamp flashes, and it looks round to see who did that.
ONE IDEA: a scrap of the night river, no longer than a finger, that has caught one single reflection and will not let go of it.
CLEAR MARK of the family: the lamp at the tail. Here it is a drop of light that two buds hold fast; one stage later it dances loose between two crooked rays; grown up it is the lamp of the whole village.
Along its side the other lamps are there already, small and dark, not one of them lit yet.
RIBBUZZ (stage 2): all legs and no legs, too long for itself. The lamps come on in the wrong order, and every time the crest stands up it gets a shock from it.
Real animal behind it: the young electric eel, a thread with a big head that hangs in the roots and already hunts with tiny shocks.
SHAPE MOTIF: one line of light on moving water, an S that never stands still. COLOUR: teal water, magenta hem, one lamp gold."""
import os; YOUNG = 2 if globals().get('RIB2') else 1; os.environ['STAGE'] = str(YOUNG)
import sys, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from forge import _field, field; from numba import njit
from fairykit import borrow
from eyes import alive
G_ = globals(); GP = 'electric_02'; GLOW = '#2f8f96'; S2 = YOUNG == 2
borrow(G_, GP, '_ray'); _ray = njit(fastmath=True)(_ray)
K = Beast(f'electric_02_s{YOUNG}'); b = K.b; B = b.bone; UP = V(0, 1, 0); X1 = V(1, 0, 0); K.shade = (.70, .74, .92)
for p_ in ('fin', 'silk', 'fan'): K.pal(p_, ['#123a5e', '#7a2a9a', '#ff5fb4'], rough=.72)
K.pal('ray', ['#0f4f55', '#8f1f66', '#e23a9b', '#ffd83a', '#fff3b0'], glow=(.0, .80), rough=.5); K.pal('tooth', ['#8a78d8', '#d8ccff', '#ffffff'], glow=(.05, .35), rough=.5); K.pal('globe', ['#ffb03a', '#ffe06a', '#fffbe0'], glow=.95, rough=.4); K.pal('core', ['#fffbe8', '#ffffff', '#ffffff'], glow=1.); K.pal('halo', ['#fff0c0', '#ffb84a', '#a97cff'], glow=.95)
# ------------------------------------------------------------ the line of the body, from the tail to the neck, in the middle plane (height, forward)
if S2: PTS, RAD, HC, H0, NB, SH_ = [(1.050, -.780), (.860, -.900), (.590, -.850), (.330, -.640), (.165, -.350), (.150, -.030), (.310, .200), (.560, .190), (.780, -.020), (1.000, -.130), (1.210, -.030), (1.330, .110)], [.014, .028, .044, .058, .070, .078, .080, .078, .074, .068, .062, .060], V(0, 1.420, .270), .47, 22, .82
else: PTS, RAD, HC, H0, NB, SH_ = [(.190, -.480), (.095, -.380), (.075, -.210), (.115, -.050), (.225, .050), (.365, .050), (.480, -.020), (.590, -.045)], [.010, .024, .037, .047, .054, .057, .055, .052], V(0, .715, .040), .37, 14, .62
PE = V(0, *PTS[-1]); K.serpent([tuple(PE + (V(0, *q) - PE) / SH_) for q in PTS], RAD, H=H0, head=tuple(HC), bones=NB, k=.025); H = K.H; h = K.h; c, e = K._c, K._e; K.nz = .30; K.nos = []
PA = K.path; PT_ = unit3(np.gradient(PA, axis=0)); PN = np.cross(PT_, X1); PN = PN * (1 if (PN[-1] @ V(0, .4, -1)) > 0 else -1); PR_ = K.prad; NP_ = len(PA); bone_i = lambda i: f's{min(NB - 1, int(i) // 3)}'; at = lambda u, A: np.array([np.interp(u * (NP_ - 1), np.arange(NP_), A[:, k]) for k in range(3)]); rad = lambda u: float(np.interp(u * (NP_ - 1), np.arange(NP_), PR_))  # PN: towards the back
TP, TT = PA[0], -PT_[0]
# ------------------------------------------------------------ head
if S2:  # lanky: a long nose, a jaw that hangs a little, one heavy fold over the eye
    e('head', (0, .020, -.060), (.185, .165, .240), .06); e('head', (0, .000, .180), (.130, .095, .230), .07); e('head', (0, -.010, .370), (.090, .060, .110), .05); e('head', (.115, -.045, -.020), (.080, .100, .150), .06); JR = rot(17); HG = V(0, -.070, .000); jq = lambda q: tuple(HG + JR @ (V(*q) - HG))
    e('jaw', jq((0, -.120, .120)), (.115, .046, .190), .05, JR); e('jaw', jq((0, -.115, .310)), (.075, .034, .120), .04, JR); b.cut('jaw', h(*(HG + rot(8.5) @ V(0, -.004, .300))), V(.230, .020, .270) * H, .012 * H, rot(8.5)); EY, ER, D0 = V(.1210, .0720, .1150), .0880, unit(V(.74, .14, .66))
    c('head', (.040, .080, .330), (.095, .150, .170), .018, .030, .05); c('head', (.095, .150, .170), (.155, .170, .000), .030, .026, .05)
else:  # a round tadpole head, all eyes, and one small round hole of a mouth
    e('head', (0, .020, -.010), (.300, .255, .300), .06); e('head', (0, -.060, .200), (.190, .130, .150), .08); e('jaw', (0, -.165, .150), (.125, .060, .130), .05); e('head', (.170, -.050, .060), (.130, .130, .160), .07); EY, ER, D0 = V(.2050, .0500, .1650), .1280, unit(V(.66, .06, .75))
LK = ER / .064; U0 = unit(np.cross(UP, D0)); V0 = np.cross(D0, U0); b.cut('head', h(*(EY + D0 * ER * .85)), V(.92, .84, .52) * ER * H, .022 * H, np.stack([U0, V0, D0], 1)); b.ell('head', h(*EY), V(1, 1, 1) * ER * H, .003 * H)
def onball(x, y, k=1.): x, y = x / ER, y / ER; return EY + (U0 * x + V0 * y + D0 * np.sqrt(max(0., 1 - x * x - y * y))) * ER * k
def lid(pts, r_, k, sm):
    Q = catmull([onball(x * LK, y * LK, k) for x, y in pts], 17)
    for i in range(16): t = np.sin(np.pi * (i + .5) / 16) ** .5; c('head', Q[i], Q[i + 1], r_ * LK * (.60 + .40 * t), r_ * LK * (.60 + .40 * t), sm * LK)
if S2: lid([(-.055, .000), (-.034, .013), (.000, .023), (.034, .029), (.056, .022)], .0115, 1.03, .010); lid([(-.055, -.010), (-.030, -.034), (.002, -.043), (.034, -.035), (.056, .004)], .0100, 1.02, .010)
else: lid([(-.055, .012), (-.036, .036), (.000, .048), (.036, .038), (.056, .012)], .0085, 1.02, .010); lid([(-.055, -.012), (-.034, -.037), (.002, -.047), (.036, -.037), (.056, -.010)], .0085, 1.01, .010)
A1 = b.arrays(); fz = lambda x, y: float((_ray(A1, h(x, y, .04), V(0, 0, 1.), .8)[0][2] - K.hc[2]) / H)
if S2: MO = None; K.my = lambda P: K.hc[1] + (HG[1] - np.tan(np.radians(8.5)) * (K.hp(P)[:, 2] - HG[2])) * H; K.mz = (9., 9.1)
else: MO = V(0, -.105, fz(0, -.105)); b.cut('jaw', h(*(MO + V(0, 0, .010))), V(.050, .046, .062) * H, .016 * H); K.my = lambda P: np.full(len(P), K.hc[1] - .105 * H); K.mz = (9., 9.1)
b.ell('s0', TP + TT * .012, V(.030, .036, .030) if not S2 else V(.020, .024, .020), .02)  # the drop at the end of the tail
K.dec.append(dict(o=h(*(EY + D0 * ER)), d=D0, z=ER * .6 * H))
borrow(G_, GP, 'eyeballs', change={'eyeballs': [("g = unit(lerp(V(.80 * m, .10, .80), EYEC, .80 if m * EYEC[0] > 0 else .10))", "g = unit(V((.52 if S2 else .42) * m, .02, .86))"), ("RI, PU = 40., 6.5", "RI, PU = (72., 15.) if S2 else (74., 30.)"), ("y * 80. / (RI * .78)", "y * 80. / (RI * .62 if S2 else 34.)"), ("pupil=(PU / RI, .80)", "pupil=(PU / RI, .62 if S2 else 34. / RI)"), ("top=.27", "top=(.40 if S2 else .62)")]})
K._eyes = eyeballs; K.freeze(); K.hit = lambda o, d, far=.7: _ray(K.base, np.asarray(o, float), np.asarray(unit(d), float), float(far)); BASE = b.arrays()
# ------------------------------------------------------------ teeth, and the two rays that hold the lamp
g_ = np.random.default_rng(4)
if S2:
    for sg, bn_, zs in ((-1, 'head', (.440, .385, .320, .240, .160)), (1, 'jaw', (.400, .335, .260, .180))):  # needles that have not sorted themselves out yet
        for j, z_ in enumerate(zs):
            m_ = HG + rot(8.5) @ V(0, 0, z_); q, n = K.hit(h(0, m_[1] + .034 * -sg, z_ * .55), V(.9 * (.10 + j * .30), 0, 1.), .5); q = q - n * .006; l = .055 * H * g_.uniform(.7, 1.4); d = unit(V(g_.uniform(-.25, .35), sg, .15)); K.hard2([q - d * .003, q + d * l * .5, q + d * l], [.0050, .0036, .0005], 'tooth', bn_, True, n=5, seg=6)
else:
    for x in (.012, .030): q = h(x, MO[1] + .034 - 6. * x * x, MO[2] - .022); K.hard2([q + UP * .004, q - UP * .004, q - UP * .012], [.0040, .0032, .0004], 'tooth', 'head', True, n=4, seg=6)
R1 = V(1, 0, 0); UT = np.cross(TT, R1); UT = UT * (1 if UT[1] > 0 else -1); LR = .072 if S2 else .034; LC = TP + (TT * .155 + UP * .030 + R1 * .030 if S2 else TT * .014)
if S2:
    for k, (w1, w2, l_) in ((1, (.085, .110, 1.)), (-1, (.075, .070, .72))): K.hard2([TP - TT * .02, TP + TT * .020 + R1 * k * .040, TP + TT * .100 * l_ + R1 * k * w1 * 1.15, TP + TT * .190 * l_ + R1 * k * w2 * 1.05 + UT * .02, TP + TT * .255 * l_ + R1 * k * w2 * .50 + UT * .035], [.015, .016, .013, .009, .0010], 'ray', 's0', False, flat=.65, n=26, seg=9)
else:
    for k in (1, -1): K.hard2([TP - TT * .030 + R1 * k * .016, TP - TT * .004 + R1 * k * .040, TP + TT * .030 + R1 * k * .043, TP + TT * .056 + R1 * k * .022 + UT * .006], [.0060, .0080, .0062, .0008], 'ray', 's0', False, flat=.6, n=16, seg=9)
if S2:
    b.bone('orb0', 's0', LC); a_ = np.linspace(-np.pi / 2, np.pi / 2, 15); sg = 22; v = np.array([V(np.cos(t) * np.cos(q), np.sin(t), np.cos(t) * np.sin(q)) for t in a_ for q in np.arange(sg) / sg * 6.2832]); f = np.array([t for i in range(14) for j in range(sg) for t in ([i * sg + j, (i + 1) * sg + j, i * sg + (j + 1) % sg], [i * sg + (j + 1) % sg, (i + 1) * sg + j, (i + 1) * sg + (j + 1) % sg])]); w = v[f[len(f) // 2]]; f = f if np.cross(w[1] - w[0], w[2] - w[0]) @ w.mean(0) > 0 else f[:, ::-1]; K.parts.append(((LC + v * LR, f, np.c_[np.full(len(v), 2 * K.T('globe') + .5), np.zeros(len(v))]), 8, 'orb0', False))
# ------------------------------------------------------------ fins: a hem of silk along the belly and the back
borrow(G_, GP, 'finpaint'); K.sheetfn = {'fin': finpaint, 'fan': finpaint, 'silk': lambda *a: finpaint(*a, vl=True)}
def ribbon(u0, u1, n, sd, hf, amp, wl, pal):
    cv, bn = [], []
    for u in np.linspace(u0, u1, n): p, nn, r = at(u, PA), unit(at(u, PN)) * sd, rad(u); t = (u - u0) / (u1 - u0); ht = hf(t); ph = 2 * np.pi * u / wl; a = amp * min(1., ht / .05); T = unit(at(u, PT_)); cv.append([p + nn * (r - .012), p + nn * (r + ht * .5) + X1 * a * .4 * np.sin(ph), p + nn * (r + ht * (1 + .14 * np.sin(ph * 1.7 + 1))) + X1 * a * np.sin(ph - .5) - T * ht * .25]); bn.append(bone_i(u * (NP_ - 1)))
    K.sheet(cv, bn, 0., 0., K.R(pal), 9, 1, (1, 0, 0), 1.); return len(K.sheets) - 1
env = lambda pk, a=.12, b_=.2: (lambda t: pk * float(smooth(0, a, t) * smooth(1, 1 - b_, t)) + .002)
if S2: ONE = [ribbon(.03, .90, 210, -1, env(.110), .050, .115, 'fin'), ribbon(.10, .62, 120, 1, env(.050, .3, .3), .024, .100, 'fin')]
else: ONE = [ribbon(.04, .88, 120, -1, env(.056), .020, .17, 'fin'), ribbon(.10, .93, 120, 1, env(.044, .2, .15), .016, .15, 'fin')]
def silk(pts, ws, n, tw):  # the brow line that one day will be two long ribbons
    vp = catmull([h(*q) for q in pts], n); cv, bn = [], []; K.pair('veil0', 'head', vp[0]); K.pair('veil1', 'veil0', vp[n // 2])
    for i in range(n): t = i / (n - 1); T = unit(vp[min(n - 1, i + 1)] - vp[max(0, i - 1)]); n1 = unit(V(.35, 1, .1) - T * (V(.35, 1, .1) @ T)); n2 = np.cross(T, n1); a = np.radians(tw * t + 30 * np.sin(t * 9)); d = n1 * np.cos(a) + n2 * np.sin(a); w = np.interp(t, np.linspace(0, 1, len(ws)), ws) * H; cv.append([vp[i] - d * w * .4, vp[i] + d * w * .1 + n2 * w * .10, vp[i] + d * w * .6]); bn.append('head' if t < .2 else 'veil0R' if t < .5 else 'veil1R')
    K.sheet(cv, bn, 0., 0., K.R('silk'), 9, 1, (1, 0, 0), 1.)
if S2: silk([(.050, .110, .300), (.115, .195, .130), (.200, .290, -.080), (.360, .400, -.260), (.470, .400, -.520), (.640, .540, -.720)], [.010, .070, .120, .150, .110, .004], 44, 100)
else: silk([(.085, .215, .160), (.120, .290, .080), (.190, .370, -.030), (.270, .400, -.170), (.320, .470, -.280)], [.010, .070, .100, .080, .004], 28, 60)
if S2:  # the crest: uneven rays that stand up when it is frightened, and it is often frightened
    CX = [(.30, .055), (.22, .150), (.14, .115), (.06, .260), (-.02, .190), (-.10, .340), (-.18, .230), (-.25, .270), (-.31, .080)]; CP = []; cv = []
    for z_, l in CX: q, n = K.hit(h(0, .02, z_), UP, .5); d = unit(V(0, 1, -.55 - .5 * (.3 - z_))); tip = q + d * l * H; CP.append((q, tip)); cv.append([q - UP * .010, lerp(q, tip, .5) - V(0, 0, .006), tip]); K.hard2([q - UP * .006, lerp(q, tip, .5), tip], [.0070, .0048, .0006], 'ray', 'head', False, n=9, seg=7)
    cw = []
    for i in range(len(cv)): cw.append(cv[i]); (cw.append([lerp(cv[i][0], cv[i + 1][0], .5), lerp(cv[i][1], cv[i + 1][1], .5) - UP * .004, lerp(lerp(cv[i][2], cv[i + 1][2], .5), lerp(cv[i][1], cv[i + 1][1], .5), .55)]) if i < len(cv) - 1 else None)
    K.sheet(cw, ['head'] * len(cw), 0., 0., K.R('fan'), 9, 2, (1, 0, 0), 1.); ONE.append(len(K.sheets) - 1)
NS = len(K.sheets); _sh = K._sheets
def sheets(*a):  # the fins in the middle exist once
    d = _sh(*a); n = len(d['v']) // 2; r = np.minimum((d['uv'][:, 1] * NS).astype(int), NS - 1); keep = ~((np.arange(2 * n) >= n) & np.isin(r, ONE)); f = d['f'][keep[d['f']].all(1)]; use = np.unique(f); m = np.zeros(2 * n, int); m[use] = np.arange(len(use)); d.update(v=d['v'][use], n=d['n'][use], uv=d['uv'][use], w=np.array(d['w'], np.float32)[use], f=m[f]); return d
K._sheets = sheets
# ------------------------------------------------------------ sparks
borrow(G_, GP, 'strike', 'lightning'); LIT = []
def arc(a, c_, amp, r_, seed, br, bn, tip=(1., .08)): q = strike(a, c_, (0, 0, 0), amp, r_, seed, br, 0, tip); lightning(q, bn, hw=5.); LIT.append(np.vstack([w for w, _ in q]))
if S2:
    arc(CP[3][1], h(0, .150, .270), .11, .0050, 21, 1, 'head', (.6, .5)); arc(CP[5][1], CP[3][1], .11, .0042, 22, 1, 'head', (.6, .6)); arc(CP[5][1], CP[5][1] + V(.05, .11, -.04), .12, .0036, 23, 1, 'head'); arc(CP[6][1], at(.90, PA) + unit(at(.90, PN)) * rad(.90), .11, .0040, 24, 1, 'head', (.6, .4))  # it shocks its own nose and its own neck
    for j, d in enumerate((V(.8, .7, .1), V(-.7, .6, -.3), V(.2, -.9, .3))): d = unit(d); arc(LC + d * LR * .8, LC + d * LR * 1.9, .12, .0036, 31 + j, 1, 'orb0')
else:
    for j, d in enumerate((V(.75, .55, -.45), V(-.70, .70, -.30), V(.10, -.30, -1.))): d = unit(d); arc(LC + d * .040, LC + d * .115, .13, .0024, 31 + j, 1, 's0')
LTR = cKDTree(np.vstack(LIT))
# ------------------------------------------------------------ paint: the river at night, and lamps that are not lit yet
PTr = cKDTree(PA); YEL, HOT, MAG, AMB = hexc('#ffcf2e'), hexc('#fff6cc'), hexc('#ff4fae'), hexc('#ff9a34'); NL = 13 if S2 else 7; LIT_ = {1: 1., 2: .35, 5: .9, 8: .55, 9: 1., 11: .25} if S2 else {}
K.coat('#158a92', '#0b5160', '#c8f4e0', 'slick', .05, nose=None, mouthc='#22124e', rough=.55); skin0 = K._skin
def skin(P, N):
    c0, hm, ro, em = skin0(P, N); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); x = np.abs(q[:, 0]); m1, m2 = noise3(P, 9., 4) - .5, noise3(P, 40., 3) - .5; d_, j = PTr.query(P, workers=-1); u = j / (NP_ - 1.) + ((P - PA[j]) * PT_[j]).sum(1) / (np.linalg.norm(PA[-1] - PA[-2]) * (NP_ - 1)); bk = ((P - PA[j]) * PN[j]).sum(1) / PR_[j]; hd = np.maximum(smooth(.93, 1.0, u), smooth(1.0, .7, np.linalg.norm(q / V(.36, .34, .50), axis=1)))
    f1 = noise3(P * V(1, .7, .7) + (m1 * .03)[:, None], 21., 3) - .5; f2 = noise3(P + 7., 44., 3) - .5; wa = np.clip(np.maximum(smooth(.05, .008, np.abs(f1)) * smooth(-.25, .1, m1), .5 * smooth(.05, .01, np.abs(f2))), 0, 1); dp = smooth(.55, .05, u)
    k = np.clip(.44 - .34 * bk + .50 * m1, 0, 1); c_ = ramp(['#06303e', '#0d6470', '#1ba3a4', '#5cd8c4', '#d2f6de'], k); c_ = mix(c_, ramp(['#141c50', '#2b3d98', '#4f58cc', '#8a6ede', '#d68ad0'], k), dp * .70); c_ = mix(c_, hexc('#7fe8dc'), wa * .30); hm = .0014 * f1 + .0008 * f2 + .0008 * wa; ro = np.full(len(P), .55); em = hexc('#28e0c8') * (wa * .05)[:, None]
    fo = smooth(.25, .0, np.abs(((u * (64 if S2 else 34) + .4 * m1) % 1) - .5) * 2) * smooth(.1, -.5, bk) * (1 - hd); c_ = c_ * (1 - .22 * fo)[:, None]; hm = hm - .0012 * fo
    # the row of lamps on the side: rings of pale skin with a dark glass in the middle. A few are on, in no order at all
    ul = (u - .10) / .78 * NL; g = np.floor(ul); z = (ul - g - .5) / NL * .78 * (NP_ - 1) * np.linalg.norm(np.diff(PA, axis=0), axis=1).mean(); r0 = PR_[j]; a_ = (bk - .30) * r0; rr = np.hypot(z, a_) / (.0165 if S2 else .0115); on = (g >= 0) * (g < NL) * (1 - hd) * (A[:, 0] > r0 * .35); lit = np.zeros(len(P))
    for i, w in LIT_.items(): lit = np.where(g == i, w, lit)
    ring = on * np.exp(-((rr - 1.12) / .22) ** 2); gls = on * smooth(1.05, .80, rr); hal = on * np.exp(-(rr / 2.8) ** 2) * lit; c_ = mix(c_, hexc('#bff2dc'), ring * .60); c_ = mix(c_, mix(hexc('#0a2a44'), hexc('#2f7f9a'), smooth(.7, .2, np.hypot(z + .003, a_ - .003) / .0115)), gls * (1 - lit)); c_ = mix(c_, HOT, gls * lit); c_ = mix(c_, mix(AMB, MAG, .4), hal * .55); em = em + mix(AMB, MAG, .3) * (hal * .28)[:, None]; em = mix(em, mix(YEL, HOT, .5) * lit[:, None], gls * (lit > 0))
    if S2:  # under a lit lamp trembles its reflection
        for a0, w in ((.026, .020), (.040, .014), (.052, .009)): dq = on * smooth(1.6, .4, np.abs(a_ + a0 + .0012 * np.sin(z * 90 + g)) / .0032) * (np.abs(z) < w); c_ = mix(c_, YEL, dq * lit * .9); em = mix(em, YEL * .55, dq * lit)
    # head: dark above, pale below, a soft violet mouth
    fc = ramp(['#0a4152', '#0f7480', '#24aeac', '#74dcc8', '#d6f7e2'], np.clip(.50 - 1.5 * q[:, 1] - .20 * N[:, 1] + .6 * m1, 0, 1)); fc = mix(fc, hexc('#7fe8dc'), wa * .18); sd = np.linalg.norm(np.c_[x, q[:, 1:]] - EY, axis=1) - ER; fc = mix(fc, hexc('#0d2f52'), np.exp(-(np.clip(sd, 0, None) / .030) ** 2) * .55); fc = fc * (1 - .55 * np.exp(-np.clip(sd, 0, None) / .009))[:, None]
    if S2: w_ = q - HG; GN = rot(8.5) @ UP; GM = rot(8.5) @ V(0, 0, 1); md, me = w_ @ GM, w_ @ GN; ins = smooth(.10, .5, -np.sign(me) * (N @ GN)) * smooth(.040, .028, np.abs(me)) * smooth(.0, .04, md) * (md < .62)
    else: ins = smooth(1.10, .88, np.linalg.norm((q - MO - V(0, 0, .006)) / V(.052, .048, .068), axis=1)); md = -.6 * (q[:, 2] - MO[2]) + .1
    fc = mix(fc, ramp(['#8a5ad0', '#5a2fa8', '#2a1660'], np.clip(md / (.5 if S2 else .16), 0, 1)), ins)
    for i in range(3): gx = .30 + .045 * i; gd = np.abs(-q[:, 2] - (.10 if S2 else .13) - .040 * i + .8 * (q[:, 1] + .02) ** 2) - .0075; gi = smooth(.004, -.002, gd) * smooth(.085, .055, np.abs(q[:, 1] + .02)) * (x > .06); fc = mix(fc, hexc('#fff0b0'), gi); em = em + hexc('#ffc23a') * (gi * .55 + .10 * np.exp(-np.clip(gd, 0, None) / .02) * smooth(.12, .05, np.abs(q[:, 1] + .02)) * (x > .06))[:, None] * hd[:, None]  # gills
    c_ = mix(c_, fc, hd); em = mix(em, hexc('#a67cff') * (ins * .30)[:, None] + em, hd)
    # the lamp at the tail lights up the whole end of the body from inside
    dl = np.linalg.norm(P - LC, axis=1); tp = smooth(.050, .030, dl) * (not S2) + smooth(.045, .020, np.linalg.norm(P - TP - TT * .012, axis=1)) * S2; hz = np.exp(-(dl / (.26 if S2 else .13)) ** 1.5); c_ = mix(c_, hexc('#ffb05a'), hz * .55 * (1 - hd)); em = em + AMB * (hz * .26 * (1 - hd))[:, None]; c_ = mix(c_, HOT, tp); em = mix(em, mix(YEL, HOT, .45) * .95, tp)
    lt = np.exp(-(LTR.query(P, workers=-1)[0] / .05) ** 1.3); c_ = mix(c_, hexc('#ffe6b0'), lt * .22); em = em + hexc('#ffb84a') * (lt * .10)[:, None]; return c_, hm, np.clip(ro, .3, 1.), em
K._skin = skin
# ------------------------------------------------------------ pose: never straight. It looks at you over its own shoulder
if S2: K.pose = {**{f's{i}': [0, float(.13 * np.sin(i * .72 + .4)), float(.17 * np.sin(i * .72 + 1.3))] for i in range(1, NB)}, 'head': [.10, .22, -.16], 'jaw': [.05, 0, 0], 'veil0R': [0, .1, .1], 'veil0L': [.1, 0, .15]}
else: K.pose = {**{f's{i}': [0, float(.12 * np.sin(i * .85 + .2)), float(.14 * np.sin(i * .85 + 1.2))] for i in range(1, NB)}, 'head': [.05, .16, .15], 'jaw': [.05, 0, 0]}
K.lift = .10
from wonder import wonder
wonder(K, flow=['fin', 'silk'], ends=[('halo', -.10, 1.)], into='light', trace='ripples', colors=['#0b5160', '#e23a9b', '#ffcf2e'], heart=tuple(map(float, LC)), power=tuple(map(float, h(0, -.10, .42))), reach=.22 if not S2 else .35)
K.save(res=.0060 if S2 else .0036, tris=54000 if S2 else 36000)
