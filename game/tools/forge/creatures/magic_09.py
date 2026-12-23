"""MAGIC 9. NISHIKIRA, the Fish Who Kept Climbing (nishikigoi, brocade koi + kirameku, to shimmer). Size 3.2 m.
ONE IDEA: the waterfall it once climbed came along: a ribbon of bright water comes down out of nothing, passes behind it and under it and is gone again, without a beginning, and the koi leaps up it for ever.
BODY: pearl brocade, every scale edged with gold, vermilion patches; at the root of the tail the scales turn to violet water and run out into the stream. Veil fins of painted silk follow every turn a second later.
CANNOT BE: the water climbs by itself, in the air, and never spills. Two lanterns grow like drops at the end of its long whiskers.
KOI: brocade patches, two pairs of whiskers, deep broad body, blunt snout with a small fish's mouth, gill covers, eyes at the sides, big scales in even rows. A little of the dragon it could have become is in the long whiskers and the sweep of the fins.
Its ring: the bow of the stream. Motif: the S of a stream. Colour: 60 pearl, 25 vermilion, 10 violet water, 5 gold; only the lanterns and the crests of the water glow.
Power: the root of the tail where the body becomes water, from there the river stands up and circles, Up The Falls (and Ring Of Water, The Dragon Gate)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from magickit2 import *
from eyes import alive
GLOW = '#c8b8ff'
K = Beast('magic_09'); b = K.b; B = b.bone; K.alive = .04; K.shade = (.72, .60, .90); X_ = hexc; UP = V(0, 1, 0); Y = 1.2
K.H = H = .56; K.hc = HC = V(0, Y - .005, .58); K.S, K.L = Y, .6; h = K.h; e, c = K._e, K._c
# ============================================================ bones along the body, nose at +z
J = [.40, .12, -.16, -.46, -.76, -1.06, -1.36]   # head, front, middle, then the back
for n, p, z in (('root', None, None), ('body1', 'root', J[2]), ('body0', 'body1', J[2]), ('head', 'body0', J[0]), ('jaw', 'head', None), ('body2', 'body1', J[3]), ('body3', 'body2', J[4]), ('body4', 'body3', J[5])): B(n, p, (0, 0, 0) if n == 'root' else (0, Y - .05, .56) if n == 'jaw' else (0, Y, z))
CHAIN = ['body4', 'body3', 'body2', 'body1', 'body0', 'head']; SOFT = [.09] * 5 + [.10]
CJ = [J[6], J[5], J[4], J[3], J[2], J[0]]; smoothchain(K, CHAIN, CJ, SOFT, lambda P: P[:, 2])
K.nk = [V(0, Y, .3), HC]; K.nb = K.nk[0]; K.tail = [V(0, Y, -1.3), V(0, Y, -1.4)]
ST = [(.60, .01, .118, .124), (.46, .015, .172, .186), (.28, .02, .218, .250), (.06, .02, .238, .286), (-.16, .01, .232, .282), (-.46, .0, .196, .240), (-.80, .0, .134, .176), (-1.12, .0, .080, .118), (-1.40, .0, .040, .084)]
nb_ = lambda z: CHAIN[int(np.clip(np.searchsorted(CJ, z) - 1, 0, 5))]
for (z0, y0, w0, g0), (z1, y1, w1, g1) in zip(ST[:-1], ST[1:]): b.slab(nb_((z0 + z1) / 2), V(0, Y + y0, z0), V(0, Y + y1, z1), w0, w1, UP, (g0 + g1) / (w0 + w1), .07)
# ============================================================ face: broad calm forehead, round cheeks, small soft mouth
e('head', (0, .040, .04), (.236, .222, .290), .09); b.slab('head', h(0, .020, .16), h(0, -.050, .395), .215 * H, .108 * H, V(0, 1, .22), .92, .09); e('head', (.150, -.020, -.060), (.112, .200, .205), .05); e('jaw', (0, -.120, .22), (.120, .060, .190), .08)
ER = .128; EL = unit(V(.88, .16, .45)); EC = V(.128, .040, .215) - EL * .040; e('head', tuple(EC), (ER,) * 3, .035)
_cut = b.cut; b.cut = lambda *a, **k: None; K.mouth(-.078, .34, .56, .0030, .066, 0., bow=0.); b.cut = _cut   # the jaw line only; the mouth is closed: one short pressed line round the blunt snout
zz = np.linspace(.2, .8, 400); MZ = float(zz[np.argmax(field(b.arrays(), np.array([h(0, -.078, z) for z in zz])) > 0)])
for x_, y_, z_, r_ in ((.056, -.034, MZ - .035, .024), (.070, -.108, MZ - .085, .018)): e('head', (x_, y_, z_), (r_, r_ * .9, r_ * 1.3), .025)   # soft roots of the whiskers
EYES['koi'] = [(-1.0, -.02), (-.86, .42), (-.48, .60), (.02, .64), (.52, .58), (.88, .36), (1.0, -.02), (.86, -.50), (.50, -.86), (.0, -1.0), (-.50, -.86), (-.86, -.50)]
K.look('koi', at=tuple(EC + EL * ER), look=tuple(EL), size=.092, top='#5a2a10', low='#ffd070', tilt=0, lid=0, iris=(.0, .0, .80), pupil='#1a0a2c', lash='#4a1a3c')
_d = K.dec[-1]; _D = b.arrays(); ECW, ERW = h(*EC), ER * H; SH = _d['shape']; IO = int(np.argmax(SH[:, 0])) + 1
def lidrow(pts, up, r, out, n=17, k=.014):
    c_ = catmull(np.c_[pts, pts[:, 0] * 0], n)[:, :2] + V(0, up); q_ = K.drop(_D, _d['o'] + (_d['u'] * c_[:, :1] + _d['v'] * c_[:, 1:]) * _d['z'], _d['d']) + _d['d'] * out * H; t_ = np.linspace(0, 1, n); R_ = r * H * (.42 + .58 * np.sin(PI * np.clip(t_ * .9 + .06, 0, 1)) ** .6)
    for i in range(n - 1): b.cap('head', q_[i], q_[i + 1], R_[i], R_[i + 1], k * H)
RG_ = np.vstack([SH, SH[:1]]) * V(1.24, 1.26); q_ = catmull(np.c_[RG_, RG_[:, 0] * 0], 41)[:, :2]; q_ = K.drop(_D, _d['o'] + (_d['u'] * q_[:, :1] + _d['v'] * q_[:, 1:]) * _d['z'], _d['d'])
for i in range(40): b.cap('head', q_[i], q_[i + 1], .0135 * H, .0135 * H, .022 * H)   # the eye lies in a soft raised ring of skin
OP = _d["z"] * V(1.20, 1.04, 0); b.cut('head', ECW + _d['d'] * ERW * .98, V(OP[0], OP[1], .075 * H), .010 * H, np.stack([_d['u'], _d['v'], _d['d']], 1))   # the socket
lidrow(SH[:IO] * V(1.08, 1.), .20, .024, .006, k=.020); lidrow(SH[:IO] * V(1.05, 1.), .46, .024, -.004, k=.040)   # and a heavier fold over it: calm, no lids, it is a fish
K.freeze(); ARR = b.arrays()
def push(P, D_):
    P = np.array(P, float); D_ = unit3(np.array(D_, float))
    for _ in range(40): P = P - D_ * field(ARR, P)[:, None] * .9
    return P
# ============================================================ the pose: a leap, drawn in the plane of the picture
A_ = D2R(30); CAM = unit(V(np.sin(A_), .04, np.cos(A_))); SX = unit(np.cross(UP, CAM)); BO = V(0, Y, J[2])
S = lambda x, y, z=0.: SX * x + UP * y + CAM * z   # right, up, towards you; (0, 0) is the middle joint of the body
rz = lambda *z: [V(0, Y, q) for q in z]
K.pose = {}; face(K, 'body1', unit(S(.12, .98, .14)), S(.95, -.10, -.30))
face(K, 'body0', unit(S(-.52, .78, .34)), S(.80, .56, -.22)); face(K, 'head', unit(S(-.70, .32, .64)), S(.36, .93, -.06))
follow(K, ['body2', 'body3', 'body4'], rz(*J[3:]), [S(*q) for q in ((0, 0), (.03, -.30, -.02), (.16, -.57, -.02), (.37, -.78, 0))])
MP = posed(K); at = lambda n, p: onto(K, n, V(*p), MP); PED = at('body4', (0, Y, -1.38)); PD = unit(at('body4', (0, Y, -1.4)) - at('body4', (0, Y, -1.2)))
px = lambda p: ((np.asarray(p) - BO) @ SX, (np.asarray(p) - BO)[1], (np.asarray(p) - BO) @ CAM); print('head', [round(float(q), 2) for q in px(onto(K, 'head', HC, MP))], 'tail', [round(float(q), 2) for q in px(PED)])
PX, PY, PZ = px(PED); P0 = lambda x, y, z=0.: BO + S(x, y, z)
# ---- the stream: it comes out of nothing up on the right, falls behind the koi, turns, runs under it and is gone again
LP = [P0(1.10, .98, -.30), P0(.72, .66, -.36), P0(.22, .16, -.40), P0(-.36, -.16, -.36), P0(-.76, -.58, -.22), P0(-.74, -1.06, -.02), P0(-.30, -1.38, .14), P0(.32, -1.48, .20), P0(.98, -1.40, .14), P0(1.62, -1.16, .02)]
NL = 190; LV = catmull(LP, NL)
for _ in range(260): LV[1:-1] = LV[1:-1] * .5 + (LV[:-2] + LV[2:]) * .25
LT = unit3(np.gradient(LV, axis=0)); NW = 8; WN = [f'veilw{i}' for i in range(NW)]
for i, n in enumerate(WN): B(n, WN[i - 1] if i else 'body1', unpose(K, 'body1', LV[int((i + .15) * (NL - 1) / NW)], MP))
ww = lambda t: list(zip(WN, hats(WN, [(i + .15) / NW for i in range(NW)], .06, np.asarray(t).ravel()).T.reshape(NW, *np.shape(t))))
# ============================================================ painted sheets
C = Cloth(K); VER, GOLD, PEARL = X_('#f0482e'), X_('#f3bf4d'), X_('#fdf7f0')
def p_water(t, x):  # t along the stream, x across it
    a = np.abs(2 * x - 1); wx = x + .05 * np.sin(t * 23) + .03 * np.sin(t * 51 + 2); s1, s2, s3 = nz(t, wx, 5., 9., 1), nz(t, wx, 9., 19., 2, 3), nz(t, x, 22, 5., 3, 3)
    c = R3(['#5a4fd0', '#6f6ae6', '#7fa2f4', '#8f86f0', '#7a5fe0', '#8f8cf4', '#a6c0ff'], t + .15 * (s1 - .5)); c = mix(c, X_('#b8ecff'), .75 * smooth(.50, .72, s1)); al = .60 + .26 * smooth(.42, .70, s1) + .10 * (s3 - .5)
    ink = smooth(.50, .60, nz(t, wx, 2.4, 5.5, 7, 3) + .12 * gauss(t, .80, .13) - .13); c = mix(c, R3(['#ffb074', '#ff7a50', '#f0482e', '#ff7a50', '#ffb074'], t * 1.6 - .5), .88 * ink); al = np.maximum(al, .76 * ink)
    ln = smooth(.60, .70, s2); c = mix(c, V(1, 1, 1), .55 * ln); al = al + .30 * ln; hem = .90 - .05 * nz(t, x * 0, 7, 1, 9, 2); fo = np.exp(-((a - hem) / .055) ** 2); c = mix(c, V(1, 1, 1), .88 * fo); al = np.maximum(al, .95 * fo) * smooth(hem + .10, hem + .05, a); return c, np.clip(al, 0, 1) * smooth(.01, .26, t) * smooth(.99, .72, t), c * (.10 + .22 * smooth(.5, .7, s1) + .35 * fo + .15 * ln)[..., None]
def p_foam(t, x):
    a = np.abs(2 * x - 1); s1 = nz(t, x, 14, 6., 11); s2 = nz(t, x, 40, 9., 12, 3); al = np.exp(-((2 * x - 1) / .45) ** 2) * (.35 + .9 * smooth(.45, .65, s1)) * smooth(.03, .28, t) * smooth(.97, .70, t); al = al * (.6 + .8 * smooth(.4, .6, s2)); c = R3(['#ffffff', '#e4f4ff', '#c4d8ff', '#f0eaff'], t); return c, np.clip(al, 0, 1) * smooth(1., .8, a), c * .45
def p_silk(t, x):  # veil fins: brocade at the root, then gold light, then a breath of violet
    a = np.abs(2 * x - 1); n1, n2 = nz(t, x, 3.2, 1.6, 21), nz(t, x, 2., 11, 22, 3); c = R3(['#fff3ea', '#ffe6dc', '#ffd2c4', '#ffc7a8', '#ffd59a', '#f3c4e4', '#c8a6f4', '#a48cf0'], t + .10 * (n1 - .5)); pt = smooth(.505, .535, n1 + .22 * smooth(.30, .05, t) - .30 * smooth(.30, .85, t)); c = mix(c, R3(['#e23a24', '#f0482e', '#ff7a4c', '#ffb878'], t * 1.5), .94 * pt)
    ry = np.abs(((2 * x - 1) * (9.5 - 2.5 * t) % 1) - .5) * 2; ry = smooth(.84, 1., ry); c = mix(c, X_('#fff8ee'), .50 * ry); fold = .5 + .5 * np.sin((2 * x - 1) * 11 + t * 5 + 3 * n2); c = c * (.82 + .26 * fold)[..., None]; hem = np.exp(-((a - .955) / .026) ** 2); c = mix(c, X_('#ffe9b0'), .85 * hem)
    al = lerp(.97, .46, smooth(.05, .60, t)) + .22 * pt + .22 * ry + .10 * (fold - .5); al = np.maximum(al, .9 * hem) * smooth(1., .982, a) * smooth(1., .72, t) ** .8; return c, np.clip(al, 0, 1), c * (.05 + .20 * smooth(.2, .8, t) + .25 * hem)[..., None]
def p_drop(t, x): r = np.hypot(2 * x - 1, 2 * t - 1); hi = np.exp(-(np.hypot(2 * x - .72, 2 * t - .62) / .20) ** 2); c = mix(R3(['#c8e0ff', '#9fb4ff', '#ffffff'], r), V(1, 1, 1), hi); return c, np.clip(.35 + .6 * smooth(.5, .9, r) + hi, 0, 1) * smooth(1., .92, r), c * (.2 + .7 * hi)[..., None]
def p_glow(t, x): r = np.hypot(2 * x - 1, 2 * t - 1); c = R3(['#fff2c4', '#ffd070', '#ff8a4a'], r); return c, .55 * np.exp(-(r / .42) ** 2) * smooth(1., .8, r), c * .9
C.pic('water', 512, 1536, p_water, rough=.25)
C.atlas('silk', 1024, 1024, {'fin': (0, 0, .625, 1, p_silk), 'foam': (.625, 0, .875, 1, p_foam), 'drop': (.875, 0, 1., .125, p_drop), 'glow': (.875, .125, 1., .25, p_glow)}, rough=.7)
# ---- the water: a broad hollow stream, a second one that turns through it, strands of foam
WW = PchipInterpolator([0, .12, .3, .5, .7, .88, 1], [.075, .125, .165, .190, .180, .135, .070])(np.linspace(0, 1, NL))
NF = unit3(CAM[None] - LT * (LT @ CAM)[:, None])
P, t, x = ribbon(LV, WW, NF, m=NL, nx=13, cup=-.5, ruf=.05, waves=4, roll=[.2, .1, -.25, -.15, .2, .3, 0., -.2, .1, .2]); C.sheet('water', P, t, x, ww(t), posed=True)
P, t, x = ribbon(LV - CAM * .03, WW * .80, NF, m=NL, nx=9, cup=.5, ruf=.06, waves=3, seed=2., roll=[.9, 1., .7, .5, .7, 1., .8, .6, .8, 1.]); C.sheet('water', P, t, 1 - x, ww(t), posed=True)
SD = np.cross(LT, NF); tt = np.linspace(0, 1, NL)
for k, (ph, tn, rr, w) in enumerate(((0., 2., .62, .030), (3.1, 2., .74, .022))):
    a = ph + TAU * tn * tt; o = (SD * np.cos(a)[:, None] + NF * np.sin(a)[:, None] * .62) * (WW * rr)[:, None]; P, t, x = ribbon(LV + o, w * (.6 + .4 * np.sin(tt * 19 + ph)), NF, m=NL, nx=3); C.sheet('foam', P, t, x, ww(t), posed=True)
jo = int(np.argmin(np.linalg.norm(LV - P0(1.0, -1.36, .14), axis=1))); BR = [PED - PD * .10, PED + PD * .06, PED * .45 + LV[jo] * .55 + S(-.03, -.03, .02), LV[jo], LV[min(jo + 14, NL - 1)]]   # the tail itself runs out into the stream
P, t, x = ribbon(BR, np.array([.035, .050, .062, .060, .02]), CAM, m=40, nx=7, cup=-.4, ruf=.06); C.sheet('water', P, .50 + .49 * t, x, [('body4', smooth(.6, .1, t)), (WN[6], 1 - smooth(.6, .1, t))], posed=True)
RG = np.random.default_rng(9)
for i in range(30):
    j = int(RG.uniform(.25, .80) * (NL - 1)); a = RG.uniform(0, TAU); p = LV[j] + (SD[j] * np.cos(a) + NF[j] * np.sin(a) * .5) * WW[j] * RG.uniform(1.05, 1.55); r = RG.choice([.007, .011, .017, .024], p=[.4, .3, .2, .1]); P, t, x = disc(p, CAM, r, seg=9, k=2); C.sheet('drop', P, t, x, ww(np.full((2, 10), j / (NL - 1.))), posed=True)
# ---- veil fins of silk. Each is a few long sheets from one root, on its own bones
def veil(name, root_bone, root, ends, W, nrm, nb=4, m=44, nx=11, ruf=.16, waves=2.4, cup=.18, spread=V(0, 0, 0)):
    """ends: one list of points for every sheet, all in the picture. root: place on the body in the picture."""
    mid = catmull([root] + ends[len(ends) // 2], 60); nm = [f'veil{name}{i}' for i in range(nb)]
    for i, n in enumerate(nm): B(n, nm[i - 1] if i else root_bone, unpose(K, root_bone, mid[int(i * 60 / nb * .94 + (2 if i == 0 else 0))], MP))
    for k, pts in enumerate(ends):
        f = k - (len(ends) - 1) / 2; w = W * (1 - .12 * abs(f)); P, t, x = ribbon([root - unit(pts[0] - root) * .03 + spread * f, root + spread * f] + pts, np.array([.20, .34, .62, .88, 1., .96, .78, .45, .08]) * w, V(*nrm), m=m, nx=nx, cup=cup * (-1) ** k, ruf=ruf, waves=waves, seed=k * 1.9, roll=[.25 * f + .55 * np.sin(q * 5.2 + k * 1.4) * q for q in np.linspace(0, 1, 9)]); C.sheet('fin', P, t, x, [(root_bone, smooth(.12, .0, t))] + [(n, q * (1 - smooth(.12, .0, t))) for n, q in zip(nm, hats(nm, np.arange(nb) / nb * .94 + .03, .10, t.ravel()).T.reshape(nb, *t.shape))], posed=True)
sk = lambda n, o, d: at(n, push([V(*o) + unit(V(*d)) * .35], [d])[0])
FS = .84; S_ = lambda x, y, z=0.: S(x * FS, y * FS, z * FS)
R_ = sk('body0', (0, Y - .08, .26), (1, -.25, 0)); veil('p', 'body0', R_, [[R_ + S_(-.10, -.18, .16), R_ + S_(-.36, -.42, .26), R_ + S_(-.74, -.46, .22), R_ + S_(-1.08, -.24, .10), R_ + S_(-1.38, -.30, .0)], [R_ + S_(-.04, -.22, .17), R_ + S_(-.20, -.58, .28), R_ + S_(-.54, -.82, .26), R_ + S_(-.92, -.72, .16), R_ + S_(-1.22, -.86, .06)]], .17, CAM, spread=S(.03, -.05, 0))
R_ = sk('body0', (0, Y - .08, .26), (-1, -.25, 0)); veil('q', 'body0', R_, [[R_ + S_(-.20, .02, -.10), R_ + S_(-.52, .10, -.18), R_ + S_(-.86, .34, -.22), R_ + S_(-1.12, .30, -.20), R_ + S_(-1.34, .52, -.18)]], .16, CAM)
R_ = sk('body1', (0, Y, -.18), (0, 1, 0)); veil('d', 'body1', R_, [[R_ + S_(.18, .20, -.04), R_ + S_(.46, .42, -.08), R_ + S_(.80, .36, -.10), R_ + S_(1.12, .10, -.06), R_ + S_(1.44, .16, .0)], [R_ + S_(.20, .08, -.02), R_ + S_(.50, .16, -.02), R_ + S_(.82, -.02, .02), R_ + S_(1.06, -.28, .06), R_ + S_(1.34, -.32, .10)]], .19, CAM, spread=S(.02, -.09, 0))
veil('t', 'body4', PED - PD * .03, [[PED + S_(.18, -.12, .05), PED + S_(.50, -.10, .10), PED + S_(.80, .14, .10), PED + S_(1.02, .52, .04), PED + S_(1.34, .74, -.02)], [PED + S_(.18, -.26, .08), PED + S_(.46, -.52, .14), PED + S_(.84, -.60, .14), PED + S_(1.18, -.38, .08), PED + S_(1.48, -.42, .02)], [PED + S_(.08, -.34, .10), PED + S_(.20, -.76, .18), PED + S_(.52, -1.10, .20), PED + S_(.92, -1.18, .14), PED + S_(1.24, -1.04, .08)]], .20, CAM, spread=S(.03, -.02, .02))
R_ = sk('body2', (0, Y, -.62), (.3, -1, 0)); veil('v', 'body2', R_, [[R_ + S_(-.12, -.10, .08), R_ + S_(-.26, -.34, .12), R_ + S_(-.28, -.66, .12), R_ + S_(-.46, -.92, .06)]], .11, CAM, nb=3, m=32, nx=9)
# ---- whiskers with lanterns, and lanterns that ride the stream
K.pal('whisk', ['#f2e0de', '#ffc49a', '#f0683e', '#f3bf4d'], glow=(.0, .3), rough=.7); K.pal('paper', ['#ffd060', '#fff0b0', '#ffd878', '#ff9a48'], rings=5, glow=(.75, .55), rough=.8); K.pal('cap', ['#a8281c', '#e04a2c'], rough=.7)
nl = [0]
def lantern(p, r, parent, base):
    n = f'orb{nl[0]}'; nl[0] += 1; q = unpose(K, base, p, MP); d = unit(unpose(K, base, p + UP, MP) - q); B(n, parent, q); Rl = align(d); K.ball(q, r, 'paper', n, mirror=False, sq=(1, 1.12, 1), R=Rl)
    for sg in (1, -1): K.ball(q + d * r * 1.06 * sg, r * .36, 'cap', n, mirror=False, sq=(1, .42, 1), R=Rl)
    P, t, x = disc(p - CAM * r * .2, CAM, r * 3.2, seg=20, k=3); C.sheet('glow', P, t, x, n, posed=True); return n
for sg, pts, r0, rl in ((1, [(.09, -.06, .06), (.10, -.26, .12), (-.04, -.44, .18), (-.26, -.46, .20), (-.46, -.36, .20), (-.62, -.46, .20)], .0036, .062), (-1, [(-.12, .0, .0), (-.30, -.10, .02), (-.50, -.02, .04), (-.66, .14, .04), (-.86, .14, .04), (-.96, .0, .04)], .0036, .054)):
    r_ = at('head', push([h(.056 * sg, -.034, .60)], [(.25 * sg, 0, 1)])[0]); q = [r_ + S(*z) for z in pts]; K.hard2([unpose(K, 'head', z, MP) for z in [r_ - (q[0] - r_) * .1, r_] + q], np.array([3.3, 2.5, 1.35, .90, .66, .48, .36, .26]) * r0, 'whisk', 'head', mirror=False, n=40, seg=8); lantern(q[-1] - UP * rl * 1.25, rl, 'head', 'head')
for sg in (1, -1): r_ = at('head', push([h(.070 * sg, -.108, .55)], [(.6 * sg, 0, 1)])[0]); K.hard2([unpose(K, 'head', z, MP) for z in [r_, r_ + S(.05 * sg - .02, -.08, .05), r_ + S(.05 * sg - .06, -.20, .07), r_ + S(.09 * sg - .12, -.25, .06)]], [.0095, .0058, .0028, .0004], 'whisk', 'head', mirror=False, n=20, seg=7)
K.lift = .20
# ============================================================ the brocade
PT = [((.00, .15, .72), (.125, .125, .19)), ((.05, .25, .24), (.26, .24, .17)), ((.22, .04, -.12), (.15, .22, .17)), ((.0, .22, -.44), (.26, .27, .15)), ((.15, -.02, -.74), (.13, .19, .15)), ((.0, .12, -1.00), (.11, .13, .10))]
NOS = (push([h(.048, .035, .75)], [(0, .1, 1)])[0] - HC) / H
def _skin(P, N):
    n = len(P); q = K.hp(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; z = P[:, 2]; y = P[:, 1] - Y; em = np.zeros((n, 3)); w1, w2 = noise3(P, 5., 3) - .5, noise3(P, 13., 3) - .5; gz = .405 + .060 * np.cos(np.clip(y / .24, -1, 1) * 1.5); hd = smooth(-.006, .006, z - gz)
    c = ramp(['#f6ece6', '#f4e4e0', '#eccfe0', '#d2b6ec', '#ad9ae6'], np.clip(.42 - .95 * y + .3 * w1 - .12 * N[:, 1], 0, 1)); fl = lambda p, n_: np.tile(V(0, 0, -1.), (len(p), 1))
    sf = lambda p: np.interp(p[:, 2], [-1.4, -.8, 0, .4], [.046, .074, .098, .076]); fade = lambda p, n_: smooth(.50, .49, p[:, 2]); hs, rs, es = plates(K, P, N, sf, fade, fl, .085, 1.10, .10, 3); body = 1 - hd; es = smooth(.05, .75, es)
    pm = np.full(n, 9.)
    for (x0, y0, z0), r in PT: pm = np.minimum(pm, np.linalg.norm((np.c_[A[:, 0], y, z] - V(x0, y0, z0)) / V(*r), axis=1))
    pm = pm + .55 * w1 + .30 * w2 + .10 * (rs - .5); red = smooth(1.03, .97, pm); rc = ramp(['#ff7a48', '#f0482e', '#d42f24', '#c02628'], np.clip(.5 + .9 * y + .5 * w1, 0, 1)); c = mix(c, X_('#ffc98a'), .8 * smooth(1.16, 1.03, pm)); c = mix(c, rc, red)
    wh = (1 - red) * body; c = mix(c, X_('#ffd08a'), .55 * wh * smooth(.62, .80, rs)); c = mix(c, X_('#e6c4f0'), .5 * wh * (rs > .02) * smooth(.30, .14, rs)); c = c * (1 + .22 * (rs - .5) * body)[:, None]; c = mix(c, mix(X_('#eb9a48') * np.ones((n, 1)), X_('#ffc070'), red), .72 * es * body); em += X_('#ffd9a0') * (.05 * es * body)[:, None]; hm = hs * smooth(gz - .004, gz - .030, z)
    # gold line of the gill cover and its soft shadow
    sd_ = smooth(.23, .15, np.abs(y + .01)); g = gauss(z, gz + .004, .0050) * sd_; c = mix(c, X_('#f0b84a'), .80 * g); sh = np.where(z < gz, np.exp(-((gz - z) / .030) ** 1.3), 0) * smooth(gz + .001, gz - .003, z) * sd_; c = c * mix(np.ones((n, 3)), np.array([.42, .34, .52]) * np.ones((n, 3)), .85 * sh); hm += .0055 * smooth(gz + .060, gz + .010, z) * smooth(gz - .012, gz + .010, z) * sd_ - .004 * sh
    # behind the middle the scales turn to water
    wa = smooth(-.86, -1.36, z + .22 * w1); c = mix(c, ramp(['#c9b8ff', '#8f8cf4', '#6f6ae6', '#7fc4ff'], np.clip((-z - .85) / .5 + .4 * w2, 0, 1)), .62 * wa * (1 - .55 * red)); em += c * (.22 * wa)[:, None] + V(1, 1, 1) * (.25 * wa * es)[:, None]
    # face
    er = np.linalg.norm(Q - EC, axis=1) / ER
    fd2 = lambda p, n_: smooth(.150, .06, (p[:, 2] - K.hc[2]) / H) * smooth(.36, .40, p[:, 2]) * smooth(1.45, 1.75, np.linalg.norm(np.c_[np.abs(p[:, 0]), p[:, 1:] - K.hc[1:]] / H - EC, axis=1) / ER); h2, r2, e2 = plates(K, P, N, lambda p: np.full(len(p), .021), fd2, fl, .050, 1.05, .05, 8); f2 = fd2(P, N) * hd * smooth(gz + .008, gz + .034, z); hm += .62 * h2 * f2; c = c * (1 + .10 * (r2 - .5) * f2)[:, None]; c = mix(c, X_('#dcaac8'), .34 * smooth(.1, .8, e2) * f2)
    mk = np.linalg.norm((Q - V(.20, .110, -.085)) @ np.array([[1, 0, 0], [0, .82, .57], [0, -.57, .82]]) / V(.17, .150, .070), axis=1) + 1.5 * w1 + .7 * w2; c = mix(c, X_('#ffb48a'), .55 * smooth(1.30, .95, mk) * hd); c = mix(c, X_('#ee5434') * (1 - .16 * (smooth(.1, .8, e2) * f2))[:, None], .92 * smooth(1.05, .88, mk) * hd)
    ir_ = noise3(P * V(1, 1.6, 1), 9., 2) + .35 * N[:, 1]; pe = ramp(['#ffd0dc', '#fff0d0', '#c8f0e4', '#c8d0ff', '#f0c8f4'], np.clip((ir_ - .15) / .9, 0, 1)); wp = .34 * hd * smooth(.05, -.12, Q[:, 1] - .06) * (1 - .8 * smooth(1.1, .8, mk)); c = mix(c, pe, wp); em += pe * (.035 * wp / .34)[:, None]
    up_ = P[:, 1] - Y; fo = gauss(er, 1.62, .06) * hd * smooth(.2, -.4, (Q[:, 1] - EC[1]) / ER); hm -= .0010 * fo; c = c * (1 - .10 * fo)[:, None]
    ml = q[:, 1] + .078 + .34 * np.maximum(MZ - .02 - q[:, 2], 0); fr = smooth(MZ - .100, MZ - .075, q[:, 2]) * hd; sl = gauss(ml, 0, .0042) * fr; rm = np.exp(-(ml / .024) ** 2) * fr; c = mix(c, X_('#fbeae2'), .60 * rm); hm += .0022 * rm - .0042 * sl; c = mix(c, X_('#9a6272'), .80 * sl); no = np.linalg.norm((Q - NOS) / V(.013, .010, .014), axis=1); c = mix(c, X_('#a04a50'), smooth(1.3, .7, no))
    pb = noise3(P, 120., 2) - .5; c = c * (1 + .06 * pb)[:, None]; hm += .0006 * pb; return c, hm, np.full(n, .62), em
K._skin = _skin
# ============================================================ the eye: a lantern seen through water
_ep = hero_.eye_paint
def eye_paint(x, y, shape, **k):
    ix, iy, ir = k['iris']; c, e_ = _ep(x, y, shape, **{**k, 'slit': 0, 'spark': 0., 'edge': .060}); a_ = c[..., 3]; ins = smooth(.012, -.012, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape) + .02); u, v = (x - ix) / ir, (y - iy) / ir; r = np.hypot(u, v); an = np.arctan2(u, v)
    g = R3(['#ffe9a0', '#ffcb58', '#ee9838', '#b9562e', '#5c2338', '#2c1030'], (r - .44) / .56); g = g * (1 - .20 * (.5 + .5 * np.cos(an * 40 + 2 * np.sin(an * 5))) * smooth(.45, .65, r))[..., None]; rg = np.random.default_rng(3); fk = np.zeros(r.shape)
    for _ in range(46): a0, r0, w0 = rg.uniform(-PI, PI), rg.uniform(.56, .90), rg.uniform(.018, .036); fk = np.maximum(fk, np.exp(-(((u - r0 * np.sin(a0)) ** 2 + (v - r0 * np.cos(a0)) ** 2) / w0 ** 2)))
    g = mix(g, X_('#ffe08a'), .85 * fk); g = mix(g, X_(k['pupil']), smooth(.47, .41, r)); lg = np.exp(-(((u + .30) / .10) ** 2 + ((v - .26) / .15) ** 2) ** 1.5); g = mix(g, X_('#ffe7a8'), .95 * lg)
    q = mix(c[..., :3], g, ins); return alive(np.dstack([q, a_]), g * .22 * ins[..., None], x, y, iris=(ix, iy, ir), calm=1, light=(-.30, .26), edge=.060, glint=.25)
hero_.eye_paint = eye_paint; _ey = K._eyes
def _eyes(iris, one, S=512): p = _ey(iris, one, S); v = p['v']; c_ = ECW * np.where(v[:, :1] < 0, [[-1, 1, 1]], [[1, 1, 1]]); d = unit3(v - c_); p['n'] = d; p['v'] = c_ + d * (ERW + .0022); p['rough'] = .85; return p
K._eyes = _eyes
from wonder import wonder
wonder(K, power=(0, Y, -1.34), reach=.4, colors=['#3a2a9a', '#8f86f0', '#e8f4ff'])
K.save(res=.0058, tris=56000, head_tex=1.8)
