"""ELECTRIC L2. OCTEMPEST, the horse the storm came in on.
Power: the lightning in his great chest. Nobody holds reins on him: from there light runs down into eight legs, four of them so fast that they are nothing but light.
One idea: he is so fast that each stride is still there when the next one begins: four legs of night, four of light.
Impossible body: eight legs that open like a fan; mane and tail are two weather fronts that try to keep up.
Face: long, noble, awake; deep amber eyes under a white star, no anger in them.
Differs from the class: the highest and longest, all stretched forward; 07 is a wedge with its head down, he is an arch with his head up; the only one with legs of light.
Motif: the stride, one curve again and again. 60 deep blue, 20 silver violet, 15 white light, 5 yellow gold."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from electric_a_kit import *
from wonder import wonder
K = Beast('electric_L2'); GLOW = '#9fb8ff'; F = Volt(K, ('#4a7cff', '#e8f0ff')); g = np.random.default_rng(22)
S, L, H = 1.66, .70, .80; K.lift = .30
K.quad(S=S, L=L, H=H, neck=[(0, 1.70, .72), (0, 2.05, .98), (0, 2.22, 1.22)], head=(0, 2.20, 1.42), tail=[(0, 1.60, -.86), (0, 1.66, -1.02), (0, 1.62, -1.20), (0, 1.54, -1.40), (0, 1.46, -1.60), (0, 1.40, -1.80)], tr=(.075, .06, .05, .04, .03, .010), nr=(.345, .275, .185), limb=1.22, wide=1.26, deep=1.24, paw=1.15, hoof=True, waist=.86)
b, B = K.b, K.b.bone; h = K.h
K.long(ml=.80, mw=1.0, deep=1.05, brow=1.0, nose=1.10, cheek=1.12); b.cap('head', h(0, .10, .16), h(0, .0, .52), .055 * H, .046 * H, .05 * H); b.cap('head', h(.050, .085, .235), h(.165, .110, .105), .028 * H, .030 * H, .03 * H); b.cap('head', h(.085, -.070, .28), h(.150, -.050, .06), .020 * H, .036 * H, .03 * H)
b.ell('chest', V(0, 1.40, .66), V(.30, .33, .26), .10); b.ell('chest', V(.11, 1.33, .80), V(.13, .19, .11), .05); b.ell('hips', V(.17, 1.46, -.62), V(.21, .30, .33), .10); b.ell('chest', V(.21, 1.46, .44), V(.14, .33, .23), .07)
for q0, q1, r in ((V(0, 1.84, .56), V(0, 2.26, .84), .17), (V(0, 2.26, .84), V(0, 2.36, 1.14), .125)): b.cap('neck', q0, q1, r, r * .86, .10)      # the crest of a stallion
b.cap('neck', V(.085, 1.62, .86), V(.085, 2.06, 1.16), .085, .060, .05)
b.ell('spine', V(0, 1.475, .02), V(.285, .300, .60), .14)      # one deep barrel from breast to hip
K.ear((.085, .140, -.03), (.125, .310, .03), .058, face=(.3, .0, 1.)); K.freeze()
# the front of the storm: small heads of cloud along the crest, from which the mane stands up
i0 = len(b.p); CR = even(catmull([V(0, 2.50, 1.36), V(0, 2.52, 1.14), V(0, 2.42, .84), V(0, 2.12, .54), V(0, 1.90, .26), V(0, 1.82, -.04)], 100), 26)
EG = unit(V(.78, .02, .62)); ER = .060 * H; EC = seat(K, h(.03, .045, .17), EG, ER, .85); b.cap('head', h(.065, .105, .260), h(.170, .115, .090), .026 * H, .034 * H, .03 * H); socket(K, 'head', EC, EG, ER, (1.0, .60), lid=1.20, k=.03); K.freeze(); ball_eye(F, 'eye_', EC, EG, ER, ('#3a2408', '#e8a01c', '#fff0b0'), rim='#0c0a1e', white='#0c0e28', pupil=(.56, .36), size=1.0, glow=.75)
Fl = Fleece(F, {'top': ('#26306e', '#4c5cae', '#8493dc', '#c2ccf8', '#ffffff'), 'low': ('#141a48', '#28347a', '#4a5ab0', '#7c8cd8', '#b8c4f6')})
for i, p in enumerate(CR):
    bn = 'head' if i < 4 else 'neck' if i < 17 else 'chest'
    for x, sz, pal in ((0, .30, 'top'), (.9, .30, 'low')): q, n = K.hit(p - V(0, .30, .06), V(x, 1, .1), .8); Fl.tuft(q, n, (0, .4, -1), sz * lerp(.75, 1.25, np.sin(np.pi * i / 25)), pal, bn, mirror=x > 0, dome=.26, stand=.8)
# ------------------------------------------------------------ weather fronts: mane and tail
CP = ('#12163c', '#26306e', '#4c5cae', '#93a2e2', '#e9eeff'); HH = 1.62; W0 = np.linalg.norm(np.diff(CR, axis=0), axis=1).sum(); PC = np.vstack([CR, CR[-1] + np.linspace(0, 1, 9)[1:, None] * V(0, -.02, -.80)]); PC = even(PC, 34); W0 = np.linalg.norm(np.diff(PC, axis=0), axis=1).sum()
rise = lambda x: .02 + .42 * max(0., x - 1.25); tw = lambda x, y1, r, l=.95: ((x, rise(x)), (x + l * (y1 - rise(x)), y1 + .5 * rise(x)), r, r * .80); SG = [((.05, .05), (1.25, .05), .10, .13), ((1.25, .05), (W0 - .20, rise(W0 - .20) + .14), .13, .09)] + [tw(x, y, r) for x, y, r in ((.08, .56, .11), (.26, .92, .14), (.50, 1.18, .17), (.80, 1.22, .19), (1.10, 1.02, .19), (1.40, .76, .18), (1.70, .50, .15), (1.98, .28, .12))]
B('veil1', 'neck', V(0, 2.1, .75)); q = np.linspace(0, 1, 34)
F.glass('maneA', softcloud(SG, W0, HH, CP, 5, 1200, puff=.15, foot=0., inner=veins([flashes((.30, .12), (1.45, .78), .13, 3), flashes((1.25, .16), (2.10, .52), .13, 9, 1)], '#6f94ff')), 1024); F.glass('maneB', softcloud([(a, b_, r0 * .9, r1 * .8) for a, b_, r0, r1 in SG], W0, HH, CP, 13, 1000, puff=.15, foot=0., inner=veins([flashes((.60, .14), (1.70, .66), .13, 21, 1)], '#6f94ff')), 1024)
for nm, a, dx, mir in (('maneA', 0, 0, False), ('maneB', 36, .06, True)): d = unit(V(np.sin(np.radians(a)), .86 * np.cos(np.radians(a)), -.62)); F.pane(nm, sail(PC + V(dx, -.06, 0), np.tile(d, (34, 1)), np.full(34, HH), .12 if a else 0, 10, V(1, 0, 0)), np.stack(np.meshgrid(q, np.linspace(0, 1, 10), indexing='ij'), -1), 'veil1', mir)
TL = even(catmull([V(0, 1.64, -.72), V(0, 1.90, -1.02), V(0, 1.92, -1.50), V(0, 1.80, -2.05), V(0, 1.82, -2.70)], 100), 30); WT = np.linalg.norm(np.diff(TL, axis=0), axis=1).sum(); TG = [((.06, .62), (.40, .66), .06, .15), ((.40, .66), (.90, .64), .18, .23), ((.90, .64), (1.35, .70), .22, .13), ((1.35, .70), (WT - .10, .84), .12, .03), ((.70, .60), (1.15, .42), .15, .05), ((.95, .74), (1.40, .98), .12, .04)]
B('veil2', 'tail1', V(0, 1.7, -1.0)); ql = np.linspace(0, 1, 30)
for nm, a, sd in (('tailA', 90, 6), ('tailB', 25, 17)): F.glass(nm, softcloud(TG, WT, 1.2, CP, sd, 1000, puff=.13, foot=.25, torn=.30, rain=.6 if a == 90 else 0., inner=veins([flashes((.35, .68), (1.10, .58), .12, sd, 2)], '#6f94ff')), 1024); d = V(np.cos(np.radians(a)), np.sin(np.radians(a)), 0); F.pane(nm, TL[:, None] + d[None, None] * (np.linspace(0, 1, 10) * 1.2 - .64)[None, :, None], np.stack(np.meshgrid(ql, np.linspace(0, 1, 10), indexing='ij'), -1), 'veil2')
# ------------------------------------------------------------ four legs of light: the stride that is still there
def p_leg(p, t, x, P, N): k_ = smooth(.26, .98, t + .05 * (noise3(P, 6., 2) - .5)); c = ramp(['#28307a', '#2f49c4', '#5c9cff', '#bfe0ff', '#ffffff'], np.clip(k_ + .06 * N[:, 1] * k_, 0, 1)); return c, 0 * t, 0 * t + .75, c * np.clip(.95 * k_, 0, 1)[:, None]      # night at the hip, light at the foot, without a seam
F.fn('lleg', p_leg); LJ = {}
tone_ = lambda v: np.clip(1.08 - v[:, 1] / (S * .92), 0, 1)
for n_, J, par, rr_ in (('g', K.fr, 'chest', (.115, .064, .040, .026)), ('k', K.bk, 'hips', (.140, .072, .040, .026))):
    J = [V(j[0] * .92, j[1], j[2] + (-.16 if n_ == 'g' else .16)) for j in J]; J[3][1] = .0; LJ[n_] = J; p = par
    for i, c in enumerate('abc'): K.pair(n_ + c, p, J[i]); p = n_ + c
    a, k_, f_, e_ = J; e2 = e_ + V(0, .03, .03); hk = 1. if n_ == 'g' else 1.15      # clean slender limbs of light: one thigh, one shin, one cannon, round joints
    for bn_, p0, p1, rs in ((n_ + 'aR', a + V(0, .10, 0), k_, (.130 * hk, .122 * hk, .088 * hk, .062)), (n_ + 'bR', k_, f_, (.062, .072, .046, .036)), (n_ + 'cR', f_, e2, (.041, .031, .028, .012))):
        C_ = lerp(p0[None], p1[None], np.linspace(0, 1, 14)[:, None]); F.tube(C_, np.interp(np.linspace(0, 1, 14), [0, .30, .65, 1], rs), 'lleg', bn_, seg=18, mirror=True, raw=True, t=(float(tone_(p0[None])[0]), float(tone_(p1[None])[0])))
    for bn_, p_, r_ in ((n_ + 'bR', k_, .0625), (n_ + 'cR', f_, .0415)): F.tube([p_ + V(0, np.cos(q_) * r_, 0) for q_ in np.linspace(0, np.pi, 10)], [max(.0005, r_ * np.sin(q_)) for q_ in np.linspace(0, np.pi, 10)], 'lleg', bn_, seg=18, mirror=True, raw=True, t=(float(tone_(p_[None])[0]),) * 2)
    for an, l_ in ((-.55, .20), (.10, .15)): d_ = V(.25 * np.sin(an * 3), -np.cos(an), -.75 + np.sin(an)); F.tube(F.zig(e2 + V(0, .02, 0), e2 + unit(d_) * l_, .10, 60 + int(an * 10), 3), [.0085, .005, .001], 'vcore', n_ + 'cR', seg=5, m=14, mirror=True)      # no hoof: the light runs out into two fine sparks
# ------------------------------------------------------------ hide: night with a storm inside
LN = []
for (a_, c_, sd) in (((.24, 1.62, .42), (.16, 1.20, -.10), 1), ((.20, 1.60, -.40), (.24, 1.10, -.60), 2), ((.14, 1.98, .92), (.20, 1.62, .55), 3)):
    z = K.proj(even(F.zig(V(*a_), V(*c_), .20, 30 + sd, 5) * V(1.3, 1, 1), 180)); LN.append(np.c_[z, .0095 * (.2 + .8 * np.sin(np.pi * np.linspace(.02, .98, 180)))])
LN = np.vstack(LN); LT = cKDTree(LN[:, :3]); bolt_ = lambda A, N, q, P: (lambda d, j: (smooth(1.15, .7, d / LN[j, 3]), hexc('#eaf4ff'), .95))(*LT.query(A, workers=2)); bglow = lambda A, N, q, P: (lambda d, j: (np.exp(-(d / (LN[j, 3] * 6)) ** 2) * .6, hexc('#4a7cff'), .5))(*LT.query(A, workers=2))
star = lambda A, N, q, P: (smooth(.010, -.010, np.abs(q[:, 0]) - np.interp(q[:, 2], [.08, .20, .34, .50, .70], [.004, .040, .016, .022, .046])) * (q[:, 1] > -.05) * (q[:, 2] > .08), hexc('#eef2ff'), .10)
dapple = lambda A, N, q, P: (smooth(.60, .72, noise3(P, 9., 2)) * smooth(.9, 1.4, A[:, 1]) * smooth(.2, -.3, A[:, 2]) * .5, hexc('#6f7fd0'), .0)
K.coat('#3a469c', '#28307a', '#20276a', 'fur', .050, 1.5, marks=[dapple, star, K.m_head('#5a6cc0', (.14, -.06, .10), (.05, .07, .16), .5), K.m_head('#8fa0e0', (0, -.11, .74), (.08, .05, .07), .5), bglow, bolt_], legs='#232a6a', nose='#12133a', mouthc='#160f28', tone=.22, gap=.35)
_h0 = K._hard
def hard(k, P, sv, N, ed):
    if k == 2: e = smooth(.10, .0, P[:, 1]); c = mix(np.tile(hexc('#0f1238'), (len(P), 1)), hexc('#ffdf5a'), e * .8); return c, 0 * e, np.full(len(P), .5), hexc('#ffcf2e')[None] * (e * .7)[:, None]
    return _h0(k, P, sv, N, ed)
K._hard = hard
# ------------------------------------------------------------ the gallop: a wave of eight
K.pose = {'hips': [-.06, 0, 0], 'spine': [-.03, 0, 0], 'chest': [-.03, .05, 0], 'neck': [.12, .10, 0], 'head': [.26, .22, .03], 'tail0': [-.10, 0, 0]}
R = Rig(K); fj, bj = K.fr[3], K.bk[3]; T_ = lambda J, q_: V(q_ * J[0], 0, J[2] + .03)
lg_ = lambda q, tp, goal, turn, ge: R.leg([q[:-1] + c + q[-1] for c in 'abc'], tp, goal, turn, guess=ge)
gJ, kJ = LJ['g'][3], LJ['k'][3]; mr = V(-1, 1, 1); fl_ = lambda J: V(J[0], 0, J[2])
lg_('fR', T_(fj, 1), (.24, 1.12, 1.98), [-.30, 0, 0], (-1.35, 0, 0, .5)); lg_('fL', T_(fj, -1), (-.24, .74, 1.62), [.30, 0, 0], (-1.1, 0, 0, .9))
lg_('gR', fl_(gJ), (.25, -.06, 1.30), [-.25, 0, 0], (-.6, 0, 0, .4)); lg_('gL', fl_(gJ) * mr, (-.24, -.10, .52), [.35, 0, 0], (.1, 0, 0, .9))
lg_('bR', T_(bj, 1), (.25, .70, -1.95), [1.25, 0, 0], (1.1, 0, 0, .1)); lg_('bL', T_(bj, -1), (-.25, .34, -1.60), [.95, 0, 0], (.8, 0, 0, .1))
lg_('kR', fl_(kJ), (.24, -.08, -1.02), [.55, 0, 0], (.2, 0, 0, .1)); lg_('kL', fl_(kJ) * mr, (-.24, -.10, -.24), [.05, 0, 0], (-.6, 0, 0, .4))
wonder(K, trace='sparks', power=(0, 1.44, .86), reach=.8)
from solid import solid; solid(K)      # small holes must not dissolve into the skin
F.save(res=.0105, tris=66000)
