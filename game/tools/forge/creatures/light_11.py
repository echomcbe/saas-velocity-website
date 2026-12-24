"""LIGHT 11. MIRORYX, the Horns on the Horizon.  Size 3 m
ONE IDEA: an oryx in full gallop whose hindquarters are a mirage: behind the shoulder the coat tears into level bands, and between and behind them there is only shimmering air that still has the shape of haunch and hind legs and runs out in long flat waves, with a far oasis hanging in them upside down.
Power: the small sun hung between two endless horns of light; white fire runs up the horns into it, and its light lies on brow, crest and back; Between the Horns, then Once a Year, the Lake.
STORY: once a year the lake it runs on is real, and nobody has ever caught it on that day.
IMPOSSIBLE: you can see through the half of it that does the running.
MOTIF: the level band of shimmering air (coat edge, legs, waves). COLOUR: warm cream and sand, dark brown, sky blue with one apricot glow."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from lightkit2 import *
import hero as hero_
from eyes import alive
def soft_throat():      # throat and jaw angle turn with the head: the change from neck to head is spread there, so that the skin does not fold into slivers
    import forge as f_
    old = f_.skin
    def new(A, P, nb, side):
        W = np.array(old(A, P, nb, side)); c = V(0, 1.84, .86); m = np.linalg.norm(P - c, axis=1) < .36
        if m.sum() < 50: return W
        q = P[m]; g = unit3(grads(A, q)); d, i = cKDTree(q).query(q, 64, distance_upper_bound=.075); ok = np.isfinite(d); i = np.where(ok, i, 0); k = np.exp(-(np.where(ok, d, 9) / .040) ** 2) * ok * ((g[i] * g[:, None]).sum(-1) > .3); k = k / k.sum(1, keepdims=True); w0 = W[m]; w = w0.copy()
        for _ in range(12): w = (w[i] * k[..., None]).sum(1)
        a = smooth(.36, .24, np.linalg.norm(q - c, axis=1))[:, None] * smooth(.10, -.02, q[:, 1:2] - 1.90 + .25 * (q[:, 2:3] - .9)); W[m] = lerp(w0, w, a); return W
    for m_ in list(sys.modules.values()):
        if getattr(m_, 'skin', None) is old: m_.skin = new
def soft_scale():      # the face gets finer paint than the body; the change is spread down the throat instead of jumping there, which left white specks in the game
    import kit as k_
    n0, u0, got = k_.normals, k_.unwrap, {}
    def normals(v, f): got[len(v)] = v.copy(); return n0(v, f)
    def unwrap(vs, f, n, size):
        v = got.get(len(vs))
        if v is not None:
            r = np.linalg.norm(vs - HC, axis=1) / (np.linalg.norm(v - HC, axis=1) + 1e-9); k = float(np.percentile(r, 99.5))
            if k > 1.05: g = 1 + (k - 1) * smooth(-.30, .10, v[:, 2] - .66) * smooth(1.52, 1.86, v[:, 1] + .35 * (v[:, 2] - .9)); vs = HC + (v - HC) * g[:, None]; print('face paint', round(k, 2), 'spread over the throat')
        return u0(vs, f, n, size)
    k_.normals, k_.unwrap = normals, unwrap
field = whole_field(); soft_throat(); K = Lit('light_11'); G = Glow(K); G.rough = .42; b = K.b; B = b.bone; h = K.h; rg = np.random.default_rng(11)
# ================================================================ the solid half: head, crest, shoulders
H = K.H = 1.0; K.S, K.L = 1.2, .8; K.alive = .05; K.shade = (.90, .78, .74); HC = K.hc = V(0, 1.99, .98); K.lift = .16
NK = [V(0, 1.46, .26), V(0, 1.68, .50), V(0, 1.87, .74)]; K.nk = NK; K.nb = NK[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.10, -.70]); B('spine', 'hips', [0, 1.18, -.30]); B('chest', 'spine', [0, 1.22, .12]); B('neck', 'chest', NK[0]); B('neck2', 'neck', NK[1]); B('head', 'neck2', h(0, -.04, -.13)); B('jaw', 'head', h(0, -.09, .04))
b.ell('chest', [0, 1.175, .15], [.215, .345, .345], .10, rot(-18)); b.ell('chest', [0, 1.42, .08], [.105, .150, .280], .10, rot(-10)); IS = len(b.p); b.cap('spine', [0, 1.212, .00], [0, 1.236, -.52], .254, .240, .12); IH = len(b.p); b.ell('hips', [0, 1.235, -.76], [.200, .262, .300], .10, rot(10))
b.ell('chest', [.080, 1.140, .425], [.090, .175, .110], .035, rot(-22, 14)); b.ell('chest', [.132, 1.290, .215], [.076, .262, .125], .040, rot(22, 0, 6)); b.ell('chest', [.152, 1.075, .150], [.074, .175, .130], .040, rot(-24))      # breast, shoulder blade, the long muscle above the elbow
b.chain(['chest', 'neck', 'neck2', 'neck2'], [V(0, 1.33, .20), NK[0] + V(0, -.02, .03), NK[1] + V(0, -.012, .012), NK[2], h(0, -.02, -.05)], (.235, .200, .166, .138, .126), .09); b.ell('neck', [0, 1.52, .33], [.115, .310, .230], .09, rot(38)); b.cap('neck', [0, 1.28, .46], [0, 1.62, .64], .118, .092, .08); b.chain(['neck', 'neck', 'neck2'], [V(.115, 1.30, .44), V(.112, 1.50, .55), V(.098, 1.72, .70), h(.074, -.090, .000)], (.070, .058, .050, .042), .075)
FR = [V(.130, 1.14, .30), V(.150, .74, .38), V(.140, .36, .38), V(.140, .17, .44)]; K.fr = FR; p_ = 'chest'
for q, j in zip('abc', FR): K.pair('f' + q, p_, j); p_ = 'f' + q
al = lambda a, c: align(c - a)
b.ell('faR', lerp(FR[0], FR[1], .30), [.090, .235, .125], .06, al(FR[0], FR[1])); b.cap('faR', lerp(FR[0], FR[1], .4), FR[1], .078, .050, .05); b.ell('fbR', FR[1] + V(0, .004, .010), [.050, .066, .056], .03); b.cap('fbR', FR[1], FR[2], .044, .034, .03); b.ell('fbR', lerp(FR[1], FR[2], .45) + V(0, 0, -.016), [.026, .130, .028], .02); b.ell('fcR', FR[2], [.040, .050, .050], .02); b.cap('fcR', FR[2], FR[3], .034, .036, .02)
PAST = V(0, -.082, .034); b.cap('fcR', FR[3], FR[3] + PAST, .031, .026, .015)      # a slim slanting pastern; the cloven hoof under it is a part of its own
HOCK = [V(.120, 1.22, -.74), V(.150, .855, -.645), V(.145, .55, -.87), V(.145, .17, -.82)]; BK = HOCK; K.bk = BK; p_ = 'hips'
for q, j in zip(('ba', 'bb', 'bc'), BK): K.pair(q, p_, j); p_ = q
TORSO = len(b.p)      # up to here: head end, breast and trunk. The hind legs are made of air only
def hind(b):      # croup, broad thigh, clear hock, straight cannon: as strong as the shoulder in front
    b.ell('baR', lerp(BK[0], BK[1], .40) + V(-.012, .02, -.050), [.104, .310, .205], .09, al(BK[0], BK[1])); b.ell('hips', [.088, 1.13, -.925], [.085, .205, .115], .08, rot(-10)); b.cap('baR', lerp(BK[0], BK[1], .45), BK[1], .118, .078, .07); b.ell('baR', BK[1] + V(0, .01, .018), [.056, .072, .058], .04)
    b.cap('bbR', BK[1], BK[2], .076, .041, .05); b.ell('bbR', lerp(BK[1], BK[2], .28) + V(0, .015, -.022), [.054, .150, .080], .045, al(BK[1], BK[2])); b.ell('bcR', BK[2], [.038, .058, .048], .025); b.ell('bcR', BK[2] + V(0, .040, -.036), [.019, .050, .024], .022)
    b.cap('bcR', BK[2], BK[3], .037, .034, .02); b.ell('bcR', lerp(BK[2], BK[3], .5) + V(0, 0, -.014), [.027, .150, .030], .02); b.ell('bcR', BK[3], [.037, .042, .042], .02)
    b.cap('bcR', BK[3], BK[3] + PAST, .031, .026, .015)
K.claws = []
K.mouth = lambda *a, **k: None      # no lips: the mouth is one short drawn line
NZ = .22 + .44 * .90; K.long(.90, .60, .78, .82, .60, .74); K.nos = []; K.nz = .66; b.cap('head', h(0, .092, .085), h(0, -.026, NZ - .10), .092 * H, .036 * H, .05); b.cap('head', h(.066, .020, .110), h(.010, -.062, NZ - .09), .078 * H, .034 * H, .05)
for i_, q_ in enumerate(b.p):      # a slim lower jaw that stays behind the upper lip: no chin
    if q_[1] == 'jaw' and q_[0] == 1: b.p[i_] = (*q_[:3], q_[3] + .026 * H, q_[4] - .035 * H, q_[5] * .80, q_[6] * .60, q_[7] * .75, *q_[8:])
    elif q_[1] == 'jaw': b.p[i_] = (*q_[:6], q_[6] + .022 * H, q_[7] - .02 * H, q_[8], q_[9] * .72, *q_[10:])
SHAPE = [(-.98, -.06), (-.62, .24), (-.04, .37), (.52, .34), (.98, .08), (.74, -.28), (.22, -.44), (-.34, -.44), (-.82, -.34)]; EA, EL = (.106, .040, .165), (.86, .10, .50)
K.seat_eye(EA, EL, 1, .073, SHAPE); K.eyelid((0, 1, 2, 3, 4), .10, .0150, .0020, .016)
K.pair('ea', 'head', h(.135, .100, -.085))
E0, E1 = h(.112, .098, -.078), h(.392, .222, -.185); ea_ = unit(E1 - E0); EL_ = np.linalg.norm(E1 - E0); en = V(.05, .20, 1.); en = unit(en - ea_ * (en @ ea_)); ER = np.stack([np.cross(ea_, en), ea_, en], 1)      # the ear: a rolled foot that grows out of the skull and opens into a thick cup
b.cap('eaR', E0, E0 + ea_ * EL_ * .34, .052 * H, .040 * H, .035); b.ell('eaR', E0 + ea_ * EL_ * .60, [.066, .148, .036], .025, ER); b.cap('eaR', E0 + ea_ * EL_ * .80, E0 + ea_ * EL_ * 1.02, .026, .009, .02); b.ell('eaR', E0 + ea_ * EL_ * .60 + en * .026, [.046, .122, .030], .010, ER, -1)
LZ = [V(0, 1.10, -.62), V(0, 1.06, -1.05), V(0, 1.03, -1.50), V(0, 1.02, -1.95), V(0, 1.02, -2.40)]; p_ = 'hips'
for i, q in enumerate(LZ): p_ = B(f'tail{i}', p_, q)
K.nline = catmull([V(0, 1.36, .10), *NK, h(0, .02, -.08)], 80); K.bline = catmull([NK[0], V(0, 1.32, -.3), V(0, 1.28, -.8), V(0, 1.12, -1.04)], 60); K.freeze()
WHOLE = b.arrays().copy(); TP = [q for q in b.p[:TORSO] if q[-1] > 0]      # the animal before the air takes it
b.cap('spine', [0, 1.212, .00], [0, 1.225, -.30], .254, .242, .12); b.cap('spine', [0, 1.225, -.30], [0, 1.32, -.72], .222, .060, .06); b.p[IH] = b.p.pop(); b.p[IS] = b.p.pop()      # the solid trunk narrows to nothing inside the picture of the coat: no cut edge anywhere
# ================================================================ colour
SUN = h(0, .880, -.300); BLUE = ['#ffffff', '#dff4ff', '#a6dcff', '#6cc0fb', '#4ba6f3', '#4798ea']
def onface(p): o = h(0, .03 - .17 * p[2], p[2] - .02); q, _ = K.hit(o, h(*p) - o, .4); q = (q - HC) / H; return V(abs(q[0]), q[1], q[2])
ML = [cKDTree(catmull([onface(p) for p in q], 200)) for q in (((.062, .170, .020), (.092, .130, .085), (.110, .060, .160), (.112, -.010, .210), (.096, -.100, .245), (.066, -.260, .290)), ((0, .200, .040), (0, .170, .130), (0, .130, .220), (0, .080, .330), (0, .030, .440), (0, -.010, .530), (0, -.028, NZ - .045)), ((.106, -.030, .215), (.094, -.052, .285), (.072, -.050, .365), (.040, -.010, .450), (0, .010, .490)))]
CR = [K.hit(K.nline[j], (lambda T: (lambda u: u if u[1] > 0 else -u)(unit(np.cross(T, X_))))(unit(K.nline[min(79, j + 1)] - K.nline[max(0, j - 1)])), .5)[0] for j in range(14, 80, 2)]; CT = cKDTree(catmull(CR, 200)); BT = cKDTree(np.array([K.hit(V(0, 1.2, z), Y_, .6)[0] for z in np.linspace(.12, -.9, 40)]))
def strands(P, N, f, ln, n=7):
    """Short smooth hair: noise drawn out along the way the hair lies."""
    d = flow(P, N); d = unit3(d - N * (d * N).sum(1)[:, None]); return sum(noise3(P + d * (ln * q), f, 2) for q in np.linspace(-1, 1, n)) / n - .5
HR = dict(skin=1.)
def coat(A, N, q, P):
    n = len(A); w = noise3(P, 3., 3) - .5; hr = strands(P, N, 105., .030, 9); hr2 = strands(P, N, 58., .060, 9); HR['h'] = hr + .6 * hr2; x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; Q = np.c_[x, y, z]; hd = smooth(.46, .40, np.linalg.norm((q - V(0, -.03, .25)) * V(1.2, 1.2, .62), axis=1)); bdy = smooth(.30, .56, np.linalg.norm((q - V(0, -.03, .25)) * V(1.2, 1.2, .62), axis=1) + .25 * hr + .12 * w); e = np.zeros((n, 3))
    up = .5 + .5 * N[:, 1] + .10 * w + .16 * hr; c = ramp(['#e6d6bd', '#d9c3a2', '#c6a782', '#b18d68', '#99734f'], up); c = mix(ramp(['#cfb08c', '#e6d2b2', '#f1e3ca', '#f6ecd8'], up), c, bdy); c = mix(c, hexc('#f8ecd4'), smooth(1.12, .98, P[:, 1] + .03 * w) * bdy * (P[:, 2] < .45) * .85); c = c * (1 + .85 * hr + .45 * hr2)[:, None]
    # one connected dark drawing on the face: horn, eye, jaw and the blaze down to the nose
    ink = ramp(['#0b0809', '#171011', '#2a1b18'], .35 + 1.5 * hr); ed_ = .65 * hr + .25 * hr2; mk = np.zeros(n)
    for k, (tw, ww) in enumerate((([0, .2, .45, .75, .92, 1], [.030, .032, .050, .040, .024, .004]), ([0, .12, .35, .7, .93, 1], [.066, .050, .032, .046, .036, .012]), ([0, .3, .6, 1], [.040, .031, .030, .056]))): d, j = ML[k].query(Q); mk = np.maximum(mk, smooth(1.20, .86, d / np.interp(j / 199., tw, ww) + ed_))
    mk = np.clip(mk * hd, 0, 1); c = mix(c, ink, mk)
    c = mix(c, hexc('#3d3230'), smooth(1.25, .75, np.linalg.norm((Q - V(0, -.060, NZ + .018)) / V(.034, .026, .034), axis=1) + .4 * hr) * hd); u_, v_ = x - .021, y + .062; nl = np.hypot((u_ * .8 + v_ * .6) / .0125, (v_ * .8 - u_ * .6 + 18 * (u_ * .8 + v_ * .6) ** 2) / .0052); c = mix(c, hexc('#0a0709'), smooth(1.25, .8, nl) * (z > NZ - .03) * hd); s = np.abs(y + .112 + .12 * (NZ - z)); c = mix(c, hexc('#4a3638'), np.exp(-(s / .0030) ** 2) * smooth(NZ - .075, NZ - .05, z) * hd * .35)
    # ears: dark tip and rim, pink warmth inside; the mane stands on a dark line that runs on down the back
    r_ = (A - E0) @ ER; tt = r_[:, 1] / EL_; er = smooth(.10, .20, tt) * (np.abs(r_[:, 0]) < .1) * (np.abs(r_[:, 2]) < .09) * (tt < 1.2); inn_ = er * smooth(.2, .6, N @ ER[:, 2] * 1.) * smooth(.064, .040, np.abs(r_[:, 0])); c = mix(c, hexc('#d9a58c'), inn_ * .55); c = mix(c, ink, er * smooth(.80, .98, tt + .35 * hr))
    c = mix(c, ink, smooth(1.2, .8, CT.query(P)[0] / .040 + ed_) * (1 - er)); c = mix(c, ramp(['#4a2f22', '#7a5238'], .5 + hr), smooth(1.4, .6, BT.query(P)[0] / np.interp(P[:, 2], [-.9, .1], [.008, .024]) + 1.5 * ed_) * (P[:, 2] < .14) * .85 * HR['skin'])
    yl = 1.035 + .035 * np.sin((P[:, 2] - .1) * 4); c = mix(c, ink, smooth(1.25, .7, np.abs(P[:, 1] - yl) / np.interp(P[:, 2], [-.7, -.35, .0, .20, .30], [.010, .040, .032, .013, .002]) + 1.6 * ed_) * smooth(.30, .12, P[:, 2]) * smooth(.04, .09, x) * bdy * .88)      # the dark flank line: his own horizon
    fr = (A[:, 2] > .20) & (A[:, 0] > .04); leg = smooth(.86, .50, A[:, 1] + .5 * hr2) * np.maximum(fr, A[:, 2] < -.35); c = mix(c, ramp(['#3a241b', '#543524', '#7a5238'], .3 + (A[:, 1] - .3) * 1.4 + 1.2 * hr), leg * .97); c = mix(c, hexc('#17100f'), smooth(.215, .150, A[:, 1]) * (leg > .1))
    inn = smooth(-.006, -.030, field(WHOLE, P)) * smooth(.10, -.06, P[:, 2]) * (P[:, 1] > .8) * HR['skin']; ac = ramp(['#dcc29a', '#cdb795', '#8fb4d2'], -P[:, 2] * 2.); c = mix(c, ac, inn); e = mix(e, ac * .05, inn)
    # the mirage begins in him: a bright thread of horizon over the flank line, the pale desert sky in the shade of neck and breast, heat along the edge of the mask
    dy = P[:, 1] - yl; on_ = bdy * smooth(.05, .10, x) * smooth(.78, .86, P[:, 1]); hl = np.exp(-((dy - .036 - .003 * np.sin(P[:, 2] * 55 + 4 * w)) / .0050) ** 2) * smooth(.50, .26, P[:, 2]) * smooth(-1.0, -.6, P[:, 2]) * np.clip(.65 + 1.6 * w + .3 * np.sin(P[:, 2] * 23), .15, 1) * on_
    rf = smooth(-.030, -.055, dy) * smooth(-.19, -.07, dy) * smooth(.24, .02, P[:, 2]) * smooth(.35, .9, .5 + .5 * np.sin(P[:, 1] * 230 + 2.2 * np.sin(P[:, 2] * 13) + 5 * w)) * on_; c = mix(c, hexc('#9fd0f4'), rf * .50)
    nb = smooth(.12, .38, P[:, 2] + .30 * (P[:, 1] - 1.3)) * bdy * smooth(.98, 1.14, P[:, 1]) * (1 - er); bn = smooth(.40, .66, noise3(P * V(1.6, 13., 1.6) + 3.1, 1., 3) + .10 * hr); ny = N[:, 1] + .3 * hr; s1 = nb * smooth(.12, -.50, ny) * (.13 + .30 * bn); s2 = nb * smooth(-.65, -.15, ny) * smooth(.40, .0, ny) * (1 - bn) * .28; c = mix(c, hexc('#84c0f0'), s1); c = mix(c, hexc('#ffbf80'), s2); mg = 4 * mk * (1 - mk) * hd * smooth(.02, .05, x + .04 * (z < .5)); c = mix(c, hexc('#ffb45e'), mg * .42); c = mix(c, hexc('#fff0cc'), hl * .85)
    e += hexc('#ffd694') * (.50 * hl)[:, None] + hexc('#ffb45e') * (.30 * mg + .10 * s2)[:, None] + hexc('#84c0f0') * (.12 * s1 + .12 * rf)[:, None]; e += c * (.08 * (1 - mk) * (1 - leg) * (1 - inn))[:, None]; L = SUN - P; r = np.linalg.norm(L, axis=1); lt = np.clip((L / r[:, None] * N).sum(1) * .8 + .2, 0, 1) * np.exp(-(r / 1.0) ** 2) * (1 - .9 * mk); c = mix(c, hexc('#ffe4bc'), lt * .38); e += hexc('#ffb868') * (.17 * lt)[:, None]; return c, e
K.coatfn = coat
def paint(A, N, q, P): c, e = coat(A, N, q, P); return np.ones(len(A)), c, e.max(1) / np.maximum(c.max(1), .05)
K.coat('#ffffff', '#ffffff', '#ffffff', 'none', .046, .5, tone=0., flow=lambda P, N: flow(P, N), nose=None, mouthc='#6a5048', marks=[paint])
sk_ = K._skin
def skin_(P, N): c, hm, ro, em = sk_(P, N); return c, hm + .0050 * HR['h'], ro, em      # the short hair is also felt in the relief
K._skin = skin_; K.furpal('fur'); EDX = K.dec[0]; NOSE = h(0, -.050, .595)
def headed(P): q = (P - HC) / H; return smooth(.46, .34, np.linalg.norm((q - V(0, -.02, .24)) * V(1, 1, .72), axis=1))
def flow(P, N): f = headed(P)[:, None]; dn = unit3(P - NOSE) + V(0, -.12, -.1); nk = smooth(.10, .45, P[:, 2] + .4 * (P[:, 1] - 1.4))[:, None]; lg = (smooth(.95, .75, P[:, 1]) * (P[:, 2] > .1))[:, None]; bd = V(0, -.35, -1.) * (1 - nk) + V(0, -.8, -.75) * nk; bd = bd * (1 - lg) + V(0, -1., -.10) * lg; return dn * f + bd * (1 - f)
# ================================================================ crest, ears
def hairs(cs, N_, lay=4, short=.55):
    """A dense row of single hairs that stand side by side, each with its own length and colour. t: root to tip."""
    def f_(t, x):
        A_, C_ = np.zeros(t.shape), np.zeros((*t.shape, 3)); u = x * .5 + .5
        for k in range(lay):
            r_ = np.random.default_rng(40 + k); n = int(N_ * (1 + .23 * k)); le, ln, cc = r_.uniform(short, 1., n + 9), r_.uniform(-1.3, 1.3, n + 9), r_.uniform(0, 1, n + 9); c = u * n + .37 * k + .5 * np.sin(u * 23 + k) * t ** 2; i = np.clip(np.floor(c).astype(int), 0, n + 8); f = c - i - .5; q = t / le[i]; w = .50 * np.clip(1 - q, 0, 1) ** .55 + .12 * (q < .25); a = smooth(.08, -.08, np.abs(f + .22 * ln[i] * q) - w) * (q < 1); C_ = np.where(a[..., None] > .5, ramp2(cs, .75 * cc[i] * (.35 + .65 * t) + .25 * t - .25 * np.abs(f)), C_); A_ = np.maximum(A_, a)
        C_ = np.where(A_[..., None] > .5, C_, ramp2(cs, .3 + 0 * t)); return C_, A_, C_ * .05
    return f_
G.tex('mane', 2048, 384, hairs(['#0e0a0b', '#1f1514', '#38241d', '#5b3a2a'], 190), group='hair'); G.tex('down', 512, 256, hairs(['#e8cfae', '#f6e6cc', '#fdf6e8'], 46, 3, .4), group='hair')
def crest(t, x):
    """Foot, way up and way along of the mane at t (withers 0, poll 1), x metres beside the middle."""
    j = t * 78.99; a = int(j); T = unit(K.nline[min(79, a + 2)] - K.nline[max(0, a - 1)]); c = lerp(K.nline[a], K.nline[min(79, a + 1)], j - a); u = unit(np.cross(T, X_)); u = u if u[1] > 0 else -u; p, nn = K.hit(c + X_ * x, u, .5); return p, u, T
MW = lambda t: [('neck', smooth(.62, .42, t)), ('neck2', smooth(.42, .62, t) * smooth(.985, .90, t)), ('head', smooth(.90, .985, t))]
for k, x_ in enumerate(np.linspace(-.032, .032, 9)):      # a dense short brush: nine rows of hair, one behind the other
    tt_ = np.linspace(.17, .995, 26); P_, N_ = [], []
    for t in tt_: p, u, T = crest(t, x_); ln_ = np.interp(t, [.17, .30, .60, .92, 1], [.035, .095, .118, .110, .070]) * (1 - .30 * (x_ / .032) ** 2) * (1 + .10 * np.sin(k * 2.3 + t * 31)); d = unit(u - T * .28 + X_ * (x_ * 7)); P_.append([p - u * .012 + (d * s_ - T * .22 * s_ ** 2) * ln_ for s_ in (0, .4, .72, 1.)]); N_.append([unit(u * .8 + X_ * (np.sign(x_ + 1e-6) * (.35 + 12 * abs(x_))))] * 4)
    x2 = np.tile(np.linspace(-1, 1, 26)[None], (4, 1)); G.sheet('mane', np.swapaxes(np.array(P_), 0, 1), [(b_, np.tile(w_, (4, 1))) for b_, w_ in MW(tt_)], np.swapaxes(np.array(N_), 0, 1), x=x2 if k % 2 else -x2)
for i in range(34):      # and short rows across it, so that it is closed from the front as well
    t = .20 + .79 * i / 33; q_ = []
    for x_ in (-.034, 0, .034): p, u, T = crest(t, x_); ln_ = np.interp(t, [.17, .30, .60, .92, 1], [.035, .095, .118, .110, .070]) * (.72 if x_ else 1.); d = unit(u - T * .28 + X_ * (x_ * 7)); q_.append([p - u * .012 + (d * s_ - T * .22 * s_ ** 2) * ln_ for s_ in (0, .5, 1.)])
    x0 = rg.uniform(-.9, .8); G.sheet('mane', np.swapaxes(np.array(q_), 0, 1), [(b_, np.full((3, 3), float(w_))) for b_, w_ in MW(t)], np.tile(unit(u + T * .3), (3, 3, 1)), x=np.tile(np.linspace(x0, x0 + .11, 3)[None], (3, 1)))
for sd_ in (-1, 1):      # hair inside the ear, from both rims towards the middle
    for off, le_ in ((.050, .050), (.034, .044)):
        P_ = [[E0 + ea_ * EL_ * q + ER[:, 0] * sd_ * (off * np.sin(np.pi * np.clip((q - .14) / .92, 0, 1)) ** .6 - s_ * le_) + en * (.010 + .012 * np.sin(np.pi * s_ * .8)) + ea_ * .03 * s_ for q in np.linspace(.24, .84, 7)] for s_ in (0, .5, 1.)]; G.sheet('down', np.array(P_), 'eaR', en, mirror=True)
# ================================================================ two endless horns of light, and the sun they carry
B('orb0', 'head', SUN); K.pal('horn', ['#1d1312', '#38231b', '#74442a', '#c98544', '#ffcb78', '#ffe9b4', '#fff9e6', '#ffffff'], glow=(.0, 1.)); HNP = catmull([h(*p) for p in ((.050, .140, .000), (.072, .360, -.170), (.125, .750, -.500), (.190, 1.150, -.850), (.262, 1.560, -1.200))], 400); u = np.r_[np.linspace(0, .62, 130), np.linspace(.645, 1, 13)]; HP_ = HNP[np.round(u * 399).astype(int)]; rg_ = (.5 + .5 * np.cos(u * TAU * 33 + 1.2 * np.sin(u * 9))) ** .8 - .45
G.tube(HP_, (np.interp(u, [0, .1, .5, .85, 1], [.040, .036, .025, .013, .002]) * (1 + .26 * rg_ * smooth(.62, .04, u))) * H, 'horn', 'head', seg=9, mirror=True, t=np.clip(u * 1.42 + .035 * rg_ * smooth(.6, .1, u), 0, 1))      # long rings that sink softly into the light
def sheath(t, x): ax = np.abs(x); a = (.75 * np.exp(-(x / .16) ** 2) + .42 * np.exp(-ax / .30)) * smooth(1., .6, ax) * smooth(.14, .62, t) * smooth(1., .93, t) * (.92 + .08 * np.sin(t * 60)); return ramp2(['#fffdf0', '#ffe9b0', '#ffc46a', '#ff9e58'], ax * 1.1), a, ramp2(['#fff6d8', '#ffdc90', '#ffae4c', '#ff8a48'], ax * 1.1)
G.tex('sheath', 96, 1024, sheath)
for a_ in (0, 60, 120): G.band('sheath', HNP, np.interp(np.linspace(0, 1, 9), [0, .2, .7, 1], [.07, .12, .13, .07]), V(np.cos(D(a_)), 0, np.sin(D(a_))), 'head', n=5, m=24, mirror=True)
def corona(t, x):
    r = np.hypot(x, 2 * t - 1); an = np.arctan2(2 * t - 1, x); ry = .5 + .3 * np.sin(an * 9 + .6) + .2 * np.sin(an * 16 + 2.1); a = .42 * np.exp(-(r / .24) ** 2) + .26 * np.exp(-r / .22) + .34 * ry * np.exp(-np.clip(r - .20, 0, 9) / .26); cc_ = ramp2(['#ffdc80', '#ffcb62', '#ffa83c', '#ff7c30', '#ff6a48'], r * 1.5); return cc_ * .15, np.clip(a, 0, 1) * smooth(1., .75, r), cc_
G.tex('corona', 384, 384, corona); SR, SA = [.045, .066, .086, .104, .120, .136, .156, .182], [.45, .42, .38, .32, .24, .15, .09, .05]      # no solid ball: eight thin shells of light, soft from every side
def core(t, x): c = ramp2(['#fffbe6', '#fff3c0', '#ffe28a', '#ffc64e', '#ffa232'], t); return c * lerp(.85, .15, t)[..., None], np.interp(t, np.linspace(0, 1, 8), SA), c
G.tex('core', 16, 256, core); G.tex('ember', 16, 16, lambda t, x: (np.ones((*t.shape, 3)) * hexc('#ffb23c'), 0 * t + .30, np.ones((*t.shape, 3)) * hexc('#ffb23c')), group='air')
def shell(tx, r, t0): q, a = np.meshgrid(np.linspace(0, np.pi, 11), np.linspace(0, TAU, 19), indexing='ij'); N_ = np.stack([np.sin(q) * np.cos(a), np.cos(q), np.sin(q) * np.sin(a)], -1); G.sheet(tx, V(*SUN) + N_ * r, 'orb0', N_, 0 * q + t0, 0 * q)
for i, r in enumerate(SR): shell('core', r, i / 7)
shell('ember', .076, .5)      # the one the far model keeps
K.pal('hoof', ['#3a261d', '#1d1412', '#100c0d', '#2b201d'])
def hoof(J, bone):
    """Cloven, long and pointed: two claws, each a loft from the pastern down to a flat sole."""
    th = np.linspace(0, TAU, 17)[:-1]; ct, st = np.cos(th), np.sin(th); fr = np.clip(ct, 0, 1)
    for sg in (-1, 1):
        R = [V(sg * .021, 0, .034) + V(*J) + np.c_[w * st * (1 - .62 * fr ** 1.6) + sg * .007 * fr * lf / .09, np.full(16, y_), z_ + np.where(ct > 0, lf, lb) * ct] for y_, w, lf, lb, z_ in ((-.070, .012, .012, .016, -.004), (-.080, .0185, .024, .026, .0), (-.098, .0215, .046, .031, .006), (-.116, .0225, .070, .034, .012), (-.130, .0220, .092, .034, .016), (-.133, .0190, .086, .030, .016))]
        v = np.vstack(R + [R[-1].mean(0)[None], R[0].mean(0)[None]]); n = len(R); f = []
        for i in range(n - 1):
            for j in range(16): k = (j + 1) % 16; f += [[i * 16 + j, i * 16 + k, i * 16 + 16 + j], [i * 16 + k, i * 16 + 16 + k, i * 16 + 16 + j]]
        for j in range(16): k = (j + 1) % 16; f += [[(n - 1) * 16 + j, (n - 1) * 16 + k, n * 16], [k, j, n * 16 + 1]]
        f = np.array(f); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * (v[f].mean(1) - v.mean(0))).sum() > 0 else f[:, ::-1]; G._part(v, f, np.r_[np.repeat(np.linspace(0, 1, n), 16), 1, 0], np.zeros(len(v)), 'hoof', bone, True)
hoof(FR[3], 'fcR'); hoof(BK[3], 'bcR')
for d in (V(.45, .1, .88), V(1, .1, -.2)): G.disc('corona', SUN, d, .62, 'orb0', k=4, seg=28)
def star(t, x): g = rays(x, 2 * t - 1, .95); c = ramp2(['#ffc870', '#fff6d0'], g * 1.4); return c, g * smooth(1, .85, np.hypot(x, 2 * t - 1)), c
G.tex('star', 192, 192, star)
# ================================================================ the running half: haunch and hind legs as clear air, bent in level bands
import forge as forge_, kit as kit2_
GB = forge_.Body(); GB.bones, GB.names = b.bones, b.names; GB.p = list(TP); hind(GB); GA = GB.arrays()
gv, gf = forge_.polygonise(GA, [-.6, -.05, -1.6], [.6, 1.75, .50], .0125); gv, gf = kit2_.fs.simplify(gv.astype(np.float32), gf.astype(np.int32), target_count=15000, agg=3); gv = gv.astype(float); gf = gf[(gv[gf][:, :, 2] < .32).all(1)]; use, gf = np.unique(gf, return_inverse=True); gf = gf.reshape(-1, 3); gv = gv[use]; gn = grads(GA, gv); fn = np.cross(gv[gf[:, 1]] - gv[gf[:, 0]], gv[gf[:, 2]] - gv[gf[:, 0]]); gf = gf if (fn * gn[gf].mean(1)).sum() > 0 else gf[:, ::-1]
bn_ = [q[0] for q in b.bones]; bi_ = {q: i for i, q in enumerate(bn_)}; pr_ = lambda q, c: bi_[q[:-1] + c] if q[-1] in 'LR' and q[:-1] + 'R' in bi_ else bi_[q]; GW = forge_.skin(GA, gv, len(bn_), np.array([[pr_(q, 'L'), pr_(q, 'R')] for q in bn_]))
GY, GZ = (0., 1.62), (-1.70, .40); BD = lambda y, z: y * 30 + 1.5 * np.sin(z * 3.1 + 1.) + .8 * np.sin(z * 7.3 + y * 5); m_ = (gv[:, 0] > -.01) & (gn[:, 0] > .12); GT, GV0, GN0 = cKDTree(gv[m_][:, 1:]), gv[m_].copy(), gn[m_].copy()
def ghost(t, x):
    """Seen from the side: height and length. In front the whole coat; it thins out in level veils, and what stays of haunch and legs is a picture in warm air."""
    y = GY[1] + (GY[0] - GY[1]) * t; z = GZ[0] + (GZ[1] - GZ[0]) * (x + 1) / 2; sh = y.shape; d, i = GT.query(np.c_[y.ravel(), z.ravel()], 6); w = 1 / (d + .002) ** 2; w = (w / w.sum(1, keepdims=True))[..., None]; N = unit3((GN0[i] * w).sum(1)); P = np.c_[(GV0[i][..., 0] * w[..., 0]).sum(1), y.ravel(), z.ravel()]; P = P - N * field(GA, P)[:, None]; HR['skin'] = 0.; cc, ce = coat(P, N, (P - HC) / H, P); HR['skin'] = 1.; cc, ce = [gaussian_filter(k_.reshape(*sh, 3), (1.2, 1.2, 0)) for k_ in (cc, ce)]
    n1 = nz(t, x, 34., 1.6, 5, 3); n2 = nz(t, x, 80., 3.4, 9, 2); hm = smooth(-.46, -.62, z + .10 * (n1 - .5)) * smooth(.66, .86, y + .14 * (n2 - .5)) * smooth(1.26, 1.08, y); cc = mix(cc, hexc('#c39a68') * (.90 + .20 * n2)[..., None], hm * .92); a_ = BD(y, z); st = .5 + .5 * np.sin(a_ + 2.2 * (n1 - .5)); s_ = np.clip(.5 + .75 * (n1 - .5) * 2 + .30 * (n2 - .5) * 2, 0, 1); zl = -.46 - np.clip(y - .80, -.3, .8) * .78; cov = smooth(-.15, .13, z - zl + .46 * (s_ - .5))      # the torn line slants from the croup down to the knee
    lo_ = smooth(.96, .58, y); im = smooth(-.18, .66, st + .9 * (n1 - .5)); im = lerp(im, 1., np.maximum(lo_ * .8, smooth(.50, .36, y))); nx = np.abs(N[:, 0]).reshape(sh); rim = smooth(.62, .18, nx) * (1 - lo_ * .7)
    sk = ramp2(['#4f7fae', '#5e9fd6', '#86bfea', '#bfe0f4'], (y - .5) / .95 + .35 * (n2 - .5)); c = mix(sk, cc * (.80 + .22 * smooth(.2, .95, nx))[..., None], im); c = mix(c, hexc('#ffe3b0'), rim * .45)
    a = lerp(.62, .84, lo_) + .14 * im + .16 * rim; a = a * lerp(.86 + .28 * (s_ - .5), 1., lo_); a = np.clip(lerp(np.clip(a, 0, .95), .975, cov), 0, .975) * smooth(.27, -.20, z + .20 * (s_ - .5)) * np.maximum(smooth(.94, 1.04, y), smooth(.02, -.10, z)); c = mix(c, cc, cov) * lerp(1., 1.03, cov)[..., None]; return c, a, mix(c * .14, ce, cov)
G.tex('ghost', 1024, 1024, ghost, group='air')
gu = np.c_[(gv[:, 2] - GZ[0]) / (GZ[1] - GZ[0]), (gv[:, 1] - GY[1]) / (GY[0] - GY[1])]; gv = gv + gn * lerp(-.012, .004, smooth(-.12, -.23, gv[:, 2]))[:, None]; gv[:, 2] += (.012 * np.sin(BD(gv[:, 1], gv[:, 2])) + .004 * np.sin(gv[:, 1] * 71)) * smooth(-.55, -.95, gv[:, 2]) * smooth(.80, 1.05, gv[:, 1]); G.sh.append(('ghost', gv, gn, np.clip(gu, 0, 1), gf, [(n_, GW[:, i]) for i, n_ in enumerate(bn_) if GW[:, i].max() > .001]))
def wts(Z_, k):
    o = []
    for i, (n_, z0) in enumerate(k): a = np.ones_like(Z_) if i == 0 else smooth(k[i - 1][1], z0, Z_); c = np.zeros_like(Z_) if i == len(k) - 1 else smooth(z0, k[i + 1][1], Z_); o.append((n_, a * (1 - c)))
    return o
def veil(t, x):
    """One thin level breath of warm air: coat in front, sky behind, nothing at both ends."""
    n1 = nz(t, x, 5., 2.5, 21, 3); c = ramp2(['#f4dfb8', '#efd2a2', '#dfdccb', '#9ccff5', '#5fb0ee'], t * 1.05 + .35 * (n1 - .5)); a = np.exp(-(x / .48) ** 2) * smooth(1., .7, np.abs(x)) * smooth(0., .38, t) * smooth(1., .50, t) * (.55 + .7 * n1); return c, np.clip(a, 0, .70), c * .12
G.tex('veil', 96, 1024, veil)      # not in the far model: there they would be boards
def side_x(y, z): X = np.linspace(.0, .34, 120); f_ = field(GA, np.c_[X, np.full(120, y), np.full(120, z)]); i = np.nonzero(f_ < 0)[0]; return X[i[-1]] if len(i) else .0
for k, (y_, z0, ln_, w_) in enumerate(((1.420, -.62, .75, .022), (1.340, -.68, .95, .032), (1.250, -.52, .85, .024), (1.160, -.50, 1.00, .036), (1.070, -.38, .85, .024), (.980, -.34, .90, .030))):      # level veils over the change from coat to air
    zz = np.linspace(z0, z0 - ln_, 9); xx = np.array([side_x(y_, z) for z in zz]); xx = np.maximum(xx, .05 + .0 * zz); C = np.c_[xx + .012 + .035 * np.linspace(0, 1, 9) ** 2, y_ + .012 * np.sin(np.linspace(0, 5, 9) + k), zz]; C = catmull(list(C), 18); G.band('veil', C, w_, Y_, wts(C[:, 2], [('chest', .10), ('spine', -.28), ('hips', -.62)]), n=5, m=18, mirror=True)
# ================================================================ long flat waves, all windows on ONE far horizon: dunes, one group of palms and a sinking sun, upside down
def palm(u, v, u0, hg, lean, sd=0.):
    """A palm that hangs from the horizon (v downwards), softened by the air."""
    r_ = v / hg; tr = np.abs(u - u0 - lean * r_ ** 2) - (.011 - .005 * r_); o = smooth(.009, -.007, tr) * smooth(-.12, .05, r_) * smooth(1.04, .96, r_); du, dv = u - u0 - lean, v - hg
    for k in range(12): a_ = -2.95 + k * .53 + sd + .25 * np.sin(k * 2.7 + sd * 9); fl = .105 * (hg / .24) ** .5 * (1 + .25 * np.sin(k * 1.9 + sd * 5)); q = np.clip((du * np.cos(a_) + dv * np.sin(a_)) / fl, 0, 1); px, py = q * fl * np.cos(a_), q * fl * np.sin(a_) - .55 * fl * q ** 2; o = np.maximum(o, (q < .985) * smooth(1.5, .3, np.hypot(du - px, dv - py) / (.0035 + .0085 * np.sin(np.pi * np.clip(q, .05, .97)))))
    return o
HZ = 1.00
def upright(u, v):
    """The far desert as it stands: u along, v above the horizon. Colour, glow."""
    c = ramp2(['#ffbf72', '#ffd096', '#ffe6c4', '#bfe0f2', '#74b6ec', '#5aa3e4'], np.clip(v / .46, 0, 1)); su = np.hypot(u - 2.30, v - .070); hal = np.exp(-(su / .17) ** 2); c = mix(c, hexc('#ffa64e'), hal * .7); sun = smooth(.108, .090, su); c = mix(c, hexc('#fff1b8'), sun); g = sun + .3 * hal
    d2 = .075 + .050 * np.sin(u * 2.7 + .4) + .016 * np.sin(u * 7.1 + 2.) - .045 * np.exp(-((u - 2.30) / .26) ** 2); k2 = smooth(.010, -.010, v - d2); c = mix(c, mix(hexc('#e2a878'), hexc('#f0c08c'), np.clip(v / .13, 0, 1)), k2 * .95); g = g * (1 - k2)
    pl = 0 * u
    for q in ((1.42, .270, .045, .2), (1.60, .345, -.040, .9), (1.82, .235, .050, 1.6)): pl = np.maximum(pl, palm(u, v - .015, *q))
    pl = np.maximum(pl, smooth(.016, -.012, v - .035 - .030 * np.exp(-((u - 1.62) / .24) ** 2) * (.7 + .3 * np.sin(u * 41) * np.sin(u * 23))) * np.exp(-((u - 1.62) / .30) ** 4)); c = mix(c, hexc('#4c5346'), pl * .74); g = g * (1 - pl)
    d1 = .026 + .034 * np.sin(u * 1.9 + 2.6) + .010 * np.sin(u * 5.3); k1 = smooth(.008, -.008, v - d1); c = mix(c, mix(hexc('#b9693a'), hexc('#dd9656'), np.clip(v / .06, 0, 1)), k1); return c, g * (1 - k1)
def land(z, y, palms):
    """World place z, y: above the horizon the desert upright, below it once more on its head, paler and trembling."""
    u = -z; v = y - HZ - .006 * np.sin(u * 5.); dp = np.clip(-v, 0, 1); ua = u + .004 * np.sin(y * 40 + 2 * np.sin(u * 3)); ub = u + (.006 + .055 * dp) * np.sin(v * 95 + 1.6 * np.sin(u * 4)) + .03 * dp * np.sin(v * 190 + u * 6)
    c, g = upright(np.where(v > 0, ua, ub), np.where(v > 0, v, dp * 1.06)); lake = mix(c, hexc('#7fc0f2'), .30 + .5 * np.clip(dp / .5, 0, 1)); gl = smooth(.55, .95, .5 + .5 * np.sin(v * 150 + 260 * v * v + 1.4 * np.sin(u * 7) + 2.6 * np.sin(u * 2.3 + v * 21))) * smooth(.0, .10, dp) * (.5 + .5 * np.sin(u * 5.1 + v * 43)); lake = mix(lake, hexc('#f4fbff'), .10 + .26 * gl); w = (v < 0)[..., None] * 1.
    c = c * (1 - w) + lake * w; ln = np.exp(-(v / .0075) ** 2); c = mix(c, hexc('#fff6dc'), ln * .85); return c, ln, g * np.where(v > 0, 1., .5), smooth(.10, .0, np.abs(v))
def window(C, wd, lean, palms, dense, seed):
    C = catmull([V(*q) for q in C], 400); W = PchipInterpolator(np.linspace(0, 1, len(wd)), wd)
    def f_(t, x):
        I_ = np.linspace(0, 1, 400); c, ln, g, near = land(np.interp(t, I_, C[:, 2]), np.interp(t, I_, C[:, 1]) + W(t) * x / np.sqrt(1 + lean * lean), palms); s1 = nz(t, x, 4., 5., seed, 3); s2 = nz(t, x, 7., 24., seed + 5, 3)
        ed_ = np.abs(x) + .42 * (s1 - .5) + .26 * (s2 - .5); a = smooth(1.04, .66, ed_) * smooth(1., .84, np.abs(x)) * smooth(.0, .26, t + .16 * (s1 - .5)) * smooth(1., .70, t + .30 * (s1 - .5) + .2 * (s2 - .5)); a = a * np.clip(dense * (.86 + .28 * smooth(.35, .7, s2)) + .12 * near + .1 * ln, 0, .96); l_ = c.mean(-1, keepdims=True); c = np.clip(l_ + (c - l_) * 1.40, 0, 1)      # daylight in the game washes colour out: deeper paint, more light of its own
        return c * .88, a, c * (.10 + .40 * g + .22 * ln)[..., None]
    return f_
def wave(tx, C, wd, lean, k, amp, ph, mirror=False, m=54, n=9):
    """A long level sheet that stands in the air like a strip of far horizon and rolls slowly."""
    C = catmull([V(*q) for q in C], m); u_ = np.linspace(0, 1, m)[:, None]; x = np.linspace(-1, 1, n)[None]; W = PchipInterpolator(np.linspace(0, 1, len(wd)), wd)(u_); T = unit3(np.gradient(C, axis=0)); S = V(lean, 1., 0.); S = unit3(S - T * (T @ S)[:, None]); Q = np.cross(T, S); P_ = C[:, None] + S[:, None] * (W * x)[..., None] + Q[:, None] * (amp * smooth(.05, .4, u_) * np.sin(u_ * 13 + ph + 1.1 * x) + W * .30 * x ** 2)[..., None]; N_ = unit3(np.cross(np.gradient(P_, axis=0), np.gradient(P_, axis=1))); G.sheet(tx, P_, wts(P_[..., 2], k), N_ * (np.sign(N_[..., :1] + 1e-9) if mirror else 1), mirror=mirror)
KC = [('hips', -.62), ('tail0', -1.20), ('tail1', -1.65), ('tail2', -2.10), ('tail3', -2.55), ('tail4', -3.0)]; KS = KC      # all waves hang on the same five bones: one horizon
WC, wc = [(0, 1.06, -.84), (0, 1.05, -1.20), (0, 1.03, -1.70), (0, 1.02, -2.25), (0, 1.02, -3.05)], [.20, .42, .50, .44, .14]; WS, ws = [(.15, .60, -1.00), (.20, .58, -1.35), (.28, .55, -1.80), (.33, .54, -2.25), (.30, .58, -2.85)], [.06, .12, .15, .13, .05]
G.tex('far', 512, 2048, window(WC, wc, .15, True, .90, 3), group='air')
wave('far', WC, wc, .15, KC, .05, 0.)
# ================================================================ the eye: dark and deep, one ember of dusk at the bottom
def eye(x, y, shape, **k):
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, ir = .0, -.01, .80; r = np.hypot(x - ix, y - iy) / ir; dy = (y - iy) / ir
    c = ramp2(['#ffc05a', '#e08a34', '#a4581f', '#4e281b', '#1f1113'], .40 + .50 * dy); c = mix(c, hexc('#120a0c'), smooth(.88, 1.02, r) * .95); e = c * (.75 * smooth(.6, -.7, dy) * smooth(1., .85, r))[..., None]; p = smooth(1.10, .88, np.sqrt(((x - ix) / (.50 * ir)) ** 2 + ((y - iy) / (.38 * ir)) ** 2)); c = mix(c, hexc('#0c0516'), p); e = e * (1 - p)[..., None]
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(hexc('#120a0b'), c.shape), c, inn); e = e * inn[..., None]; up = .03 + .07 * smooth(-.10, .30, y); return alive(np.dstack([c, smooth(.012, -.012, d - up)]), e, x, y, iris=(ix, iy, ir), pupil=(.50, .38), calm=.45, edge=.07, glow=1.1, glint=1.3)
hero_.eye_paint = eye
ey_ = K._eyes
def eyes_(*a, **k):      # the rim of the eye lies down on the skin and never stands off the face
    q = ey_(*a, **k); x, y = (q['uv'][:, 0] - .5) * 3, (.5 - q['uv'][:, 1]) * 2.2; sh_ = np.array(SHAPE); w = smooth(-.16, .02, poly(x, y, sh_)); gap = np.clip(field(b.arrays(), q['v'] * V(1, 1, 1)) - .0025, 0, .03); sg = np.where(q['v'][:, :1] < 0, -1., 1.); q['v'] = q['v'] - np.c_[EDX['d'][0] * sg[:, 0], np.full(len(x), EDX['d'][1]), np.full(len(x), EDX['d'][2])] * (gap * w)[:, None]; return q
K._eyes = eyes_
# ================================================================ the pose: neck thrown forward, one water leg folded, one reaching
K.pose = dict(hips=[D(5), 0, 0], spine=[D(-4), 0, 0], chest=[D(-6), 0, 0], neck=[D(5), .10, 0], neck2=[D(3), .24, D(2)], head=[D(16), .58, D(4)], eaR=[0, D(18), D(-8)], eaL=[0, D(-24), D(10)], tail1=[0, D(-7), 0], tail2=[0, D(-9), 0], tail3=[0, D(4), 0], tail4=[0, D(12), 0])
PB = lambda n: (n, b.bones[b.names[n]][2]); _, Gc = world(K, [PB('hips'), PB('spine'), PB('chest')], V(0, 0, 0)); aim(K, 'f', FR, [(.08, -.34, .94), (.02, -.80, -.60), (0, -.10, -.99)], 1, Gc); aim(K, 'f', FR, [(-.10, -.30, .95), (-.03, -.26, .96), (0, -.52, .85)], -1, Gc)      # one folded, one reaching
_, Gh = world(K, [PB('hips')], V(0, 0, 0)); aim(K, 'b', BK, [(.04, -.97, -.06), (.02, -.66, -.75), (0, -.80, -.60)], 1, Gh); aim(K, 'b', BK, [(-.04, -.84, .52), (-.02, -.78, -.62), (0, -.98, -.12)], -1, Gh)      # both hind legs push off
from wonder import wonder
wonder(K, trace='ripples', power='orb0', reach=.30)
_done = K.done
def done_(out, *a, **k):      # the far model keeps the see-through half, or only half an animal would be left
    r = _done(out, *a, **k); f = out + '.json'; j = json.load(open(f)) if os.path.exists(f) else {}; j['whole'] = ['air']; json.dump(j, open(f, 'w')); return r
K.done = done_
soft_scale(); G.install(); K.save(res=.0080, tris=34000)
