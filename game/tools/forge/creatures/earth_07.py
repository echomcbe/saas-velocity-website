"""EARTH 7. RATELGAR, the One Who Does Not Care. Once it walked through a landslide, because the honey was on the other side. The landslide has been following it ever since and has not landed yet.
ONE IDEA: a small, broad brawler in the front of a breaking wave of rock. Its white cloak begins as fur on the brow, turns to chalk over the back and stands up behind it as a wave of slabs that curls over its head and hangs there.
Impossible body: from the shoulders back the coat IS the landslide. What cannot be: tons of stone in the air that wait for its fist.
Power: the fists, ringed with baked clay; when one comes down the wave slides one step further (Broken Ground, Clay Fist). Honey light glows in the hollow of the wave.
Outline: low wide wedge, two huge forearms, one fist up, a curling crest above. Ring: the clay ring round each fist. Motif: the broken slab.
55 ink violet / 25 chalk / 12 terracotta / 8 honey. Small: big eyes, few and bold shapes. Differs from all others: lowest and widest, the only one that fights with its hands on the ground, the only frozen movement."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
from earth_a_kit import _locks
GLOW = '#ffc24a'; H = .60
K = Rock('earth_07'); K.shade = (.50, .44, .66); b = K.b; B = b.bone
eyes_with(iris=(.0, -.06, .70), pupil=(.34, .46), edge=.08)
# ================================================================ body: a barrel on short legs, all the weight in the shoulders
K.S, K.L, K.H = .56, .40, H; K.hc = V(0, .600, .700); hc = K.hc; h = K.h; K.nb = V(0, .56, .44); K.nk = [K.nb]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .40, -.36]); B('spine', 'hips', [0, .45, -.06]); B('chest', 'spine', [0, .49, .20]); B('neck', 'chest', [0, .56, .44]); B('head', 'neck', h(0, -.05, -.20)); B('jaw', 'head', h(0, -.10, .02)); T = K.tail = [V(0, .40, -.56), V(0, .36, -.68), V(0, .34, -.80), V(0, .35, -.91), V(0, .39, -1.00), V(0, .45, -1.06)]; p = 'hips'
for i in range(5): p = B(f'tail{i}', p, T[i])
b.ell('chest', [0, .500, .235], [.290, .235, .270], .10); b.ell('spine', [0, .440, -.06], [.255, .205, .300], .12); b.ell('hips', [0, .400, -.350], [.245, .205, .225], .10); b.cap('neck', [0, .560, .36], h(0, .0, -.08), .200, .165, .10); b.chain([f'tail{i}' for i in range(5)], T, [.085, .075, .062, .048, .034, .012], .05)
A_ = [V(.235, .560, .270), V(.415, .335, .200), V(.385, .160, .425), V(.385, .080, .490)]; R_ = [V(.160, .400, -.370), V(.255, .235, -.250), V(.235, .105, -.425), V(.240, .055, -.375)]
for n, P, par in (('f', A_, 'chest'), ('b', R_, 'hips')): K.pair(n + 'a', par, P[0]); K.pair(n + 'b', n + 'a', P[1]); K.pair(n + 'c', n + 'b', P[2])
b.ell('faR', A_[0] + V(.030, -.01, .0), [.135, .165, .150], .08, rot(0, 0, 28)); b.cap('faR', A_[0], A_[1], .120, .092, .06); b.ell('fbR', lerp(A_[1], A_[2], .34) + V(.012, .01, -.01), [.098, .140, .108], .05, align(A_[2] - A_[1])); b.cap('fbR', A_[1], A_[2], .088, .066, .04)
FC = A_[3]; b.ell('fcR', FC + V(0, -.022, -.004), [.088, .046, .080], .03); b.cap('fcR', A_[2] + V(0, -.01, .01), FC + V(0, -.012, -.02), .056, .062, .03)      # a slim wrist, then a broad digging paw
FG = [(-.066, .052, .92), (-.024, .070, 1.05), (.021, .070, 1.0), (.063, .050, .88)]; CLW = []
for x, z, k in FG:
    a_ = x * 3.2; d = V(np.sin(a_), 0, np.cos(a_)); q0, q1, q2 = FC + V(x, -.012, z * .55), FC + V(x, .004, z) + d * .030 * k, FC + V(x, -.030, z) + d * .074 * k; b.cap('fcR', q0, q1, .030, .0285, .010); b.cap('fcR', q1, q2, .0275, .0245, .008); b.ell('fcR', q2 + V(0, -.016, -.004), [.022, .016, .024], .005); CLW.append((q2, d, k))
b.ell('fcR', FC + V(0, -.060, .030), [.050, .018, .030], .008); b.ell('fcR', FC + V(.038, -.060, -.012), [.028, .016, .030], .008); b.ell('fcR', FC + V(-.038, -.060, -.012), [.028, .016, .030], .008)
b.cap('fcR', FC + V(-.070, -.020, -.020), FC + V(-.108, -.034, .030), .028, .022, .010); CLW.append((FC + V(-.108, -.034, .030), unit(V(-.5, 0, .9)), .8))
b.ell('baR', lerp(R_[0], R_[1], .45), [.110, .150, .140], .07, rot(-24, 0, 16)); b.cap('baR', R_[0], R_[1], .110, .078, .06); b.cap('bbR', R_[1], R_[2], .072, .048, .04); K.paw('bcR', R_[3], 1.65, 4)
K.bear(ml=.62, mw=1.02, cheek=1.15, brow=1.35); K._e('head', (0, .115, -.02), (.19, .10, .20), .06); K._c('head', (0, .060, .16), (0, .000, .29), .050, .044, .05); K._e('head', (.056, -.076, .25), (.056, .046, .070), .04)
NZ = K.nz; b.ell('head', h(0, .004, NZ + .022), V(.060, .042, .036) * H, .010 * H); b.cut('head', h(.030, -.002, NZ + .050), V(.017, .015, .026) * H, .006 * H, rot(0, 24, 24)); b.cut('head', h(.052, -.012, NZ + .030), V(.016, .008, .020) * H, .005 * H, rot(0, 50, 20)); b.cut('head', h(0, -.034, NZ + .060), V(.006, .034, .022) * H, .005 * H); K.nos = [(0, .002, NZ + .024)]      # a wet pad, two comma nostrils, the groove to the lip
K.freeze(); ED = unit(V(.50, .10, .86)); p, n = K.hit(h(.10, .042, .05), ED, .5); EO = (p - hc) / H
b.cut('head', h(*(EO + ED * .010)), V(.120, .090, .030) * H, .030 * H, np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1)); IN_ = unit(np.cross(V(0, 1, 0), ED)); b.cut('head', h(*(EO - IN_ * .105 - V(0, .030, 0) + ED * .016)), V(.045, .060, .034) * H, .022 * H, np.stack([IN_, np.cross(ED, IN_), ED], 1)); b.ell('head', h(*(EO - ED * .052)), V(.094, .074, .060) * H, .012 * H)
EYES['brawl'] = [(-1.04, -.40), (-.52, .02), (.02, .26), (.62, .46), (1.12, .54), (1.00, -.02), (.54, -.52), (-.10, -.66), (-.72, -.58)]
K.look('brawl', at=tuple(EO - ED * .004), look=tuple(ED), size=.112, top='#b4470e', low='#ffd24a', tilt=3, lid=.026, glow=.35, lash='#0e0a1c', pupil='#0a0610')
b.ell('head', h(.205, .085, -.045), V(.050, .062, .036) * H, .02 * H, rot(0, 30, -20)); b.cut('head', h(.222, .085, -.020), V(.028, .040, .020) * H, .012 * H)
K.freeze()
# ================================================================ colours
CH = ['#6a5a86', '#b9a9b4', '#f0e4d4', '#fffaf0']; TC = ['#6a2430', '#b04a30', '#d9774a', '#f6b684']
K.pal('chalk', ['#c8b8c4', '#f2e8dc', '#ffffff'], rough=.9); K.pal('ink', ['#150f2a', '#2e2354', '#5a4a92'], rough=.8); K.pal('claw', ['#5a4a6a', '#e8d8c0', '#fff6e6'], rough=.6); K.pal('tooth', ['#e8d4b4', '#fffaf0'], rough=.5)
CAV = V(0, .84, .02)
def hollow(A, N, x): d = unit3(CAV - A); return smooth(.10, .80, (N * d).sum(1)) * smooth(1.0, .35, np.linalg.norm(A - CAV - V(0, .05, -.15), axis=1)) * .30
chalk = stone(CH, 4., .55, .62, .7, rim='#ffffff', strata=((0, 1, .15), .055, ['#d9714a', '#f2e4d2', '#c9b2bc', '#fff4e4', '#8a6a9a'], .42), glow=('#ffb43a', hollow), seed=2)
chalk0 = chalk
def chalk(P, N, x):      # outside chalk; inside, honey light that dies away through clay red to plum at the rim
    c, hm, ro, e = chalk0(P, N, x); i = np.floor(x / 2 + 1e-4); d = unit3(CAV - P); k = smooth(.0, .55, (N * d).sum(1)); t = np.clip(1.08 - cKDTree(PC).query(P * V(0, 1, 1))[1] / 199. + .22 * (h01(i, 7) - .5) + .22 * (noise3(P, 9., 3) - .5), 0, 1); q = ramp(['#ffe08a', '#ffb638', '#ec7a34', '#a83e4a', '#5a2a66'], t); b = np.abs(((P[:, 1] + .15 * P[:, 2] + .03 * noise3(P, 5., 3)) / .045 % 1) - .5) * 2; q = q * (1 - .22 * smooth(.6, 1., b))[:, None]; lt = k * smooth(.62, .05, t); ed = smooth(.32, .03, np.clip(x - 2 * i, 0, 1)); q = mix(q, X('#fff0b8'), ed * lt * .8); return mix(c, q, k), hm, ro, e + q * (lt * .95)[:, None]
clay = stone(TC, 6., .6, .55, .65, rim='#ffd9ae', seed=4); clay2 = stone(TC, 6., .6, .50, .6, rim='#ffd9ae', crack=(.07, '#ffc24a', .9), seed=5)
# ================================================================ the cloak: fur on the brow, chalk blocks over the back
LINE = catmull([h(0, .16, .22), h(0, .26, .0), V(0, .770, .46), V(0, .745, .22), V(0, .680, -.10), V(0, .610, -.36), V(0, .47, -.55)], 50)
axis = catmull([h(0, .02, .20), h(0, .02, -.05), V(0, .56, .40), V(0, .50, .20), V(0, .45, -.06), V(0, .40, -.34), V(0, .42, -.50)], 50)
bn = lambda t: 'head' if t < .20 else 'neck' if t < .34 else 'chest' if t < .56 else 'spine' if t < .74 else 'hips'
K.freeze0 = K.base
# ================================================================ painting
def coat(A, N, q, P):
    st_ = noise3(A * V(60, 14, 14), 1., 3) - .5; up = smooth(.1, .8, N[:, 1]); c = mix(X('#1a1232'), X('#43347a'), np.clip(up * .8 + .5 * st_ + .15, 0, 1)); c = mix(c, X('#7a4a8a'), smooth(.30, .05, A[:, 1]) * .35); return np.ones(len(A)), c, 0
def cap(A, N, q, P):
    z = q[:, 2]; j = .022 * np.sin(q[:, 0] * 60 + z * 9); hd = smooth(-.36, -.22, z) * smooth(-.4, -.2, q[:, 1]); ln = np.interp(z, [-.4, -.1, .10, .22, .33, .5], [-.06, .02, .105, .125, .16, .20]); m1 = smooth(ln - .05, ln + .05, q[:, 1] + j + .10 * (noise3(A * V(60, 20, 20), 1., 2) - .5)) * hd * smooth(.40, .34, z); return m1 * .7, '#8a7aa6', 0
def back(A, N, q, P): return smooth(.16, .30, N[:, 1] + .20 * (noise3(A, 12., 2) - .5)) * (A[:, 1] > .42) * (q[:, 2] < -.12) * (A[:, 0] < .30) * .7, '#8a7aa6', 0
wd = unit(A_[3] - A_[2]); WR = align(wd, (1, 0, 0))
SG = ((10, -.010, .050, (1.1, .8, 1.)), (62, .018, .036, (.9, 1.2, .9)), (118, -.006, .046, (1.2, .8, .9)), (170, .030, .028, (1., 1., .8)), (232, .004, .040, (1., .9, 1.1)), (300, -.014, .030, (.9, 1.1, 1.)), (36, -.062, .034, (1., 1.2, .8)), (92, -.070, .024, (.9, 1., 1.)), (145, -.058, .030, (1.1, .9, 1.)), (20, -.112, .020, (1., 1.2, 1.)), (128, -.108, .017, (1., 1., 1.)))      # clay breaks through the fur in uneven lumps, larger towards the fist, some missing
SW = []
for an_, up_, r_, sq_ in SG: e = WR[:, 0] * np.cos(np.radians(an_)) + WR[:, 2] * np.sin(np.radians(an_)); hp_, _ = K.hit(A_[2] + wd * up_, e, .3); SW.append((hp_ - e * r_ * .10, r_))
def seam(A, N, q, P): d = np.min([np.linalg.norm(A - c, axis=1) - r_ * .98 for c, r_ in SW], 0); return smooth(.022, .006, d + .012 * (noise3(A, 40., 2) - .5)) * .85, '#0c0716', 0
eo = V(*EO)
K.coat('#43347a', '#2a2050', '#1a1232', tex='fur', size=.05, relief=.8, tone=.2, gap=.4, mouthc='#220a1c', rough=.85, nose='#1c1226', marks=[coat, back, cap, seam, K.m_head('#0f0a20', eo, (.125, .100, .11), .35), lambda A, N, q, P: (smooth(.046, .036, A[:, 1]) * smooth(-.1, -.5, N[:, 1]) * smooth(.24, .20, np.linalg.norm((A - FC) * V(1, 0, 1), axis=1)), '#d8687a', 0), K.m_head('#8a5f9a', (0, -.05, .36), (.12, .075, .10), .5), K.m_head('#191022', (0, .002, K.nz + .024), (.066, .048, .050), .14), K.m_line('#0a0610', [(0, -.03, K.nz + .05), (0, -.085, K.nz + .02)], .007, head=True), K.m_head('#050208', (.032, -.003, K.nz + .045), (.020, .017, .030), .2)])
K.claw(1.9)
for q, d, k in CLW: K.hard2([q - d * .010, q + d * .034 * k + V(0, .010, 0), q + d * .078 * k + V(0, -.004, 0), q + d * .112 * k + V(0, -.030, 0)], [.0165, .0150, .0095, .0008], 'claw', 'fcR', True, n=14, seg=8)
def fang(a, L_, r_, up):      # one tooth, rooted deep under the lip
    zc = K.hc[2] + H * lerp(K.mz[0], K.mz[1], .42); sg = 1 if up else -1; a = np.radians(a); d = V(np.sin(a), 0, np.cos(a)); y = K.my(V(0, 0, zc)[None])[0]
    for _ in range(3): p, nn = K.hit(V(0, y + sg * .030 * H, zc), d, .9 * H + .2); y = K.my(p[None])[0]
    nn = unit(nn * V(1, 0, 1)); b_ = p - nn * r_ * H * 1.35; b_[1] = y + sg * .010 * H; t_ = V(b_[0], y - sg * L_ * H, b_[2]) + nn * r_ * H * .5; K.hard2([b_, lerp(b_, t_, .5) + nn * r_ * H * .35, t_], [r_ * H, r_ * H * .85, r_ * H * .05], 'tooth', 'head' if up else 'jaw', n=12, seg=9)
K.pal('gum', ['#1e0a1e', '#3e1230', '#6a2a44'], rough=.75)
def lip(a, up, dy=.012, dn=.020):
    zc = K.hc[2] + H * lerp(K.mz[0], K.mz[1], .42); sg = 1 if up else -1; d = V(np.sin(a), 0, np.cos(a)); y = K.my(V(0, 0, zc)[None])[0]
    for _ in range(3): p, nn = K.hit(V(0, y + sg * .030 * H, zc), d, .9 * H + .2); y = K.my(p[None])[0]
    nn = unit(nn * V(1, 0, 1)); return V(p[0], y + sg * dy * H, p[2]) - nn * dn * H
for up in (True, False):
    am = np.radians(80 if up else 60); aa = np.linspace(-am, am, 17); K.hard2([lip(a, up, .006, .030) for a in aa], [.004] + [.0100 * H] * 15 + [.004], 'gum', 'head' if up else 'jaw', False, n=52, seg=9)
for a, L_, r_, up in ((27, .082, .0195, True), (6, .020, .0095, True), (47, .034, .0125, True), (66, .022, .0110, True), (15, .062, .0160, False), (38, .024, .0110, False)): fang(a, L_, r_, up)
# ================================================================ clay: a ring round each fist, plates on knuckles and shoulders
for i, ((c_, r_), (an_, up_, _, sq_)) in enumerate(zip(SW, SG)): K.chunk(c_, r_, clay2, 'fcR' if up_ > -.05 else 'fbR', 70 + i, sq_, 10, None, True)
for i, x in enumerate((-.062, -.021, .021, .062)): K.poly_slab(irregular(6, .026, i, .10, (.85, 1.15)), -.012, .016, clay, 'fcR', True, frame=align((0, .60, .80), (0, 1, -.7)), o=FC + V(x * .95, .020, .050 - .014 * (abs(x) / .06) ** 2), bevel=.2)
P, N, r = K.seeds((0, .3, .0), (.6, .8, .5), .125, lambda P, N: (np.linalg.norm((P - A_[0] - V(.09, .06, .0)) / V(.12, .15, .16), axis=1) < 1.) & (N[:, 0] > .35), seed=3); K.mosaic(P, N, r, clay, 'faR', thick=.042, gap=.012, tilt=.26, most=.85, flow=lambda P, N: np.tile(V(0, .5, .8), (len(P), 1)))
pk = lambda P, N: (mantle(P, N) < .35) & (P[:, 1] > .09) & (P[:, 1] < .60) & (np.linalg.norm(P - FC, axis=1) > .13) & (np.linalg.norm(P - A_[2], axis=1) > .06) & (P[:, 2] < .47)
def mantle(P, N, soft=.10):      # how much of the white coat grows here: 1 on the crown and the back, dying away hair by hair
    q = (np.c_[np.abs(P[:, 0]), P[:, 1:]] - hc) / H; ln = np.interp(q[:, 2], [-.4, -.1, .10, .22, .33, .5], [-.06, .02, .105, .125, .19, .30]); hd = (q[:, 1] - ln) / .07; bd = (N[:, 1] - .22 - .5 * smooth(.30, .10, P[:, 1] - .30)) / .22; m = np.where(P[:, 2] > .50, hd, np.where(P[:, 2] < .38, bd, lerp(bd, hd, np.clip((P[:, 2] - .38) / .12, 0, 1)))); return np.where(P[:, 1] > .36, m, -9.)
h1 = lambda P, k: h01(np.round(P[:, 0] * 911) + 17 * np.round(P[:, 1] * 733) + 5 * np.round(P[:, 2] * 577), k)
def eyefar(P): d = np.c_[np.abs(P[:, 0]), P[:, 1:]] - h(*EO); return np.maximum(np.hypot((d @ IN_) / (.166 * H), (d @ np.cross(ED, IN_)) / (np.where(d @ np.cross(ED, IN_) * np.sign(np.cross(ED, IN_)[1]) < 0, .100, .076) * H)), 0) + 9 * ((d @ ED) < -.09 * H)
def headfur(P, N): q = (P - hc) / H; dy = (P[:, 1] - K.my(P)) / H; mz_ = q[:, 2] > K.mz[0] - .02; ns = np.linalg.norm((q - V(0, .002, NZ + .024)) / V(.074, .056, .070), axis=1); return (eyefar(P) > 1.) & ((dy > .040) | (dy < -.030) | ~mz_) & (ns > 1.) & (q[:, 2] > -.58) & (P[:, 1] > .36)
def hflow(P, N): d = unit3(P - h(0, .03, NZ + .06)); return d * V(1.1, .9, 1) + V(0, 0, -.55) + V(0, -.45, 0) * smooth(.0, -.12, (P[:, 1] - hc[1]) / H)[:, None]
def hlen(P, N): q = (P - hc) / H; return lerp(.082, .024, smooth(-.10, .34, q[:, 2])) * (1 + .35 * (mantle(P, N) > 0))
def hpal(P, N): m = mantle(P, N) + 1.1 * (h1(P, 3) - .5); q = (P - hc) / H; e = eyefar(P); return np.where((e < 1.30) & (q[:, 2] > -.02), 'ink', np.where(m > .45, 'chalk', np.where(m > .05, 'ash', np.where(e < 1.35, 'ink', np.where((q[:, 2] > .20 + .10 * (h1(P, 5) - .5)) & (q[:, 1] < .06), 'muz', 'fur')))))
K.pal('fur', ['#120c26', '#3a2c74', '#7b63b8'], rough=.85); K.pal('ash', ['#3a2c5e', '#a898c0', '#f4ead8'], rough=.9); K.pal('muz', ['#34205a', '#75509a', '#b590c8'], rough=.85)
_locks()(K, (0, .30, .34), (.34, .90, 1.02), headfur, hflow, hlen, lambda P, N: lerp(.0175, .0080, smooth(-.10, .30, (P[:, 2] - hc[2]) / H)), lambda P, N: (lambda q: np.where((q == 'neck') & (P[:, 2] > .455) & (N[:, 1] > .1), 'head', q))(K.nearbone(P)), hpal, lift=.09, width=.135, m=4, seed=5, name='head fur')
K.pelt((0, .34, -.62), (.40, .80, .33), lambda P, N: (mantle(P, N) + 1.0 * (h1(P, 4) - .5) > .0), lambda P, N: np.c_[N[:, 0] * .55, -.35 - .5 * np.abs(N[:, 0]), np.full(len(P), -1.)], lambda P, N: .085 + .05 * noise3(P, 5., 2), .031, lambda P, N: np.where(mantle(P, N) + .8 * (h1(P, 6) - .5) > .35, 'chalk', 'ash'), lift=.26, width=.17, m=4, seed=8, name='mantle')      # the mantle grows hair by hair, white between dark, never a cap
K.pelt((0, .50, .24), (.36, .90, .60), lambda P, N: (mantle(P, N) + .5 * (h1(P, 9) - .5) > .55) & (P[:, 2] < .50 + .1 * (h1(P, 2) - .5)), lambda P, N: np.c_[N[:, 0] * .4, -.25 - .3 * np.abs(N[:, 0]), np.full(len(P), -1.)], .105, .023, lambda P, N: np.where(mantle(P, N) + .8 * (h1(P, 9) - .5) > .3, 'chalk', 'ash'), lift=.42, width=.14, m=4, seed=12, name='nape'); K.pelt((0, .22, -1.10), (.16, .60, -.56), lambda P, N: P[:, 2] < -.58, lambda P, N: np.c_[N[:, 0] * .3, .25 * smooth(-.8, -1.05, P[:, 2]) - .10, np.full(len(P), -1.)], lambda P, N: lerp(.095, .065, smooth(-.6, -1.05, P[:, 2])), .021, lambda P, N: np.where(P[:, 2] < -.96 + .05 * (h1(P, 7) - .5), 'chalk', np.where((N[:, 1] > .5) & (h1(P, 8) > .35), 'ash', 'fur')), lift=.24, width=.22, m=4, seed=9, name='tail'); K.pelt((0, .05, -.65), (.62, .72, .62), pk, lambda P, N: np.tile(V(.0, -.75, -.75), (len(P), 1)), lambda P, N: .060 + .035 * noise3(P, 4., 2), .034, 'fur', lift=.22, width=.26, m=4)
# ================================================================ the wave
for i, (q, par) in enumerate((((0, .50, -.52), 'hips'), ((0, 1.02, -.76), 'veil0'), ((0, 1.40, -.30), 'veil1'))): B(f'veil{i}', par, q)
PR = np.array([(0, .36, -.50), (0, .58, -.68), (0, .86, -.80), (0, 1.14, -.74), (0, 1.36, -.48), (0, 1.44, -.12), (0, 1.38, .24), (0, 1.22, .46), (0, 1.05, .50)], float); PC = catmull(PR, 200); HW = PchipInterpolator([0, .15, .35, .6, .85, 1.], [.18, .27, .37, .49, .50, .34])
def wave(u, v):
    u, v = np.asarray(u, float), np.asarray(v, float); i = np.clip(u, 0, 1) * 199; j = np.minimum(i.astype(int), 198); c = PC[j] + (PC[j + 1] - PC[j]) * (i - j)[..., None]; T_ = unit3(PC[j + 1] - PC[j]); nn = np.stack([0 * u, -T_[..., 2], T_[..., 1]], -1); w = HW(np.clip(u, 0, 1)); s_ = np.sin(v * 1.35) / np.sin(1.35); return c + np.stack([s_ * w, 0 * u, 0 * u], -1) - nn * (.20 * (v ** 2) * w / .4)[..., None] * -1 * WS + np.stack([0 * u, .03 * np.sin(v * 3 + u * 5), .05 * np.sin(v * 2.2 + 1)], -1)
WS = 1.
P, N, r, (u, v) = K.onsurf(wave, lambda u, v: .185 - .04 * h01(np.round(u * 5) + 9 * np.round(v * 2), 2) - .045 * np.abs(v) - .035 * smooth(.75, 1., u), seed=5, out=CAV); vb = lambda p: (lambda t: 'veil0' if t < .30 else 'veil1' if t < .62 else 'veil2')(np.argmin(np.linalg.norm(PC - p * V(0, 1, 1), axis=1)) / 199)
print('wave slabs', len(P)); TOP = K.mosaic(P, N, r, chalk, vb, thick=.068, gap=.022, bevel=.20, tilt=.22, sink=.004, mirror=False, proj=False, half=False, lift=.001, most=.95, seed=2)
K.mosaic(P, -N, r, chalk, vb, thick=lambda P, N: .030 + .085 * h01(np.round(P[:, 0] * 91) + np.round(P[:, 1] * 57), 4) ** 1.5, gap=.016, bevel=.34, tilt=.42, sink=.006, mirror=False, proj=False, half=False, most=.98, dome=.35, seed=7)      # the inside is cut just as deep: slabs that lean and jut into the hollow
def joint(P_, N_, x): t = 1.05 - cKDTree(PC).query(P_ * V(0, 1, 1))[1] / 199. + .3 * (noise3(P_, 8., 2) - .5); c = ramp(['#ffcf6a', '#f08a30', '#a83c3a', '#4a2050', '#2a1440'], np.clip(t, 0, 1)); return c, 0 * t, np.full(len(t), .8), c * (.7 * smooth(.7, .0, t))[:, None]
nu, nv = 40, 21; UU, VV_ = np.meshgrid(np.linspace(0, .965, nu), np.linspace(-.93, .93, nv), indexing='ij'); WG = wave(UU.reshape(-1), VV_.reshape(-1)); ff = np.array([t for i in range(nu - 1) for j in range(nv - 1) for t in ([i * nv + j, (i + 1) * nv + j, i * nv + j + 1], [i * nv + j + 1, (i + 1) * nv + j, (i + 1) * nv + j + 1])]); un = (ff // nv).max(1) / nu
for bn_, lo_u, hi_u in (('veil0', -1, .30), ('veil1', .30, .62), ('veil2', .62, 2)):      # the bed the slabs lie in: no holes, only lit joints
    q_ = ff[(un > lo_u) & (un <= hi_u)]; K.put(WG, q_, .5, joint, bn_, hard=False); K.put(WG, q_[:, ::-1], .5, joint, bn_, hard=False)
for i, v_ in enumerate(np.linspace(-.92, .92, 9)):      # the claws of the crest, in order from the middle to the sides
    p = wave(np.array([.985]), np.array([v_]))[0]; q = 1 - .55 * abs(v_); d = V(v_ * .28, -.85, .10 + .25 * np.sin(i * 2.)); K.shard(p - unit(d) * .03, d, .24 * q * (1.2 if i % 2 else .75), .052 * (.6 + .4 * q), chalk, 'veil2', sides=5, seed=i, flat=.7)
for sx in (-1, 1):
    for i, u_ in enumerate(np.linspace(.40, .90, 6)): p = wave(np.array([u_]), np.array([sx * 1.02]))[0]; K.shard(p, V(sx * .75, -.35, .55 - .5 * (u_ < .6)), .13 + .03 * np.sin(i * 2.4), .036, chalk, vb(p), sides=5, seed=20 + i, flat=.7)
for i, (c, r_) in enumerate((((.30, .98, .62), .040), ((-.24, 1.02, .66), .032), ((.54, .90, .30), .030), ((-.56, .92, .24), .036))): B(f'orb{i}', 'veil2', c); K.chunk(c, r_, chalk, f'orb{i}', seed=i, n=9)
# ================================================================ pose: right fist planted, left fist up, chin down, looking straight at you
D = np.radians
K.pose = {'chest': [D(-6), D(10), D(5)], 'neck': [D(6), D(8), 0], 'head': [D(6), D(14), D(-5)], 'jaw': [.10, 0, 0], 'tail0': [D(10), D(-14), 0], 'tail2': [0, D(-16), 0]}
tip = FC - V(0, .080, 0); K.reach(['faR', 'fbR', 'fcR'], tip, (.40, .0, .52), (0, 8, 0)); K.reach(['faL', 'fbL', 'fcL'], tip * V(-1, 1, 1), (-.36, .56, .86), (-78, 16, -8), start=[(-.8, .2, 0), (-.5, 0, 0)])
from wonder import wonder
wonder(K, trace='dust', flow=[], power='fcR', reach=.28)
from solid import solid; solid(K)
K.save(res=.0062, tris=60000)
