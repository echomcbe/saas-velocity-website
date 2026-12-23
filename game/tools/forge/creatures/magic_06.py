"""MAGIC 6. KHEPRALIS, the One Who Pushes the Morning (Khepri + lapis). Size 0.9 m.
ONE IDEA: a scarab that stands on its front legs and pushes the sun up with its hind feet, backwards; its lapis wing cases stand open like two doors, and there is no insect inside, only the dawn.
BODY: polished lapis with depth, green and violet at its edges, grooves and fine punctures, gold laid into the grooves; between the open cases first light, turquoise above, peach, then white-gold where the day begins.
CANNOT BE: the small sun climbs on a strip of daylight that it leaves behind it in the air.
SCARAB: broad toothed forelegs, shovel of a head with a lobed rim, feelers like little fans, six legs. FACE: a flat toothed shovel, small domed jewel eyes at its sides, two feelers; it has a job and takes it seriously.
Its ring: a small sun in a hoop of lapis. Colour: 60 lapis, 20 dawn, 10 gold, 10 turquoise; only sun, dawn and strip glow.
Power: the small sun at its hind feet, daylight runs from it down the strip and into the open cases, White Noon (and Push The Sun)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from magickit2 import *
GLOW = '#ffc85a'
K = Beast('magic_06'); b = K.b; B = b.bone; K.alive = .05; K.shade = (.40, .46, .86); X_ = hexc; UP = V(0, 1, 0)
K.H = H = .56; K.hc = HC = V(0, .372, .485); K.S, K.L = .5, .5; h = K.h; e, c = K._e, K._c
TH, AX = V(0, .500, .180), unit(V(0, .66, -.75)); NN = unit(np.cross(AX, V(1, 0, 0))); NN = NN if NN[1] > 0 else -NN; AB = TH + AX * .13; SUN, RS = V(0, 1.250, -.560), .185
for n, p, a in (('root', None, V(0, 0, 0)), ('hips', 'root', TH), ('chest', 'hips', TH + V(0, -.02, .03)), ('neck', 'chest', V(0, .40, .30)), ('head', 'neck', V(0, .36, .35)), ('jaw', 'head', V(0, .28, .46)), ('spine', 'hips', AB)): B(n, p, a)
K.nk = [V(0, .42, .28), HC]; K.nb = K.nk[0]; K.tail = [AB, AB + AX * .4]
# ============================================================ body: breast shield like a cushion, abdomen a drop of dawn
RT = np.stack([V(1, 0, 0), NN, AX], 1); fr_ = lambda x, n, a: TH + V(x, 0, 0) + NN * n + AX * a
b.ell('chest', fr_(0, -.02, -.02), (.250, .150, .165), .05, RT); b.ell('chest', fr_(0, .055, -.02), (.185, .110, .135), .07, RT); b.ell('chest', fr_(.150, -.035, -.045), (.105, .085, .110), .05, RT)
b.ell('spine', fr_(0, -.030, .300), (.178, .122, .235), .03, RT)
# head: a small round skull; the flat toothed shovel in front of it is a plate of its own (below)
SR = rot(30, 0, 0); SC = V(0, -.030, .100)
e('head', (0, .035, -.05), (.215, .130, .200), .05); e('head', (0, -.015, .10), (.200, .070, .170), .05, SR); e('head', (.165, .020, .010), (.060, .060, .080), .03); e('head', (0, .110, .06), (.030, .045, .060), .04); e('jaw', (0, -.100, .08), (.120, .045, .120), .05)
ER = .094; EL = unit(V(.66, .34, .67)); EC = V(.170, .082, .085); e('head', tuple(EC), (ER,) * 3, .010)
EYES['jewel'] = [(np.cos(a) * 1., np.sin(a) * 1.) for a in np.linspace(PI, -PI, 13)[:-1]]
K.look('jewel', at=tuple(EC + EL * ER), look=tuple(EL), size=.083, top='#1a1040', low='#2a5a7a', tilt=0, lid=0, iris=(0, 0, 1.02), pupil='#140a30', lash='#0c1236')
_d = K.dec[-1]; _D = b.arrays(); ECW, ERW = h(*EC), ER * H; SH = _d['shape']
eyefold(K, _d, _D, SH[:7] * 1.12, 0, .013, -.004, H, k=.010, ends=.5); eyefold(K, _d, _D, np.vstack([SH[6:], SH[:1]]) * 1.12, 0, .010, -.004, H, k=.010, ends=.5)
# legs: front ones carry everything, middle ones hold the balance, hind ones hold the sun
LEG = dict(f=[fr_(.165, -.100, -.075), V(.385, .345, .200), V(.375, .125, .255), V(.370, .012, .320)], m=[fr_(.185, -.085, .050), V(.430, .465, -.075), V(.505, .185, -.185), V(.550, .012, -.230)], h=[fr_(.130, -.080, .240), V(.330, .860, -.240), V(.250, 1.060, -.440), SUN + unit(V(.62, -.20, .55)) * (RS + .012)])
SPINES = []; RL = dict(f=(.036, .024, .032, .009), m=(.032, .020, .016, .007), h=(.036, .022, .017, .008))
for n in 'fmh':
    J, r = LEG[n], RL[n]; K.pair(n + 'a', 'chest' if n != 'h' else 'spine', J[0]); K.pair(n + 'b', n + 'aR', J[1]); K.pair(n + 'c', n + 'bR', J[2]); m = lerp(J[0], J[1], .5); b.cap(n + 'aR', J[0], m, r[0] * .9, r[0] * 1.30, .022); b.cap(n + 'aR', m, J[1], r[0] * 1.30, r[1] * .85, .012); b.ell(n + 'aR', J[1], (r[1] * 1.06,) * 3, .006); d = unit(J[2] - J[1]); sd = unit(np.cross(d, V(0, 0, 1) if n != 'h' else V(0, 1, 0))); sd = sd if sd[0] > 0 else -sd
    b.slab(n + 'bR', J[1] + d * r[1] * .8, J[2], r[1] * .62, r[2], np.cross(d, sd), .42 if n == 'f' else .7, .005)
    if n == 'f':
        for q in (.42, .62, .82, 1.0): p = lerp(J[1], J[2], q); SPINES.append((p + sd * .006, unit(sd * .88 + d * .48), .040 + .030 * q))
    f = unit(J[3] - J[2]); LT = np.linalg.norm(J[3] - J[2])   # foot: four small beads and two claws
    for i in range(4): p = lerp(J[2], J[3], (i + .55) / 4); b.cap(n + 'cR', p - f * LT * .11, p + f * LT * .07, r[3] * .85, r[3] * 1.30, .003)
    for sg in (1, -1): g = unit(V(sg * .55, 0, .9) if n == 'f' else V(.8, 0, sg * .6) if n == 'm' else V(.4 * sg, .7, -.35)); b.cap(n + 'cR', J[3], J[3] + g * .030, r[3] * .7, .0022, .004)
K.freeze(); ARR = b.arrays()
# feelers: a stalk and four thin blades that fan out, dark gold
K.pal('fan', ['#4a2f10', '#9a6a1c', '#d8a23a', '#8a5c1a'], glow=(.0, .04), rough=.35); K.pal('stalk', ['#14235c', '#6a4a1a'], rough=.35); K.pal('spine', ['#14508a', '#1a7a80', '#c9922c'], rough=.3); [K.hard2([p, p + g * L_ * .5 + V(0, .002, 0), p + g * L_], [.0125, .0080, .0008], 'spine', 'fbR', n=5, seg=7) for p, g, L_ in SPINES]; K.pair('va', 'head', h(.095, .040, .190)); r0, r1 = h(.095, .030, .190), h(.235, .200, .400)
K.hard2([r0, lerp(r0, r1, .5) + V(.006, .016, 0), r1], [.0080, .0060, .0062], 'stalk', 'vaR', n=10, seg=7)
for i in range(4): a = D2R(-4 + 17 * i); K.leaf(r1 - V(.004, 0, 0), unit(V(np.cos(a), np.sin(a), .42)), V(-.35, .05, 1), .105 - .006 * abs(i - 1.5), .0072, 'fan', 'vaR', 'round', .14, 0, .25, thick=.004, m=8)
# two pairs of small feelers under the shovel, where a mouth would be
for x, z, L_, sp in ((.050, .215, .046, .25), (.095, .185, .038, .7)): p = h(x, -.150, z); K.hard2([p, p + V(sp * .4, -.55, .75) * L_ * .5, p + V(sp * .5, -1.15, .75) * L_ * .8, p + V(sp * .2, -1.45, .35) * L_], [.0042, .0034, .0038, .0014], 'fan', 'jaw', n=12, seg=7)
# ============================================================ sheets
C = Cloth(K); GOLD, TQ = X_('#d9a02c'), X_('#1fa08c'); DAY = ['#fff0b0', '#ffd070', '#ffa050', '#f87a68', '#e87aa0', '#8ac0d8', '#30b8c0', '#2470c0']
def pits(t, x, ft, fx, seed=1):   # fine punctures in a loose grid
    g = np.random.default_rng(seed); a, c_ = t * ft, x * fx; i, j = np.floor(a).astype(int), np.floor(c_).astype(int); r1_ = np.modf(np.abs(np.sin(i * 12.9 + j * 78.2 + seed) * 43758.5))[0]; r2_ = np.modf(np.abs(np.sin(i * 39.3 + j * 11.1 + seed) * 24634.6))[0]; return smooth(1., .3, np.hypot(a - i - .35 - .3 * r1_, c_ - j - .35 - .3 * r2_) / .27)
def lapis(t, x, edge_):   # depth: dark ground, brighter clouds under the polish, green and violet towards the edges, a few grains of gold
    n1, n2, n3 = nz(t, x, 4, 3, 31), nz(t, x, 15, 12, 32), nz(t, x, 90, 80, 33, 2); c = R3(['#070f3c', '#0f2270', '#1a3fa6', '#2c62d0'], .62 * smooth(.25, .75, n1) + .45 * (n2 - .3)); c = mix(c, X_('#5a2ab0'), .55 * smooth(.45, .05, edge_) * smooth(.35, .65, n1)); c = mix(c, X_('#0f8a78'), .60 * smooth(.30, .0, edge_) * smooth(.62, .40, n1)); return mix(c, X_('#e8b850'), .7 * smooth(.80, .86, n3))
def p_case(t, x):  # wing case. t: from the hinge to the tip, x: from the seam (0) to the outer edge (1)
    e_ = np.minimum(np.minimum(x, 1 - x), np.minimum(t * 1.4, (1 - t) * 1.4)); cc = lapis(t, x, e_ * 2.2); gr = np.zeros(t.shape); gd = np.zeros(t.shape); ins = smooth(.05, .09, e_)
    for i, q in enumerate(np.linspace(.13, .87, 8)):
        d = np.abs(x - q - .05 * np.sin(PI * t) * (1 - q)); k = smooth(.05, .12, t) * smooth(.97 - .10 * abs(q - .4), .90 - .10 * abs(q - .4), t); gr = np.maximum(gr, smooth(.0130, .0035, d) * k)
        if i % 2 == 1: gd = np.maximum(gd, smooth(.0062, .0040, d) * k)
    r = np.hypot((x - .46) * 1.0, (t - .30) * 1.35); an = np.arctan2((t - .30) * 1.35, x - .46); clear = smooth(.175, .19, r); gr, gd = gr * clear, gd * clear; su = np.maximum(smooth(.050, .046, r), smooth(.0070, .0045, np.abs(r - .078))); ray = smooth(.092, .096, r) * smooth(.165, .155, r) * smooth(.86, .93, np.cos(an * 16)); su = np.maximum(su, ray); sg = np.maximum(smooth(.057, .050, r), np.maximum(smooth(.012, .006, np.abs(r - .078)), smooth(.088, .094, r) * smooth(.170, .160, r) * smooth(.76, .90, np.cos(an * 16)))); hem = smooth(.0100, .0070, np.abs(e_ - .040)); hg = smooth(.018, .010, np.abs(e_ - .040)); gd = np.clip(np.maximum(np.maximum(gd, su), hem), 0, 1); gr = np.clip(np.maximum(np.maximum(gr, sg), hg), 0, 1); pt = pits(t, x, 62, 44) * (1 - gr) * ins
    cc = cc * (1 - .72 * gr - .42 * pt)[..., None]; g_ = R3(['#7a4c10', '#c98f24', '#f0c860'], .5 + .8 * (nz(t, x, 24, 18, 35) - .5)); cc = mix(cc, g_, gd); return cc, 1, cc * (.03 + .07 * gd)[..., None], -5. * gr + 2.4 * gd - 2.2 * pt + 1.2 * (nz(t, x, 9, 7, 36) - .5)
def p_inner(t, x): n1 = nz(t, x, 4, 3, 41); q = np.clip(t * .75 + .35 * np.abs(x - .4) + .25 * (n1 - .5), 0, 1); cc = R3(DAY[:7], q * 1.05); ra = .5 + .5 * np.sin(x * 46 + 3 * n1); cc = mix(cc, X_('#fff6d0'), .28 * ra * smooth(.8, .2, t)); return cc * .9, 1, cc * (.34 * smooth(1.25, .1, q))[..., None]
C.atlas('case', 1024, 512, dict(outer=(0, 0, .5, 1, p_case), inner=(.5, 0, 1, 1, p_inner)), blend=False, double=False, rough=.30, bump=.8)
U, Vv = np.meshgrid(np.linspace(0, 1, 25), np.linspace(0, 1, 17), indexing='ij'); LE, RE = .560, .235; HG = fr_(.115, .085, .115); K.pair('wa', 'spine', fr_(.055, -.020, .120))
def shell(u, v, r_): w = np.sin(PI * np.clip(u, 0, 1) ** .78 * .985 + .012) ** .62; ph = D2R(lerp(1, 104, v)); return fr_(0, 0, 0)[None, None] + AX * (.100 + LE * u)[..., None] + (V(1, 0, 0) * np.sin(ph)[..., None] * 1.06 + NN * np.cos(ph)[..., None] * .92) * (r_ * w)[..., None] - NN * .03
OPEN = rod(NN, D2R(-56)) @ rod(AX, D2R(-58)); OPEN = rod(V(1, 0, 0), D2R(40)) @ OPEN; op = lambda P: HG + (P - HG) @ OPEN.T
SO, SI = op(shell(U, Vv, RE)), op(shell(U, Vv, RE - .020)); cr = np.cross(SO[12, 9] - SO[12, 8], SO[13, 8] - SO[12, 8]); outw = SO[12, 8] - SI[12, 8]; fl_ = (np.cross(SO[12, 9] - SO[12, 8], SO[13, 8] - SO[12, 8]) @ outw) < 0
C.sheet('outer', SO, U, Vv, 'waR', mirror=True, flip=fl_); C.sheet('inner', SI, U, Vv, 'waR', mirror=True, flip=not fl_)
loop = lambda S_: np.concatenate([S_[0], S_[1:, -1], S_[-1, -2::-1], S_[-2::-1, 0]]); a_, b_ = loop(SO), loop(SI); n_ = len(a_)
for fl in (False, True): C.sheet('outer', np.stack([a_, b_], 1), np.linspace(.2, .8, n_)[:, None], np.array([[.012, .03]]), 'waR', mirror=True, flip=fl)
# ---- the shovel: one flat, sharp plate with six teeth and an edge of gold
def rim_(a): q = np.clip(1 - np.abs(a) / D2R(72), 0, 1); return 1 + .125 * smooth(0, .12, q) * (np.abs(np.modf(np.abs(a) / D2R(24))[0] * 2 - 1) ** 1.25 * -1 + 1) * 1. - .01
na, nr = 97, 7; aa, rr_ = np.linspace(-D2R(112), D2R(112), na), np.linspace(.10, 1, nr); AA, RR_ = np.meshgrid(aa, rr_); X_s, Z_s = np.sin(AA) * .285 * RR_ * lerp(1, rim_(AA), RR_ ** 3), np.cos(AA) * .285 * RR_ * lerp(1, rim_(AA), RR_ ** 3); dome = .050 * (1 - RR_ ** 2.2)
def plate(off): return HC + H * ((SC + V(0, .030, .010)) + np.stack([X_s, dome + off * (1 - RR_ ** 8) + .012 * RR_ ** 6, Z_s], -1) @ SR.T)
def p_plate(t, x):
    cc = lapis(t * .8, x * 2.4, (1 - t) * 2.); g = smooth(.952, .966, t); gv = smooth(.022, .010, np.abs(t - .945)); mid = np.abs(x - .5) * t; md = smooth(.0052, .0032, mid) * smooth(.30, .36, t) * smooth(.80, .74, t); mg = smooth(.012, .006, mid) * smooth(.28, .36, t) * smooth(.82, .74, t); pt = pits(t, x, 34, 110, 4) * smooth(.93, .88, t) * (1 - mg); cc = cc * (1 - .6 * np.maximum(gv, mg) - .45 * pt)[..., None]; g = np.maximum(g, md); cc = mix(cc, R3(['#7a4c10', '#d09a2c', '#f0c860'], .5 + .8 * (nz(t, x, 12, 40, 37) - .5)), g); return cc, 1, cc * (.03 + .06 * g)[..., None], -4. * np.maximum(gv, mg) + 2. * g - 2.4 * pt
C.pic('shovel', 1024, 384, p_plate, blend=False, double=False, rough=.30, bump=.45); P1, P2 = plate(0), plate(-.022); fl_ = np.cross(P1[3, 49] - P1[3, 48], P1[4, 48] - P1[3, 48])[1] < 0; tt_, xx_ = np.broadcast_to(rr_[:, None], (nr, na)), np.broadcast_to(np.linspace(0, 1, na)[None], (nr, na)); C.sheet('shovel', P1, tt_, xx_, 'head', flip=fl_); C.sheet('shovel', P2, tt_, xx_, 'head', flip=not fl_)
# ---- the dawn between the doors: soft beams that stand up out of the drop of light
def p_beam(t, x): a = np.abs(2 * x - 1); n1 = nz(t, x, 1.5, 7, 51); cc = R3(['#fffbe2', '#ffe9a0', '#ffc27a', '#ffa890', '#a8dce0'], t * 1.1); al = smooth(1., .0, a) ** 1.3 * (.22 + .22 * smooth(.35, .75, n1)) * smooth(0, .22, t) * smooth(1., .15, t); return cc, np.clip(al, 0, 1), cc * .42
def p_strip(t, x):  # a strip of real day: colours that flow, soft banks of cloud, nothing has an edge
    a = np.abs(2 * x - 1 + .10 * np.sin(t * 9)); n1, n2, n3 = nz(t, x, 9, 1.1, 61, 5), nz(t, x, 5, 2.2, 62), nz(t, x, 26, 4., 63, 4); cc = R3(['#6a4ab8', '#b060b8', '#f07898', '#ff9a70', '#ffc070', '#f8dca0', '#90d0d8', '#58b0e0', '#a8d8f0', '#ffe8b0'], t + .16 * (n2 - .5)); cl = smooth(.40, .74, n1 * .72 + n3 * .28) * smooth(1., .3, a); hi = smooth(.0, .35, n1 - nz(t + .012, x, 9, 1.1, 61, 5) + .15); cc = mix(cc, mix(X_('#ffc0a8'), X_('#fff8ec'), hi), .72 * cl); al = (.50 + .34 * cl + .20 * (n2 - .5)) * smooth(1., .42, a) * smooth(.0, .34, t) * smooth(1., .86, t); return cc, np.clip(al, 0, 1), cc * (.20 + .10 * cl)[..., None]
def p_cor(t, x): u, v = 2 * x - 1, 2 * t - 1; r = np.hypot(u, v); a = np.arctan2(v, u); n1 = noise3(np.c_[np.cos(a).ravel() * 1.6, np.sin(a).ravel() * 1.6, r.ravel() * 1.5], 1., 4).reshape(r.shape); q = np.clip((r - .40) / .60, 0, 1); al = np.where(r < .40, .55, .55 * np.exp(-q / (.16 + .20 * n1))) * smooth(1., .75, r); cc = R3(['#fff0b0', '#ffc850', '#ff8a40', '#f06a70'], q * 1.8); return cc, np.clip(al, 0, 1), cc * .40
def p_sun(t, x):   # slow bright currents
    a = x * TAU; p = np.stack([np.cos(a) * np.sin(t * PI), np.cos(t * PI), np.sin(a) * np.sin(t * PI)], -1).reshape(-1, 3); w1 = noise3(p, 1.7, 3) - .5; w2 = noise3(p + 5, 1.7, 3) - .5; q = p + np.c_[w1, w2, -w1] * 1.3; n1 = noise3(q * V(1, 1.9, 1), 2.6, 4).reshape(t.shape); n2 = noise3(q * V(1, 2.4, 1) + 9, 6.5, 3).reshape(t.shape); fil = np.exp(-(np.abs(n1 - .5) / .085) ** 1.6); k = np.clip(.5 + 1.7 * (n1 - .5) + .5 * (n2 - .5), 0, 1); cc = R3(['#d8501c', '#f5821f', '#ffae34', '#ffd25a'], k); cc = mix(cc, X_('#fff2b8'), .60 * fil); return cc, 1, cc * (.42 + .36 * fil)[..., None], 0 * t
C.atlas('day', 1024, 1024, dict(strip=(0, 0, .3, 1, p_strip), beam=(.3, 0, .6, .5, p_beam), corona=(.6, 0, 1., .4, p_cor))); C.pic('sun', 768, 384, p_sun, blend=False, double=False, rough=.9)
o = fr_(0, .02, .24)
for i, (a, L, w) in enumerate(((-48, .46, .12), (-18, .56, .14), (18, .56, .14), (48, .46, .12), (0, .60, .12))):
    d = unit(NN * np.cos(D2R(a)) + V(np.sin(D2R(a)), 0, 0) + AX * (.35 if i < 4 else .8)); pts = [o + d * L * q + AX * (i % 2) * .05 for q in np.linspace(.12, 1, 6)]; P, t, x = ribbon(pts, np.array([.8, 1.2, 1.7, 2.1, 2.5]) * w, AX * -1 + NN * .3, m=9, nx=3); C.sheet('beam', P, t, x, 'spine')
# ---- the strip of day that carries the sun
B('veilday0', 'root', V(-.50, .10, -.48)); B('veilday1', 'veilday0', V(-.22, .34, -1.00)); B('veilday2', 'veilday1', V(-.10, .80, -1.14)); B('orbsun', 'spine', SUN)
SP = [V(-.92, .20, .22), V(-.74, .10, -.12), V(-.50, .12, -.55), V(-.30, .27, -.92), V(-.16, .54, -1.14), V(-.10, .84, -1.14), V(-.05, 1.08, -.98), V(0, 1.22, -.76), V(0, 1.27, -.60)]; SV = catmull(SP, 80); P, t, x = ribbon(SV, np.array([.07, .14, .19, .21, .21, .20, .19, .17, .14]), lerp(V(.35, .85, .1), V(.86, .25, -.42), smooth(.05, .5, np.linspace(0, 1, 80))[:, None]), m=44, nx=7, cup=.16, ruf=.04, waves=2)
sw = lambda t: list(zip(['veilday0', 'veilday1', 'veilday2', 'orbsun'], hats(['veilday0', 'veilday1', 'veilday2', 'orbsun'], [0, .42, .70, .96], .12, t.ravel()).T.reshape(4, *t.shape))); C.sheet('strip', P, t, x, sw(t))
# ---- the small sun: no ring, slow currents, a soft corona that looks the same from all sides
tg, xg = np.meshgrid(np.linspace(0, 1, 17), np.linspace(0, 1, 29), indexing='ij'); G = SUN + RS * np.stack([np.cos(xg * TAU) * np.sin(tg * PI), np.cos(tg * PI), np.sin(xg * TAU) * np.sin(tg * PI)], -1); C.sheet('sun', G, tg, xg, 'orbsun', flip=(np.cross(G[8, 9] - G[8, 8], G[9, 8] - G[8, 8]) @ (G[8, 8] - SUN)) < 0)
for az in (125, 30): cam_ = unit(V(np.sin(D2R(az)), .10, np.cos(D2R(az)))); P, t, x = disc(SUN, cam_, RS * 2.45, seg=24, k=3); C.sheet('corona', P, t, x, 'orbsun')
# ============================================================ pose and paint
K.pose = dict(head=[-.06, .22, .05], waL=[0, .05, .06], vaL=[0, 0, .10]); K.lift = 0.
edge = edge_of_eye(K, _d, ECW, ERW)
def _skin(P, N):
    n = len(P); q = K.hp(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; em = np.zeros((n, 3)); w1, w2 = noise3(P, 5., 3) - .5, noise3(P, 16., 3) - .5; L_ = (P - TH) @ RT; ax_, nn_ = L_[:, 2], L_[:, 1]; hd = smooth(.30, .36, P[:, 2]) * smooth(.62, .52, P[:, 1]) * (A[:, 0] < .20) * (P[:, 1] > .17)
    n1, n2 = noise3(P, 9., 4), noise3(P, 32., 3); c = ramp(['#070f3c', '#0f2270', '#1a3fa6', '#2c62d0'], np.clip(.62 * smooth(.25, .75, n1) + .45 * (n2 - .3) + .12 * N[:, 1], 0, 1)); gz_ = np.clip(1 - np.abs(N[:, 1]), 0, 1); c = mix(c, X_('#5a2ab0'), .50 * smooth(.45, .95, gz_) * smooth(.42, .62, n1)); c = mix(c, X_('#0f8a78'), .55 * smooth(.55, 1., gz_) * smooth(.52, .38, n1)); c = mix(c, X_('#e8b850'), .7 * smooth(.84, .90, noise3(P, 260., 2)) * .8); pk = K_pits(P, .0105); c = c * (1 - .42 * pk)[:, None]; hm = -.0009 * pk + .0010 * (n2 - .5); ro = np.full(n, .27); r1 = np.full(n, .5)
    # legs turn turquoise towards the feet, gold at the claws
    lg = np.full(n, 9.); tt = np.zeros(n)
    for k in 'fmh':
        for i in range(3): t_, d_ = seg_d(A, LEG[k][i], LEG[k][i + 1]); m = d_ < lg; lg = np.where(m, d_, lg); tt = np.where(m, (i + t_) / 3, tt)
    on = smooth(.075, .055, lg) * smooth(.16, .30, tt) * (1 - hd); c = mix(c, ramp(['#1a3fa6', '#14307e', '#14508a', '#1a7a80', '#8a6420', '#c9922c'], tt), on * .85)
    # breast shield: a rim of turquoise, a gold line, a rising sun
    ch = smooth(.135, .115, ax_) * (nn_ > -.06) * (1 - hd) * (lg > .05); rr = np.hypot(A[:, 0] / .245, (ax_ + .02) / .160); c = mix(c, TQ * (1 + .3 * (r1 - .5))[:, None], ch * smooth(.90, .94, rr) * smooth(1.03, .99, rr) * smooth(-.05, -.02, nn_)); g = ch * smooth(.018, .012, np.abs(rr - .86)); gv = ch * smooth(.040, .022, np.abs(rr - .86)); hm = hm * (1 - g) - .0028 * gv + .0012 * g; c = c * (1 - .5 * gv * (1 - g))[:, None]; r = np.hypot(A[:, 0], (ax_ - .075) * 1.0); an = np.arctan2(ax_ - .075, A[:, 0]); up = (ax_ < .075); g = np.maximum(g, ch * np.maximum(smooth(.040, .036, r), np.maximum(gauss(r, .058, .0042), smooth(.070, .074, r) * smooth(.125, .115, r) * smooth(.72, .86, np.cos(an * 14)))) * up); c = mix(c, GOLD * (1 + .3 * (r1 - .5))[:, None], np.clip(g, 0, 1)); em += GOLD * (.10 * np.clip(g, 0, 1))[:, None]
    # the abdomen is not there: only dawn
    dw = smooth(.150, .185, ax_) * smooth(.022, .036, lg + .02 * (ax_ > .2)) * smooth(.235, .20, A[:, 0]); s_ = np.clip((ax_ - .16) / .40 + .16 * w1 - .25 * np.clip(nn_ / .12, -1, 1) * .4, 0, 1); dc = ramp(DAY, .17 + .80 * s_); cl = smooth(.42, .75, noise3(P * V(1.6, 5, 5), 1.6, 5)); dc = mix(dc, X_('#fff0d8'), .34 * cl); sm = np.abs(np.modf((ax_ - .015 * np.cos(A[:, 0] / .05)) / .062)[0] - .5) * .062; sj = smooth(.0075, .0015, sm) * dw; dc = dc * (1 - .50 * sj)[:, None] + X_('#c06a20') * (.30 * sj)[:, None]; hm = hm - .004 * sj * 8; ro = lerp(ro, .9, dw); c = mix(c, dc, dw); em = em * (1 - dw)[:, None] + dc * (dw * .34)[:, None]; hm = hm * (1 - .92 * dw)
    # face: polished like the rest, a line of gold down the brow, a dark seat for the eye
    er = np.linalg.norm(Q - EC, axis=1) / ER; md = hd * smooth(.0085, .0060, Q[:, 0]) * (N[:, 1] > -.2) * smooth(.02, .06, q[:, 1]); c = mix(c, GOLD, .9 * md); c = mix(c, GOLD * .8, .8 * hd * smooth(.05, .03, np.abs(er - 1.30))); c = c * (1 - .7 * hd * smooth(1.18, 1.05, er))[:, None]; hm = hm * smooth(1.05, 1.35, er)
    c = c * (1 + .12 * w2 * (1 - dw))[:, None]; return c, hm, ro, em
def K_pits(P, s_):   # one small dent in every cell
    i = np.floor(P / s_); h1_ = lambda k: np.modf(np.abs(np.sin(i @ V(127.1, 311.7, 74.7) + k) * 43758.5453))[0]; f = P / s_ - i; return smooth(1., .35, np.linalg.norm(f - np.c_[.35 + .3 * h1_(1.), .35 + .3 * h1_(2.), .35 + .3 * h1_(3.)], axis=1) / .30)
K._skin = _skin
def comb(u, v, g):   # honeycomb, finer at the rim; a warm sun in it
    s_ = .115; a = u / s_; c_ = v / (s_ * .866); j = np.round(c_); i = np.round(a - .5 * (j % 2)); best = np.full(u.shape, 9.); sec = np.full(u.shape, 9.)
    for dj in (-1, 0, 1):
        for di in (-1, 0, 1): jj = j + dj; ii = np.round(a - .5 * (jj % 2)) + di; d = np.hypot(a - (ii + .5 * (jj % 2)), (c_ - jj) * .866); sec = np.where(d < best, best, np.minimum(sec, d)); best = np.minimum(best, d)
    ln = smooth(.16, .03, sec - best); g = g * (1 + .30 * smooth(.45, .0, best))[..., None]; g = mix(g, X_('#050414'), .62 * ln); g = mix(g, X_('#ffb850'), .85 * np.exp(-((u + .25) ** 2 + (v - .34) ** 2) / .20 ** 2) * (1 - .5 * ln)); g = mix(g, X_('#c05a30'), .40 * np.exp(-((u + .05) ** 2 / .5 + (v - .15) ** 2 / .12)) * (1 - .6 * ln)); return mix(g, X_('#30b0a0'), .35 * np.exp(-((np.hypot(u, v) - .9) / .12) ** 2) * smooth(.2, -.6, v))
iris_paint(['#241058', '#2a1a70', '#1c3a80', '#16606e', '#0c1c3c'], pupil=.01, start=.0, edge=.03, light=(-.25, .34), glint=.5, glow=.16, extra=comb); seated(K, ECW, ERW)
from wonder import wonder
wonder(K, power=tuple(SUN), reach=.45, colors=['#152a66', '#ffc27a', '#fffbe2'])
K.save(res=.0056, tris=34000, head_tex=1.7)
