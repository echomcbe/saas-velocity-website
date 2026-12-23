"""MAGIC 9. NISHIKIRA, the Fish Who Kept Climbing (nishikigoi, brocade koi + kirameku, to shimmer). Size 3.2 m.
ONE IDEA: the waterfall it once climbed came along. It runs out of the koi as its tail, falls, turns and climbs up behind it again: one tall loop of bright water without a beginning, and the koi is the place where the water leaps.
BODY: pearl brocade in front; from the middle on the scales turn to clear violet water, and the vermilion of its patches runs out into the stream like ink. Veil fins of painted silk, three times as long as the body, follow every turn a second later.
CANNOT BE: the water climbs by itself, in the air, and never spills. Lanterns grow like drops at the end of its whiskers, and some of them ride the stream.
KOI: brocade patches, two pairs of whiskers, broad calm forehead, small round mouth, scales in even rows. A little of the dragon it could have become is in the long whiskers and the sweep of the fins.
Its ring: the loop itself. Motif: the S of a stream. Colour: 60 pearl, 25 vermilion, 10 violet water, 5 gold; only the lanterns and the crests of the water glow.
Power: the root of the tail where the body becomes water, from there the river stands up and circles, Up The Falls (and Ring Of Water, The Dragon Gate)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from magickit2 import *
from eyes import alive
GLOW = '#c8b8ff'
K = Beast('magic_09'); b = K.b; B = b.bone; K.alive = .04; K.shade = (.72, .60, .90); X_ = hexc; UP = V(0, 1, 0); Y = 1.2
K.H = H = .72; K.hc = HC = V(0, Y + .01, .56); K.S, K.L = Y, .6; h = K.h; e, c = K._e, K._c
# ============================================================ bones along the body, nose at +z
J = [.36, .16, -.06, -.28, -.50, -.72, -.94]   # head, front, middle, then the back
for n, p, z in (('root', None, None), ('body1', 'root', J[2]), ('body0', 'body1', J[2]), ('head', 'body0', J[0]), ('jaw', 'head', None), ('body2', 'body1', J[3]), ('body3', 'body2', J[4]), ('body4', 'body3', J[5])): B(n, p, (0, 0, 0) if n == 'root' else (0, Y - .05, .56) if n == 'jaw' else (0, Y, z))
CHAIN = ['body4', 'body3', 'body2', 'body1', 'body0', 'head']; SOFT = [.09] * 5 + [.10]
CJ = [J[6], J[5], J[4], J[3], J[2], J[0]]; smoothchain(K, CHAIN, CJ, SOFT, lambda P: P[:, 2])
K.nk = [V(0, Y, .3), HC]; K.nb = K.nk[0]; K.tail = [V(0, Y, -.9), V(0, Y, -1.)]
ST = [(.60, .02, .150, .135), (.46, .02, .195, .180), (.28, .02, .212, .228), (.06, .01, .210, .262), (-.18, .0, .182, .236), (-.42, .0, .136, .178), (-.66, .0, .078, .108), (-.86, .0, .050, .078), (-1.00, .0, .034, .070)]
nb_ = lambda z: CHAIN[int(np.clip(np.searchsorted(CJ, z) - 1, 0, 5))]
for (z0, y0, w0, g0), (z1, y1, w1, g1) in zip(ST[:-1], ST[1:]): b.slab(nb_((z0 + z1) / 2), V(0, Y + y0, z0), V(0, Y + y1, z1), w0, w1, UP, (g0 + g1) / (w0 + w1), .07)
# ============================================================ face: broad calm forehead, round cheeks, small soft mouth
e('head', (0, .058, .10), (.236, .222, .300), .08); b.slab('head', h(0, .020, .20), h(0, -.050, .420), .200 * H, .094 * H, V(0, 1, .25), .90, .09); e('head', (.135, -.115, .110), (.115, .095, .180), .08); e('jaw', (0, -.120, .20), (.150, .060, .190), .06); e('jaw', (0, -.110, .425), (.046, .024, .042), .025); e('head', (0, -.062, .455), (.054, .024, .040), .025)
EC = V(.160, -.004, .246); ER = .136; EL = unit(V(.62, .10, .78)); e('head', tuple(EC), (ER,) * 3, .035)
K.mouth(-.090, .34, .56, .0030, .066, 0., bow=-.050)
EYES['koi'] = [(-1.05, -.16), (-.80, .30), (-.32, .54), (.22, .58), (.72, .42), (1.12, .08), (.92, -.28), (.52, -.58), (.0, -.70), (-.52, -.60), (-.88, -.40)]
K.look('koi', at=tuple(EC + EL * ER), look=tuple(EL), size=.124, top='#5a2a10', low='#ffd070', tilt=-3, lid=0, iris=(.0, -.04, .82), pupil='#1a0a2c', lash='#4a1a3c')
_d = K.dec[-1]; _D = b.arrays(); ECW, ERW = h(*EC), ER * H; SH = _d['shape']; IO = int(np.argmax(SH[:, 0])) + 1
def lidrow(pts, up, r, out, n=17, k=.014):
    c_ = catmull(np.c_[pts, pts[:, 0] * 0], n)[:, :2] + V(0, up); q_ = K.drop(_D, _d['o'] + (_d['u'] * c_[:, :1] + _d['v'] * c_[:, 1:]) * _d['z'], _d['d']) + _d['d'] * out * H; t_ = np.linspace(0, 1, n); R_ = r * H * (.42 + .58 * np.sin(PI * np.clip(t_ * .9 + .06, 0, 1)) ** .6)
    for i in range(n - 1): b.cap('head', q_[i], q_[i + 1], R_[i], R_[i + 1], k * H)
lidrow(SH[:IO] * V(.97, 1.), .08, .020, .002, k=.012); lidrow(SH[1:IO - 1] * V(.92, 1.), .20, .020, -.012, k=.045); lidrow(np.vstack([SH[IO - 1:], SH[:1]]), -.06, .009, .000, k=.024)
K.freeze(); ARR = b.arrays()
def push(P, D_):
    P = np.array(P, float); D_ = unit3(np.array(D_, float))
    for _ in range(40): P = P - D_ * field(ARR, P)[:, None] * .9
    return P
# ============================================================ the pose: a leap, drawn in the plane of the picture
A_ = D2R(30); CAM = unit(V(np.sin(A_), .04, np.cos(A_))); SX = unit(np.cross(UP, CAM)); BO = V(0, Y, -.06)
S = lambda x, y, z=0.: SX * x + UP * y + CAM * z   # right, up, towards you; (0, 0) is the middle joint of the body
rz = lambda *z: [V(0, Y, q) for q in z]
K.pose = {}; face(K, 'body1', unit(S(-.10, .99, .16)), S(.95, .10, -.30))
face(K, 'body0', unit(S(-.26, .72, .64)), S(.70, .58, -.42)); face(K, 'head', unit(S(-.34, .06, .94)), S(.26, .96, .04))
follow(K, ['body2', 'body3', 'body4'], rz(-.28, -.50, -.72, -.94), [S(*q) for q in ((0, 0), (.055, -.215, -.02), (.155, -.415, -.02), (.260, -.610, 0))])
MP = posed(K); at = lambda n, p: onto(K, n, V(*p), MP); PED = at('body4', (0, Y, -.98)); PD = unit(at('body4', (0, Y, -1.)) - at('body4', (0, Y, -.8)))
px = lambda p: ((np.asarray(p) - BO) @ SX, (np.asarray(p) - BO)[1], (np.asarray(p) - BO) @ CAM); print('head', [round(float(q), 2) for q in px(onto(K, 'head', HC, MP))], 'tail', [round(float(q), 2) for q in px(PED)])
PX, PY, PZ = px(PED); P0 = lambda x, y, z=0.: BO + S(x, y, z)
# ---- the loop of water: from the tail down, round, and up behind the koi, back to where it came from
LP = [P0(PX - .10, PY + .22, PZ - .03), PED + PD * .02, P0(PX + .10, PY - .26, .02), P0(PX + .02, PY - .62, .14), P0(PX - .32, PY - 1.02, .30), P0(-.46, PY - 1.04, .34), P0(-.92, PY - .62, .18), P0(-.98, PY + .02, -.08), P0(-.86, PY + .66, -.34), P0(-.44, PY + 1.12, -.50), P0(.14, PY + 1.18, -.54), P0(.58, PY + .84, -.44), P0(.58, PY + .38, -.24), P0(PX - .02, PY + .10, -.08)]
LV = catmull(LP, 140)
for _ in range(320): LV[1:-1] = LV[1:-1] * .5 + (LV[:-2] + LV[2:]) * .25
LT = unit3(np.gradient(LV, axis=0)); NW = 8; WN = [f'veilw{i}' for i in range(NW)]
for i, n in enumerate(WN): B(n, WN[i - 1] if i else 'body4', unpose(K, 'body4', LV[int(4 + i * 134 / NW)], MP))
ww = lambda t: [('body4', smooth(.10, .02, t))] + [(n, q * (1 - smooth(.10, .02, t))) for n, q in zip(WN, hats(WN, [(4 + i * 134 / NW) / 139 for i in range(NW)], .05, t.ravel()).T.reshape(NW, *t.shape))]
# ============================================================ painted sheets
C = Cloth(K); VER, GOLD, PEARL = X_('#f0482e'), X_('#f3bf4d'), X_('#fdf7f0')
def p_water(t, x):  # t along the stream, x across it
    a = np.abs(2 * x - 1); wx = x + .05 * np.sin(t * 23) + .03 * np.sin(t * 51 + 2); s1, s2, s3 = nz(t, wx, 5., 9., 1), nz(t, wx, 9., 19., 2, 3), nz(t, x, 22, 5., 3, 3)
    c = R3(['#5a4fd0', '#6f6ae6', '#7fa2f4', '#8f86f0', '#7a5fe0', '#8f8cf4', '#a6c0ff'], t + .15 * (s1 - .5)); c = mix(c, X_('#b8ecff'), .75 * smooth(.50, .72, s1)); al = .60 + .26 * smooth(.42, .70, s1) + .10 * (s3 - .5)
    ink = smooth(.52, .60, nz(t, wx, 2.4, 5.5, 7, 3) + .16 * smooth(.42, .0, t) - .18 * smooth(.15, .62, t)); c = mix(c, R3(['#f0482e', '#ff7a50', '#ffb074', '#ffd9a0'], t * 1.6), .92 * ink); al = np.maximum(al, .80 * ink)
    ln = smooth(.60, .70, s2); c = mix(c, V(1, 1, 1), .55 * ln); al = al + .30 * ln; hem = .91 - .20 * np.abs(np.sin(t * 52 + 4 * nz(t, x * 0, 6, 1, 9, 2))) ** .6 * nz(t, x * 0, 11, 1, 8, 2); fo = np.exp(-((a - hem) / .055) ** 2); c = mix(c, V(1, 1, 1), .88 * fo); al = np.maximum(al, .95 * fo) * smooth(hem + .10, hem + .05, a); return c, np.clip(al, 0, 1) * smooth(0, .03, t) * smooth(1., .97, t), c * (.10 + .22 * smooth(.5, .7, s1) + .35 * fo + .15 * ln)[..., None]
def p_foam(t, x):
    a = np.abs(2 * x - 1); s1 = nz(t, x, 14, 6., 11); s2 = nz(t, x, 40, 9., 12, 3); al = np.exp(-((2 * x - 1) / .45) ** 2) * (.35 + .9 * smooth(.45, .65, s1)) * smooth(0, .08, t) * smooth(1., .85, t); al = al * (.6 + .8 * smooth(.4, .6, s2)); c = R3(['#ffffff', '#e4f4ff', '#c4d8ff', '#f0eaff'], t); return c, np.clip(al, 0, 1) * smooth(1., .8, a), c * .45
def p_silk(t, x):  # veil fins: brocade at the root, then gold light, then a breath of violet
    a = np.abs(2 * x - 1); n1, n2 = nz(t, x, 3.2, 1.6, 21), nz(t, x, 2., 11, 22, 3); c = R3(['#fff3ea', '#ffe6dc', '#ffd2c4', '#ffc7a8', '#ffd59a', '#f3c4e4', '#c8a6f4', '#a48cf0'], t + .10 * (n1 - .5)); pt = smooth(.505, .535, n1 + .22 * smooth(.30, .05, t) - .30 * smooth(.30, .85, t)); c = mix(c, R3(['#e23a24', '#f0482e', '#ff7a4c', '#ffb878'], t * 1.5), .94 * pt)
    ry = np.abs(((2 * x - 1) * (9.5 - 2.5 * t) % 1) - .5) * 2; ry = smooth(.84, 1., ry); c = mix(c, X_('#fff8ee'), .50 * ry); fold = .5 + .5 * np.sin((2 * x - 1) * 11 + t * 5 + 3 * n2); c = c * (.82 + .26 * fold)[..., None]; hem = np.exp(-((a - .955) / .026) ** 2); c = mix(c, X_('#ffe9b0'), .85 * hem)
    al = lerp(.97, .46, smooth(.05, .60, t)) + .22 * pt + .22 * ry + .10 * (fold - .5); al = np.maximum(al, .9 * hem) * smooth(1., .982, a) * smooth(1., .72, t) ** .8; return c, np.clip(al, 0, 1), c * (.05 + .20 * smooth(.2, .8, t) + .25 * hem)[..., None]
def p_drop(t, x): r = np.hypot(2 * x - 1, 2 * t - 1); hi = np.exp(-(np.hypot(2 * x - .72, 2 * t - .62) / .20) ** 2); c = mix(R3(['#c8e0ff', '#9fb4ff', '#ffffff'], r), V(1, 1, 1), hi); return c, np.clip(.35 + .6 * smooth(.5, .9, r) + hi, 0, 1) * smooth(1., .92, r), c * (.2 + .7 * hi)[..., None]
def p_glow(t, x): r = np.hypot(2 * x - 1, 2 * t - 1); c = R3(['#fff2c4', '#ffd070', '#ff8a4a'], r); return c, .55 * np.exp(-(r / .42) ** 2) * smooth(1., .8, r), c * .9
C.pic('water', 512, 1536, p_water, rough=.25)
C.atlas('silk', 1024, 1024, {'fin': (0, 0, .625, 1, p_silk), 'foam': (.625, 0, .875, 1, p_foam), 'drop': (.875, 0, 1., .125, p_drop), 'glow': (.875, .125, 1., .25, p_glow)}, rough=.7)
# ---- the water: a broad hollow stream, a second one that turns through it, strands of foam
WW = PchipInterpolator([0, .06, .14, .28, .42, .58, .72, .84, .94, 1], [.055, .090, .170, .270, .300, .270, .235, .200, .120, .045])(np.linspace(0, 1, 140))
NF = unit3(CAM[None] - LT * (LT @ CAM)[:, None])
P, t, x = ribbon(LV, WW, NF, m=140, nx=13, cup=-.55, ruf=.10, waves=7, roll=[.25, .1, -.25, -.15, .2, .3, 0., -.3, .1, .2]); C.sheet('water', P, t, x, ww(t), posed=True)
P, t, x = ribbon(LV - CAM * .03, WW * .86, NF, m=140, nx=9, cup=.5, ruf=.12, waves=6, seed=2., roll=[1., 1.1, .7, .55, .8, 1.1, .8, .6, .9, 1.1]); C.sheet('water', P, t, 1 - x, ww(t), posed=True)
SD = np.cross(LT, NF); tt = np.linspace(0, 1, 140)
for k, (ph, tn, rr, w) in enumerate(((0., 2., .62, .050), (3.1, 2., .74, .036))):
    a = ph + TAU * tn * tt; o = (SD * np.cos(a)[:, None] + NF * np.sin(a)[:, None] * .62) * (WW * rr)[:, None]; P, t, x = ribbon(LV + o, w * (.6 + .4 * np.sin(tt * 19 + ph)), NF, m=140, nx=3); C.sheet('foam', P, t, x, ww(t), posed=True)
RG = np.random.default_rng(9)
for i in range(64):
    j = int(RG.uniform(.08, .96) * 139); a = RG.uniform(0, TAU); p = LV[j] + (SD[j] * np.cos(a) + NF[j] * np.sin(a) * .5) * WW[j] * RG.uniform(1.05, 1.55); r = RG.choice([.007, .011, .017, .024], p=[.4, .3, .2, .1]); P, t, x = disc(p, CAM, r, seg=9, k=2); C.sheet('drop', P, t, x, ww(np.full((2, 10), j / 139.)), posed=True)
# ---- veil fins of silk. Each is a few long sheets from one root, on its own bones
def veil(name, root_bone, root, ends, W, nrm, nb=4, m=44, nx=11, ruf=.16, waves=2.4, cup=.18, spread=V(0, 0, 0)):
    """ends: one list of points for every sheet, all in the picture. root: place on the body in the picture."""
    mid = catmull([root] + ends[len(ends) // 2], 60); nm = [f'veil{name}{i}' for i in range(nb)]
    for i, n in enumerate(nm): B(n, nm[i - 1] if i else root_bone, unpose(K, root_bone, mid[int(i * 60 / nb * .94 + (2 if i == 0 else 0))], MP))
    for k, pts in enumerate(ends):
        f = k - (len(ends) - 1) / 2; w = W * (1 - .12 * abs(f)); P, t, x = ribbon([root - unit(pts[0] - root) * .03 + spread * f, root + spread * f] + pts, np.array([.20, .34, .62, .88, 1., .96, .78, .45, .08]) * w, V(*nrm), m=m, nx=nx, cup=cup * (-1) ** k, ruf=ruf, waves=waves, seed=k * 1.9, roll=[.25 * f + .55 * np.sin(q * 5.2 + k * 1.4) * q for q in np.linspace(0, 1, 9)]); C.sheet('fin', P, t, x, [(root_bone, smooth(.12, .0, t))] + [(n, q * (1 - smooth(.12, .0, t))) for n, q in zip(nm, hats(nm, np.arange(nb) / nb * .94 + .03, .10, t.ravel()).T.reshape(nb, *t.shape))], posed=True)
sk = lambda n, o, d: at(n, push([V(*o) + unit(V(*d)) * .35], [d])[0])
FS = .84; S_ = lambda x, y, z=0.: S(x * FS, y * FS, z * FS)
R_ = sk('body0', (0, Y - .08, .16), (1, -.25, 0)); veil('p', 'body0', R_, [[R_ + S_(-.10, -.18, .16), R_ + S_(-.36, -.42, .26), R_ + S_(-.74, -.46, .22), R_ + S_(-1.08, -.24, .10), R_ + S_(-1.38, -.30, .0)], [R_ + S_(-.04, -.22, .17), R_ + S_(-.20, -.58, .28), R_ + S_(-.54, -.82, .26), R_ + S_(-.92, -.72, .16), R_ + S_(-1.22, -.86, .06)]], .17, CAM, spread=S(.03, -.05, 0))
R_ = sk('body0', (0, Y - .08, .16), (-1, -.25, 0)); veil('q', 'body0', R_, [[R_ + S_(-.20, .02, -.10), R_ + S_(-.52, .10, -.18), R_ + S_(-.86, .34, -.22), R_ + S_(-1.12, .30, -.20), R_ + S_(-1.34, .52, -.18)]], .16, CAM)
R_ = sk('body1', (0, Y, -.02), (0, 1, 0)); veil('d', 'body1', R_, [[R_ + S_(.18, .20, -.04), R_ + S_(.46, .42, -.08), R_ + S_(.80, .36, -.10), R_ + S_(1.12, .10, -.06), R_ + S_(1.44, .16, .0)], [R_ + S_(.20, .08, -.02), R_ + S_(.50, .16, -.02), R_ + S_(.82, -.02, .02), R_ + S_(1.06, -.28, .06), R_ + S_(1.34, -.32, .10)]], .19, CAM, spread=S(.02, -.09, 0))
veil('t', 'body4', PED - PD * .03, [[PED + S_(.18, -.12, .05), PED + S_(.50, -.10, .10), PED + S_(.80, .14, .10), PED + S_(1.02, .52, .04), PED + S_(1.34, .74, -.02)], [PED + S_(.18, -.26, .08), PED + S_(.46, -.52, .14), PED + S_(.84, -.60, .14), PED + S_(1.18, -.38, .08), PED + S_(1.48, -.42, .02)], [PED + S_(.08, -.34, .10), PED + S_(.20, -.76, .18), PED + S_(.52, -1.10, .20), PED + S_(.92, -1.18, .14), PED + S_(1.24, -1.04, .08)]], .20, CAM, spread=S(.03, -.02, .02))
R_ = sk('body2', (0, Y, -.26), (.3, -1, 0)); veil('v', 'body2', R_, [[R_ + S_(-.12, -.10, .08), R_ + S_(-.26, -.34, .12), R_ + S_(-.28, -.66, .12), R_ + S_(-.46, -.92, .06)]], .11, CAM, nb=3, m=32, nx=9)
# ---- whiskers with lanterns, and lanterns that ride the stream
K.pal('whisk', ['#ffe9d8', '#ffb070', '#f0482e', '#f3bf4d'], glow=(.0, .3), rough=.7); K.pal('paper', ['#ffd060', '#fff0b0', '#ffd878', '#ff9a48'], rings=5, glow=(.75, .55), rough=.8); K.pal('cap', ['#a8281c', '#e04a2c'], rough=.7)
nl = [0]
def lantern(p, r, parent, base):
    n = f'orb{nl[0]}'; nl[0] += 1; q = unpose(K, base, p, MP); d = unit(unpose(K, base, p + UP, MP) - q); B(n, parent, q); Rl = align(d); K.ball(q, r, 'paper', n, mirror=False, sq=(1, 1.12, 1), R=Rl)
    for sg in (1, -1): K.ball(q + d * r * 1.06 * sg, r * .36, 'cap', n, mirror=False, sq=(1, .42, 1), R=Rl)
    P, t, x = disc(p - CAM * r * .2, CAM, r * 3.2, seg=20, k=3); C.sheet('glow', P, t, x, n, posed=True); return n
for sg, pts, r0, rl in ((1, [(.10, -.10, .02), (.02, -.30, .10), (-.16, -.44, .16), (-.36, -.40, .18), (-.46, -.52, .18)], .0050, .066), (-1, [(-.12, -.02, .0), (-.30, -.10, .02), (-.46, .06, .04), (-.62, .06, .04), (-.70, -.06, .04)], .0050, .058)):
    r_ = at('head', push([h(.064 * sg, -.062, .60)], [(.25 * sg, 0, 1)])[0]); q = [r_ + S(*z) for z in pts]; K.hard2([unpose(K, 'head', z, MP) for z in [r_ - (q[0] - r_) * .1, r_] + q], np.array([1.2, 1.1, .9, .75, .6, .5, .42]) * r0, 'whisk', 'head', mirror=False, n=40, seg=8); lantern(q[-1] - UP * rl * 1.25, rl, 'head', 'head')
for sg in (1, -1): r_ = at('head', push([h(.078 * sg, -.108, .55)], [(.6 * sg, 0, 1)])[0]); K.hard2([unpose(K, 'head', z, MP) for z in [r_, r_ + S(.05 * sg - .02, -.08, .05), r_ + S(.05 * sg - .06, -.20, .07), r_ + S(.09 * sg - .12, -.25, .06)]], [.0048, .0040, .0026, .0006], 'whisk', 'head', mirror=False, n=20, seg=7)
for u, off, r in ((.27, .10, .085), (.45, .05, .066), (.60, .11, .054)): j = int(u * 139); lantern(LV[j] + NF[j] * (off + .03) + UP * .05, r, WN[int(np.clip((j - 4) / 134 * NW, 0, NW - 1))], 'body4')
K.lift = .20
# ============================================================ the brocade
PT = [((.00, .24, .74), (.115, .16, .25)), ((.05, .25, .12), (.20, .15, .18)), ((.18, .02, -.14), (.11, .18, .16)), ((.0, .20, -.40), (.14, .10, .13)), ((.08, -.02, -.60), (.07, .10, .12))]
NOS = (push([h(.048, .035, .75)], [(0, .1, 1)])[0] - HC) / H
def _skin(P, N):
    n = len(P); q = K.hp(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; z = P[:, 2]; y = P[:, 1] - Y; em = np.zeros((n, 3)); w1, w2 = noise3(P, 5., 3) - .5, noise3(P, 13., 3) - .5; gz = .345 + .065 * np.cos(np.clip(y / .26, -1, 1) * 1.5); hd = smooth(-.006, .006, z - gz)
    c = ramp(['#f6ece6', '#f4e4e0', '#eccfe0', '#d2b6ec', '#ad9ae6'], np.clip(.42 - .95 * y + .3 * w1 - .12 * N[:, 1], 0, 1)); fl = lambda p, n_: np.tile(V(0, 0, -1.), (len(p), 1))
    sf = lambda p: np.interp(p[:, 2], [-1., -.5, 0, .4], [.030, .046, .058, .050]); fade = lambda p, n_: smooth(.42, .41, p[:, 2]); hs, rs, es = plates(K, P, N, sf, fade, fl, .055, 1.10, .10, 3); body = 1 - hd
    pm = np.full(n, 9.)
    for (x0, y0, z0), r in PT: pm = np.minimum(pm, np.linalg.norm((np.c_[A[:, 0], y, z] - V(x0, y0, z0)) / V(*r), axis=1))
    pm = pm + .55 * w1 + .30 * w2 + .10 * (rs - .5); red = smooth(1.03, .97, pm); rc = ramp(['#ff7a48', '#f0482e', '#d42f24', '#c02628'], np.clip(.5 + .9 * y + .5 * w1, 0, 1)); c = mix(c, X_('#ffc98a'), .8 * smooth(1.16, 1.03, pm)); c = mix(c, rc, red)
    c = c * (1 + .16 * (rs - .5) * body)[:, None]; c = mix(c, mix(X_('#ffe2b0') * np.ones((n, 1)), X_('#ffb070'), red), .42 * es * body); em += X_('#ffd9a0') * (.05 * es * body)[:, None]; hm = hs * body
    # gold line of the gill cover and its soft shadow
    g = gauss(z, gz, .0055) * smooth(.19, .12, np.abs(y + .02)); c = mix(c, X_('#f3bf4d'), .85 * g); sh = gauss(z, gz - .016, .014) * smooth(.21, .13, np.abs(y + .02)); c = c * (1 - .28 * sh)[:, None]; hm += .004 * g - .003 * sh
    # behind the middle the scales turn to water
    wa = smooth(-.38, -.86, z + .18 * w1); c = mix(c, ramp(['#c9b8ff', '#8f8cf4', '#6f6ae6', '#7fc4ff'], np.clip((-z - .4) / .6 + .4 * w2, 0, 1)), .62 * wa * (1 - .55 * red)); em += c * (.22 * wa)[:, None] + V(1, 1, 1) * (.25 * wa * es)[:, None]
    # face
    er = np.linalg.norm(Q - EC, axis=1) / ER; bl = np.exp(-(np.linalg.norm((Q - V(.200, -.125, .270)) / V(.085, .050, .10), axis=1)) ** 2) * hd; c = mix(c, X_('#ff9a90'), .50 * bl); so = smooth(1.40, 1.02, er) * hd; c = mix(c, X_('#9a5a90'), .42 * so * smooth(.6, -.1, (Q[:, 1] - EC[1]) / ER)); fo = gauss(er, 1.36, .035) * hd * smooth(.1, -.5, (Q[:, 1] - EC[1]) / ER); hm -= .0012 * fo; c = c * (1 - .16 * fo)[:, None]
    lz = (P[:, 1] - K.my(P)) / H; fr = smooth(.26, .32, q[:, 2]) * (q[:, 2] < K.mz[1]) * (Q[:, 0] < .062); lp = gauss(np.abs(lz), .020, .012) * fr; c = mix(c, X_('#ff9c86'), .65 * lp); hm += .0020 * lp; c = mix(c, X_('#8a2a3c'), smooth(.0110, .0040, np.abs(lz)) * fr); no = np.linalg.norm((Q - NOS) / V(.013, .010, .014), axis=1); c = mix(c, X_('#a04a50'), smooth(1.3, .7, no))
    pb = noise3(P, 120., 2) - .5; c = c * (1 + .06 * pb)[:, None]; hm += .0006 * pb; return c, hm, np.full(n, .62), em
K._skin = _skin
# ============================================================ the eye: a lantern seen through water
_ep = hero_.eye_paint
def eye_paint(x, y, shape, **k):
    ix, iy, ir = k['iris']; c, e_ = _ep(x, y, shape, **{**k, 'slit': 0, 'spark': 0., 'edge': .085}); a_ = c[..., 3]; ins = smooth(.012, -.012, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape) + .02); u, v = (x - ix) / ir, (y - iy) / ir; r = np.hypot(u, v); an = np.arctan2(u, v)
    g = R3(['#fff0b0', '#ffd468', '#f79a3c', '#d2502c', '#7a2348', '#3a1448'], (r - .36) / .68); g = g * (1 - .14 * (.5 + .5 * np.cos(an * 40 + 2 * np.sin(an * 5))) * smooth(.4, .6, r))[..., None]; g = mix(g, X_('#fff4cc'), .45 * gauss(r, .70, .025)); g = mix(g, X_(k['pupil']), smooth(.46, .41, r)); q = mix(c[..., :3], g, ins); return alive(np.dstack([q, a_]), g * .22 * ins[..., None], x, y, iris=(ix, iy, ir), calm=1, light=(-.33, .28), edge=.085, glint=.8)
hero_.eye_paint = eye_paint; _ey = K._eyes
def _eyes(iris, one, S=512): p = _ey(iris, one, S); v = p['v']; c_ = ECW * np.where(v[:, :1] < 0, [[-1, 1, 1]], [[1, 1, 1]]); d = unit3(v - c_); p['n'] = d; p['v'] = c_ + d * (ERW + .0022); p['rough'] = .85; return p
K._eyes = _eyes
from wonder import wonder
wonder(K, power=(0, Y, -.96), reach=.4, colors=['#3a2a9a', '#8f86f0', '#e8f4ff'])
K.save(res=.0058, tris=56000, head_tex=1.8)
