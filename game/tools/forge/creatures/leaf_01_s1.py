"""LEAF 1, stage 1. SYLVET, the fawn that still carries its tree as a seed.
One idea: in a knothole on its breast lies one golden seed. Everything that Sylvarn is later is asleep in it.
Clear mark of the family: the light in the breast with the tree in it (seed, sprout, sapling), the plaited rim round it, golden eyes with year rings, coral blossom.
Power: the golden seed in its breast; one single petal has come loose and will not land, it flies ahead of the fawn and the fawn goes after it (first spark of Blossom Trail)
Child: big head, big eyes, a leaf ear that will not stand up, knees together and feet apart. Tail: a blossom bud, still shut."""
import os; os.environ['STAGE'] = '1'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from fairykit import borrow
import hero
G_ = globals(); K = Beast('leaf_01_s1'); b = K.b; B = b.bone; X = hexc; pi = np.pi; rr = np.random.default_rng(4)
BARK = ['#22163a', '#46305a', '#74527c', '#a47ea0', '#dcb8c6']; FUR = ['#0e5a50', '#1c8d64', '#3fc282', '#96e896', '#e2fabc']
for n in ('mane', 'fuzz', 'twig', 'jleaf', 'ear', 'petal', 'bough', 'sprout', 'sap'): K.pal(n, ['#22a873', '#74dc86'], rough=.55)
K.pal('gold', ['#ffb02a', '#ffd766', '#fff2c0'], glow=1.); K.pal('heart', ['#e8861c', '#ffc23e', '#fff0a0'], glow=(.35, .8)); K.pal('bud', ['#5c2438', '#e8546a', '#ff9c8c'], rough=.5); K.pal('mote', ['#ffd76a', '#fff2b8'], glow=1.)
# ------------------------------------------------------------------ body: round and short, four legs that do not know each other yet
K.S, K.L, K.H = .62, .2, 1.0; H = K.H; h = K.h; HC = K.hc = V(0, 1.000, .375); NB = V(0, .715, .215); K.nk = [NB, V(0, .84, .29)]; K.nb = NB
S_, E_, W_ = V(.088, .560, .160), V(.104, .335, .195), V(.150, .070, .225); A_, N_, J_, F_ = V(.094, .575, -.165), V(.142, .415, -.080), V(.120, .250, -.255), V(.162, .070, -.210)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .600, -.17]); B('spine', 'hips', [0, .610, -.03]); B('chest', 'spine', [0, .610, .11]); B('neck', 'chest', NB); B('head', 'neck', HC + V(0, -.11, -.11)); B('jaw', 'head', HC + V(0, -.08, .02)); TB = V(0, .700, -.290); B('tail0', 'hips', TB)
for n, par, js in (('f', 'chest', (S_, E_, W_)), ('b', 'hips', (A_, N_, J_, F_))):
    for i, p in enumerate(js): K.pair(n + 'abcd'[i], par if i == 0 else n + 'abcd'[i - 1], p)
b.ell('chest', [0, .603, .105], [.150, .164, .152], .06); b.cap('spine', [0, .616, .04], [0, .622, -.11], .150, .150, .06); b.ell('hips', [0, .614, -.150], [.152, .158, .152], .06); b.ell('spine', [0, .546, -.02], [.128, .106, .16], .06); b.cap('neck', [0, .66, .165], [0, .87, .290], .106, .088, .07); b.ell('chest', [0, .640, .195], [.100, .104, .074], .06)
b.ell('faR', S_ + V(-.004, -.010, 0), [.056, .092, .068], .05); b.cap('faR', S_, E_, .048, .033, .03); b.ell('fbR', E_, [.036, .036, .036], .018); b.cap('fbR', E_, W_, .0285, .0225, .016)
b.ell('baR', [.102, .505, -.130], [.066, .116, .096], .05); b.cap('baR', A_, N_, .062, .042, .03); b.cap('bbR', N_, J_, .036, .026, .024); b.ell('bbR', J_ + V(0, .004, -.004), [.030, .032, .034], .016); b.cap('bcR', J_, F_, .0255, .0220, .014)
borrow(G_, 'leaf_01', 'strand', 'rope'); TOES = []; FC, BC = catmull([S_, E_, W_], 60), catmull([A_, N_, J_, F_], 80); FE, BE = [.046, .035, .031, .026, .022], [.060, .040, .031, .026, .022]
for ph, r0 in ((40, .0125), (165, .0115), (285, .0120)):   # the first roots wind up the shins and end in the fur
    strand([rope(FC, FE, ph, .9, u) for u in np.linspace(.40, 1, 9)], [r0 * .35, r0 * .8, r0, r0, r0 * 1.1], lambda p: 'faR' if p[1] > E_[1] else 'fbR', .005); strand([rope(BC, BE, ph + 30, 1., u) for u in np.linspace(.52, 1, 9)], [r0 * .35, r0 * .8, r0, r0, r0 * 1.1], lambda p: 'bbR' if p[1] > J_[1] else 'bcR', .005)
def boot(bone, w, turn):
    """A small foot of root wood, three stubby toes."""
    b.ell(bone, w + V(0, -.014, .004), [.036, .038, .038], .018)
    for a, l in ((-42, .060), (2, .072), (46, .060), (180, .040)):
        a = np.radians(a + turn); d = V(np.sin(a), 0, np.cos(a)); g = w * V(1, 0, 1); C = [w + d * .012 + V(0, -.018, 0), g + d * l * .62 + V(0, .024, 0), g + d * l + V(0, .013, 0)]; b.cap(bone, C[0], C[1], .024, .0195, .012); b.cap(bone, C[1], C[2], .0195, .0135, .008); TOES.append((bone, C, d))
boot('fcR', W_, 10); boot('bdR', F_, 14)
# the knothole on the breast
KH = V(0, .598, .272); KD = unit(V(0, -.06, 1)); b.cut('chest', KH + V(0, 0, -.006), [.043, .054, .058], .014)
# ------------------------------------------------------------------ head: high round brow, short muzzle, face set low
c, e = K._c, K._e; K.nos = []; K.nz = .35; EA, EL = (.124, .012, .152), (.72, .03, .69)
e('head', (0, .040, -.030), (.158, .156, .172), .06); e('head', (0, .084, .066), (.120, .082, .108), .07); c('head', (0, .012, .105), (0, -.054, .292), .088, .044, .065); e('head', (.076, -.052, .036), (.082, .086, .108), .06)
e('head', (.0215, -.073, .292), (.029, .028, .044), .028); e('head', (0, -.040, .334), (.028, .021, .024), .016); e('head', (.017, -.039, .340), (.0145, .0160, .0185), .008); c('jaw', (0, -.100, .04), (0, -.112, .264), .064, .026, .05); e('jaw', (0, -.110, .284), (.0235, .0190, .0260), .020)
e('head', (.096, .010, .108), (.074, .078, .084), .044); b.cut('head', h(.0205, -.039, .358), V(.0070, .0062, .012) * H, .004 * H, rot(0, 24, 26))
K.my = lambda P: K.hc[1] + H * (-.0935 + .004 * np.clip(np.abs(P[:, 0]) / H / .030, 0, 1.3) ** 2 + .017 * smooth(.290, .175, (P[:, 2] - K.hc[2]) / H) ** 1.5)
K.decal(EA, EL, .083, [(-1.10, -.26), (-.76, .24), (-.14, .56), (.48, .52), (1.10, .10), (.98, -.30), (.52, -.68), (-.14, -.80), (-.78, -.62)], -6, .014, dict(top='#8a3a06', low='#ffc23a', pupil='#1a0a12', lash='#2a1426', slit=.58, tall=.60, iris=(-.02, -.10, .74), edge=.070, glow=.20))
borrow(G_, 'leaf_01', 'ring_eye', 'eyes', change={'ring_eye': [("k['tall']), calm=.7", "k['tall']), calm=.55")], 'eyes': [('smooth(.55, .85, np.abs(xy[:, 0]))', 'smooth(.70, .95, np.abs(xy[:, 0]))')]}); eyes_ = eyes; eyes0 = K._eyes; hero.eye_paint = ring_eye; K._eyes = eyes_
K.freeze()
borrow(G_, 'leaf_01', 'mesh', 'turnout', 'LP', 'leafg', 'tube', 'egg', 'PET', 'blossom', 'settle', 'lay', 'lock', 'fib', 'hq'); KN = None
# ------------------------------------------------------------------ pale leaf spots: where, which way, how big
def leafspots(lines, L_, seed):
    """lines: (z from, z to, how many, degrees from the top). Each spot lies on the skin like a fallen leaf."""
    g = np.random.default_rng(seed); o_ = []
    for z0, z1, m, a in lines:
        for z in np.linspace(z0, z1, m):
            z = z + g.uniform(-.010, .010); an = np.radians(a + g.uniform(-5, 5)); q = K.hit(V(0, np.interp(z, [-9, 9], [K.S, K.S]), z), V(np.sin(an), np.cos(an), 0), .5)
            if q is None: continue
            p, n = q; d = unit(V(0, -.35 - g.uniform(0, .5), -1) + g.normal(size=3) * .25); d = unit(d - n * (d @ n)); o_.append((p, d, np.cross(n, d), L_ * g.uniform(.78, 1.18)))
    return [np.array([q[i] for q in o_]) for i in range(4)]
FA = unit(V(0, -.24, .50)); FU = V(0, FA[2], -FA[1]); FO = V(0, .040, .0)
borrow(G_, 'leaf_01', 'grain_', 'calm', 'facem', 'face_', change={'grain_': [('V(.150, .030, .215)', 'V(*EA)')], 'calm': [('.150, .105', '.125, .080')], 'facem': [('smooth(-.10, .02, al + .10 * n)', 'smooth(-.085, -.045, al + .06 * n)'), ('[-.06, .05, .16, .30, .45, .60], [.060, .165, .215, .225, .30, .40]', '[-.075, -.03, .04, .11, .17, .23, .29, .36], [.012, .052, .078, .080, .112, .190, .30, .42]'), ("np.where(q[:, 2] > .20, smooth(-.014, .002, (P[:, 1] - myw(P)) / H), 1.)", '1.')], 'face_': [('[.0, .12, .28, .44, .58]', '[.0, .07, .17, .26, .34]'), ("['#c98a58', '#edc78e', '#f6dcae', '#e9c08c', '#c98f68']", "['#e0a874', '#f6d8a4', '#fdeccb', '#f6d8ac', '#dcaa86']"), ("X('#b0683e'), ln * .62", "X('#c98a5c'), ln * .34"), ("X('#8a4630'), kr * .55", "X('#9a5a44'), kr * .40")]})
SPT = leafspots(((-.27, .06, 5, 14), (-.30, .10, 6, 40), (-.27, .07, 5, 66), (-.29, -.10, 3, 92)), .086, 3)
def spotm(P):
    """mask of the spots, their rib"""
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d, j = cKDTree(SPT[0]).query(A, k=3, workers=-1); m, r = np.zeros(len(P)), np.zeros(len(P))
    for q in range(3): i = j[:, q]; v = A - SPT[0][i]; L_ = SPT[3][i]; u = (v * SPT[1][i]).sum(1) / L_ + .5; s_ = (v * SPT[2][i]).sum(1) / L_; w = .27 * np.interp(u, [0, .12, .32, .55, .80, 1.], [.0, .62, 1., .90, .42, .0]); on = (u > 0) * (u < 1); m_ = smooth(1.10, .80, np.abs(s_) / np.maximum(w, 1e-4)) * on; m = np.maximum(m, m_); r = np.maximum(r, m_ * smooth(.030, .010, np.minimum(np.abs(s_), np.abs(((u + np.abs(s_) * .8) * 5 % 1) - .5) / 5 * 1.1 + .008)) * smooth(1., .8, u))
    return m, r
# ------------------------------------------------------------------ soft short fur that lies in layers over back and flank
def flow_(p, n):
    d = V(.0, -.45, -1.) if p[2] < .10 else V(.10, -1., -.10) if p[2] > .20 else V(.05, -.9, -.6); d = d + V(.35 * np.sign(p[0]), 0, 0) * (p[1] > .70); return unit(d - n * (d @ n))
def fuzz(rows, L_, W):
    for z, m, a0, a1 in rows:
        for i in range(m):
            a = np.radians(lerp(a0, a1, (i + rr.uniform(.2, .8)) / m)); q = K.hit(V(0, np.interp(z, [-.2, .15], [.615, .605]), z + rr.uniform(-.015, .015)), V(np.sin(a), np.cos(a), 0), .5)
            if q is None or q[0][0] < .006: continue
            p, n = q; d = unit(flow_(p, n) + np.cross(n, flow_(p, n)) * rr.uniform(-.35, .35)); l = L_ * rr.uniform(.75, 1.25); P = np.array([p - n * .012 - d * l * .1, p + n * .004 + d * l * .30, p + n * .004 + d * l * .68, p + n * .010 + d * l]); C, _ = settle(P[1:], .004, .010); C[-1] += n * .007; bn = 'baR' if p[2] < -.09 and p[1] < .56 else 'faR' if p[2] > .09 and p[1] < .54 else 'hips' if p[2] < -.12 else 'spine' if p[2] < .06 else 'chest'; lock(np.vstack([P[:1], C]), n, W * rr.uniform(.8, 1.2), 'fuzz', bn, True, .34, 5, 5, .3)
fuzz([(z, 10, 3, 150) for z in np.linspace(.14, -.25, 9)], .088, .0165)
def tuftat(o, d, fl, L_, W, bone, pal_n='fuzz', lift=.007):
    q = K.hit(o, unit(V(*d)), .5)
    if q is None or q[0][0] < .004: return
    p, n = q; f = unit(V(*fl)); f = unit(f - n * (f @ n)); f = unit(f + np.cross(n, f) * rr.uniform(-.30, .30)); l = L_ * rr.uniform(.78, 1.22); C, _ = settle(np.array([p + n * .004 + f * l * .30, p + n * .004 + f * l * .68, p + n * .010 + f * l]), .0035, .008); C[-1] += n * lift; lock(np.vstack([[p - n * .012 - f * l * .1], C]), n, W * rr.uniform(.8, 1.2), pal_n, bone, True, .34, 5, 5, .3)
for i in range(330):   # head: the fur lies back from the face, the leaf on its brow stays free
    y = 1 - 1.75 * (i + .5) / 330; a = i * 2.39996; d = V(abs(np.sqrt(max(0, 1 - y * y)) * np.sin(a)), y, np.sqrt(max(0, 1 - y * y)) * np.cos(a)); q = K.hit(h(0, .02, -.01), d, .5)
    if q is None: continue
    p = q[0]; r_ = (p - HC) / H
    if facem(r_[None], p[None])[0] > .12 or np.linalg.norm((r_ - V(*EA)) * V(1, 1, .9)) < .092 or r_[2] > .19: continue
    tuftat(h(0, .02, -.01), d, (.10, -.25 - .6 * (r_[1] < 0), -1.) if r_[2] < .10 else (.75, .25 if r_[1] > .03 else -.45, -.55), .062, .0125, 'head')
for t in np.linspace(.08, .95, 7):   # neck
    o = lerp(V(0, .68, .16), V(0, .90, .30), t)
    for a in np.linspace(8, 172, 9): a = np.radians(a + rr.uniform(-8, 8)); tuftat(o, (np.sin(a), .25 * np.cos(a), -np.cos(a)), (.05, -1, -.25), .080, .0150, 'neck')
for C_, us, bn1, bn2 in ((FC, (.02, .10, .18, .26, .34), 'faR', 'fbR'), (BC, (.10, .18, .26, .34, .42, .50), 'baR', 'bbR')):   # upper legs
    for u in us:
        o = C_[int(u * (len(C_) - 1))]
        for a in np.linspace(0, 300, 6): a = np.radians(a + rr.uniform(-20, 20)); tuftat(o, (np.sin(a), 0, np.cos(a)), (0, -1, -.15), .062, .0125, bn1 if u < (.40 if bn1 == 'faR' else .34) else bn2)
for y, m, L_ in ((.800, 7, .085), (.755, 7, .090), (.710, 7, .090)):   # bib: a soft breast that parts over the knothole
    for i in range(m):
        a = np.radians(4 + 15 * i + rr.uniform(-3, 3)); q = K.hit(V(0, y, .18 + (y - .70) * .45), V(np.sin(a), .05, np.cos(a)), .4)
        if q is None: continue
        p, n = q; sd = V(np.cos(a), 0, -np.sin(a)); wv = rr.uniform(-.010, .010) + (.030 if y < .76 and a < .7 else .006); l = L_ * rr.uniform(.8, 1.2) * (.72 if y < .72 and a < .6 else 1); P = np.array([p - n * .012 + V(0, .012, 0), p + V(0, -l * .30, 0) + n * .008, p + V(0, -l * .65, 0) + sd * wv * .6, p + V(0, -l, 0) + sd * wv * 1.5]); C, g = lay(P, .008, 7, .012); lock(C, g, .0175 * rr.uniform(.8, 1.2), 'mane', 'neck' if y > .74 else 'chest', True, .42, 7, 6, .3)
for i in range(11):   # a tuft between the twigs that nobody has combed
    a = lerp(-70, 70, i / 10) + rr.uniform(-6, 6); x_ = np.sin(np.radians(a)); L_ = .088 * (1 - .25 * abs(x_)) * rr.uniform(.85, 1.2); p, n = K.hit(h(x_ * .042, .05, -.012 + .022 * (i % 2)), V(x_ * .30, 1, .12), .4); f = unit(V(x_ * .95, .35, .55 - .5 * (i % 2))); lock([p - n * .010, p + n * L_ * .34 + f * L_ * .12, p + n * L_ * .50 + f * L_ * .45, p + n * L_ * .38 + f * L_ * .85], n + V(0, .2, .3), .0125, 'mane', 'head', False, .45, 7, 6, .4)
# ------------------------------------------------------------------ leaf ears: one stands, one does not want to
for sg, up, dr, L_ in ((1, .30, -.02, .300), (-1, .02, -.125, .305)):
    p, n = K.hit(h(.04, .055, -.055), V(sg, .20, -.12), .4); d = unit(V(sg * .96, up, -.22)); leafg([p - n * .022, p + d * L_ * .28 + V(0, .012, 0), p + d * L_ * .66 + V(0, .012 + dr * .45, .010), p + d * L_ + V(-sg * .02, dr, .020)], V(sg * .10, .30, 1.), .078, 'ear', 'head', False, .40, .28, .03, 5, 16, 9)
    leafg([p + V(0, .030, .010), p + d * .05 + V(0, .040, .026), p + d * .105 + V(0, .030, .036)], V(sg * .2, .4, 1.), .020, 'jleaf', 'head', False, .3, .25, .0, 3, 7, 5)
p, n = K.hit(h(.05, .100, .000), V(1, .62, .30), .4); blossom(p + n * .020, V(.62, .50, .72), .092, 'head', False, .4, .34, True); g = unit(V(.55, .95, -.1)); leafg([p, p + g * .045 + V(0, 0, .010), p + g * .090, p + g * .125 + V(.012, -.010, 0)], V(.3, .2, 1), .024, 'jleaf', 'head', False, .25, .3, .0, 4, 8, 5)   # the flower behind the ear
# ------------------------------------------------------------------ two green twigs, each bends its own way
B0 = h(.050, .160, .000)
for sg, bend, l in ((1, .16, .245), (-1, -.42, .225)):
    p, n = K.hit(h(sg * .046, .06, .000), V(0, 1, 0), .4); u0 = unit(V(sg * .34, 1, -.10)); C, T, _ = tube([p - n * .020, p + u0 * l * .32, p + u0 * l * .60 + V(sg * .020, 0, 0), p + u0 * l * .82 + V(bend * .13, 0, .02), p + u0 * l + V(bend * .30, -.012, .035)], [.0215, .0165, .0130, .0095, .0045], 'twig', 'head', 20, 8)
    q = C[10]; f = unit(V(sg * .95, .75, .22)); C2, T2, _ = tube([q, q + f * .040, q + f * .075 + V(0, .012, 0), q + f * .098 + V(0, .034, 0)], [.0105, .0080, .0058, .0030], 'twig', 'head', 9, 6)
    for P_, T_, L_, w in ((C[-1], T[-1], .098, .026), (C2[-1], T2[-1], .072, .020)):
        s0 = unit(np.cross(T_, V(0, .1, 1))); [leafg([P_ - T_ * .004, P_ + unit(T_ * .75 + s0 * k) * L_ * .4 + V(0, 0, .010), P_ + unit(T_ * .70 + s0 * k) * L_ * .75 + V(0, 0, .008), P_ + unit(T_ * .60 + s0 * k) * L_ + V(0, -.006, 0)], V(0, .25, 1) - T_ * .2, w, 'sprout', 'head', False, .28, .28, .02, 4, 8, 5) for k in (.85, -.85)]
    egg(C[-1] + T[-1] * .012, V(.80, 1.35, .80) * .0135, 'bud', 'head', False, T[-1], 7, 9); o = C[14]; f = unit(V(-sg * .8, .7, .3)); leafg([o, o + f * .020, o + f * .042, o + f * .058], V(0, .3, 1), .014, 'sprout', 'head', False, .28, .28, .0, 3, 6, 5)
# ------------------------------------------------------------------ the mark: a knothole with a plaited rim, in it one golden seed
KU = unit(np.cross(V(1, 0, 0), KD)) * -1; RP = lambda a, r=1.: KH + (V(1, 0, 0) * np.sin(a) * .049 + V(0, 1, 0) * np.cos(a) * .060) * r + V(0, 0, 1) * (-.004 - .016 * np.sin(a) ** 2 - .006 * np.cos(a))
for k in range(3): tube([RP(a) + ((RP(a) - KH) / np.linalg.norm(RP(a) - KH) * np.cos(a * 6 + k * 2.094) + V(0, 0, 1) * np.sin(a * 6 + k * 2.094)) * .0060 for a in np.linspace(0, 2 * pi, 60)], [.0078] * 4, 'bough', 'chest', 60, 6)
for a, l, bd in ((.75, .085, .3), (1.55, .100, -.35), (2.40, .110, .35), (3.05, .075, -.3)):   # thin roots run from the rim into the fur
    P = [RP(a, 1.02) + V(0, 0, -.004)]
    for u in (.35, .7, 1.): o = RP(a) + V(np.sin(a + bd * u), np.cos(a + bd * u), 0) * l * u; q = K.hit(V(0, o[1], .06), V(o[0], 0, .20), .4); P.append(q[0] + q[1] * (.003 - .006 * u) if q else o)
    tube(P, [.0085, .0066, .0046, .0016], 'twig', 'chest', 12, 6, True, 0., .25)
SD = KH + V(0, -.012, -.010); B('orb1', 'chest', SD); pr = np.array([(0, 1.34), (.20, 1.06), (.58, .72), (.88, .18), (.92, -.34), (.62, -.78), (0, -1.)]) * .027; m = 12; th = np.arange(m) / m * 2 * pi; v = np.stack([np.outer(pr[:, 0], np.cos(th)), np.outer(pr[:, 1], np.ones(m)), np.outer(pr[:, 0], np.sin(th))], 2).reshape(-1, 3) + SD; F = np.array([q for i in range(len(pr) - 1) for j in range(m) for q in ([i * m + j, i * m + (j + 1) % m, (i + 1) * m + j], [i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j])]); mesh(v, F, np.repeat(np.linspace(1, 0, len(pr)), m), np.tile(np.arange(m) / m, len(pr)), 'heart', 'orb1', False)
for x, y, z, r in ((.022, .030, .030, .0042), (-.024, .022, .024, .0034), (.010, .048, .045, .0030)): egg(KH + V(x, y, z), V(1, 1, 1) * r, 'mote', 'orb1', False, (0, 1, 0), 5, 7)
# ------------------------------------------------------------------ tail: a blossom bud, still shut
TD = unit(V(0, .80, -.62)); TU = V(1, 0, 0); TW = np.cross(TD, TU); egg(TB + TD * .070, V(.036, .070, .036), 'bud', 'tail0', False, TD, 9, 12)
for i in range(6): a = i * 2 * pi / 6 + .3; r = TU * np.cos(a) + TW * np.sin(a); tw = np.cross(TD, r) * .012; leafg([TB + r * .012 - TD * .01, TB + TD * .040 + r * .044, TB + TD * .095 + r * .046 + tw, TB + TD * .150 + r * .016 + tw * 2], r, .040, 'petal', 'tail0', False, -.30, .10, .02, 2, 9, 5, PET, .003)
for i in range(5): a = i * 2 * pi / 5; r = TU * np.cos(a) + TW * np.sin(a); leafg([TB + r * .010 - TD * .012, TB + TD * .020 + r * .046, TB + TD * .060 + r * .058, TB + TD * .092 + r * .080], r, .024, 'jleaf', 'tail0', False, -.22, .25, .0, 4, 8, 5)
for i in range(9): a = i * 2 * pi / 9; r = TU * np.cos(a) + TW * np.sin(a); l = .085 * rr.uniform(.8, 1.2); p, n = K.hit(TB + r * .040 - TD * .10, TD, .3) or (TB, TD); lock([p - TD * .015, p + TD * l * .30 + r * .012, p + TD * l * .60 + r * .030, p + TD * l * .80 + r * .060], r + TD * .2, .020, 'mane', 'hips', False, .42, 7, 6)
# ------------------------------------------------------------------ one petal that will not land; it flies ahead and the fawn wants it
PP = h(-.060, .125, .560); B('orb0', 'root', PP); d = unit(V(.55, .35, -.75)); n = unit(V(.55, .55, .60)); l = .105; leafg([PP - d * l * .5, PP - d * l * .15 + n * l * .10, PP + d * l * .2 + n * l * .16, PP + d * l * .5 + n * l * .30], n, .044, 'petal', 'orb0', False, .22, .10, .0, 2, 9, 5, PET, .0025)
PL = catmull([PP + V(-.02, -.02, .0), PP + V(-.09, -.08, .01), PP + V(-.12, -.18, -.02), PP + V(-.06, -.29, -.06)], 30)
for i, (j, r) in enumerate(((3, .0062), (8, .0050), (13, .0052), (18, .0038), (23, .0034), (28, .0024))): egg(PL[j] + V(np.sin(i * 2.4), np.cos(i * 2.4), 0) * .008, V(1, 1, 1) * r, 'mote', 'orb0', False, (0, 1, 0), 5, 7)
# ------------------------------------------------------------------ sprouts between the toes; one small garden where it stood (picture only)
for bn, C, d in TOES:
    q = V(d[2], 0, -d[0])
    if d[2] > -.5 and rr.random() < .8: s_ = rr.choice([-1, 1]); p = C[1] + q * s_ * .014 + V(0, .006, 0); g = unit(V(0, 1, 0) + d * .35 + q * s_ * .5); l = rr.uniform(.030, .046); leafg([p - g * .006, p + g * l * .5, p + g * l + d * .008], V(0, .3, 0) + d, .0085, 'sprout', bn, True, .3, .2, .0, 2, 5, 3, LP, .002, False)
B('perch0', 'root', V(0, 0, 0)); GP = V(.30, 0, .33); r3 = np.random.default_rng(5)
for i in range(3): f = i * 2.399 + 1.; r = .030 + .012 * i; q = GP + V(np.sin(f) * r, 0, np.cos(f) * r); tip = q + V(np.sin(f) * .02, .085 - .018 * i, np.cos(f) * .02); tube([q - V(0, .01, 0), lerp(q, tip, .5) + V(.004, 0, 0), tip], [.0042, .0034, .0028], 'sap', 'perch0', 6, 5); blossom(tip, V(np.sin(f) * .5, 1, np.cos(f) * .5 + .3), .044 - .006 * i, 'perch0', False, f, .5)
for i in range(12): f = i * 2.399; r = .014 + .060 * np.sqrt(i / 12); q = GP + V(np.sin(f) * r, -.01, np.cos(f) * r); g = unit(V(np.sin(f) * .5, 1, np.cos(f) * .5)); l = r3.uniform(.045, .080); leafg([q, q + g * l * .5, q + g * l + V(np.sin(f), -.2, np.cos(f)) * l * .22], V(np.sin(f), .3, np.cos(f)), .0085, 'sprout', 'perch0', False, .3, .2, .0, 2, 5, 3, LP, .002, False)
# ------------------------------------------------------------------ paint
def legbark(P):
    """1 where the leg is wood: only the shins, the border runs out in fibres"""
    n = fib(P, (70, 10, 70), 1.) - .5; return smooth(.300, .215, P[:, 1] + .13 * n)
def furc(P, N):
    """colour of the coat: sunlit mint on the back, deeper green below, cream belly, pale leaves on it"""
    g = np.where(P[:, 1] > .80, fib(P, (60, 30, 22)), fib(P, (70, 34, 14))); f = fib(P, (150, 70, 34)); up = smooth(.38, .80, P[:, 1]); v = np.clip(.30 + .34 * up + .50 * (g - .5) + .26 * (f - .5), 0, 1); c_ = ramp(FUR, v); un = smooth(.52, .46, P[:, 1] + .05 * (g - .5)) * smooth(-.1, -.6, N[:, 1]) * smooth(.36, .42, P[:, 1]); c_ = mix(c_, X('#e9f7c4'), un * .8); m, r = spotm(P); m = m * smooth(.40, .46, P[:, 1]); c_ = mix(c_, ramp(['#c8f29a', '#f4ffd0'], np.clip(.55 + .9 * (g - .5), 0, 1)), m * .95); return mix(c_, X('#7fd07c'), r * .55), g, m
def coat_(A, N, q, P): c_, g, m = furc(P, N); return np.ones(len(P)), c_, .10 * m
def bark_(A, N, q, P): m = legbark(P); g, w = fib(P, (85, 11, 85), 1.), noise3(P, 9., 3); c_ = ramp(BARK, np.clip(.40 + 1.0 * (g - .5) + .6 * (w - .5) + .08 * N[:, 1], 0, 1)); return m, mix(c_, X('#8fe88a'), smooth(.030, .006, P[:, 1]) * .55), 0.
def shinsap(A, N, q, P): n = noise3(P * V(1, .14, 1) + 2.3, 22., 2); ln = smooth(.018, .004, np.abs(n - .5)); return ln * legbark(P) * smooth(.04, .10, P[:, 1]) * .8, '#ffc862', .55
def knot_(A, N, q, P): d = np.linalg.norm((A - KH) * V(1, .84, .55), axis=1); g = fib(P, (90, 14, 90), 1.); return smooth(.082, .060, d + .030 * (g - .5)), ramp(BARK, np.clip(.38 + 1. * (g - .5), 0, 1)), 0.
def knotin(A, N, q, P): v = (A - KH) / V(.044, .055, .060); d = np.linalg.norm(v, axis=1); m = smooth(1.10, .98, d) * (((KH - P) * N).sum(1) > 0); return m, ramp(['#ffc64a', '#ee8418', '#8a340e'], np.clip((A[:, 2] - KH[2] + .050) / .060, 0, 1)), .75
def blush(A, N, q, P): d = np.linalg.norm((hq(q) - V(.108, -.074, .140)) / V(.042, .030, .050), axis=1); return smooth(1.2, .2, d) * .50, '#ff9080', .03
def nose_(A, N, q, P): a = hq(q); wx = .030 * (1 - .45 * np.clip((-.040 - a[:, 1]) / .026, 0, 1)); d = np.linalg.norm((a - V(0, -.038, .348)) / np.c_[wx, 0 * wx + .0255, 0 * wx + .034], axis=1); return smooth(1.12, .94, d), mix(X('#7a3a50'), X('#d88a94'), smooth(.1, .9, N[:, 1]) * .75), 0.
def lips_(A, N, q, P): d = np.abs(P[:, 1] - K.my(P)) / H; z = q[:, 2]; ok = smooth(.170, .205, z) * (np.abs(q[:, 0]) < .1); ph = smooth(.0032, .0012, np.abs(q[:, 0])) * (z > .30) * smooth(-.095, -.088, q[:, 1]) * smooth(-.058, -.066, q[:, 1]); return np.maximum(smooth(.0036, .0014, d / np.interp(z, [.17, .22, .28], [.45, .8, 1.])) * ok, ph) * .85, '#6a3036', 0.
def lash_(A, N, q, P): a = hq(q); C = catmull([V(.182, .024, .090), V(.186, .034, .058), V(.180, .052, .022)], 40); d, j = cKDTree(C).query(a, workers=-1); return smooth(1.2, .6, d / (.0075 * (1.05 - j / 39))) * .85, '#2a1426', 0.
K.coat('#22a873', '#22a873', '#22a873', 'bare', .04, 1., tone=.04, gap=.2, nose=None, mouthc='#5a2030', rough=.72, marks=[coat_, bark_, shinsap, knot_, knotin, face_, blush, lash_, nose_, lips_])
skin0, pal0 = K._skin, K._pal
def skin(P, N): c_, hm, ro, em = skin0(P, N); g = np.where(P[:, 1] > .80, fib(P, (60, 30, 22)), fib(P, (70, 34, 14))); f = fib(P, (150, 70, 34)); w = legbark(P); q = (P - K.hc) / H; dl = np.abs(P[:, 1] - K.my(P)) / H * 1.; lp = smooth(.006, .0, dl) * smooth(.170, .205, q[:, 2]); return c_, hm + (.0030 * (g - .5) + .0016 * (f - .5)) * (1 - w) + .0050 * w * (fib(P, (85, 11, 85), 1.) - .5) - .0030 * lp, ro, em
borrow(G_, 'leaf_01', 'pal'); pal_ = pal
def pal(p, t, x, P, N, wob=0.):
    nm = next(k for k, v in K.pals.items() if v is p)
    if nm == 'fuzz': c_, g, m = furc(P, N); s_ = np.abs(x - .5) * 2; c_ = c_ * (.90 + .20 * smooth(.2, 1., t) - .10 * s_ ** 2)[:, None]; return c_, .0014 * (noise3(np.c_[x * 14, t * 2, P[:, 2] * 3], 1., 2) - .5), np.full(len(t), .66), c_ * (.05 * m)[:, None]
    c_, hm, ro, em = pal_(p, t, x, P, N, wob)
    if nm == 'twig': gr = ramp(['#6a4a72', '#4a8f58', '#5fcf74', '#b8f58e'], np.clip(t * 1.25 + .18 * (noise3(np.c_[np.cos(x * 6.28) * 5, np.sin(x * 6.28) * 5, t * 5], 1., 2) - .5), 0, 1)); c_ = mix(gr, c_, .25 * smooth(.35, .0, t)); em = em * .8 + c_ * .08
    if nm == 'ear': c_ = mix(c_, X('#ffd0c0'), .10)
    return c_, hm, ro, em
K._skin, K._pal = skin, pal; K.shade = (.74, .62, .78); K.alive = .08
# ------------------------------------------------------------------ pose: it wants the petal and forgets its feet
K.pose = dict(neck=[.06, .10, 0], head=[-.04, .16, .16], faR=[-.10, 0, .10], fbR=[.10, 0, 0], faL=[.16, 0, -.14], fbL=[-.10, 0, 0], baR=[.06, 0, .05], baL=[-.12, 0, -.06], tail0=[.10, .10, 0], root=[0, -.10, 0])
from wonder import wonder
wonder(K, into='petals', shed=['petal'], flow=[('mane', .5)], trace='blossoms', power=tuple(KH), reach=.12)
K.save(res=.0048, tris=24000, head_tex=2.4)
