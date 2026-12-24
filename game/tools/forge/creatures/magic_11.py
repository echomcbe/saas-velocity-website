"""MAGIC 11. IBISCRIBE, the Scribe of the First Spells. Size 1.7 m.
ONE IDEA: an ibis that is still writing itself. From the crystal bill one line of gold runs through the whole bird, over brow, neck and breast into every feather; where the line has not got to yet, tail and wing tips are only drawn in the air.
BODY: soft layered vellum, ivory above, midnight inside; the dark bald head of the ibis is ink that has not dried.
CANNOT BE: the unfinished feathers carry it all the same. Strokes that came loose fly after it as a column of tiny gold birds.
IBIS: long down-curved bill, bare dark head, neck in a long curve, slender dark legs, both on the ground, one step ahead. FACE: narrow, calm, exact, a little pained by other people's mistakes.
Differs from sky_03 (folded white paper, a dancer on one leg): nothing here is folded, all is soft, layered and written.
Its ring: the line without an end. Colour: 60 ivory, 25 midnight, 10 gold, 5 violet; only the line glows.
Power: the tip of the bill, where the line comes from (Underline, The First Sentence)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from magickit2 import *
GLOW = '#e9b949'
K = Beast('magic_11'); b = K.b; B = b.bone; K.alive = .05; K.shade = (.66, .60, .74); X_ = hexc; UP = V(0, 1, 0); FL = K.r
K.H = H = .30; K.hc = HC = V(0, 1.690, .400); K.S, K.L = .98, .5; h = K.h; e, c = K._e, K._c
NK = [V(0, 1.12, .215), V(0, 1.27, .300), V(0, 1.43, .295), V(0, 1.575, .300), V(0, 1.665, .355)]; SHL = V(.095, 1.120, .080)
for n, p, a in (('root', None, V(0, 0, 0)), ('hips', 'root', V(0, .980, -.120)), ('spine', 'hips', V(0, 1.000, -.030)), ('chest', 'spine', V(0, 1.045, .090)), ('neck', 'chest', NK[0]), ('neck1', 'neck', NK[1]), ('neck2', 'neck1', NK[2]), ('neck3', 'neck2', NK[3]), ('head', 'neck3', NK[4]), ('jaw', 'head', h(0, -.06, .22)), ('tail0', 'hips', V(0, .955, -.290)), ('tail1', 'tail0', V(0, .930, -.420))): B(n, p, a)
K.nk = [NK[0], HC]; K.nb = NK[0]
# ============================================================ body: a drop, deep breast, long neck
b.ell('chest', V(0, 1.040, .085), (.122, .140, .185), .08); b.ell('spine', V(0, .995, -.050), (.112, .118, .210), .08); b.cap('hips', V(0, .980, -.140), V(0, .945, -.330), .092, .030, .06)
NV = catmull(NK, 21); NR = np.interp(np.linspace(0, 1, 21), [0, .15, .4, .7, 1], [.098, .070, .047, .037, .038])
for i in range(20): b.cap(('neck', 'neck1', 'neck2', 'neck3')[i // 5], NV[i], NV[i + 1], NR[i], NR[i + 1], .020 if i > 3 else .05)
e('head', (0, .015, -.02), (.170, .168, .235), .05); e('head', (0, .060, .080), (.120, .115, .170), .06); c('head', (0, -.005, .13), (0, -.030, .34), .118, .082, .06); e('head', (.075, .078, .100), (.070, .050, .105), .05)
EYES['scribe'] = [(-1.10, -.10), (-.62, .22), (.0, .34), (.62, .30), (1.12, .06), (.66, -.26), (.05, -.42), (-.60, -.34)]
K.look('scribe', at=(.150, .040, .110), look=(.90, .06, .42), size=.072, top='#5a3210', low='#ffd98a', tilt=5, lid=.010, iris=(.05, -.05, .62), pupil='#120c22', lash='#0c0818', slit=.9, tall=1., glow=.6)
# legs: slender, one step (the step itself is in the pose)
LJ = [V(.072, .950, -.060), V(.098, .700, .030), V(.092, .375, -.060), V(.095, .045, -.020)]; LR = [.062, .026, .0165, .0135]; TOE = []
for n, p, a in (('ba', 'hips', LJ[0]), ('bb', 'ba', LJ[1]), ('bc', 'bb', LJ[2]), ('bd', 'bc', LJ[3])): K.pair(n, p, a)
b.cap('baR', LJ[0], LJ[1], LR[0], LR[1], .03); b.cap('bbR', LJ[1], LJ[2], LR[1] * .9, LR[2], .008); b.ell('bbR', LJ[2], (.021, .024, .021), .010); b.cap('bcR', LJ[2], LJ[3], LR[2], LR[3], .006); b.ell('bdR', LJ[3] - UP * .012, (.020, .018, .022), .010)
for a, l in ((-24, .140), (4, .165), (34, .135), (176, .080)):
    d = V(np.sin(D2R(a)), 0, np.cos(D2R(a))); q = [LJ[3] * V(1, 0, 1) + d * l * t + UP * y for t, y in ((.05, .026), (.45, .018), (.80, .013), (1., .010))]
    for i in range(3): b.cap('bdR', q[i], q[i + 1], .0125 - .0015 * i, .0115 - .0016 * i, .005)
    TOE.append((q[3], d))
# wings: half open, lifted, a book that stands on its back
WE, WW = V(.265, 1.330, -.120), V(.375, 1.560, .010)
for n, p, a in (('wa', 'chest', SHL), ('wb', 'wa', WE), ('wc', 'wb', WW)): K.pair(n, p, a)
b.cap('waR', SHL, WE, .046, .030, .03); b.cap('wbR', WE, WW, .029, .021, .010); D0 = unit(V(.42, .90, .10)); D1 = unit(V(.40, .30, -.86)); D2 = unit(V(.10, -.22, -.97)); b.cap('wcR', WW, WW + D0 * .10, .021, .010, .008)
K.freeze(); ARR = b.arrays(); C = Cloth(K); GOLD = X_('#d99a28'); NRM = unit(np.cross(D1, D0)); NRM = NRM if NRM[0] > 0 else -NRM   # NRM: the side that looks out and forward, the inside of the wing
# ============================================================ paint: vellum, ink and the line
def lines(t, x, rows, seed, w=.062):   # rows of flowing strokes, no letters: a hand that swings, rests, swings again
    a = np.zeros(t.shape); u = 2 * x - 1
    for k in range(rows):
        c0 = (k + .5) / rows; g = np.random.default_rng(seed * 31 + k); y = c0 + (.16 * np.sin(u * g.uniform(7, 10) + g.uniform(0, 6)) + .13 * np.sin(u * g.uniform(15, 21) + g.uniform(0, 6))) / rows - .20 * u * u / rows; run = smooth(.30, .42, .5 + .5 * np.sin(u * g.uniform(3, 6) + g.uniform(0, 6))); a = np.maximum(a, np.exp(-((t - y) * rows / (w * (.6 + .8 * run))) ** 2) * run)
    return a * smooth(.86, .66, np.abs(u))
PRF = ([0, .06, .22, .55, .82, .94, 1], [.20, .46, .84, 1., .80, .46, .03])
def p_page(cols, ink, glow, rows=11, seed=1, open_=None, rim='#e9b949', gl_line=.5):
    """One page: soft barbs, a rib of gold, written rows. open_: from there on it is not finished, only drawn."""
    def fn(t, x):
        u = 2 * x - 1; W = np.interp(t, *PRF) * .94; d = np.abs(u) / np.maximum(W, .02); bar = .5 + .5 * np.sin((np.abs(u) * 1.6 - t * 6) * 26); n1 = nz(t, x, 6, 3, seed, 3); cc = R3(cols, np.clip(t + .16 * (n1 - .5), 0, 1)) * (.93 + .10 * bar)[..., None]; cc = cc * (1 - .16 * smooth(.25, .0, t))[..., None]
        rib = np.exp(-(u / (.050 * (1.1 - .7 * t))) ** 2); ln = lines(t, x, rows, seed); edge = np.exp(-((d - .95) / .05) ** 2) * (d < 1.02) * smooth(.0, .1, t); li = np.clip(np.maximum(.90 * rib, .85 * ln) + .40 * edge, 0, 1); cc = mix(cc, X_(ink), li); a = smooth(1.02, .96, d); em = X_(ink)[None, None] * (li * glow)[..., None]
        if open_ is not None:
            f_ = smooth(open_ - .10, open_ + .14, t + .20 * (n1 - .5) + .05 * bar); wire = np.clip(np.exp(-((d - .93) / .055) ** 2) * (d < 1.05) + rib + .75 * smooth(.80, .98, np.sin((np.abs(u) * 1.6 - t * 6) * 11)) * (d < .95) + .25 * ln, 0, 1); hot = mix(X_('#c98a1c'), X_('#ffe7a0'), smooth(.55, 1., wire)); cc = mix(cc, hot, f_); a = a * (1 - f_) + f_ * np.clip(wire * .95 + .05 * (d < 1), 0, 1); em = em * (1 - f_)[..., None] + hot * (f_ * wire * gl_line)[..., None]
        return cc, a, em, 1.6 * (1 - d ** 2) + .5 * bar + 1.4 * rib
    return fn
IV, IVD = ['#d8c6a6', '#f1e6d0', '#fbf6ea', '#fdf9f0'], ['#cbb692', '#e8d9bd', '#f6eddb']; MN = ['#141030', '#1c1746', '#2a2468', '#40359a']
C.atlas('pages', 1536, 1024, dict(up=(0, 0, .2, .62, p_page(IV, '#c8922e', .12, 13, 1)), upo=(.2, 0, .4, .62, p_page(IV, '#c8922e', .14, 13, 2, open_=.60)), inn=(.4, 0, .6, .62, p_page(MN, '#f2bd4c', .55, 13, 3)), ino=(.6, 0, .8, .62, p_page(MN, '#f2bd4c', .60, 13, 4, open_=.56, gl_line=.75)), draw=(.8, 0, 1, .62, p_page(['#40359a', '#6a50c8'], '#f2bd4c', .5, 9, 5, open_=.16, gl_line=.75)),
    cov=(0, .62, .2, 1, p_page(IVD + ['#fbf6ea'], '#cf9a38', .10, 6, 6)), incov=(.2, .62, .4, 1, p_page(['#1c1746', '#2e2774', '#5a48b0'], '#f2bd4c', .40, 6, 7)), bodya=(.4, .62, .55, 1, p_page(IVD + ['#fdf9f0'], '#dcb468', .03, 1, 8)), bodyb=(.55, .62, .70, 1, p_page(['#c4b08e', '#e4d5ba', '#f4ebda'], '#dcb468', .03, 1, 9)), dusk=(.70, .62, .85, 1, p_page(['#3a3178', '#8478b4', '#d8cadc'], '#d9b06a', .06, 1, 10)), ink=(.85, .62, 1, 1, p_page(['#120e2a', '#1c1746', '#352c78'], '#8a6a3c', .05, 1, 11))), rough=.8, bump=.5)
def page(p, d, n, L, w, keys, wt, bend=.10, side=0., cup=.22, m=8, gap=.0022):
    """keys: picture on the side n looks to, picture on the other side."""
    d = unit(V(*d)); n = unit(V(*n) - d * (V(*n) @ d)); q = np.cross(d, n); t = np.linspace(0, 1, m); x = np.linspace(-1, 1, 3); c_ = V(*p) + d * (t * L)[:, None] + n * (bend * L * t ** 2)[:, None] + q * (side * L * t ** 2)[:, None]; P = c_[:, None] + q * (w * x)[None, :, None] - n * (cup * w * x ** 2)[None, :, None]
    for key, s_, fl in ((keys[0], 1, False), (keys[1], -1, True)):
        if key: C.sheet(key, P + n * gap * s_, t[:, None], (x[None] + 1) / 2, wt, True, flip=fl)
Cf = lambda a: lerp(D0, D1, smooth(0, 1, a)) if a <= 1 else lerp(D1, D2, smooth(0, 1, a - 1))
# ------ quills: nine at the hand, eight at the arm; the outermost ones are still being drawn
for i in range(9): a = i / 8; p = lerp(WW + D0 * .10, WW, a ** .7); L = .60 + .10 * np.sin(PI * (a * .8 + .1)) - .05 * a; k = i < 5; page(p - NRM * .0030 * i, Cf(a), NRM, L, .062, ('ino' if k else 'inn', 'upo' if k else 'up'), [('wcR', 1.)], bend=-.10 - .05 * (1 - a), side=.05)
for i in range(8): a = i / 7; p = lerp(WW, lerp(SHL, WE, .55), a); page(p - NRM * (.027 + .0026 * i), Cf(1 + a * .85), NRM, .52 - .12 * a, .066, ('inn', 'up'), [('wbR', 1.)] if a < .62 else [('waR', 1.)], bend=-.08, side=.03)
for row, (L, w, n_, o_) in enumerate(((.30, .050, 12, .010), (.175, .040, 13, .017))):
    for i in range(n_):
        a = i / (n_ - 1); s_ = a * 1.9; p = lerp(WW + D0 * .085, WW, s_ / .45) if s_ < .45 else lerp(WW, WE, (s_ - .45) / .75) if s_ < 1.2 else lerp(WE, SHL, (s_ - 1.2) / .80); d = unit(Cf(min(1.9, a * 1.95))); bn = 'wcR' if s_ < .45 else 'wbR' if s_ < 1.2 else 'waR'; l = L * (1 - .25 * a)
        page(p + NRM * (o_ + .006), d, NRM, l, w, ('incov', None), bn, bend=-.06); page(p - NRM * (o_ + .012 + .020 * (a > .45)), d, NRM, l, w, (None, 'cov'), bn, bend=.04)
# ------ tail: five long plumes that are nothing but line
for i, (a, L) in enumerate(((0, .62), (13, .58), (27, .50), (42, .40))):
    for q in ((0,) if i == 0 else (1,)):
        d = unit(V(np.sin(D2R(a)), -.34 - .05 * i, -np.cos(D2R(a)))); p = V(.012 * i, .955 + .004 * (3 - i), -.300 + .012 * i); n = unit(V(.25 * np.sin(D2R(a)), 1, .3)); t = np.linspace(0, 1, 8); wt = [('tail0', np.repeat((1 - smooth(.1, .5, t))[:, None], 3, 1)), ('tail1', np.repeat(smooth(.1, .5, t)[:, None], 3, 1))]
        if i: page(p, d, n, L, .060, ('draw', 'draw'), wt, bend=-.24, side=-.10)
        else:
            keep = len(C.q); page(p, d, n, L, .062, ('draw', 'draw'), wt, bend=-.26); C.q = [q_ for k_, q_ in enumerate(C.q) if k_ < keep or (k_ - keep) % 2 == 0]   # the middle one once only
# ------ body feathers: vellum in soft layers, dusk towards the tail
def zone(P): return smooth(.13, -.30, P[:, 2] + .25 * (P[:, 1] - 1.0))
def nkpos(P): dd, i = cKDTree(NV).query(P); return np.where((P[:, 1] > 1.13) & (P[:, 2] > .16), i / 20., 0.), dd
def fsize(P): s_, _ = nkpos(P); lg = P[:, 1] < .86; return np.where(s_ > .1, np.interp(s_, [.1, .5, .75], [.034, .024, .022]), np.where(lg, .030, .040))
def rule(P, n):
    N_ = len(P); vs = FL.random(N_); s_, _ = nkpos(P); arm = (np.min([seg_d(P, x_, y_)[1] for x_, y_ in ((SHL, WE), (WE, WW), (WW, WW + D0 * .1))], 0) < .052) & (P[:, 0] > .13); lg = (P[:, 1] < .90) & (P[:, 0] > .035) & ~arm
    fr = smooth(.10, .75, n[:, 2])[:, None]; d = V(0, -.45, -1.) * (1 - fr) + V(0, -1., -.10) * fr; d = np.where((s_ > 0)[:, None], -unit3(np.gradient(NV, axis=0))[np.clip((s_ * 20).astype(int), 0, 20)] + V(0, 0, -.25), d); L = np.where(s_ > 0, np.interp(s_, [0, .3, .75], [.095, .065, .050]), .115); w = L * .36; z = zone(P)
    key = np.where(z + .30 * (vs - .5) > .74, 'dusk', np.where(FL.random(N_) > .5, 'bodya', 'bodyb')); key = np.where(s_ > .52 + .22 * (vs - .5), 'ink', np.where(s_ > .40 + .18 * (vs - .5), 'dusk', key)); L = np.where(s_ > .86, 0, L)
    d = np.where(lg[:, None], V(0, -1, -.15), d); L = np.where(lg, .075, L); w = np.where(lg, .024, w); key = np.where(lg & (P[:, 1] < .79), 'dusk', key); L = np.where(lg & (P[:, 1] < .715), 0, L)
    da = np.where((P[:, 1] > WE[1])[:, None], unit(WW - WE), unit(WE - SHL)); d = np.where(arm[:, None], D1 * .8 + da * .4, d); L = np.where(arm, .060, L); w = np.where(arm, .022, w); key = np.where(arm, np.where((n @ NRM) > .1, 'ink', 'bodya'), key)
    return dict(L=L, w=w, d=d, lift=np.where(lg, .06, .10), key=key)
FP = coatof(K, C, ARR, fsize, rule, base=.004, res=.010, order=lambda P: -P[:, 2] - P[:, 1] * .4)
# ============================================================ the line: out of the bill, over the brow, down the neck, into breast, wing and leg
def p_line(t, x): a = np.abs(2 * x - 1); cc = mix(X_('#c07c14'), X_('#fff0b8'), smooth(.45, .08, a)); return cc, np.clip(smooth(.55, .22, a) + .28 * smooth(1., .3, a) ** 2, 0, 1) * smooth(0, .02, t) * smooth(1., .93, t), cc * .75
def gull(t, x, k): u = 2 * x - 1; y = .42 + k * (.55 * np.abs(u) ** .8 - .75 * u * u) * -1; a = np.exp(-(((t - y - .06 * u) / (.055 * (1.15 - np.abs(u)))) ** 2)) * smooth(1., .9, np.abs(u)); cc = mix(X_('#c98a1c'), X_('#ffe9a8'), smooth(.4, .95, a)); return cc, np.clip(a, 0, 1), cc * .8
C.atlas('gold', 512, 512, dict(line=(0, 0, .25, 1, p_line), gull0=(.25, 0, 1, .5, lambda t, x: gull(t, x, 1.)), gull1=(.25, .5, 1, 1, lambda t, x: gull(t, x, .55))))
bn_ = [q[0] for q in b.bones]; bi_ = {q: i for i, q in enumerate(bn_)}; pr_ = lambda q, c_: bi_[q[:-1] + c_] if q[-1] in 'LR' and q[:-1] + 'R' in bi_ else bi_[q]
def thread(pts, w, off, m=40, mirror=True, taper=(1, .35)):
    Q = catmull(np.array(pts), m)
    for i in range(10):
        Q = Q - forge_.grads(ARR, Q) * np.clip(field(ARR, Q) - off, -.03, .03)[:, None]
        for _ in range(2 if i < 9 else 1): Q[1:-1] = (Q[:-2] + 2 * Q[1:-1] + Q[2:]) / 4
    n = unit3(forge_.grads(ARR, Q)); W = forge_.skin(ARR, Q, len(bn_), np.array([[pr_(q, 'L'), pr_(q, 'R')] for q in bn_])); T = unit3(np.gradient(Q, axis=0)); S = np.cross(T, n); r = w * np.linspace(*taper, m)[:, None] * (1 + .35 * np.sin(np.linspace(0, 9, m)))[:, None]; P = np.stack([Q - S * r, Q + n * r * .3, Q + S * r], 1); C.sheet('line', P, np.tile(np.linspace(0, 1, m)[:, None], (1, 3)), np.tile(np.linspace(0, 1, 3), (m, 1)), [(bn_[k], np.repeat(W[:, k:k + 1], 3, 1)) for k in range(len(bn_)) if W[:, k].max() > .01], mirror=mirror)
nk = lambda s_, a: (lambda i: NV[i] + (V(np.sin(a), 0, 0) + unit(np.cross(V(1, 0, 0), unit3(np.gradient(NV, axis=0))[i])) * -np.cos(a)) * NR[i] * 1.1)(int(s_ * 20))   # a: 0 front of the neck, 90 degrees its side, 180 the nape
A_ = D2R
thread([h(.020, .050, .34), h(.030, .160, .16), h(.045, .185, -.02), h(.075, .110, -.20), nk(.95, A_(120)), nk(.78, A_(95)), nk(.58, A_(75)), nk(.38, A_(95)), nk(.18, A_(100)), V(.125, 1.08, .16), V(.130, 1.00, .10), V(.105, .92, .10), V(.09, .93, .18)], .0046, .008, m=80)
thread([nk(.50, A_(70)), nk(.36, A_(40)), nk(.20, A_(25)), V(.05, 1.06, .26), V(.09, .99, .22), V(.075, .93, .16), V(.04, .96, .22)], .0060, .011)
thread([V(.13, 1.05, .10), V(.135, 1.05, -.04), V(.12, 1.02, -.16), V(.08, .99, -.24), V(.045, 1.03, -.20), V(.06, 1.07, -.13)], .0060, .012)
thread([V(.12, .97, .04), V(.115, .90, -.02), LJ[1] + V(.04, .10, .0), LJ[1] + V(.03, .0, .02), lerp(LJ[1], LJ[2], .5) + V(.02, 0, .01), LJ[2] + V(.02, .0, .01), lerp(LJ[2], LJ[3], .5) + V(.02, 0, .01), LJ[3] + V(.015, .01, .02)], .0050, .007, m=60, taper=(1, .6))
# ------ bill: crystal, dark where it grows out of the head, light where it writes
K.pal('claw', ['#1c1746', '#3a3178'], rough=.5); K.pal('bill', ['#17123a', '#3c2f86', '#8a6fdc', '#cbb6f6', '#ffe9b4'], glow=(.02, .55), rough=.22); K.pal('billlow', ['#17123a', '#35297a', '#7a5fd0', '#c0a8f0'], glow=(.02, .30), rough=.25)
for p, d in TOE: K.hard2([p - d * .006, p + d * .014 + UP * .003, p + d * .030 - UP * .006], [.0085, .0060, .0008], 'claw', 'bdR', n=8, seg=7)
BL = [(0, .005, .26), (0, -.005, .52), (0, -.085, .84), (0, -.255, 1.12), (0, -.500, 1.32)]; K.hard2([h(*q) for q in BL], [.0235, .0185, .0135, .0090, .0016], 'bill', 'head', mirror=False, n=40, seg=14, up=(1, 0, 0)); K.hard2([h(0, y - .058 + .020 * i / 3., z - .02) for i, (_, y, z) in enumerate(BL[:4])] + [h(0, -.445, 1.285)], [.0170, .0125, .0090, .0060, .0012], 'billlow', 'jaw', mirror=False, n=36, seg=12, up=(1, 0, 0)); TIP = h(0, -.505, 1.325)
# ============================================================ pose: a deep bow, one step forward
K.pose = dict(chest=[.10, 0, 0]); NT = [NK[0], V(.01, 1.235, .345), V(.03, 1.265, .500), V(.055, 1.165, .625), V(.075, 1.045, .665)]
NT[0] = (posed(K)['neck'] @ np.r_[NK[0], 1])[:3]; NT = [NT[0]] + [q + (NT[0] - NK[0]) for q in NT[1:]]; follow(K, ['neck', 'neck1', 'neck2', 'neck3'], NK, NT); face(K, 'head', (-.30, -.52, .80))
K.pose.update(baL=[-.30, 0, 0], bbL=[.06, 0, 0], bdL=[.24, 0, 0], baR=[.22, 0, 0], bbR=[-.04, 0, 0], bdR=[-.18, 0, 0], waL=[0, .06, .05]); K.lift = -.030
TP = onto(K, 'head', TIP); print('tip in the picture', TP.round(3))
# ============================================================ the line in the air: one swing of the hand that never lifts
def flour(pts, w, m, turns=0., bone='head'):
    Q = catmull(np.array(pts), m); T = unit3(np.gradient(Q, axis=0)); view = unit(V(.62, .10, .78)); S = unit3(np.cross(T, view)); s_ = np.linspace(0, 1, m); r = w * (.55 + .45 * np.sin(s_ * 23 + 1) ** 2) * smooth(-.02, .05, s_) * smooth(1.02, .75, s_); N_ = np.cross(S, T); P = np.stack([Q - S * r[:, None], Q + N_ * r[:, None] * .25, Q + S * r[:, None]], 1); C.sheet('line', P, np.tile(s_[:, None], (1, 3)), np.tile(np.linspace(0, 1, 3), (m, 1)), bone, posed=True)
R_ = lambda x, y, z: TP + V(x, y, z)
flour([TP, R_(.02, -.10, .05), R_(.14, -.17, .10), R_(.32, -.12, .10), R_(.46, .02, .04), R_(.50, .20, -.02), R_(.42, .33, -.04), R_(.32, .28, -.02), R_(.34, .17, .02), R_(.45, .15, .02), R_(.60, .26, -.04), R_(.70, .46, -.12), R_(.72, .68, -.20)], .0125, 110)
flour([R_(.14, -.17, .10), R_(.02, -.24, .16), R_(-.14, -.20, .20), R_(-.22, -.08, .20), R_(-.17, .01, .18), R_(-.09, -.03, .17), R_(-.12, -.11, .18)], .0085, 60)
# ------ strokes that came loose: a column of small gold birds, from the writing and from the wing tips
def bird(p, s_, n, roll, bone, k): n = unit(V(*n)); u = unit(UP - n * n[1]); r = np.cross(u, n); u, r = u * np.cos(roll) + r * np.sin(roll), r * np.cos(roll) - u * np.sin(roll); X = np.linspace(-1, 1, 3); C.sheet(f'gull{k}', np.array([[V(*p) + r * q * s_ + u * g * s_ * .55 - n * abs(q) * s_ * .25 for q in X] for g in (1, -1)]), np.array([[0.], [1.]]), (X[None] + 1) / 2, bone, posed=True)
for i in range(3): B(f'orbf{i}', 'chest', V(0, 1.75 + .1 * i, -.3 - .1 * i))
for i in range(11): q = i / 10; bird((.62 - 1.05 * q + .05 * np.sin(i * 2.4), 1.42 + .72 * q ** .8 + .05 * np.cos(i * 3.1), .52 - 1.15 * q), .026 + .034 * np.sin(PI * (.15 + .8 * q)), (.5, .1, .8), -.35 + .25 * np.sin(i * 1.7), f'orbf{i % 3}', i % 2)
# ============================================================ skin
UC = {}
CK = dict(bodya='#e6d8be', bodyb='#dccdb0', dusk='#7a6eae', ink='#1c1746')
def m_under(A, N, q, P):
    if not UC: UC['c'] = np.array([X_(CK[z]) for z in rule(FP, forge_.grads(ARR, FP))['key']]) * .8; UC['t'] = cKDTree(FP)
    D, I = UC['t'].query(A, k=10); w = np.exp(-(D / .018) ** 2) + 1e-9; return smooth(.060, .036, D[:, 0]), (UC['c'][I] * w[..., None]).sum(1) / w.sum(1)[:, None], 0.
def m_head(A, N, q, P): return smooth(.66, .78, np.where(P[:, 2] > .16, nkpos(A)[0], 0) + (P[:, 1] > 1.60) * 1.), ramp(['#0f0b26', '#1c1746', '#2c2462'], np.clip(.35 + .4 * N[:, 1] + .7 * (noise3(P, 26., 3) - .5), 0, 1)), 0.
def m_leg(A, N, q, P): return smooth(.75, .70, A[:, 1]), ramp(['#16113a', '#221b56', '#342b7a'], np.clip(.4 + .8 * (noise3(P, 40., 2) - .5) + .2 * np.sin(A[:, 1] * 420), 0, 1)), 0.
def m_lore(A, N, q, P): return smooth(.045, .015, np.abs(q[:, 1] - .03 + .05 * (np.abs(q[:, 0]) - .1))) * smooth(.12, .20, q[:, 2]) * smooth(.40, .30, q[:, 2]) * .7, '#8455d6', .10   # violet light where the bill grows out of the ink
K.coat('#d8c8ac', '#cdbb9c', '#e6d8be', 'hide', .020, .12, marks=[m_under, m_leg, m_head, m_lore], tone=.10, gap=.25, rough=.62)
def lift_(u, v, g): return mix(g, X_('#8455d6'), .35 * smooth(.1, .9, v))
iris_paint(['#ffe9b0', '#f6c65a', '#d98a2c', '#7a3a6a', '#2a1a4a'], pupil=.40, edge=.035, light=(-.30, .20), glint=.45, flecks=0, glow=.40, extra=lift_)
from wonder import wonder
wonder(K, power=tuple(TIP), reach=.5, colors=['#1c1746', '#e9b949', '#fff3cf'])
K.save(res=.0050, tris=30000, head_tex=1.8)
import json; j_ = json.load(open(sys.argv[1] + '.json')); j_.update(whole=['pages'], lid='#120e2a'); json.dump(j_, open(sys.argv[1] + '.json', 'w'))
