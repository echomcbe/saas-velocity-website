"""MAGIC 6. KHEPRALIS, the One Who Pushes the Morning (Khepri + lapis). Size 0.9 m.
ONE IDEA: a scarab that stands on its front legs and pushes the sun up with its hind feet, backwards; its lapis wing cases stand open like two doors, and there is no insect inside, only the dawn.
BODY: soft velvet of lapis with gold lines and turquoise seams; between the open cases first light, turquoise above, peach, then white-gold where the day begins.
CANNOT BE: the small sun climbs on a strip of daylight that it leaves behind it in the air.
SCARAB: broad toothed forelegs, shovel of a head with a lobed rim, feelers like little fans, six legs. FACE: large mild eyes under heavy lids; it has a job and takes it seriously.
Its ring: the gold ring round the sun. Colour: 60 lapis, 20 dawn, 10 gold, 10 turquoise; only sun, dawn and strip glow.
Power: the small sun at its hind feet, daylight runs from it down the strip and into the open cases, White Noon (and Push The Sun)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from magickit2 import *
GLOW = '#ffc85a'
K = Beast('magic_06'); b = K.b; B = b.bone; K.alive = .05; K.shade = (.40, .46, .86); X_ = hexc; UP = V(0, 1, 0)
K.H = H = .50; K.hc = HC = V(0, .335, .415); K.S, K.L = .5, .5; h = K.h; e, c = K._e, K._c
TH, AX = V(0, .500, .180), unit(V(0, .66, -.75)); NN = unit(np.cross(AX, V(1, 0, 0))); NN = NN if NN[1] > 0 else -NN; AB = TH + AX * .13; SUN, RS = V(0, 1.250, -.560), .185
for n, p, a in (('root', None, V(0, 0, 0)), ('hips', 'root', TH), ('chest', 'hips', TH + V(0, -.02, .03)), ('neck', 'chest', V(0, .40, .30)), ('head', 'neck', V(0, .36, .35)), ('jaw', 'head', V(0, .28, .46)), ('spine', 'hips', AB)): B(n, p, a)
K.nk = [V(0, .42, .28), HC]; K.nb = K.nk[0]; K.tail = [AB, AB + AX * .4]
# ============================================================ body: breast shield like a cushion, abdomen a drop of dawn
RT = np.stack([V(1, 0, 0), NN, AX], 1); fr_ = lambda x, n, a: TH + V(x, 0, 0) + NN * n + AX * a
b.ell('chest', fr_(0, -.02, -.02), (.250, .150, .165), .05, RT); b.ell('chest', fr_(0, .055, -.02), (.185, .110, .135), .07, RT); b.ell('chest', fr_(.150, -.035, -.045), (.105, .085, .110), .05, RT)
b.ell('spine', fr_(0, -.030, .300), (.178, .122, .235), .03, RT)
# head: one flat shield with a toothed rim, as wide as the brow; it slopes down to the front
SR = rot(36, 0, 0); SC = V(0, -.045, .130); SA = V(.290, .085, .265)
e('head', (0, .045, -.05), (.250, .150, .200), .05); e('head', tuple(SC), tuple(SA), .05, SR)
for a in (12, 36, 62):
    if a > 0: d = V(np.sin(D2R(a)) * SA[0], 0, np.cos(D2R(a)) * SA[2]); p0, p1 = SC + SR @ (d * .72), SC + SR @ (d * .99); b.slab('head', h(*p0), h(*p1), .070 * H, .068 * H, SR @ V(0, 1, 0), .55, .030 * H)
e('head', (.075, .125, .02), (.060, .045, .130), .06); e('jaw', (0, -.120, .08), (.130, .050, .120), .05)
ER = .150; EL = unit(V(.52, .14, .84)); EC = V(.188, .068, .062); e('head', tuple(EC), (ER,) * 3, .035)
EYES['scarab'] = [(-1.0, -.06), (-.84, .30), (-.42, .54), (.08, .50), (.58, .38), (.92, .12), (.98, -.14), (.80, -.52), (.42, -.78), (-.08, -.86), (-.56, -.72), (-.90, -.42)]
K.look('scarab', at=tuple(EC + EL * ER), look=tuple(EL), size=.138, top='#0f5a5a', low='#d8fff0', tilt=0, lid=0, iris=(-.02, .0, .92), pupil='#0e1030', lash='#101a48')
_d = K.dec[-1]; _D = b.arrays(); ECW, ERW = h(*EC), ER * H; SH = _d['shape']; IO = 7
eyefold(K, _d, _D, SH[:IO] * V(1.02, 1), .08, .022, .004, H, k=.012); eyefold(K, _d, _D, SH[:IO], .30, .024, -.004, H, k=.030); eyefold(K, _d, _D, np.vstack([SH[IO - 1:], SH[:1]]), -.10, .014, .001, H, k=.014)
# legs: front ones carry everything, middle ones hold the balance, hind ones hold the sun
LEG = dict(f=[fr_(.165, -.100, -.075), V(.360, .330, .330), V(.335, .110, .455), V(.315, .012, .520)], m=[fr_(.185, -.085, .050), V(.430, .480, .020), V(.500, .190, -.050), V(.545, .012, -.075)], h=[fr_(.130, -.080, .240), V(.330, .860, -.240), V(.250, 1.060, -.440), SUN + unit(V(.62, -.20, .55)) * (RS + .012)])
RL = dict(f=(.050, .036, .036, .013), m=(.040, .028, .019, .010), h=(.044, .031, .021, .011))
for n in 'fmh':
    J, r = LEG[n], RL[n]; K.pair(n + 'a', 'chest' if n != 'h' else 'spine', J[0]); K.pair(n + 'b', n + 'aR', J[1]); K.pair(n + 'c', n + 'bR', J[2]); m = lerp(J[0], J[1], .5); b.cap(n + 'aR', J[0], m, r[0], r[0] * 1.12, .03); b.cap(n + 'aR', m, J[1], r[0] * 1.12, r[1], .02); d = unit(J[2] - J[1]); sd = unit(np.cross(d, V(0, 0, 1) if n != 'h' else V(0, 1, 0))); sd = sd if sd[0] > 0 else -sd
    b.slab(n + 'bR', J[1], J[2], r[1] * .72, r[2] * (1.45 if n == 'f' else 1.2), np.cross(d, sd), .36, .012); b.cap(n + 'cR', J[2], J[3], r[2] * .62, r[3], .012)
    for q in ((.34, .56, .78, .98) if n == 'f' else (.45, .68, .90)): p = lerp(J[1], J[2], q); L = (.062 + .05 * q) if n == 'f' else .036; b.cap(n + 'bR', p, p + (sd * .92 + d * .45) * L, .017 if n == 'f' else .010, .004 if n == 'f' else .003, .010)
    f = unit(J[3] - J[2])
    for sg in (1, -1): g = unit(V(sg * .55, 0, .9) if n == 'f' else V(.8, 0, sg * .6) if n == 'm' else V(.4 * sg, .7, -.35)); b.cap(n + 'cR', J[3], J[3] + g * .034 + V(0, .0 if n != 'h' else .01, 0), .010, .004, .006)
K.freeze(); ARR = b.arrays()
# feelers: little fans of gold
K.pal('fan', ['#8a5a20', '#f4bf3a', '#ffe9a0'], rib='#fff2c0', glow=(.0, .12), rough=.8); K.pal('stalk', ['#1c3a8c', '#2a8fa8'], rough=.8); K.pair('va', 'head', h(.150, .120, .150)); r0 = h(.150, .110, .150); r1 = r0 + V(.085, .070, .060)
K.hard2([r0 - V(.01, .01, .01), lerp(r0, r1, .5) + V(.012, .02, 0), r1], [.0085, .0070, .0065], 'stalk', 'vaR', n=12, seg=8)
for i in range(4): a = D2R(-14 + 17 * i); K.leaf(r1, unit(V(np.cos(a) * .8 + .2, np.sin(a) * .8 + .35, .30)), V(-.3, .1, 1), .085 - .004 * abs(i - 1.5), .0135, 'fan', 'vaR', 'petal', .10, 0, .2, thick=.004, m=8)
# velvet fringe under the shield and on the forelegs
K.pal('fringe', ['#152a66', '#1f5a9a', '#2fa8a8'], glow=(0, .04), rough=.85)
for i in range(34):
    a = D2R(lerp(0, 62, (i + .5) / 34)); o = fr_(0, -.02, -.02); d = V(np.sin(a), 0, 0) - AX * np.cos(a); p, n = K.hit(o - NN * .045, unit(d), .5); K.leaf(p - n * .006, unit(d - NN * .8), n, .050, .0062, 'fringe', 'chest', 'leaf', .1, 0, .2, thick=.0025, m=6)
for q in np.linspace(.12, .96, 16): p = lerp(LEG['f'][0], LEG['f'][1], q); p, n = K.hit(p, V(0, -1, .25), .2); K.leaf(p - n * .005, unit(V(.1, -1, .15)), V(0, 0, 1), .042, .0055, 'fringe', 'faR', 'leaf', .1, 0, .2, thick=.0025, m=6)
# ============================================================ sheets
C = Cloth(K); GOLD, TQ = X_('#f4bf3a'), X_('#38c9b8'); DAY = ['#fff0b0', '#ffd070', '#ffa050', '#f87a68', '#e87aa0', '#8ac0d8', '#30b8c0', '#2470c0']
def velvet(t, x, s_=1.): return nz(t, x, 60 * s_, 90 * s_, 31, 4) - .5, nz(t, x, 5, 4, 32) - .5
def p_case(t, x):  # t: from the hinge to the tip, x: from the seam (0) to the outer edge (1)
    v1, v2 = velvet(t, x); cc = R3(['#3c6ae0', '#2a52c4', '#2348a8', '#1c3a92', '#152a66'], .15 + .55 * x + .30 * t + .5 * v2); cc = cc * (1 + .55 * v1)[..., None]; e_ = np.minimum(np.minimum(x, 1 - x) * 1.0, np.minimum(t * 1.4, (1 - t) * 1.4)); ln = np.zeros(t.shape)
    for q in (.24, .44, .64, .82): ln = np.maximum(ln, smooth(.0085, .004, np.abs(x - q - .05 * np.sin(PI * t))) * smooth(.10, .16, t) * smooth(.90 - .10 * q, .84 - .10 * q, t))
    r = np.hypot((x - .44) * 1.0, (t - .30) * 1.35); su = np.maximum(smooth(.050, .044, r), smooth(.0095, .005, np.abs(r - .085))); an = np.arctan2(t - .30, x - .44); su = np.maximum(su, smooth(.10, .105, r) * smooth(.175, .165, r) * smooth(.80, .90, np.cos(an * 16))); ln = np.where(r < .195, 0, ln); g = np.clip(np.maximum(ln, su), 0, 1); hem = smooth(.050, .034, e_); gh = smooth(.012, .006, np.abs(e_ - .058)); cc = mix(cc, TQ * (1 + .5 * v1)[..., None], hem); cc = mix(cc, GOLD * (1 + .5 * v1)[..., None], np.maximum(g, gh)); return cc, 1, cc * (.05 + .16 * np.maximum(g, gh) + .08 * hem)[..., None]
def p_inner(t, x): n1 = nz(t, x, 4, 3, 41); q = np.clip(t * .75 + .35 * np.abs(x - .4) + .25 * (n1 - .5), 0, 1); cc = R3(DAY[:7], q * 1.05); ra = .5 + .5 * np.sin(x * 46 + 3 * n1); cc = mix(cc, X_('#fff6d0'), .28 * ra * smooth(.8, .2, t)); return cc * .9, 1, cc * (.34 * smooth(1.25, .1, q))[..., None]
C.atlas('case', 1024, 512, dict(outer=(0, 0, .5, 1, p_case), inner=(.5, 0, 1, 1, p_inner)), blend=False, double=False, rough=.82)
U, Vv = np.meshgrid(np.linspace(0, 1, 25), np.linspace(0, 1, 17), indexing='ij'); LE, RE = .560, .235; HG = fr_(.115, .085, .115); K.pair('wa', 'spine', HG)
def shell(u, v, r_): w = np.sin(PI * np.clip(u, 0, 1) ** .78 * .985 + .012) ** .62; ph = D2R(lerp(1, 104, v)); return fr_(0, 0, 0)[None, None] + AX * (.100 + LE * u)[..., None] + (V(1, 0, 0) * np.sin(ph)[..., None] * 1.06 + NN * np.cos(ph)[..., None] * .92) * (r_ * w)[..., None] - NN * .03
OPEN = rod(NN, D2R(-56)) @ rod(AX, D2R(-58)); OPEN = rod(V(1, 0, 0), D2R(40)) @ OPEN; op = lambda P: HG + (P - HG) @ OPEN.T
SO, SI = op(shell(U, Vv, RE)), op(shell(U, Vv, RE - .020)); cr = np.cross(SO[12, 9] - SO[12, 8], SO[13, 8] - SO[12, 8]); outw = SO[12, 8] - SI[12, 8]; fl_ = (np.cross(SO[12, 9] - SO[12, 8], SO[13, 8] - SO[12, 8]) @ outw) < 0
C.sheet('outer', SO, U, Vv, 'waR', mirror=True, flip=fl_); C.sheet('inner', SI, U, Vv, 'waR', mirror=True, flip=not fl_)
loop = lambda S_: np.concatenate([S_[0], S_[1:, -1], S_[-1, -2::-1], S_[-2::-1, 0]]); a_, b_ = loop(SO), loop(SI); n_ = len(a_)
for fl in (False, True): C.sheet('outer', np.stack([a_, b_], 1), np.linspace(.2, .8, n_)[:, None], np.array([[.012, .03]]), 'waR', mirror=True, flip=fl)
# ---- the dawn between the doors: soft beams that stand up out of the drop of light
def p_beam(t, x): a = np.abs(2 * x - 1); n1 = nz(t, x, 1.5, 7, 51); cc = R3(['#fffbe2', '#ffe9a0', '#ffc27a', '#ffa890', '#a8dce0'], t * 1.1); al = smooth(1., .1, a) * (.34 + .58 * smooth(.42, .70, n1)) * smooth(0, .10, t) * smooth(1., .25, t); return cc, np.clip(al, 0, 1), cc * .42
def p_strip(t, x):  # a strip of real day: blue above, warm below, small clouds
    a = np.abs(2 * x - 1); n1, n2 = nz(t, x, 18, 1.6, 61), nz(t, x, 7, 3, 62); cc = R3(['#3a4a9a', '#6a5aa8', '#e8789a', '#ff9a68', '#ffc068', '#8fd0d0', '#48b8d0', '#ffd880'], t + .10 * (n2 - .5)); cl = smooth(.52, .66, n1) * smooth(1., .5, a); cc = mix(cc, X_('#fffaf0'), .8 * cl); hm_ = gauss(a, .93, .035); cc = mix(cc, X_('#ffe08a'), .9 * hm_); al = (.62 + .25 * cl) * smooth(1., .96, a); al = np.maximum(al, .95 * hm_) * smooth(.0, .30, t) * smooth(1., .93, t); return cc, np.clip(al, 0, 1), cc * (.16 + .20 * hm_)[..., None]
def p_cor(t, x): u, v = 2 * x - 1, 2 * t - 1; r = np.hypot(u, v); a = np.arctan2(v, u); n1 = noise3(np.c_[np.cos(a).ravel() * 3, np.sin(a).ravel() * 3, r.ravel() * 1.2], 1., 4).reshape(r.shape); L = .50 + .36 * smooth(.35, .70, n1); al = np.clip(.95 * np.exp(-((r - .36) / .13) ** 2) * (r > .36) + .95 * (r <= .36), 0, 1) * .75 * smooth(L, L * .72, r) + .30 * np.exp(-(r / .55) ** 2) * smooth(1., .8, r); cc = R3(['#fffbe0', '#fff0b0', '#ffd060', '#ff9a50', '#ff7a6a'], (r - .25) / .65); return cc, np.clip(al, 0, 1), cc * .45
C.atlas('day', 1024, 1024, dict(strip=(0, 0, .3, 1, p_strip), beam=(.3, 0, .6, .5, p_beam), corona=(.6, 0, 1., .4, p_cor)))
o = fr_(0, .02, .24)
for i, (a, L, w) in enumerate(((-52, .50, .12), (-22, .62, .14), (22, .62, .14), (52, .50, .12), (0, .66, .12), (-36, .44, .10), (36, .44, .10))):
    d = unit(NN * np.cos(D2R(a)) + V(np.sin(D2R(a)), 0, 0) + AX * (.55 if i < 4 else 1.2)); pts = [o + d * L * q + AX * (i % 2) * .05 for q in np.linspace(.12, 1, 6)]; P, t, x = ribbon(pts, np.array([.5, .8, 1., 1.15, 1.3]) * w, AX * -1 + NN * .3, m=16, nx=5); C.sheet('beam', P, t, x, 'spine')
# ---- the strip of day that carries the sun
B('veilday0', 'root', V(-.50, .10, -.42)); B('veilday1', 'veilday0', V(.10, .34, -.88)); B('veilday2', 'veilday1', V(.38, .80, -.95)); B('orbsun', 'spine', SUN)
SP = [V(-.86, .10, .02), V(-.62, .085, -.30), V(-.30, .14, -.62), V(.06, .30, -.86), V(.32, .56, -.96), V(.38, .86, -.94), V(.24, 1.10, -.84), V(.04, 1.20, -.74)]; SV = catmull(SP, 80); P, t, x = ribbon(SV, np.array([.05, .12, .16, .17, .165, .15, .13, .10]), lerp(V(.2, .85, .5), V(.45, .25, .85), np.linspace(0, 1, 80)[:, None]), m=80, nx=11, cup=.16, ruf=.05, waves=3)
sw = lambda t: list(zip(['veilday0', 'veilday1', 'veilday2', 'orbsun'], hats(['veilday0', 'veilday1', 'veilday2', 'orbsun'], [0, .42, .70, .96], .12, t.ravel()).T.reshape(4, *t.shape))); C.sheet('strip', P, t, x, sw(t))
# ---- the small sun and its ring
K.pal('sun', ['#ff9a30', '#ffb03c', '#ffc85a', '#ffe08a', '#ffb850'], veins='#fff0b8', glow=(.42, .55), rough=.9); K.ball(SUN, RS, 'sun', 'orbsun', mirror=False); CAM = unit(V(np.sin(D2R(30)), .05, np.cos(D2R(30))))
P, t, x = disc(SUN - CAM * .02, CAM, RS * 2.55, seg=40, k=5); C.sheet('corona', P, t, x, 'orbsun')
K.pal('ring', ['#e8a030', '#ffd970', '#e8a030', '#ffe9a0', '#e8a030'], glow=(.18, .18), rough=.75); K.ringof(SUN, RS * 1.42, .0085, 'ring', 'orbsun', axis=(.32, .90, .28), n=60)
# ============================================================ pose and paint
K.pose = dict(head=[-.10, .22, .05], waL=[0, .05, .06], vaL=[0, 0, .15]); K.lift = 0.
edge = edge_of_eye(K, _d, ECW, ERW)
def _skin(P, N):
    n = len(P); q = K.hp(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; em = np.zeros((n, 3)); w1, w2 = noise3(P, 5., 3) - .5, noise3(P, 16., 3) - .5; L_ = (P - TH) @ RT; ax_, nn_ = L_[:, 2], L_[:, 1]; hd = smooth(.30, .36, P[:, 2]) * smooth(.62, .52, P[:, 1]) * (A[:, 0] < .20) * (P[:, 1] > .17)
    c = ramp(['#152a66', '#1c3a92', '#2348a8', '#3460d4', '#5a86f0'], np.clip(.45 + .42 * N[:, 1] + .30 * w1, 0, 1)); fl = lambda p, n_: unit3(np.c_[p[:, 0] * .3, np.full(len(p), -.9), np.full(len(p), .25)]); h1, r1, s1 = fur(K, P, N, lambda p: np.full(len(p), .0135), fl, None, .045, 5, 2.4); c = c * (1 + .26 * (r1 - .5))[:, None] * (1 - .34 * s1)[:, None]; hm = h1; ro = np.full(n, .85)
    # legs turn turquoise towards the feet, gold at the claws
    lg = np.full(n, 9.); tt = np.zeros(n)
    for k in 'fmh':
        for i in range(3): t_, d_ = seg_d(A, LEG[k][i], LEG[k][i + 1]); m = d_ < lg; lg = np.where(m, d_, lg); tt = np.where(m, (i + t_) / 3, tt)
    on = smooth(.075, .055, lg) * smooth(.16, .30, tt) * (1 - hd); c = mix(c, ramp(['#2348a8', '#2348a8', '#1f58a8', '#38c9b8', '#f4bf3a'], tt), on * .85)
    # breast shield: a rim of turquoise, a gold line, a rising sun
    ch = smooth(.135, .115, ax_) * (nn_ > -.06) * (1 - hd) * (lg > .05); rr = np.hypot(A[:, 0] / .245, (ax_ + .02) / .160); c = mix(c, TQ * (1 + .3 * (r1 - .5))[:, None], ch * smooth(.90, .94, rr) * smooth(1.03, .99, rr) * smooth(-.05, -.02, nn_)); g = ch * gauss(rr, .86, .020); r = np.hypot(A[:, 0], (ax_ - .075) * 1.0); an = np.arctan2(ax_ - .075, A[:, 0]); up = (ax_ < .075); g = np.maximum(g, ch * np.maximum(smooth(.040, .036, r), np.maximum(gauss(r, .058, .0042), smooth(.070, .074, r) * smooth(.125, .115, r) * smooth(.72, .86, np.cos(an * 14)))) * up); c = mix(c, GOLD * (1 + .3 * (r1 - .5))[:, None], np.clip(g, 0, 1)); em += GOLD * (.10 * np.clip(g, 0, 1))[:, None]
    # the abdomen is not there: only dawn
    dw = smooth(.150, .185, ax_) * (lg > .040) * smooth(.235, .20, A[:, 0]); s_ = np.clip((ax_ - .16) / .40 + .16 * w1 - .25 * np.clip(nn_ / .12, -1, 1) * .4, 0, 1); dc = ramp(DAY, .17 + .80 * s_); cl = smooth(.54, .66, noise3(P * V(2.2, 9, 9), 1.6, 4)); dc = mix(dc, X_('#fff8e0'), .55 * cl); c = mix(c, dc, dw); em = em * (1 - dw)[:, None] + dc * (dw * .34)[:, None]; hm = hm * (1 - .92 * dw)
    # face
    er = np.linalg.norm(Q - EC, axis=1) / ER; c = mix(c, ramp(['#4a78ea', '#2f58c8', '#2348a8'], (er - 1) / 1.4), .6 * hd * smooth(2.4, 1.1, er)); g = hd * gauss(er, 1.62, .045) * smooth(-.35, .1, (Q[:, 1] - EC[1]) / ER); c = mix(c, GOLD, .85 * g); sq = (Q - SC) @ SR; sr = np.hypot(sq[:, 0] / SA[0], sq[:, 2] / SA[2]); f_ = hd * smooth(-.10, .0, sq[:, 2]) * smooth(1.35, 1.6, er); c = mix(c, TQ * (1 + .3 * (r1 - .5))[:, None], .9 * f_ * smooth(1.10, 1.17, sr)); md = hd * smooth(.022, .012, Q[:, 0] * (1 + 2 * np.clip(q[:, 2], 0, 1))) * smooth(-.10, .0, q[:, 2]) * smooth(.27, .23, q[:, 2]) * (N[:, 1] > 0); c = mix(c, GOLD, .8 * md); d, u = edge(A); w_ = lerp(.0045, .0095, smooth(-.5, 0, u)) * H; ll = smooth(1.15, .75, d / w_) * lerp(.55, .95, smooth(-.5, 0, u)); c = mix(c, X_('#0e1640'), ll); hm = hm * (1 - ll)
    c = c * (1 + .12 * w2 * (1 - dw))[:, None]; return c, hm, ro, em
K._skin = _skin
iris_paint(['#eafff4', '#9ff0dc', '#38c9b8', '#1f86a8', '#1f3f92', '#141a50'], pupil=.46, edge=.055, light=(-.30, .22), glint=.45, flecks=18, glow=.24); seated(K, ECW, ERW)
from wonder import wonder
wonder(K, power=tuple(SUN), reach=.45, colors=['#152a66', '#ffc27a', '#fffbe2'])
K.save(res=.0056, tris=54000, head_tex=1.7)
