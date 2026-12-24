"""SKY 3, stage 2. CRANIFOLD, a letter that somebody began to fold and was called away from.
One idea: half of it is still a chick, half is already paper, and it stands on its knees like on a pair of stilts, very proud and about to fall over.
Clear mark of the family: the kite fold (now a wing full of them, not one like the other), the ink stroke behind the eye, the bill like a pen, a spot of dawn on the brow where the sun will hang one day.
Power: the wings; when it half opens them wind falls out of the folds, winds once round its long legs, and in it tumble the first five cranes, one of them upside down.
The restless one: neck too thin, knees too large, warm brown fluff left on nape, back and thighs, the white feathers come through in patches."""
import os; os.environ['STAGE'] = '2'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from chicks import *
GLOW = '#8cc6f2'
G_ = globals(); Plume = Bird; X_ = V(1, 0, 0); WHITE = '#ffffff'; borrow(G_, 'sky_03', 'INKPX', 'writing', 'WR', 'ink', 'inked', 'SKY', 'Letter')
K = Letter('sky_03_s2'); b, B, pal, AIR = start(K, ('#ffffff', '#f3f8ff', '#cfe2ff', '#a8c2f8'), .22); rg = np.random.default_rng(14)
pal('fz', ['#a0603e', '#dca064', '#f8d29a', '#ffeac4'], rough=.9, fluff=.10); pal('fz_b', ['#7c4232', '#bb764a', '#e4a668', '#f6cc94'], rough=.9, fluff=.08)
pal('soft', ['#c0c6ec', '#efeefc', WHITE], barbs=.28, under=.18, rough=.65); pal('softr', ['#e8b9a8', '#fbe2d2', '#fff6ee'], barbs=.28, under=.18, rough=.65); pal('tan_', ['#b87a50', '#ecc08a', '#fbe4c0'], barbs=.28, under=.18, rough=.7)
pal('flap', ['#8f86c6', '#cfc6ea', '#f7f2fb', '#fff0ea', '#ffd2c8'], rough=.6); pal('page', ['#9c93cf', '#e9e2f7', '#fff1ee', '#ffcfc8', '#e6b0e4', '#a08cf2', '#5566dc'], rough=.6)
pal('beak', ['#f4a8b0', '#8a80d0', '#4a55b4', '#2b3288', '#1d2166'], horn=.6, rough=.6); pal('claw', ['#1d2166', '#12143f'], rough=.5); pal('mini', [WHITE, '#f3f1fd', '#cfe0ff'], glow=.20, rough=.6); pal('inkf', ['#1d2166', '#2b3288', '#5a74d8'], rough=.7); pal('crest', [WHITE, '#ffe6df', '#ffb0a0', '#ff6a4c'], glow=(0, .35), rough=.6); pal('spot', ['#ff5a3c', '#ff7a58', '#ffb098'], glow=(.55, .30), rough=.8)
for n_, r0 in (('sky', .02), ('sky2', .20)): pal(n_, [WHITE], rough=.62); K.pals[n_].update(art='sky', r0=r0)
# ---- body: small and high up, a long thin neck in a loose S
PIT = 34; c = V(0, 1.300, 0); R_ = rot(-PIT); fw, up = R_ @ V(0, 0, 1), R_ @ V(0, 1, 0); H = 1.16
NL = [c + fw * .16 + up * .04, V(0, 1.500, .270), V(0, 1.660, .370), V(0, 1.850, .350), V(0, 2.020, .210), V(0, 2.170, .130)]; hc = V(0, 2.270, .235); N0 = NL[0]; T0 = c - fw * .30 - up * .01; K.H, K.hc, K.S, K.L = H, hc, 1.3, .4; h = K.h; K.nk, K.nb, K.tail = NL, N0, [T0, T0 - fw * .3]
B('root', None, [0, 0, 0]); B('hips', 'root', c - fw * .15); B('spine', 'hips', c); B('chest', 'spine', c + fw * .10); B('neck', 'chest', NL[1]); B('neck1', 'neck', NL[2]); B('neck2', 'neck1', NL[4]); B('head', 'neck2', hc + V(0, -.08, -.07) * H); B('jaw', 'head', hc + V(0, -.04, .08) * H); B('tail0', 'hips', T0)
b.ell('spine', c - fw * .03, [.152, .158, .250], .08, R_); b.ell('chest', c + fw * .10 - up * .02, [.142, .152, .170], .09, R_); b.cap('hips', c - fw * .16, T0, .108, .045, .10)
nl = catmull(NL + [hc + V(0, -.02, -.02)], 80); nr = pch([0, .16, .34, .60, .85, 1.], [.122, .080, .058, .050, .050, .070]); nb_ = lambda t: 'chest' if t < .18 else 'neck' if t < .38 else 'neck1' if t < .68 else 'neck2'
for i in range(20): t0, t1 = i / 20, (i + 1) / 20; b.cap(nb_((t0 + t1) / 2), nl[int(t0 * 79)], nl[int(t1 * 79)], float(nr(t0)), float(nr(t1)), .06 if i < 4 else .03)
e, cc = K._e, K._c; K.nz = .4
e('head', (0, .008, -.028), (.120, .110, .140), .045); e('head', (.042, -.030, .034), (.074, .070, .098), .045); cc('head', (0, .002, .075), (0, -.012, .180), .066, .032, .045)
K.eyeball((.104, .006, .070), (.88, .03, .47), 3, .0700, 1.42, [(-1.02, -.12), (-.78, .36), (-.30, .66), (.26, .68), (.76, .42), (1.04, -.02), (.80, -.50), (.20, -.77), (-.42, -.74), (-.86, -.48)], sink=-.008, hollow=(1.60, 1.45, .78), lift=.38, rim=(.0050, .0092), deep=1., paint=iris(['#fff0b0', '#ffc24a', '#ff8a5a', '#c86aa8', '#5a62d0', '#23267e'], rim='#141650', dark='#0b0c2c', pupil=.46, top=.52, window=.62))
# ---- legs: stilts, and the knees came first
LEG = [c - fw * .02 - up * .09 + X_ * .080, V(.105, 1.000, .125), V(.110, .560, -.045), V(.108, .046, .030)]
claws = legs(K, LEG, [.078, .040, .0225, .0205], ((-34, .165, .0135), (2, .200, .0145), (38, .160, .0135), (180, .085, .0120)), foot=.0270, thigh=(lerp(LEG[0], LEG[1], .35), [.072, .110, .076], .05)); b.ell('bcR', LEG[2] + V(0, .006, .004), [.050, .062, .054], .020); b.ell('bbR', LEG[1] + V(0, -.010, .006), [.052, .056, .054], .024)
# ---- arms of the wings, short, held half open
O_ = V(0, 1.45, .0); U_ = unit(V(0, 1, -.20)); n_ = unit(np.cross(X_, U_)); WC = V(.16, 1.52, -.05); Uk = [0, .34, .68, 1.]; AX, AY, PHI, LEN = pch(Uk, [.080, .200, .285, .310]), pch(Uk, [-.080, -.010, .110, .250]), pch(Uk, [-66, -34, 6, 52]), pch(Uk, [.44, .60, .74, .66])
swp = lambda x: -.24 * np.abs(x) ** 1.4; root = lambda u: O_ + X_ * float(AX(u)) + U_ * float(AY(u)) + n_ * float(swp(AX(u))); wb = lambda u: 'waR' if u < .34 else 'wbR' if u < .68 else 'wcR'; wdir = lambda u: unit(X_ * np.cos(rad(float(PHI(u)))) + U_ * np.sin(rad(float(PHI(u)))) - n_ * .34)
for q, s_ in ((-1, 'L'), (1, 'R')): m_ = V(q, 1, 1); B('wa' + s_, 'chest', (c + fw * .09 + up * .09 + X_ * .10) * m_); B('wb' + s_, 'wa' + s_, root(.34) * m_); B('wc' + s_, 'wb' + s_, root(.68) * m_)
b.cap('chest', c + fw * .07 + up * .05 + X_ * .08, root(.10), .085, .052, .08)
for i in range(10): a, e_ = i / 10, (i + 1) / 10; b.slab(wb((a + e_) / 2), root(a), root(e_), lerp(.054, .024, a), lerp(.054, .024, e_), n_, .65, .045 if i < 3 else .02)
K.freeze(); claws(1.)
# ---- bill
K.loft([(.030, .140), (.022, .220), (.006, .320), (-.018, .410), (-.036, .465)], [(-.012, .140), (-.016, .220), (-.024, .320), (-.036, .410), (-.041, .463)], [.036, .028, .019, .010, .0015], 'beak', 'head', n=28, ridge=.34, seg=18); K.loft([(-.012, .120), (-.018, .220), (-.0265, .320), (-.0385, .440)], [(-.040, .120), (-.040, .220), (-.041, .320), (-.0415, .441)], [.034, .025, .016, .0015], 'beak', 'jaw', n=22, seg=16, ridge=-.30)
# ---- the head is already white; the ink stroke is there, not quite dry
SK = catmull([K.hit(h(0, y, z), X_, .4)[0] for y, z in ((.000, .095), (.012, .040), (.018, -.010), (.040, -.065), (.080, -.120))], 120); ST = cKDTree(SK); SW = .024 * np.sin(PI * np.linspace(.08, 1, 120) ** .8) * H + .003
for r_ in range(15):
    q = r_ / 14; z = lerp(.165, -.135, q); rr = lerp(.62, 1.10, smooth(0, .5, q))
    for j in range(13):
        a = PI * (j + .5 * (r_ % 2)) / 12
        if a > 2.75 and z < .04: continue
        mid = a < .02 or a > PI - .02; p, n = K.hit(h(0, -.004, z), V(np.sin(a), np.cos(a), 0), .4); p[0] *= not mid; d_ = np.linalg.norm(p - K.ball['c'] - K.ball['d'] * K.ball['R']) / H
        if d_ < .096 or z > np.interp(a, [0, .5, 1.1, 1.7, 3.1], [.130, .110, .020, .060, .120]): continue
        kd_, js = ST.query(V(abs(p[0]), *p[1:])); kk = rr * lerp(.62, 1., float(smooth(.08, .17, d_))); wm = z < -.03 and a < 1.3 and noise3(np.array([p]), 7., 2)[0] > .50; K.hug(p, (n[0] * .25, -.22 * q, -1), n, .066 * kk * H, .0185 * kk ** .7 * H, 'inkf' if kd_ < SW[js] else 'tan_' if wm else 'soft', 'head', 'cov', .0015, .004 + .006 * wm, .10, mirror=not mid, m=7, nx=3)
for i, t in enumerate(np.linspace(.965, .30, 20)):
    k = int(t * 79); T_ = unit(nl[min(79, k + 1)] - nl[max(0, k - 1)]); fr = np.cross(X_, T_); sz = lerp(1.45, .86, smooth(.40, .85, t)); m_ = 6
    for j in range(m_ + 1):
        a = PI * (j + .5 * (i % 2)) / m_
        if a > PI + .01: continue
        mid = a < .02 or a > PI - .02; p, n = K.hit(nl[k], fr * np.cos(a) + X_ * np.sin(a), .4); p[0] *= not mid
        if np.linalg.norm(p - hc) < .118: continue
        K.hug(p, -T_, n, .100 * sz, .0240 * sz, 'softr' if a < 1.2 else 'soft', nb_(t), 'lance', .004, .008 + rg.uniform(0, .006), .20, mirror=not mid, m=7, nx=3)
# ---- the breast has begun to fold: three rows of flat paper, then feathers in patches
for r_, (t, cnt, L_, w) in enumerate(((.300, 4, .175, .044), (.210, 5, .210, .054), (.110, 5, .235, .060))):
    k = int(t * 79); T_ = unit(nl[k + 1] - nl[max(0, k - 1)]); fr = np.cross(X_, T_)
    for j in range(cnt):
        a = PI * (j + .5 * (r_ % 2)) / (cnt - .5) * .74; mid = a < .02; p, n = K.hit(nl[k], fr * np.cos(a) + X_ * np.sin(a), .4); p[0] *= not mid; p2, n2 = K.hit(p - T_ * L_ * .8 + n * .10, -n, .4); d = p2 + n2 * .030 - p; K.kite(p - n * .004, d, n + n2, L_ * rg.uniform(.9, 1.1), w, 'flap', nb_(t), cam=.018, wide=.55, root=.5, tipb=.3, mirror=not mid)
BL = catmull([c + fw * .24, c + fw * .06, c - fw * .14, T0 - fw * .02], 100); PA = lambda p: noise3(np.array([p * V(1, 1, 1) + 2.1]), 5.2, 2)[0]
for i in range(13):
    q = i / 12; k = int(q * 99); o = BL[k]; T_ = -unit(BL[min(99, k + 1)] - BL[max(0, k - 1)]); u_ = unit(np.cross(T_, X_)); u_ = u_ if u_ @ up > 0 else -u_
    for j in range(12):
        a = PI * (j + .5 * (i % 2)) / 11
        if a > PI + .01: continue
        dr = u_ * np.cos(a) + X_ * np.sin(a); mid = a < .02 or a > PI - .02; p, n = K.hit(o, dr, .5); p[0] *= not mid
        if q < .22 and a > 1.6: continue
        if PA(p) > .53 and not mid: continue   # here the fluff is still at home
        K.hug(p, -T_ + X_ * rg.uniform(-.2, .2), n, .150 * rg.uniform(.85, 1.15), .0400, 'soft' if (i * 7 + j * 5) % 4 else 'softr', 'chest' if q < .30 else 'spine' if q < .60 else 'hips', 'cov', .004, .010 + .018 * rg.uniform(0, 1) ** 3, .18, mirror=not mid, m=8, nx=3)
K.lay()
# ---- the wings: seven folds, not one like the other, and warm down where they join the body
NW = 7
for i in range(NW):
    u = i / (NW - 1); d = wdir(u) + np.cross(wdir(u), n_) * rg.uniform(-.10, .10); L_ = float(LEN(u)) * (1.06, .86, 1.1, .92, 1.05, .82, 1.0)[i]; nn = unit(n_ + X_ * (.34 * (-1) ** i)); K.kite(root(u) + n_ * (.014 * (i % 2) - .012), d, nn, L_, .098 * (1, .84, 1.06, .9, 1., .86, .92)[i], 'sky', wb(u), cam=.040 + .016 * (i % 2), wide=.62, gap=.006, tipb=(-.9, .9, -.4, -1.2, .8, -.6, -1.)[i])
for i in range(NW - 1):
    u = (i + .5) / (NW - 1); d = wdir(u)
    for sg in (1, -1): K.kite(root(u) + n_ * sg * .030, d, unit(n_ * sg + X_ * .2 * (-1) ** i), float(LEN(u)) * .56, .076, 'sky2', wb(u), cam=.024, wide=.60, tipb=.0, back=False)
for sg in (1, -1):
    for r, (cnt, L_, w, z_) in enumerate(((10, .175, .036, .052), (9, .125, .032, .060))):
        for i in range(cnt): u = (i + .5 * (r % 2)) / cnt; d = wdir(u); K.quill(root(u) - d * (.016 + .026 * r) + n_ * sg * (z_ - .022 * u), d + V(0, rg.uniform(-.1, .1), 0), n_ * sg, L_ * lerp(1.05, .80, u), w, 'tan_' if (i + r) % 3 == 0 else 'soft', wb(u), 'lance', bend=-.10, camber=.24, m=8, nx=3, back=False)
for i, (a, L_, w) in enumerate(((0, .33, .058), (28, .25, .050), (54, .18, .042))): td = unit(-fw * .80 + V(0, .36, 0)); tn = unit(np.cross(td, X_)); tn = tn if tn[1] > 0 else -tn; K.kite(T0 + fw * .04, td * np.cos(rad(a)) + X_ * np.sin(rad(a)), tn, L_, w, 'page', 'tail0', cam=.022, wide=.48, root=.4, mirror=a > 0)
# ---- the spot of dawn, and the first three petals of the crest round it, still pressed flat; a tuft of down that never lies still
SP, SN = K.hit(h(0, .06, .030), V(0, 1, .55), .5); [K.quill(SP - SN * .004 + V(np.sin(rad(a)), 0, 0) * .004, unit(V(np.sin(rad(a)), .30 * abs(np.cos(rad(a))), np.cos(rad(a)) * -1.)) if False else unit(np.cross(SN, V(np.cos(rad(a)), 0, np.sin(rad(a))))), SN, .046 * H, .0165 * H, 'spot', 'head', 'petal', bend=-.10, camber=.22, mirror=False, m=8, nx=3) for a in range(0, 360, 45)]
for i, (a, an, L_, w) in enumerate(((0, -58, .200, .026), (26, -66, .165, .022), (-26, -66, .165, .022))): p, n = K.hit(h(0, .02, -.040), V(np.sin(rad(a)), 1, 0), .4); K.kite(p - n * .014, V(np.sin(rad(a)) * .8, np.cos(rad(an)), np.sin(rad(an))), V(0, 1, .6), L_ * H, w * H, 'crest', 'head', cam=.010, wide=.58, root=.4, tipb=1.6, mirror=False)
# ---- wind out of the folds, once round the stilts; five cranes tumble in it
borrow(G_, 'sky_03', 'crane'); tq = np.linspace(0, 1, 180); an_ = rad(40 - 470 * tq); RR = np.interp(tq, [0, .12, .4, .75, 1], [.34, .58, .66, .52, .36]); YY = np.interp(tq, [0, .15, .5, 1.], [1.34, 1.12, .70, .17]); PW = np.stack([np.cos(an_) * RR, YY + .05 * np.sin(an_ * 2), np.sin(an_) * RR - .04], 1); PW = catmull(list(PW[::6]), 240)
RW = AIR.bone('ringW', 'hips', V(0, .72, -.03)); od = unit3(PW * V(1, 0, 1)); AIR.band(PW, od * .30 + V(0, .95, 0), [.03, .085, .12, .13, .14, .13, .11, .08, .02], RW, e0=.10, e1=.44, arc=.30, streaks=3., sway=.12, ends=(.08, .14), nx=11, m=130)
for t, k, fl in ((.17, .12, 1), (.33, .17, 1), (.50, .15, -1), (.68, .19, 1), (.86, .11, 1)): i = int(t * 239); crane(PW[i] + od[i] * .10 + V(0, .05, 0), (PW[min(239, i + 4)] - PW[i - 4]) + V(0, .02 * fl, 0), V(.2, fl, .25), k, RW)
FO = V(0, .055, .02); AIR.ring(FO, (0, 1, 0), .34, .075, 'ring1', 'root', flare=.16, turn=1.2, e0=.18, e1=.48, edge=.36, streaks=2.2, nx=7, m=48)
# ---- what is left of the chick
eb = K.ball; EO = eb['c'] + eb['d'] * eb['R']
def kd(P, N): y = (P - c) @ fw; return ((noise3(P * V(1, 1, 1) + 2.1, 5.2, 2) > .50) & (y < .22) & (P[:, 1] > 1.06) & (P[:, 1] < 1.62) & ~((N[:, 2] > .30) & (y > .10)) & (P[:, 0] < .30)) | ((P[:, 1] > 1.02) & (P[:, 1] < 1.22) & (P[:, 0] > .02) & (np.linalg.norm((P - LEG[0])[:, [0, 2]], axis=1) < .20))
down(K, kd, .074, .0255, lambda P, N: np.where(noise3(P, 9., 2) > .5, 'fz', 'fz_b'), lambda P, N: np.where((P[:, 1] < 1.17) & (P[:, 0] > .02), 'baR', np.where((P - c) @ fw > .08, 'chest', np.where((P - c) @ fw > -.08, 'spine', 'hips'))), (0, 1.00, -.46), (.34, 1.66, .34), flow=lambda P, N: np.tile(-fw * .8 + V(0, -.5, 0), (len(P), 1)) + N * V(.3, 0, .1), lift=.40, width=.38, sway=.3, name='rest of the down')
nk_ = cKDTree(nl[24:76]); down(K, lambda P, N: (nk_.query(P)[0] < .10) & (N[:, 2] < -.45) & (noise3(P + 3.3, 6., 2) > .46), .058, .0215, 'fz', lambda P, N: np.where(P[:, 1] > 1.86, 'neck2', np.where(P[:, 1] > 1.64, 'neck1', 'neck')), (0, 1.48, -.10), (.12, 2.18, .40), flow=lambda P, N: np.tile(V(0, -1., -.5), (len(P), 1)), lift=.45, width=.38, sway=.3, name='nape')
# ---- skin
def lamp(A, N, q, P): d = np.linalg.norm((A - (c + fw * .20 + V(0, .02, .02))) / V(1, 1.1, 1), axis=1); return smooth(.20, .06, d) * .8, '#ffb58c', .45
def shanks(A, N, q, P): y = A[:, 1]; return smooth(1.03, .94, y), ramp(['#141650', '#232a86', '#4a78e0', '#a8a0e0', '#f0b48c'], np.clip(y / .98, 0, 1)), 0.
def knee(A, N, q, P): d = np.minimum(np.linalg.norm(A - LEG[2] - V(0, .006, .02), axis=1), np.linalg.norm(A - LEG[1] - V(0, -.01, .02), axis=1)); return smooth(.075, .030, d) * .75, '#ff9f8c', .08
def stroke(A, N, q, P): d, j = ST.query(np.c_[np.abs(P[:, 0]), P[:, 1:]]); return smooth(1.2, .8, d / SW[j]), '#2b3288', 0.
def spot(A, N, q, P): d = np.linalg.norm(A - SP, axis=1) / H; return smooth(.060, .020, d), '#ff6a4c', .6
K.coat('#e8d4c8', '#f0e6ea', '#d8cfe6', 'feather', .035, marks=[lamp, shanks, knee, stroke, spot, K.m_lid('#141650', .0018, .0048, .6)], sizef=lambda p: np.where(p[:, 1] < 1., .020, .026), tone=.08, gap=.15)
K.shade = (.62, .62, .90); K.lift = .0; K.pose = dict(spine=[.0, .04, .05], neck=[.04, .0, .08], neck1=[.0, -.04, -.10], neck2=[.04, .04, -.06], head=[.10, .12, .16], baL=[.02, 0, .10], bbL=[.06, 0, -.04], baR=[-.10, 0, .02], bbR=[.20, 0, .10], bcR=[-.12, 0, -.06], waR=[0, -.06, .06], waL=[0, .10, .16]); K.alive = .05
from wonder import wonder
wonder(K, ends=[AIR.fade], into='mist', trace='mist', colors=['#2c62b0', '#c2d8fb', '#ffffff'], power=tuple(c + fw * .24), reach=.32)
from solid import solid
solid(K)
K.save(tris=26000)
