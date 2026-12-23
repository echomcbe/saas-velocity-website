"""ELECTRIC L2. OCTEMPEST, the horse the storm came in on.
Power: the harness of cloud on his chest, sewn with lightning. Since the knot was undone nobody holds the reins: from there light runs down into eight legs, and the road under him turns to lightning.
One idea: he is so fast that each stride is still there when the next one begins: four legs of night, four of light.
Impossible body: eight legs that open like a fan; mane and tail are two weather fronts that try to keep up.
Face: long, noble, awake; eyes like headlights over a white star, no anger in them.
Differs from the class: the highest and longest, all stretched forward; 07 is a wedge with its head down, he is an arch with his head up; the only one with legs of light.
Motif: the stride, one curve again and again. 60 deep blue, 20 silver violet, 15 white light, 5 yellow gold."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from electric_a_kit import *
from wonder import wonder
K = Beast('electric_L2'); GLOW = '#9fb8ff'; F = Volt(K, ('#4a7cff', '#e8f0ff')); g = np.random.default_rng(22)
S, L, H = 1.66, .64, .80
K.quad(S=S, L=L, H=H, neck=[(0, 1.66, .66), (0, 1.94, .92), (0, 2.12, 1.12)], head=(0, 2.17, 1.26), tail=[(0, 1.60, -.86), (0, 1.66, -1.02), (0, 1.62, -1.20), (0, 1.54, -1.40), (0, 1.46, -1.60), (0, 1.40, -1.80)], tr=(.075, .06, .05, .04, .03, .010), nr=(.25, .185, .140), limb=1.12, wide=1.04, deep=1.12, paw=1.05, hoof=True, waist=.84)
b, B = K.b, K.b.bone; h = K.h
K.long(ml=.80, mw=1.0, deep=1.05, brow=1.0, nose=1.10, cheek=1.12); b.cap('head', h(0, .10, .16), h(0, .0, .52), .055 * H, .046 * H, .05 * H); b.cap('head', h(.050, .085, .235), h(.165, .110, .105), .028 * H, .030 * H, .03 * H); b.cap('head', h(.085, -.070, .28), h(.150, -.050, .06), .020 * H, .036 * H, .03 * H)
b.ell('chest', V(0, 1.38, .62), V(.23, .27, .20), .10); b.ell('hips', V(.13, 1.42, -.58), V(.17, .26, .28), .10); b.ell('chest', V(.15, 1.40, .40), V(.13, .28, .20), .09)
K.ear((.085, .150, -.03), (.150, .420, -.02), .050, face=(.3, .0, 1.)); K.freeze()
# the front of the storm: small heads of cloud along the crest, from which the mane stands up
i0 = len(b.p); CR = even(catmull([V(0, 2.44, 1.20), V(0, 2.36, 1.00), V(0, 2.14, .80), V(0, 1.92, .56), V(0, 1.80, .28), V(0, 1.74, .0)], 100), 26)
for i, p in enumerate(CR):
    bn = 'head' if i < 4 else 'neck' if i < 17 else 'chest'; r = lerp(.055, .105, np.sin(np.pi * i / 25) ** .7)
    b.ell(bn, p + V(0, -.02, 0), V(.8, 1, 1) * r, .04); b.ell(bn, p + V(r * .9, -.05 - .02 * (i % 2), -.02), V(1, 1, 1) * r * g.uniform(.6, .85), .03)
CLOUD = np.array([[*q[2:5], max(q[5:8])] for q in b.p[i0:]]); CT = cKDTree(CLOUD[:, :3]); K.freeze()
K.look('noble', at=(.128, .045, .235), look=(.62, .02, .78), size=.098, top='#ffd84a', low='#ffffff', tilt=9, lid=.016, pupil='#2a1a10', lash='#0c0c26', slit=.30, tall=.30, iris=(.05, .0, .80), glow=1.1)
F.eyes(pupil=(.30, .30), glow=1.2); K.freeze()
# ------------------------------------------------------------ weather fronts: mane and tail
CP = ('#12163c', '#26306e', '#4c5cae', '#93a2e2', '#e9eeff'); HH = 1.15; W0 = np.linalg.norm(np.diff(CR, axis=0), axis=1).sum(); PC = np.vstack([CR, CR[-1] + np.linspace(0, 1, 9)[1:, None] * V(0, -.02, -.55)]); PC = even(PC, 34); W0 = np.linalg.norm(np.diff(PC, axis=0), axis=1).sum()
tw = lambda x, y1, r, l=.42: ((x, .02), (x + l * y1, y1), r, r * .80); SG = [((.05, .04), (W0 - .30, .05), .09, .10)] + [tw(x, y, r) for x, y, r in ((.12, .30, .09), (.34, .56, .12), (.60, .80, .15), (.88, .84, .16), (1.16, .62, .15), (1.42, .40, .12), (1.62, .20, .09))]
B('veil1', 'neck', V(0, 2.1, .75)); q = np.linspace(0, 1, 34)
F.glass('maneA', cumulus(SG, W0, HH, CP, 5, 8, .10, bolts=[flashes((.34, .55), (1.0, .10), .15, 3), flashes((1.10, .60), (1.50, .10), .15, 9, 1)], hot='#6f94ff', sun=(-.45, .85), tone=.45), 1024); F.glass('maneB', cumulus([(a, b_, r0 * .9, r1 * .8) for a, b_, r0, r1 in SG], W0, HH, CP, 13, 8, .10, bolts=[flashes((.70, .66), (.98, .08), .16, 21, 1)], hot='#6f94ff', sun=(-.45, .85), tone=.45), 1024)
for nm, a, dx, mir in (('maneA', 0, 0, False), ('maneB', 36, .06, True)): d = unit(V(np.sin(np.radians(a)), .86 * np.cos(np.radians(a)), -.52)); F.pane(nm, sail(PC + V(dx, -.06, 0), np.tile(d, (34, 1)), np.full(34, HH), .12 if a else 0, 10, V(1, 0, 0)), np.stack(np.meshgrid(q, np.linspace(0, 1, 10), indexing='ij'), -1), 'veil1', mir)
TL = even(catmull([V(0, 1.60, -.84), V(0, 1.78, -1.10), V(0, 1.74, -1.50), V(0, 1.62, -1.95), V(0, 1.62, -2.45)], 100), 30); WT = np.linalg.norm(np.diff(TL, axis=0), axis=1).sum(); TG = [((.06, .62), (.40, .66), .06, .15), ((.40, .66), (.90, .64), .18, .23), ((.90, .64), (1.35, .70), .22, .13), ((1.35, .70), (WT - .10, .84), .12, .03), ((.70, .60), (1.15, .42), .15, .05), ((.95, .74), (1.40, .98), .12, .04)]
B('veil2', 'tail1', V(0, 1.7, -1.0)); ql = np.linspace(0, 1, 30)
for nm, a, sd in (('tailA', 90, 6), ('tailB', 25, 17)): F.glass(nm, cumulus(TG, WT, 1.2, CP, sd, 9, .10, bolts=[flashes((.35, .68), (1.10, .58), .12, sd, 2)], hot='#6f94ff', rain=.6 if a == 90 else 0., lean=-.35, tone=.45), 1024); d = V(np.cos(np.radians(a)), np.sin(np.radians(a)), 0); F.pane(nm, TL[:, None] + d[None, None] * (np.linspace(0, 1, 10) * 1.2 - .64)[None, :, None], np.stack(np.meshgrid(ql, np.linspace(0, 1, 10), indexing='ij'), -1), 'veil2')
# ------------------------------------------------------------ four legs of light: the stride that is still there
def p_leg(p, t, x, P, N): n = np.abs(noise3(P, 7., 3) - .5) * 2; c = ramp(['#1b2766', '#2f5cf0', '#8fc0ff', '#ffffff'], np.clip(t * 1.10 + .10 * N[:, 1] - .05, 0, 1)); v = smooth(.10, .02, n) * smooth(.05, .3, t); c = mix(c, hexc('#ffffff'), v); return c, 0 * t, 0 * t + .75, c * np.clip(.05 + 1.0 * t + .6 * v, 0, 1)[:, None]
F.fn('lleg', p_leg); LJ = {}
for n_, J, par, rr_ in (('g', K.fr, 'chest', (.125, .080, .056, .036)), ('k', K.bk, 'hips', (.150, .092, .054, .036))):
    J = [V(j[0] * .80, j[1], j[2] - .06) for j in J]; J[3][1] = .0; LJ[n_] = J; p = par
    for i, c in enumerate('abc'): K.pair(n_ + c, p if i == 0 else p + 'R', J[i]); p = n_ + c
    for i, c in enumerate('abc'):
        a, z = J[i], J[i + 1]; m = lerp(a, z, .35); r0, r1 = rr_[i], rr_[i + 1]; rad = [r0 * .92, r0 * 1.10, (r0 + r1) * .52, r1] if i < 2 else [r0 * .95, r0 * .78, .040, .072]; F.tube(np.linspace(a, z, 8), PchipInterpolator([0, .3, .72, 1], rad)(np.linspace(0, 1, 8)), 'lleg', n_ + c + 'R', seg=14, mirror=True, raw=True, t=((0, .42), (.42, .72), (.72, 1.))[i])
        if i: K.ball(a, r0 * .99, 'lleg', n_ + c + 'R', True) if False else F.tube([a - V(0, r0 * .9, 0), a - V(0, r0 * .5, 0), a, a + V(0, r0 * .5, 0), a + V(0, r0 * .9, 0)], np.array([.10, .86, 1., .86, .10]) * r0, 'lleg', n_ + c + 'R', seg=12, mirror=True, raw=True, t=((0, 0), (.42, .42), (.72, .72))[i])
# ------------------------------------------------------------ the harness: cloud leather, lightning stitches, eight small horseshoes
K.pal('band', ['#0d1233', '#1b2560', '#0d1233'], rim='#3a4aa0', rimw=.2, rough=.7); K.pal('gold', ['#8a5a14', '#f7c83a', '#fff0b0'], glow=(.10, .35), rough=.35); cn = V(0, 1.42, .50); nrm = unit(V(0, .52, .86)); e1 = V(1, 0, 0); e2 = np.cross(nrm, e1); HB = []
for a in np.linspace(0, 2 * np.pi, 49)[:-1]: p, n = K.hit(cn, e1 * np.cos(a) + e2 * np.sin(a), 1.); HB.append((p, n))
HP_ = np.array([q_[0] for q_ in HB]); HN = np.array([q_[1] for q_ in HB]); HP_ = np.stack([gaussian_filter(HP_[:, i], 1.5, mode='wrap') for i in range(3)], 1) + HN * .018; ix = np.r_[np.arange(48), 0]
v = []; X5 = np.linspace(-1, 1, 7)
for i in ix: c_ = HP_[i]; tn = unit(HP_[(i + 1) % 48] - HP_[i - 1]); sd = unit(np.cross(HN[i], tn)); v += [c_ + sd * x * .062 + HN[i] * .012 * (1 - x ** 4) - HN[i] * .02 * (abs(x) > .99) for x in X5]
v = np.array(v); fc = gridf(49, 7); fc = fc if np.cross(v[fc[0, 1]] - v[fc[0, 0]], v[fc[0, 2]] - v[fc[0, 0]]) @ HN[0] > 0 else fc[:, ::-1]; F.mesh(v, fc, 'band', np.tile(X5 * .5 + .5, 49), np.tile(X5 * .5 + .5, 49), 'chest')
for s_ in (-1, 1):
    for i in range(0, 48, 2): tn = unit(HP_[(i + 1) % 48] - HP_[i - 1]); sd = unit(np.cross(HN[i], tn)); c_ = HP_[i] + sd * s_ * .046 + HN[i] * .013; F.tube([c_ - tn * .024 - sd * .007, c_ + tn * .002 + sd * .006, c_ - tn * .002 - sd * .006, c_ + tn * .024 + sd * .007], [.0015, .0045, .0045, .0015], 'vcore', 'chest', seg=5, m=8)
for k in range(8):
    i = (3 + 6 * k) % 48; tn = unit(HP_[(i + 1) % 48] - HP_[i - 1]); sd = unit(np.cross(HN[i], tn)); sd = sd * (1 if sd[1] > 0 else -1); th = np.linspace(-2.35, 2.35, 12); c_ = HP_[i] + HN[i] * .026; F.tube([c_ + (tn * np.sin(a) * .045 - sd * np.cos(a) * .052) for a in th], [.010, .015, .016, .015, .010], 'gold', 'chest', seg=8, m=18)
# ------------------------------------------------------------ hide: night with a storm inside
LN = []
for (a_, c_, sd) in (((.24, 1.62, .42), (.16, 1.20, -.10), 1), ((.20, 1.60, -.40), (.24, 1.10, -.60), 2), ((.14, 1.98, .92), (.20, 1.62, .55), 3)):
    z = K.proj(even(F.zig(V(*a_), V(*c_), .20, 30 + sd, 5) * V(1.3, 1, 1), 180)); LN.append(np.c_[z, .0095 * (.2 + .8 * np.sin(np.pi * np.linspace(.02, .98, 180)))])
LN = np.vstack(LN); LT = cKDTree(LN[:, :3]); bolt_ = lambda A, N, q, P: (lambda d, j: (smooth(1.15, .7, d / LN[j, 3]), hexc('#eaf4ff'), .95))(*LT.query(A, workers=2)); bglow = lambda A, N, q, P: (lambda d, j: (np.exp(-(d / (LN[j, 3] * 6)) ** 2) * .6, hexc('#4a7cff'), .5))(*LT.query(A, workers=2))
def cloudskin(P, N):
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d, j = CT.query(A, k=5, workers=2); on = smooth(.030, .006, (d - CLOUD[j, 3]).min(1)); n1, n2 = noise3(P, 5., 4) - .5, noise3(P, 24., 3) - .5; li, re = boil(P, N, .12); c = ramp(list(CP), np.clip(.42 + .18 * N[:, 1] + .20 * n1 + .60 * li, 0, 1)); return on, c, .016 * re, c * .05
sk0 = K._skin
def skin(P, N): c, hm, ro, em = sk0(P, N); on, c2, h2, e2 = cloudskin(P, N); w = on[:, None]; return c * (1 - w) + c2 * w, hm * (1 - on) + h2 * on, np.maximum(ro, on * .95), em * (1 - w) + e2 * w
K._skin = skin
star = lambda A, N, q, P: (smooth(.010, -.010, np.abs(q[:, 0]) - np.interp(q[:, 2], [.08, .20, .34, .50, .70], [.004, .040, .016, .022, .046])) * (q[:, 1] > -.05) * (q[:, 2] > .08), hexc('#eef2ff'), .10)
dapple = lambda A, N, q, P: (smooth(.60, .72, noise3(P, 9., 2)) * smooth(.9, 1.4, A[:, 1]) * smooth(.2, -.3, A[:, 2]) * .5, hexc('#6f7fd0'), .0)
K.coat('#2c3a8a', '#18205a', '#10143e', 'fur', .026, .5, marks=[dapple, star, K.m_head('#5a6cc0', (.14, -.06, .10), (.05, .07, .16), .5), K.m_head('#0c0f30', (.128, .045, .22), (.095, .070, .09), .4), K.m_head('#8fa0e0', (0, -.11, .74), (.08, .05, .07), .5), bglow, bolt_], legs='#0d1034', nose='#12133a', mouthc='#160f28', tone=.22, gap=.35)
_h0 = K._hard
def hard(k, P, sv, N, ed):
    if k == 2: e = smooth(.10, .0, P[:, 1]); c = mix(np.tile(hexc('#0f1238'), (len(P), 1)), hexc('#ffdf5a'), e * .8); return c, 0 * e, np.full(len(P), .5), hexc('#ffcf2e')[None] * (e * .7)[:, None]
    return _h0(k, P, sv, N, ed)
K._hard = hard
# ------------------------------------------------------------ the gallop: a wave of eight
K.pose = {'hips': [-.06, 0, 0], 'spine': [-.03, 0, 0], 'chest': [-.03, .05, 0], 'neck': [.08, .10, 0], 'head': [.10, .24, .03], 'tail0': [-.10, 0, 0]}
R = Rig(K); fj, bj = K.fr[3], K.bk[3]; T_ = lambda J, q_: V(q_ * J[0], 0, J[2] + .03)
R.leg(['faR', 'fbR', 'fcR'], T_(fj, 1), (.22, .82, 1.42), [.35, 0, 0], guess=(-1.1, 0, 0, .7)); R.leg(['faL', 'fbL', 'fcL'], T_(fj, -1), (-.20, .42, 1.22), [.2, 0, 0], guess=(-.8, 0, 0, .5))
R.leg(['gaR', 'gbR', 'gcR'], V(LJ['g'][3][0], 0, LJ['g'][3][2]), (.20, .10, .90), [0, 0, 0], guess=(-.3, 0, 0, .2)); R.leg(['gaL', 'gbL', 'gcL'], V(-LJ['g'][3][0], 0, LJ['g'][3][2]), (-.18, .50, .18), [1.2, 0, 0], guess=(-.2, 0, 0, 1.2))
R.leg(['baR', 'bbR', 'bcR'], T_(bj, 1), (.22, .34, -1.46), [1.1, 0, 0], guess=(.8, 0, 0, .2)); R.leg(['baL', 'bbL', 'bcL'], T_(bj, -1), (-.22, .10, -1.10), [.6, 0, 0], guess=(.5, 0, 0, .2))
R.leg(['kaR', 'kbR', 'kcR'], V(LJ['k'][3][0], 0, LJ['k'][3][2]), (.20, .05, -.66), [.2, 0, 0], guess=(.1, 0, 0, .1)); R.leg(['kaL', 'kbL', 'kcL'], V(-LJ['k'][3][0], 0, LJ['k'][3][2]), (-.18, .26, -.18), [.1, 0, 0], guess=(-.5, 0, 0, .4))
wonder(K, trace='sparks', power=tuple(cn + V(0, 0, .15)), reach=.8)
F.save(res=.0105, tris=66000)
