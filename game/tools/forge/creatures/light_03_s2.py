"""LIGHT 3, stage 2. CHANTICROW, whose voice cracks on the second note.
Power: the sun has come half way up in the clouds of its rump and holds three feathers of light, no two of them alike: one long and bent, one straight, one still half in its sheath
One idea: everything has grown, but nothing at the same speed. Legs first, then the neck, then the comb, which is so long that it falls over one eye.
Clear mark of the family: the sun behind the back. A sliver in Chantipeep, half risen here, a whole sunrise in Chanticlair.
Child and grown one at once: yellow down on head, thighs and rump; on the breast the first clouds with gold inside; on the neck the first lances of dawn, lifted like a collar that is too big."""
import os; os.environ['STAGE'] = '2'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from chicks import *
GLOW = '#ffc24a'
G_ = globals(); X_ = V(1, 0, 0); X = hexc; rn = np.random.default_rng(9); J_ = lambda k: rn.uniform(1 - k, 1 + k)
borrow(G_, 'light_03', 'PROF', 'along', 'Cock', 'pal', 'ball', 'flame', 'beam')
K = Cock('light_03_s2'); b = K.b; B = b.bone
pal('br0', ['#ff7a1e', '#ff8f2c', '#ffae48', '#ffd08c', '#ffe4c4', '#ffc4b0'], glow=(.95, 0.)); pal('br1', ['#ff6a2c', '#ff8440', '#ffab74', '#ffc4b0', '#f0a4c0'], glow=(.75, 0.)); pal('br2', ['#ec5476', '#f4809a', '#f8b0b8', '#dca0d4'], glow=(.36, 0.))
pal('cl1', ['#d8609c', '#f79cac', '#ffcfb4', '#ffeec8'], lit=('#ffd68a', .20, .30), under=.10); pal('cl2', ['#9a54bc', '#cc7cc8', '#f6aec0', '#ffd6b8'], lit=('#ffc48c', .20, .24), under=.10); pal('hz', ['#ffd48c', '#ffb07c', '#f47c98', '#b45cbc'], lit=('#ffe2a0', .26, .55), glow=(.25, 0.))
pal('cap1', ['#ff935c', '#ffbd84', '#ffe6bc'], under=.12, shaft=('#fff2d0', .15), glow=(0., .14)); pal('cap2', ['#ec5a78', '#ff8a72', '#ffbe8a'], under=.18, shaft=('#ffdca8', .15), glow=(0., .10)); pal('cap3', ['#a850b8', '#e4669c', '#ff9c88'], under=.20, shaft=('#ffc09a', .15), lit=('#ffcf90', .22, .22))
pal('prim', ['#ffe0a0', '#ffb47c', '#f47a94', '#b45cbc'], under=.12, rib='#fff0d0', lit=('#fff0b0', .22, .80)); pal('sec', ['#ffe8b8', '#ffc48c', '#f88c98'], under=.15, rib='#fff0d0', lit=('#ffe49a', .20, .60)); pal('gcov', ['#f07c98', '#ffa88c', '#ffd49c', '#fff0c8'], glow=(.10, .16), lit=('#fff2c0', .22, .45))
pal('hour', ['#fff8da', '#ffe684', '#ffc052', '#ff8f5a', '#ee5e8c', '#a450c2', '#5038b4', '#2c2688'], rib='#fff2c0', glow=(.80, .0), stars=(.62, .62, .085)); pal('cor', ['#fff8d8', '#ffeea0', '#ffd660', '#ffb046'], glow=(.62, .40)); pal('sun', ['#ffffff', '#fffce6', '#fff0a6', '#ffde6a', '#ffc648', '#ffb040', '#ff9c4a'], glow=(1., .48))
pal('dn', ['#ffab2c', '#ffcf4e', '#ffe98e', '#fffbe0'], rough=.85, glow=(0., .16)); pal('dn_f', ['#ffc244', '#ffe07a', '#fff4bc', '#fffdf0'], rough=.85, glow=(0., .14)); pal('dn_u', ['#e8648c', '#ff9a7c', '#ffcf80', '#fff0b8'], rough=.85, glow=(0., .06))
pal('comb', ['#c81e4a', '#ec3c40', '#ff6a3a', '#ffa24a', '#ffd67a'], glow=(.26, .80), rough=.6); pal('beak', ['#ff9446', '#ffb45e', '#ffdf9c', '#fff2cc'], rough=.55); pal('beaklo', ['#ff9446', '#ffb45e', '#ffd894'], rough=.55); pal('claw', ['#ffb83c', '#ffe08a', '#fffbe0'], rough=.5, glow=(.08, .20)); pal('tongue', ['#c8305c', '#f0607a', '#ff9a90'], rough=.6)
# ---- body: a small breast carried far too high
c = V(0, 1.150, 0); R_ = rot(-36); fw, up = R_ @ V(0, 0, 1), R_ @ V(0, 1, 0); H = 1.46; hc = V(0, 1.900, .270); K.H, K.hc, K.S, K.L = H, hc, 1.2, .4; h = K.h
N0, T0 = c + fw * .19 + up * .10, c - fw * .33 + up * .09; ROOT = T0 + V(0, .09, -.02); NP = [N0, V(0, 1.520, .215), V(0, 1.690, .180), hc + V(0, -.060, -.050)]; K.nk, K.nb, K.tail = NP[1:3], N0, [T0, ROOT]
B('root', None, [0, 0, 0]); B('hips', 'root', c - fw * .18); B('spine', 'hips', c); B('chest', 'spine', c + fw * .12); B('neck', 'chest', N0); B('neck1', 'neck', NP[1]); B('head', 'neck1', hc + V(0, -.11, -.05) * H); B('jaw', 'head', h(0, -.026, .080)); B('tail0', 'hips', T0); B('tail1', 'tail0', ROOT)
b.ell('chest', c + fw * .125 + up * .015, [.204, .222, .226], .08, R_); b.ell('chest', c + fw * .07 - up * .08, [.172, .164, .212], .09, R_); b.ell('spine', c - fw * .09, [.168, .170, .222], .09, R_); b.cap('hips', c - fw * .20, T0 + V(0, .02, 0), .140, .090, .08)
b.chain(['neck', 'neck', 'neck1', 'head'], [N0 - V(0, .05, .02), NP[1], NP[2], hc + V(0, -.05, -.036)], [.150, .092, .080, .092], .08)
TRUNK = b.arrays()
AR = np.array([V(.155, 1.300, .045), V(.300, 1.215, -.085), V(.435, 1.300, -.050), V(.545, 1.300, -.130)]); AU = [0, .30, .64, 1.]; NW_ = unit(V(.44, -.50, .70)); at = lambda u: np.array([np.interp(u, AU, AR[:, k]) for k in range(3)])
DU = [0, .30, .64, .80, 1.]; DD = np.array([(.12, -.55, -.82), (.28, -.62, -.70), (.52, -.58, -.60), (.70, -.32, -.60), (.84, -.04, -.50)]); di = lambda u: unit(np.array([np.interp(u, DU, DD[:, k]) for k in range(3)])); FL = lambda u: float(np.interp(u, [0, .5, .75, 1], [.250, .300, .360, .300])); bn = lambda u: 'waR' if u < .30 else 'wbR' if u < .64 else 'wcR'
for q, s_ in ((-1, 'L'), (1, 'R')): m_ = V(q, 1, 1); B('wa' + s_, 'chest', AR[0] * m_); B('wb' + s_, 'wa' + s_, AR[1] * m_); B('wc' + s_, 'wb' + s_, AR[2] * m_)
b.cap('waR', AR[0], AR[1], .064, .042, .05); b.cap('wbR', AR[1], AR[2], .038, .030, .03); b.cap('wcR', AR[2], AR[3], .028, .014, .02)
# ---- legs: grown first, with knobbly heels and feet for a bigger bird
LEG = [V(.096, 1.040, -.030), V(.132, .770, .110), V(.124, .420, -.070), V(.136, .058, .030)]
claws = legs(K, LEG, [.108, .066, .034, .031], ((-36, .215, .0255), (2, .275, .0290), (40, .210, .0255), (172, .062, .0200)), foot=.046, thigh=(lerp(LEG[0], LEG[1], .42), [.100, .172, .116], .06, rot(-22)))
b.ell('bbR', lerp(LEG[1], LEG[2], .14), [.066, .100, .074], .05); b.ell('bcR', LEG[2], [.044, .050, .050], .025)
# ---- head: still round, the beak longer, big worried eyes
e, cc = K._e, K._c; K.nz = .39
e('head', (0, .014, -.026), (.108, .112, .134), .05); e('head', (.044, -.034, .024), (.066, .064, .084), .05); e('head', (0, .034, .046), (.080, .068, .086), .05); cc('head', (0, .000, .090), (0, -.006, .138), .046, .034, .035); e('jaw', (0, -.042, .080), (.036, .022, .056), .03)
IRIS = iris(['#fff8d0', '#ffd95c', '#ff9f3a', '#f0583e', '#96205a', '#40104a'], rim='#34102e', dark='#160418', pupil=.37, top=.66)
K.eyeball((.088, .014, .070), (.80, .02, .60), 7, .0630, 1.30, [(-1.06, -.24), (-.84, .18), (-.38, .54), (.16, .69), (.68, .60), (1.05, .24), (.94, -.30), (.48, -.68), (-.10, -.79), (-.68, -.63)], sink=.001, hollow=(1.34, 1.20, .90), lift=.34, rim=(.0036, .0056), paint=IRIS); K.ball = K.ball_
K.freeze(); FULL = K.base; claws(.85)
UPL = [(-.014, .088), (-.019, .154), (-.028, .212), (-.052, .254)]
K.loft([(.038, .086), (.040, .148), (.022, .208), (-.014, .246), (-.056, .258)], UPL, [.050, .045, .033, .017, .002], 'beak', 'head', ridge=.30, seg=22); K.loft([(-.016, .086), (-.021, .148), (-.028, .196), (-.040, .228)], [(-.048, .086), (-.053, .146), (-.050, .194), (-.043, .229)], [.046, .040, .027, .002], 'beaklo', 'jaw', ridge=-.28, seg=18)
K.hard2([h(0, -.030, .080), h(0, -.024, .122), h(0, -.021, .166), h(0, -.027, .200)], [.021, .025, .021, .005], 'tongue', 'jaw', mirror=False, n=12, seg=12)
# ---- the comb: five tongues of ember that all want to stand, and all fall over to the far side; the first one hangs in front of his eye
for z0, up_, out, dn_, fw_, w, th in ((.074, .072, .118, -.030, .076, .0290, .0100), (.044, .096, .128, .030, .056, .0330, .0110), (.012, .112, .124, .072, .026, .0330, .0110), (-.022, .104, .104, .092, -.012, .0290, .0100), (-.054, .078, .074, .088, -.052, .0230, .0085)):
    flame([h(.010, .072, z0), h(.012, .092 + up_ * .55, z0 + fw_ * .10), h(-.012, .100 + up_ * .98, z0 + fw_ * .34), h(-.012 - out * .46, .096 + up_ * .92, z0 + fw_ * .62), h(-.012 - out * .82, lerp(.096 + up_ * .7, dn_, .42), z0 + fw_ * .86), h(-.012 - out, lerp(.10, dn_, .84), z0 + fw_ * .98), h(-.004 - out * .94, dn_ - .018, z0 + fw_ * 1.10)], w * H, th * H, 'comb', 'head', side=V(-.55, .80, .15), m=22, seg=10)
# ---- the sun, half way up, with three feathers of light
SC, SR = V(0, 1.215, -.385), .205; Ud = unit(V(0, 1., -.36)); UD = Ud; Bk = unit(np.cross(X_, Ud)); Bk = Bk * -np.sign(Bk[2]); ball(SC, SR, 'sun', 'tail1', 22, 36)
for phi, L_, w, dr, bk in ((-34, 1.02, .062, .06, .10), (6, 1.42, .072, -.02, .46), (44, .62, .054, .16, .06)):
    K.quill(None, None, -Bk, 1., w, 'hour', 'tail1', 'ray', camber=.24, m=20, nx=5, path=beam(rad(phi), SR * .80, L_, dr, bk), th=.004, mirror=False)
for i in range(11): a = (i - 5) * 15; K.quill(None, None, -Bk, 1., .024, 'cor', 'tail1', 'ray', camber=.24, m=9, nx=3, path=beam(rad(a), SR * .88, (.20, .13, .16)[i % 3], .02, .02, .020), th=.003, mirror=False)
for y_, z_, dy, L_, w in ((1.205, -.300, .16, .42, .044), (1.140, -.290, .02, .52, .052), (1.070, -.290, -.12, .40, .050)): K.quill(V(.06, y_, z_), V(1, dy, -.42), V(0, .35, .94), L_, w, 'hz', 'tail0', 'cloud', bend=-.03, side=.05, camber=.38, m=12, nx=5)
for rw, (la, L_, n_, w) in enumerate(((-14, .150, 5, .078), (-40, .190, 5, .080))):   # small clouds in front of the sun
    for i in range(n_ + 1):
        a = PI * (i + .5 * (rw % 2)) / n_
        if a > PI + .01 or (rw == 0 and a > 1.9): continue
        d = V(np.sin(a), 0, np.cos(a)); mid = np.sin(a) < .03; s_ = J_(.15); o_ = d * np.cos(rad(la)) + V(0, np.sin(rad(la)), 0); tg = V(0, np.cos(rad(la)), 0) - d * np.sin(rad(la)); p = SC + o_ * SR * (.97 + .03 * rw) - tg * .07; p[0] *= not mid; K.quill(p, tg + d * .30, d, L_ * s_, w * s_, 'hz' if rw == 0 else 'cl1', 'tail0', 'cloud', bend=.10, camber=.40, mirror=not mid, m=9, nx=5)
# ---- breast: the first clouds with gold under them; the belly is still a chick's
K.base = TRUNK
for i, y in enumerate(np.linspace(1.405, 1.110, 5)):
    r = float(np.interp(i, [0, 2, 4], [.165, .215, .205])); st_ = .118 / r
    for j in range(9):
        a = st_ * (j + .5 * (i % 2))
        if a > (1.75, 1.65, 1.5, 1.2, .8)[i]: break
        p, n = K.hit(V(0, y, .05), V(np.sin(a), 0, np.cos(a)), .6); mid = j == 0 and i % 2 == 0; p[0] *= not mid; s_ = J_(.10); K.puff(p, V(.10 * np.sin(a), -1, -.25), n, .168 * s_, .086 * s_, 'br0' if a < .62 else 'br1' if a < 1.15 else 'br2', 'chest', .005 + .003 * (j % 2), .024, .30, mirror=not mid)
bl = np.array([lerp(c + fw * .24, T0, t) for t in np.linspace(0, 1, 60)]); K.bline = bl; nl = catmull([N0 - V(0, .06, .03)] + NP[1:], 60); K.nline = nl
for i in range(6):   # back
    t = .14 + .80 * i / 5; r = float(np.interp(t, [0, .3, .7, 1], [.20, .21, .17, .12])); k = max(4, int(PI * r / .110 + .5))
    for j in range(k + 1):
        a = PI * (j + .5 * (i % 2)) / k
        if a > 1.75: continue
        p, n = K.hit(bl[int(t * 59)], up * np.cos(a) + V(np.sin(a), 0, 0), .6); mid = np.sin(a) < .03; p[0] *= not mid; s_ = J_(.10)
        if np.linalg.norm(nl[6:] - p, axis=1).min() < .13: continue
        K.puff(p, -fw + V(0, -.25, 0), n, .155 * s_, .080 * s_, 'cl1' if n[1] > .2 else 'cl2', 'chest' if t < .33 else 'spine' if t < .62 else 'hips', .005 + .003 * (j % 2), .022, .30, mirror=not mid)
K.base = FULL
# ---- neck: three rows of dawn lances, lifted like a collar too big for him; above them it is still down
for i, t in enumerate(np.linspace(.20, .60, 6)):
    nk = 9 if t < .4 else 7
    for j in range(nk + 1):
        a = PI * (j + .5 * (i % 2)) / nk
        if a > PI + .01: continue
        p, T, n = K.aim(nl, t, a); mid = np.sin(a) < .03; p[0] *= not mid; nm = 'cap3' if i < 2 else 'cap2' if i < 4 else 'cap1'; L_ = lerp(.190, .120, i / 5) * J_(.12); K.quill(p - n * .008, -T + V(0, -.12, -.10 * np.cos(a)) + n * (.42 - .05 * i), n, L_, lerp(.034, .023, i / 5), nm, 'neck' if t < .42 else 'neck1', 'lance', bend=.10, camber=.40, side=.08 * np.cos(a), mirror=not mid, m=9, nx=5)
# ---- wings: seven good feathers and gaps between them
for i, u in enumerate(np.linspace(.04, .58, 6)): K.quill(at(u) + NW_ * .0025 * i, di(u), NW_, FL(u) * (1., .86, 1.04, .72, 1., .90)[i], .044, 'sec', bn(u), 'sec', bend=-.05, side=.05, camber=.22, m=11, nx=5)
for i, u in enumerate((.68, .77, .88, .98)): K.quill(at(u) + NW_ * (.014 + .0025 * i), di(u), NW_, FL(u) * (1., 1.12, .70, 1.06)[i], .038, 'prim', bn(u), 'prim', bend=-.07, side=.10, camber=.22, m=13, nx=5)
for sg in (1, -1):
    for rw, (n_, f_, w, nm, off, st) in enumerate(((9, .44, .042, 'gcov', .018, .00), (8, .28, .038, 'cl1', .030, .02))):
        for i in range(n_): u = lerp(.0, .97, (i + .5 * (rw % 2)) / n_); K.quill(at(u) - di(u) * st + NW_ * sg * off * lerp(1, .6, u), di(u) + NW_ * sg * .10, NW_ * sg, FL(u) * f_ * J_(.10), w, nm, bn(u), 'cloud', bend=-.10, camber=.30, m=8, nx=5, back=False)
for i in range(9):   # all round the arm, so no bare skin shows
    u = .06 + .92 * i / 8; o = at(u); T = unit(at(min(1, u + .04)) - at(max(0, u - .04))); f1 = unit(-di(u) + T * (di(u) @ T)); f2 = np.cross(T, f1)
    for j in range(6): a = (j - 2.5 + .5 * (i % 2)) * .62; p, n = K.hit(o, f1 * np.cos(a) + f2 * np.sin(a), .18); K.hug(p, di(u) * .8 + T * .55, n, .090, .034, 'cl1' if i % 3 else 'gcov', bn(u), 'cloud', .004 + .002 * (j % 2), .014, .30, m=6, nx=5)
for i in range(3):
    for j in range(3): p, n = K.hit(V(.03, 1.355 - .050 * j, .110 - .065 * i), X_ + V(0, .25, 0), .4); K.puff(p, di(0) + V(.3, -.3, 0), n, .115, .055, 'cl1', 'chest', .012 + .003 * (j % 2), .024, .32)
K.lay()
# ---- what is left of the chick: down on head and upper neck, on belly, rump and thighs
eb = K.ball_; EO = eb['c'] + eb['d'] * eb['R']; BM = h(0, -.004, .132); near = lambda P: np.minimum(np.linalg.norm(P - EO, axis=1) - eb['z'], np.linalg.norm(P - BM, axis=1) - .044 * H); NT = cKDTree(nl); nt = lambda P: NT.query(P)[1] / 59.; hd = lambda P: (P[:, 1] > 1.60) & (P[:, 2] > -.05)
def keep(P, N): return ((np.hypot((P - EO) @ eb['u'] / 1.12, (P - EO) @ eb['v'] / .92) > eb['z']) | ((P - EO) @ eb['d'] < -.7 * eb['z'])) & (np.linalg.norm(P - BM, axis=1) > .044 * H) & (P[:, 1] > .640) & (np.linalg.norm(P - SC, axis=1) > SR * 1.05) & (hd(P) | ((P[:, 1] < 1.17) & (P[:, 0] < .26))) & ~(hd(P) & (nt(P) < .60))
thigh = lambda P: (P[:, 1] < 1.10) & (P[:, 0] > .045) & (np.minimum(*[np.linalg.norm(P - q, axis=1) for q in (lerp(LEG[0], LEG[1], .3), lerp(LEG[0], LEG[1], .75))]) < .185)
def flow(P, N): f = np.where(hd(P)[:, None], unit3(P - h(0, .0, .13)) + V(0, -.05, -.65), V(0, -1., -.45) + N * V(.35, 0, .2)); k = nt(P) < .82; f[hd(P) & k] = V(0, -1, -.25); return f
down(K, keep, lambda P, N: np.where(hd(P), lerp(.022, .052, smooth(.01, .14, near(P))), .074), lambda P, N: np.where(hd(P), lerp(.0115, .0205, smooth(.01, .12, near(P))), .0255), lambda P, N: np.where(hd(P), 'dn_f', np.where(N[:, 1] < -.30, 'dn_u', 'dn')), lambda P, N: np.where(hd(P), np.where(nt(P) < .86, 'neck1', 'head'), np.where(thigh(P), np.where(P[:, 1] < .75, 'bbR', 'baR'), np.where(P[:, 2] > .02, 'chest', 'hips'))), (0, .6, -.50), (.36, 2.12, .56), flow=flow, width=.44, lift=lambda P, N: np.where(near(P) < .05, .14, .28))
for a, L_, x_ in ((-26, .100, -.020), (30, .086, .022), (8, .124, .004)): p, _ = K.hit(h(x_, .05, -.085), V(0, 1, -.5), .5); d = unit(V(np.sin(rad(a)), .8, -.9)); K.quill(p - d * .012, d, (0, .7, .8), L_ * H, .0165 * H, 'dn_f', 'head', 'lance', bend=-.22, camber=.35, mirror=False, m=9, nx=5)
# ---- colour of the skin: warm under the down, gold and finely ringed on legs and toes, light round the sun and in the breast
def shank(A, N, q, P): k = smooth(.700, .660, A[:, 1]); r = .5 + .5 * np.sin(A[:, 1] * 150 + 3 * np.abs(A[:, 2])); return k, mix(ramp(['#ffb23e', '#ffc85a', '#ffd98a', '#ff9f6a'], np.clip(A[:, 1] / .70, 0, 1)), X('#f0863c'), .30 * smooth(.45, .05, r)) * (1 - .22 * smooth(.3, -.7, N[:, 1]))[:, None], .08 * k
def lidline(A, N, q, P): D = A - eb['c']; u, v = D @ eb['u'] / eb['z'], D @ eb['v'] / eb['z']; return smooth(.150, .060, poly(u, v, eb['shape'])) * (D @ eb['d'] > 0) * lerp(.35, 1., smooth(-.5, .2, v)), X('#54263a'), 0.   # only the edge of the lid itself, no brow
def gape(A, N, q, P): return smooth(1.15, .85, np.linalg.norm((q - V(0, -.020, .112)) / V(.036, .022, .036), axis=1)), X('#b8244e'), .06
def lit(A, N, q, P): d_ = np.linalg.norm(A - SC, axis=1); return .9 * np.exp(-((d_ - SR) / .10) ** 2), X('#ffdc7a'), .55
def heart(A, N, q, P): return smooth(-.02, .12, A[:, 2]) * smooth(1.52, 1.40, A[:, 1]) * smooth(1.02, 1.12, A[:, 1]), X('#ff9a3a'), .70
K.coat('#ffd06a', '#ffe6a0', '#ffac6c', 'slick', .05, marks=[shank, heart, gape, lit, lidline], tone=.10, gap=.2)
# ---- the second note cracks: on tiptoe, beak wide open, one wing higher than the other, toes turned in
K.shade = (1., .84, .78); K.lift = .0; K.pose = dict(spine=[-.06, .0, .0], chest=[-.05, .10, .0], neck=[.06, .02, .04], neck1=[-.04, -.02, .04], head=[-.02, -.04, .10], jaw=[.50, 0, 0], tail0=[.06, -.04, 0], waR=[.0, .10, .30], waL=[.0, -.10, -.62], wbL=[0, 0, -.20], baR=[.12, -.16, 0], bbR=[-.06, 0, 0], bcR=[-.06, 0, 0], baL=[-.46, .18, 0], bbL=[.40, 0, 0], bcL=[-.26, 0, 0], bdL=[.34, 0, 0]); K.alive = .05
from fairykit import follow; follow(K)   # the down bends with the skin, so no bald seam opens at neck, wing or knee
from wonder import wonder
wonder(K, shed=[('hour', .6)], into='stars', flow=[('comb', .3)], trace='light', power='sun', reach=.32)
from solid import solid; solid(K)   # the skin itself never dissolves
K.save(res=.0060, tris=26000, head_tex=2.0)
