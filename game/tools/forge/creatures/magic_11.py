"""MAGIC 11. IBISCRIBE, the Scribe of the First Spells. Size 1.7 m.
ONE IDEA: an ibis that is still writing itself. From the crystal bill one line of gold runs into its own breast and fills in feather after feather; the inner sides of its wings are pages: rows of signs nobody else can read run over the feathers, lift off at the tips and stay hanging in the air round the writer. Wing tips and half the tail are only drawn yet.
BODY: a long calm drop of layered vellum, ivory outside, midnight in the wings; the bare head is wet ink, and it runs up the slim neck in drops and threads until it has turned into feathers.
CANNOT BE: the writing does not stay on the page. It hangs in the air, and the last signs fly away as birds.
IBIS: long down-curved bill, bare dark head, thin neck in an S, knobbly dark legs, both on the ground, one step ahead. FACE: narrow, exact, dangerous to a mistake.
Differs from sky_03 (folded white paper, a dancer on one leg): nothing here is folded, all is soft, layered and written.
Its ring: the line without an end. Colour: 60 ivory, 25 midnight, 10 gold, 5 violet; only the line glows.
Power: the tip of the bill, where the line comes from (Underline, The First Sentence).

STATE, 24 December: version 3, final, built in W/magic_11_c (twelve signs of his own world, pages, signs in the air, ink line, dense neck, two dark legs). Material 'leaf' is solid, 'tips' (still drawn) and 'signs' are see-through. After every build: eyehold.py. Not seen in the game: walk and bite with foldMove .2, far model (whole tips, signs)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from magickit2 import *
GLOW = '#e9b949'
K = Beast('magic_11'); b = K.b; B = b.bone; K.alive = .05; K.shade = (.66, .60, .74); X_ = hexc; UP = V(0, 1, 0); A_ = D2R
K.H = H = .30; K.hc = HC = V(0, 1.905, .420); K.S, K.L = .98, .5; h = K.h; e, c = K._e, K._c
NK = [V(0, 1.10, .200), V(0, 1.255, .295), V(0, 1.445, .325), V(0, 1.635, .295), V(0, 1.795, .300), V(0, 1.880, .360)]; NN = ['neck', 'neck1', 'neck2', 'neck3', 'neck4']; SHL = V(.088, 1.110, .070)
for n, p, a in (('root', None, V(0, 0, 0)), ('hips', 'root', V(0, .985, -.120)), ('spine', 'hips', V(0, 1.000, -.030)), ('chest', 'spine', V(0, 1.035, .090))): B(n, p, a)
for i, q in enumerate(NN): B(q, NN[i - 1] if i else 'chest', NK[i])
for n, p, a in (('head', 'neck4', NK[5]), ('jaw', 'head', h(0, -.06, .22)), ('tail0', 'hips', V(0, .960, -.330)), ('tail1', 'tail0', V(0, .935, -.450))): B(n, p, a)
K.nk = [NK[0], HC]; K.nb = NK[0]
# ============================================================ body: one long drop, slim neck
b.ell('chest', V(0, 1.030, .080), (.104, .118, .185), .10); b.ell('spine', V(0, 1.005, -.060), (.098, .103, .230), .10); b.cap('hips', V(0, .985, -.160), V(0, .950, -.390), .082, .020, .08)
NV = catmull(NK, 26); NR = np.interp(np.linspace(0, 1, 26), [0, .12, .30, .55, .80, 1], [.084, .056, .036, .028, .029, .038])
for i in range(25): b.cap(NN[i // 5], NV[i], NV[i + 1], NR[i], NR[i + 1], .018 if i > 4 else .07)
e('head', (0, .015, -.02), (.160, .160, .235), .06); e('head', (0, .055, .080), (.115, .110, .170), .06); c('head', (0, .000, -.10), (0, -.085, -.25), .142, .120, .08); c('head', (0, -.005, .13), (0, -.030, .34), .114, .080, .06); e('head', (.078, .076, .100), (.074, .050, .110), .05)
EYES['scribe'] = [(-1.10, -.12), (-.62, .24), (.0, .38), (.62, .32), (1.12, .04), (.66, -.32), (.05, -.48), (-.60, -.38)]
K.look('scribe', at=(.150, .036, .110), look=(.90, .06, .42), size=.098, top='#5a3210', low='#ffd98a', tilt=5, lid=.009, iris=(.03, -.05, .66), pupil='#120c22', lash='#0c0818', slit=.9, tall=1., glow=1.)
# legs: thin, bent, a knob at every joint
LJ = [V(.066, .950, -.060), V(.092, .705, .040), V(.086, .385, -.075), V(.094, .045, -.010)]; LM1, LM2 = lerp(LJ[1], LJ[2], .5) + V(.004, 0, .010), lerp(LJ[2], LJ[3], .45) + V(-.003, 0, -.012); TOE = []; TQ = []
LEGP = [LJ[1], lerp(LJ[1], LM1, .5), LM1, lerp(LM1, LJ[2], .72), LJ[2], lerp(LJ[2], LM2, .28), LM2, lerp(LM2, LJ[3], .72), LJ[3]]; LEGR = [.0225, .0165, .0132, .0150, .0215, .0125, .0098, .0108, .0150]
for n, p, a in (('ba', 'hips', LJ[0]), ('bb', 'ba', LJ[1]), ('bc', 'bb', LJ[2]), ('bd', 'bc', LJ[3])): K.pair(n, p, a)
b.cap('baR', LJ[0], lerp(LJ[0], LJ[1], .45), .064, .046, .05); b.cap('baR', lerp(LJ[0], LJ[1], .45), LJ[1], .046, .023, .02)
for i in range(8): b.cap('bbR' if i < 4 else 'bcR', LEGP[i], LEGP[i + 1], LEGR[i], LEGR[i + 1], .006)
b.ell('bbR', LJ[2] + V(0, .004, -.004), (.0205, .0270, .0230), .010); b.ell('bbR', LJ[1], (.0235, .0270, .0245), .010); b.ell('bdR', LJ[3] - UP * .010, (.0185, .0170, .0205), .010)
for a, l in ((-24, .140), (4, .165), (34, .135), (176, .080)):
    d = V(np.sin(D2R(a)), 0, np.cos(D2R(a))); q = [LJ[3] * V(1, 0, 1) + d * l * t + UP * y for t, y in ((.05, .026), (.45, .017), (.80, .012), (1., .009))]
    for i in range(3): b.cap('bdR', q[i], q[i + 1], .0112 - .0013 * i, .0104 - .0014 * i, .005)
    b.ell('bdR', q[1], [.0118] * 3, .004); TOE.append((q[3], d)); TQ.append(q)
# wings: half open, lifted, a book that stands on its back
WE, WW = V(.290, 1.320, -.130), V(.430, 1.545, .000)
for n, p, a in (('wa', 'chest', SHL), ('wb', 'wa', WE), ('wc', 'wb', WW)): K.pair(n, p, a)
b.cap('waR', SHL, WE, .038, .024, .03); b.cap('wbR', WE, WW, .023, .017, .010); D0 = unit(V(.42, .90, .10)); D1 = unit(V(.80, .25, -.55)); D2 = unit(V(.55, -.30, -.78)); b.cap('wcR', WW, WW + D0 * .10, .017, .008, .008)
K.freeze(); ARR = b.arrays(); NRM = unit(np.cross(D1, D0)); NRM = NRM if NRM[0] > 0 else -NRM   # NRM: the side that looks out and forward, the inside of the wing
C = Cloth(K)
# ============================================================ paint: vellum, ink and the pen
PAPER = '#f0e6d0'
def pen(t, x, seed, asp, hairs=6, w=.006, a=.10, end=.86):
    """One stroke along the quill in one go, swelling and thinning, with a few hairs that leave it. No two alike: the seed is the hand. asp: half width / length of the feather."""
    g = np.random.default_rng(seed * 977 + 13); ts = np.linspace(.03, end * g.uniform(.86, 1.), 90); ph, f1 = g.uniform(0, 6.28), g.uniform(3.2, 5.6); us = a * (np.sin(ts * f1 + ph) - np.sin(ph) * (1 - ts)) * smooth(0, .3, ts); Q = np.c_[(2 * x - 1).ravel() * asp, t.ravel()]; m = np.zeros(t.size)
    def stroke(u_, t_, wd): D, I = cKDTree(np.c_[u_ * asp, t_]).query(Q, workers=-1); return np.exp(-(D / np.maximum(wd[I], 1e-5)) ** 2)
    m = stroke(us, ts, w * (.55 + .75 * np.sin(ts / ts[-1] * PI) ** .7 * (.7 + .3 * np.sin(ts * 11 + ph))))
    for k in range(hairs):
        i = int(lerp(10, 74, (k + g.uniform(.1, .9)) / hairs)); sd = (1 if k % 2 else -1) * (1 if g.random() > .15 else -1); q = np.linspace(0, 1, 40); L = g.uniform(.42, .78); m = np.maximum(m, .85 * stroke(us[i] + sd * L * q ** g.uniform(.75, 1.05), ts[i] + g.uniform(.10, .20) * q ** 1.25 + .012 * np.sin(q * 5 + ph), w * .55 * (1.05 - q) ** .6))
    return m.reshape(t.shape)
PRF = ([0, .06, .22, .55, .82, .94, 1], [.20, .46, .84, 1., .80, .46, .03])
def p_page(cols, ink, glow, seed, asp, hairs=6, w=.006, open_=None, rimg=0., gl=.6, drip=None, pa=.26):
    """One feather: soft barbs, a shaded edge, one stroke of the pen. open_: from there on only drawn, on pale paper; where the ink has just arrived it is still wet. drip: ink that runs down from the root."""
    def fn(t, x):
        u = 2 * x - 1; W = np.interp(t, *PRF) * .94; d = np.abs(u) / np.maximum(W, .02); bar = .5 + .5 * np.sin((np.abs(u) * 1.6 - t * 6) * 26); n1 = nz(t, x, 6, 3, seed, 3); li = pen(t, x, seed, asp, hairs, w) * smooth(1., .90, d); cc = R3(cols, np.clip(t + .16 * (n1 - .5), 0, 1)) * (.94 + .08 * bar)[..., None]; cc = cc * (1 - .20 * smooth(.25, .0, t) - .16 * np.exp(-((d - 1.0) / .09) ** 2) * (d < 1.02))[..., None]
        if drip: k_ = nz(t * .6, x, 1.2, 7, seed + 40, 2); r_ = smooth(.05, -.05, t - (.18 + 1.25 * np.clip(k_ - .28, 0, 1))); cc = mix(cc, R3(drip, .3 + .6 * t), r_)
        ed = rimg * np.exp(-((d - .95) / .05) ** 2) * (d < 1.02) * smooth(0, .15, t); k = np.clip(np.maximum(.92 * li, ed), 0, 1); cc = mix(cc, X_(ink), k); a = smooth(1.02, .96, d); em = X_(ink)[None, None] * (k * glow)[..., None]
        if open_ is not None:
            fr = open_ + .22 * (nz(t * .3, x, 1, 5, seed + 9, 2) - .5) + .03 * bar; f_ = smooth(-.035, .035, t - fr); wet = np.exp(-((t - fr) / .045) ** 2) * (d < .97); out = np.exp(-((d - .93) / .05) ** 2) * (d < 1.05); hat = np.exp(-(np.sin((np.abs(u) * 1.5 - t * 6) * 13) / .20) ** 2) * (d < .9) * smooth(.9, .3, d) * .55; wire = np.clip(np.maximum.reduce([out, li, hat, np.exp(-(u / .035) ** 2) * .8]), 0, 1)
            pap = X_(PAPER) * (.96 + .06 * n1)[..., None]; hot = mix(X_('#7a4408'), X_('#cf8a1c'), smooth(.45, 1., wire)); cc = mix(cc, mix(pap, hot, wire), f_); a = a * (1 - f_) + f_ * np.clip(wire * .97 + pa * (d < 1), 0, 1) * smooth(1.05, .97, d); em = em * (1 - f_)[..., None] + (hot * wire[..., None] * gl + pap * .02) * f_[..., None]; ww = np.clip(wet * (.35 + .65 * bar), 0, 1); cc = mix(cc, X_('#ffd878'), .85 * ww); em = em + X_('#ffc24a') * (.75 * ww)[..., None]
        return cc, a, em, 1.6 * (1 - d ** 2) + .5 * bar + 1.4 * li
    return fn
IV = ['#dccbab', '#f1e6d0', '#fbf6ea', '#fdf9f0']; MN = ['#141030', '#1c1746', '#2a2468', '#40359a']; IK = ['#0f0b26', '#1c1746', '#2c2462']; GI, GN, VI = '#b07c28', '#f0b43c', '#7a68c8'; cell = lambda i, n, t0, t1, p: (i / n, t0, (i + 1) / n, t1, p)
PG = dict(up0=p_page(IV, GI, .06, 1, .11, 7), up1=p_page(IV, GI, .06, 2, .11, 6), upo0=p_page(IV, GI, .06, 3, .10, 7, open_=.68, pa=.46), upo1=p_page(IV, GI, .06, 4, .10, 6, open_=.78, pa=.46), inn0=p_page(MN, VI, .10, 5, .11, 5, w=.004, rimg=.22), inn1=p_page(MN, VI, .10, 6, .11, 4, w=.004, rimg=.22), ino0=p_page(MN, VI, .10, 7, .10, 5, w=.004, open_=.68, rimg=.22, gl=.8, pa=.46), ino1=p_page(MN, VI, .10, 8, .10, 4, w=.004, open_=.78, rimg=.22, gl=.8, pa=.46))
PC = dict(cov0=p_page(IV, GI, .05, 12, .17, 5, w=.008), cov1=p_page(IV, GI, .05, 13, .17, 4, w=.008), inc0=p_page(['#1c1746', '#2a2468', '#41359a'], VI, .08, 14, .17, 3, w=.005), inc1=p_page(['#1c1746', '#2a2468', '#41359a'], VI, .08, 15, .17, 3, w=.005))
PT = dict(draw=p_page(IV, GN, .1, 9, .12, 8, w=.008, open_=-.2), tl0=p_page(['#cdbfae', '#e4d8c8', '#f6eddc', '#cfc0dc', '#5a4c9c'], GI, .06, 10, .12, 7, w=.007, open_=.62), tl1=p_page(['#cdbfae', '#e4d8c8', '#f6eddc'], GI, .06, 11, .12, 7, w=.007, open_=.40))
C.atlas('leaf', 2048, 2048, {**{q: cell(i, 8, 0, .62, p) for i, (q, p) in enumerate(PG.items())}, **{q: cell(i, 4, .62, 1, p) for i, (q, p) in enumerate(PC.items())}}, blend=False, rough=.8, bump=.5)   # solid: they cover what lies behind them
C.atlas('tips', 2048, 1024, {q: cell(i, 7, 0, 1, p) for i, (q, p) in enumerate([('t_' + q, PG[q]) for q in ('upo0', 'upo1', 'ino0', 'ino1')] + list(PT.items()))}, rough=.8, bump=.5)   # see-through: what is only drawn yet
IR = ['#fbf6ea', '#e6dcea', '#b9abd8', '#7a6bb8', '#41368a', '#1c1746']; irc = lambda q: '#%02x%02x%02x' % tuple(int(round(np.interp(np.clip(q, 0, 1) * 5, range(6), [int(c_[k:k + 2], 16) for c_ in IR]))) for k in (1, 3, 5))   # how ink thins out in white down
CP = {**{f'iv{i}': p_page(['#d8c8aa', '#eee3cc', '#f9f3e6', '#fdf9f0'], GI, .02, 20 + i, .34, 2, w=.007) for i in range(5)}, **{f'dk{i}': p_page(['#b8a8b4', '#cfc0d4', '#ddd2e4', '#9486c8'], GI, .02, 26 + i, .34, 2, w=.007) for i in range(2)}, **{f'ink{i}': p_page(['#0f0b26', '#17123a', '#1c1746', '#231c56'], '#2c2462', .0, 29 + i, .34, 2, w=.006) for i in range(2)}, **{f'ii{i}': p_page([irc((i + 1) / 7 + .12), irc((i + 1) / 7 + .03), irc((i + 1) / 7 - .08)], irc((i + 1) / 7 + .16), .0, 32 + i, .34, 2, w=.007) for i in range(6)}}
CN = list(CP); C.atlas('coat', 2016, 1024, {q: (i % 8 / 8, i // 8 / 2, (i % 8 + 1) / 8, (i // 8 + 1) / 2, CP[q]) for i, q in enumerate(CN)}, rough=.85, bump=.5)
def page(p, d, n, L, w, keys, wt, bend=.10, side=0., cup=.22, m=9, gap=.0022, mirror=True):
    """A free feather in its own outline (no empty corners, the far model needs that). keys: picture on the side n looks to, picture on the other side."""
    d = unit(V(*d)); n = unit(V(*n) - d * (V(*n) @ d)); q = np.cross(d, n); op = [.68, .78][int(keys[0][-1])] - .14 if keys[0] and keys[0][:3] == 'ino' else None
    for tt, pre, g_ in ((np.r_[np.linspace(0, .84, m - 2), .94, 1.], '', gap),) if op is None else ((np.linspace(0, op, 6), '', gap), (np.r_[np.linspace(op - .03, .86, 4), .94, 1.], 't_', gap * 1.15)):
        t = tt; x = np.linspace(-1, 1, 3)[None] * (np.interp(t, *PRF) * .96)[:, None]; c_ = V(*p) + d * (t * L)[:, None] + n * (bend * L * t ** 2)[:, None] + q * (side * L * t ** 2)[:, None]; P = c_[:, None] + q * (w * x)[..., None] - n * (cup * w * x ** 2)[..., None]
        for key, s_, fl in ((keys[0], 1, False), (keys[1], -1, True)):
            if key: C.sheet(pre + key, P + n * g_ * s_, t[:, None], (x + 1) / 2, wt, mirror, flip=fl)
Cf = lambda a: lerp(D0, D1, smooth(0, 1, a)) if a <= 1 else lerp(D1, D2, smooth(0, 1, a - 1))
# ------ quills: nine at the hand, eight at the arm; the outer ones are still being drawn
for i in range(9): a = i / 8; p = lerp(WW + D0 * .10, WW, a ** .7); L = .60 + .10 * np.sin(PI * (a * .8 + .1)) - .05 * a; o_ = 'o' if i < 6 else ''; page(p - NRM * .0030 * i, Cf(a), NRM, L, .062, (f'in{o_ or "n"}{i % 2}', f'up{o_}{i % 2}'), [('wcR', 1.)], bend=-.10 - .05 * (1 - a), side=.05)
for i in range(8): a = i / 7; p = lerp(WW, lerp(SHL, WE, .55), a); page(p - NRM * (.027 + .0026 * i), Cf(1 + a * .85), NRM, .52 - .12 * a, .066, (f'inn{i % 2}', f'up{i % 2}'), [('wbR', 1.)] if a < .62 else [('waR', 1.)], bend=-.08, side=.03)
def armpt(s_): return (lerp(WW + D0 * .085, WW, s_ / .45), 'wcR', D0) if s_ < .45 else (lerp(WW, WE, (s_ - .45) / .75), 'wbR', unit(WW - WE)) if s_ < 1.2 else (lerp(WE, SHL, (s_ - 1.2) / .80), 'waR', unit(WE - SHL))
for row, (L, w, n_, o_, sh) in enumerate(((.30, .050, 13, .010, 0.), (.200, .040, 16, .016, -.004), (.125, .030, 22, .021, -.012), (.075, .022, 28, .024, -.021))):   # four rows of coverts, the last one lies over the arm itself
    for i in range(n_):
        a = (i + .5 * (row % 2)) / (n_ - .5); p, bn, ax = armpt(min(1.98, a * 2.)); d = unit(Cf(min(1.9, a * 1.95))); out = unit(d - ax * (d @ ax) * .6); l = L * (1 - .22 * a); r_ = .010 * smooth(1., 1.9, a * 2); f_ = o_ + r_
        page(p + NRM * f_ + out * sh, d, NRM, l, w, (f'inc{i % 2}', None), bn, bend=-.05, m=6); page(p - NRM * (f_ + .004) + out * sh, d, NRM, l, w, (f'inc{i % 2}', f'cov{(i + row) % 2}'), bn, bend=.03, m=6)
# ------ the writing: twelve signs out of his own world, nobody's script, one broad pen. No lone dots, no crescents, no combs: those look like real writing. Strokes (x right, y down, -1..1) and how fat each is
def spi(cx, cy, r0, r1, a0, turns, n=9): q = np.linspace(0, 1, n); a = a0 + q * turns * TAU; r = lerp(r0, r1, q); return [(cx + r_ * np.cos(a_), cy + r_ * np.sin(a_)) for r_, a_ in zip(r, a)]
ring_ = lambda r, a0, a1, n=11: [(r * np.cos(A_(q)) + .04 * r, r * .92 * np.sin(A_(q))) for q in np.linspace(a0, a1, n)]
SG = [([spi(-.42, .16, .07, .50, 2.2, 1.35, 11) + [(.10, -.30), (.46, -.02), (.96, -.36)], [(.12, .62), (.50, .34), (.94, .20)]], [1.15, .8]),   # spiral with a wake
      ([[(-.22, .52), (-.52, .02), (-.22, -.58), (.42, -.96)], [(-.22, .52), (.30, .30), (.55, -.28), (.42, -.96)], [(-.62, .98), (-.24, .54), (.02, .02), (.22, -.44)]], [.9, 1., .8]),   # feather
      ([[(-.95, -.15), (-.45, -.66), (.12, -.30), (.92, -.68)], [(-.72, .30), (-.25, -.12), (.25, .26), (.86, -.06)], [(-.45, .78), (-.05, .42), (.25, .72), (.66, .50)]], []),   # three waves
      ([ring_(.24, 20, 330), ring_(.58, 150, 440), ring_(.90, -60, 95), ring_(.90, 150, 255)], [.8, 1., 1., .8]),   # ripple rings
      ([spi(-.12, .22, .08, .56, 1., 1.35, 11), [(.18, -.42), (.38, -.74), (.82, -.94)], [(.52, -.06), (.76, -.24), (.98, -.62)], [(-.26, -.42), (-.24, -.74), (.08, -.99)]], [1.1, .62, .62, .62]),   # spiral that throws sparks
      ([[(-.42, .96), (-.34, .30), (-.10, -.22)], [(-.10, -.20), (.06, -.58), (.36, -.96)], [(-.40, .92), (.02, .30), (.52, .10), (.92, .44)]], [.7, 1.75, 1.]),   # reed
      ([[(-.98, -.22), (-.62, -.72), (-.18, -.42), (.02, .06)], [(.02, .06), (.20, -.48), (.62, -.80), (.98, -.40)], [(-.66, .42), (-.36, .14), (-.10, .36), (.02, .72)], [(.02, .72), (.16, .32), (.42, .08), (.70, .32)]], [1.1, 1.1, .8, .8]),   # wing beat
      ([[(-.10, .22), (-.42, -.18), (-.86, -.42)], [(.02, .10), (.06, -.42), (-.04, -.96)], [(.16, .22), (.52, -.10), (.92, -.24)], [(.04, .44), (.10, .70), (.04, .96)]], [1.2, 1.25, 1.2, .65]),   # footprint
      ([[(.02, -.62), (-.18, -.10), (-.44, .36), (-.06, .86), (.38, .42), (.18, -.06), (.02, -.62)], [(-.40, -.94), (-.52, -.42), (-.82, .16)], [(.36, -.96), (.52, -.42), (.84, .10)]], [1., .75, .75]),   # falling drop
      ([spi(-.36, .26, .06, .54, 2.2, 1.35, 11) + [(.22, -.22)] + spi(.50, -.50, .34, .06, 2.4, 1.15, 9)], [.9]),   # two swirls on one thread
      ([[(-.98, .46), (-.42, .30), (.02, -.24), (.40, -.74), (.86, -.50), (.80, -.04), (.46, -.10), (.50, -.34)], [(-.90, .86), (-.25, .64), (.35, .72), (.96, .36)]], [1.1, 1.]),   # breaking wave
      ([[(-.80, -.72), (.05, -.80), (.70, -.16), (.94, .92)], [(-.66, -.32), (.02, -.34), (.44, .18), (.54, .90)], [(-.52, .08), (-.06, .10), (.14, .46), (.14, .88)]], [1.15, 1., .85])]   # folded wing
def sign(k, u, v, done=1., fat=1.):
    """Field of one sign: 1 on the stroke, falls to 0 at its rim and below. done: how much of it is written."""
    st, fs = SG[k % len(SG)]; m = np.full(u.size, -9.); Q = np.c_[u.ravel(), v.ravel()]; tot = len(st)
    for i, p in enumerate(st):
        e_ = np.clip(done * tot - i, 0, 1)
        if e_ <= .3: continue   # a stroke just begun would be a dot
        c_ = catmull(np.array([np.r_[q, 0.] for q in p]), 420)[:max(20, int(420 * e_)), :2]; q = np.linspace(0, 1, len(c_)); wd = fat * (fs[i] if fs else 1.) * (.045 + .105 * np.sin(PI * q ** .75) ** 1.4 * (.75 + .25 * np.sin(q * 7 + k))); D, I = cKDTree(c_).query(Q); m = np.maximum(m, 1.5 - D / wd[I])
    return m.reshape(u.shape)
def goldink(m): core = smooth(.35, 1.15, m); cc = mix(X_('#3c1a02'), mix(X_('#e8940c'), X_('#ffe07a'), smooth(.8, 1.4, m)), core); return cc, np.clip(smooth(-.45, .15, m), 0, 1), cc * (core * 1.0)[..., None]
NS, NRW = 22, 9
def p_row(r):
    def fn(t, x):
        m = np.full(t.shape, -9.); g = np.random.default_rng(300 + r); w_ = t.shape[1] / NS; al = np.ones(t.shape); last = -1
        for j in range(NS):
            k = int(g.integers(len(SG))); k = (k + 1) % len(SG) if k == last else k; last = k; left = NS - 1 - j; sc, dy, r1, r2 = g.uniform(.78, .95), g.uniform(-.06, .06), g.random(), g.random()
            if r1 < (.05, .05, .05, .05, .05, .08, .16, .34, .58)[r]: continue
            i0, i1 = int(j * w_), int((j + 1) * w_); done = g.uniform(.35, .7) if (r2 < .12 or left < 2 or (left < 5 and r2 < .5)) else 1.; m[:, i0:i1] = sign(k, ((x[:, i0:i1] * NS - j) * 2 - 1) / sc, ((t[:, i0:i1] * 2 - 1) + dy) / sc, done, 1.12)
            if done < 1: al[:, i0:i1] = .75
        cc, a, e_ = goldink(m); return cc, a * al, e_ * al[..., None]
    return fn
C.atlas('signs', 2048, 1408, {**{f'row{r}': (0, r * .0655, 1, (r + 1) * .0655, p_row(r)) for r in range(NRW)}, **{f'sg{k}': ((k % 6) / 6, .60 + .20 * (k // 6), (k % 6 + 1) / 6, .80 + .20 * (k // 6), (lambda k: lambda t, x: goldink(sign(k, (x * 2 - 1) * 1.12, (t * 2 - 1) * 1.12, 1. if k % 5 != 4 else .62, .92)))(k)) for k in range(12)}}, rough=.7)
def wingpt(a, s_):   # a point over the inner side of the wing: a 0 (front quill) .. 1.85 (at the body), s_ metres out from the arm
    p = lerp(WW + D0 * .10, WW, a ** .7) if a < 1 else lerp(WW, lerp(SHL, WE, .55), a - 1); d = Cf(a); n = unit(NRM - d * (NRM @ d)); L = .60 if a < 1 else .60 - .14 * (a - 1); return p + d * s_ + n * (np.interp(s_, [0, .08, .20, .32, .42, .56, .72], [.046, .040, .032, .024, .016, .020, .050]) - .012 * smooth(1., 1.3, a) - (.10 * s_ ** 2 / L)) + np.cross(d, n) * .05 * s_ ** 2 / L * (a < 1)
for r in range(NRW):
    s_ = .085 + .068 * r; hi = min(1.80, 1.80 - .05 * max(0, r - 5)); a = np.linspace(hi, .02 + .01 * r, 60); c_ = np.array([wingpt(q, s_) for q in a]); l_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(c_, axis=0), axis=1))]; full = NS * .056
    if l_[-1] > full: a = np.interp(np.linspace(l_[-1] - full, l_[-1], 60), l_, a); l_ = np.linspace(0, full, 60)
    a_ = np.interp(np.linspace(0, l_[-1], 34), l_, a); P = np.array([[wingpt(q, s_ + y) for q in a_] for y in (.029, 0., -.029)]); x = 1 - (l_[-1] - np.linspace(0, l_[-1], 34)) / full; k1, k2 = smooth(.92, 1.08, a_), smooth(1.55, 1.70, a_); C.sheet(f'row{r}', P, np.array([[0.], [.5], [1.]]), np.tile(x, (3, 1)), [('wcR', np.tile(1 - k1, (3, 1))), ('wbR', np.tile(k1 * (1 - k2), (3, 1))), ('waR', np.tile(k1 * k2, (3, 1)))], mirror=True)
# ------ tail: half of it is there
for i, (a, L) in enumerate(((0, .52), (10, .52), (21, .48), (33, .42), (46, .34))):
    for s_ in ((1,) if i == 0 else (1, -1)):
        d = unit(V(s_ * np.sin(D2R(a)), -.30 - .04 * i, -np.cos(D2R(a)))); p = V(s_ * .010 * i, .962 + .004 * (3 - i), -.335 + .014 * i); n = unit(V(.25 * s_ * np.sin(D2R(a)), 1, .3)); t = np.r_[np.linspace(0, .84, 7), .94, 1.]; u_ = np.repeat(smooth(.1, .5, t)[:, None], 3, 1); k = 'draw' if (s_ < 0 and i > 1) or i == 4 else ('tl0' if (i + (s_ < 0)) % 2 == 0 else 'tl1'); page(p, d, n, L, .056, (k, k), [('tail0', 1 - u_), ('tail1', u_)], bend=-.20, side=-.08 * s_, mirror=False)
# ============================================================ body feathers in even rows, from the head down to the tail and the thighs
hsh = lambda P, k=0: np.modf(np.abs(np.sin(P @ V(127.1, 311.7, 74.7) + k * 19.19)) * 43758.5453)[0]
def nkpos(P): D, i = cKDTree(NV).query(P); return np.where((D < .125) & (P[:, 1] > 1.105) & (P[:, 2] > .16), np.maximum(i, .5) / 25., 0.), D
def ang(P): D, i = cKDTree(NV).query(P); T = unit3(np.gradient(NV, axis=0))[i]; d = P - NV[i]; w = np.cross(T, V(1, 0, 0)); return np.arctan2(d[:, 0], (d * w).sum(1))
def inkness(P):   # wet ink runs from the head into the neck: threads of unlike length, and single drops ahead of them
    s, _ = nkpos(P); a = ang(P); th = noise3(np.c_[np.cos(a) * 1.9, np.sin(a) * 1.9, s * .7], 2.4, 3); lo = .86 - 1.05 * np.clip(th - .24, 0, .72); return np.where(P[:, 1] > 1.80, 1., smooth(-.17, .10, s - lo) * smooth(.06, .24, s))
AX = catmull(list(NV[25:5:-4]) + [V(0, 1.215, .265), V(0, 1.105, .165), V(0, 1.045, .070), V(0, 1.010, -.060), V(0, .985, -.200), V(0, .952, -.370)], 400); AXL = np.r_[0, np.cumsum(np.linalg.norm(np.diff(AX, axis=0), axis=1))]; AXT = unit3(np.gradient(AX, axis=0)); NECKL = AXL[np.argmin(np.linalg.norm(AX - NV[4], axis=1))]
RP, RD, RS, RK = [], [], [], []
def ring(o, T, sp, k, e0, amax=PI, reach=.24, tag=0):
    e1 = unit(e0 - T * (e0 @ T)); e2 = np.cross(T, e1); e2 = e2 if e2[0] > 0 else -e2; q = np.linspace(.002, reach, 90); probe = field(ARR, o + e2 * q[:, None]); r = q[np.argmax(probe > 0)] if (probe > 0).any() else reach; n = max(3, int(round(amax * r * 1.05 / sp)))
    for j in range(n):
        th = (j + (.28 if k % 2 else .72)) / n * amax; w = e1 * np.cos(th) + e2 * np.sin(th); f_ = field(ARR, o + w * q[:, None])
        if not (f_ > 0).any(): continue
        p = o + w * q[np.argmax(f_ > 0)]
        if p[0] < .0015: p[0] = .0015
        RP.append(p); RD.append(T); RS.append(sp); RK.append(tag)
s_, k = .012, 0
while s_ < AXL[-1] - .01:
    i = min(np.searchsorted(AXL, s_), 399); f_ = s_ / AXL[-1]; sp = np.interp(s_, [0, NECKL * .5, NECKL, NECKL + .20, AXL[-1]], [.0108, .0128, .0185, .030, .036]); ring(AX[i], AXT[i], sp, k, V(0, .9, .45)); s_ += sp * .92; k += 1
for j in range(13):   # trousers: rings round the thigh, small below
    t = j / 12; o = lerp(LJ[0] + V(0, -.02, 0), LJ[1] + V(0, .012, 0), t); T = unit(LJ[1] - LJ[0]); sp = lerp(.029, .015, t); ring(o, T, sp, j, V(0, 0, 1), TAU, .12, 1)
RP, RD, RS, RK = np.array(RP), np.array(RD), np.array(RS), np.array(RK); ok = ~((RK == 0) & (np.min([seg_d(RP, x_, y_)[1] for x_, y_ in ((SHL, WE), (WE, WW))], 0) < .050) & (RP[:, 0] > .095)); thd = seg_d(RP, LJ[0], LJ[1])[1]; ok &= ~((RK == 0) & (RP[:, 1] < .885) & (thd < .058)); RP, RD, RS, RK = RP[ok], RD[ok], RS[ok], RK[ok]; RT_ = cKDTree(RP)
INK0 = inkness(RP); INKS = (lambda D, I: (INK0[I] * np.exp(-(D / .030) ** 2)).sum(1) / np.exp(-(D / .030) ** 2).sum(1))(*RT_.query(RP, k=24))
def inkat(P): D, I = RT_.query(P, k=4); w = np.exp(-(D / .015) ** 2) + 1e-9; return (INKS[I] * w).sum(1) / w.sum(1)
def keyof(P, tag):
    r1, r2 = hsh(P), hsh(P, 3); ik = np.clip(inkat(P) * 1.06 - .03 + .05 * (r2 - .5), 0, 1); z = smooth(-.10, -.34, P[:, 2]) * (tag == 0); k = np.array([f'iv{int(q * 5) % 5}' for q in r1]); k = np.where(z + .35 * (r2 - .5) > .55, np.where(r1 > .5, 'dk0', 'dk1'), k); k = np.where((tag == 1) & (P[:, 1] < .765 + .03 * (r2 - .5)), np.where(r1 > .5, 'dk0', 'dk1'), k)
    j = np.round(ik * 7).astype(int); k = np.where((j > 0) & (j < 7), np.char.add('ii', np.clip(j - 1, 0, 5).astype(str)), k); return np.where(j >= 7, np.where(r1 > .5, 'ink0', 'ink1'), k)
def rule(P, n):   # short soft rows without a gap on the neck, longer ones on the body
    _, i = RT_.query(P); sp, tg = RS[i], RK[i]; s, _ = nkpos(P); nk_ = smooth(.02, .30, s); L = sp * lerp(2.75, 3.5, nk_); L = np.where(s > .84, L * lerp(1, .62, smooth(.84, 1., s)), L); return dict(L=L, w=sp * lerp(.80, 1.02, nk_), d=RD[i] + np.where(tg[:, None] == 0, 1., 0.) * V(0, -.10, 0), lift=np.where(tg == 1, .05, lerp(.050, .016, nk_) - .9 * smooth(.80, .985, s) ** 2), key=keyof(P, tg))
sc0 = kit_.scatter; kit_.scatter = lambda v, f, size, seed: (RP.copy(), RS.copy()); FP = coatof(K, C, ARR, None, rule, base=.0022, res=.010, bow=.32, m=5, order=lambda P: -RT_.query(P)[1].astype(float)); kit_.scatter = sc0
# ============================================================ the line: out of the bill, over the brow, down the neck, into breast, wing and leg
def p_line(t, x): a = np.abs(2 * x - 1); cc = mix(mix(X_('#f09a0a'), X_('#ffe27a'), smooth(.34, .0, a)), X_('#3c1a02'), smooth(.46, .66, a)); return cc, smooth(1., .84, a), cc * smooth(.62, .40, a)[..., None]
def gull(t, x, k): u = 2 * x - 1; y = .42 - k * (.55 * np.abs(u) ** .8 - .75 * u * u); r = np.abs(t - y - .06 * u) / (.080 * (1.12 - np.abs(u))); cc = mix(X_('#4a2806'), X_('#f0a828'), smooth(.95, .45, r)); return cc, smooth(1.15, .85, r) * smooth(1., .93, np.abs(u)), cc * (.7 * smooth(.9, .3, r))[..., None]
C.atlas('gold', 512, 512, dict(line=(0, 0, .25, 1, p_line), gull0=(.25, 0, 1, .5, lambda t, x: gull(t, x, 1.)), gull1=(.25, .5, 1, 1, lambda t, x: gull(t, x, .55))))
bn_ = [q[0] for q in b.bones]; bi_ = {q: i for i, q in enumerate(bn_)}; pr_ = lambda q, c_: bi_[q[:-1] + c_] if q[-1] in 'LR' and q[:-1] + 'R' in bi_ else bi_[q]
def thread(pts, w, off, m=40, mirror=True, taper=(1, .35)):
    Q = catmull(np.array(pts), m)
    for i in range(10):
        Q = Q - forge_.grads(ARR, Q) * np.clip(field(ARR, Q) - off, -.03, .03)[:, None]
        if i < 9: Q[1:-1] = (Q[:-2] + 2 * Q[1:-1] + Q[2:]) / 4
    n = unit3(forge_.grads(ARR, Q)); W = forge_.skin(ARR, Q, len(bn_), np.array([[pr_(q, 'L'), pr_(q, 'R')] for q in bn_])); T = unit3(np.gradient(Q, axis=0)); S = np.cross(T, n); r = w * np.linspace(*taper, m)[:, None] * (.45 + 1.05 * np.sin(np.linspace(.4, 11, m)) ** 2)[:, None]; P = np.stack([Q - S * r, Q + n * r * .3, Q + S * r], 1); C.sheet('line', P, np.tile(np.linspace(0, 1, m)[:, None], (1, 3)), np.tile(np.linspace(0, 1, 3), (m, 1)), [(bn_[k], np.repeat(W[:, k:k + 1], 3, 1)) for k in range(len(bn_)) if W[:, k].max() > .01], mirror=mirror)
def nk(s_, a): i = int(s_ * 25); f_ = unit(np.cross(V(1, 0, 0), unit3(np.gradient(NV, axis=0))[i])); f_ = f_ if f_[2] > 0 else -f_; a = A_(a); return NV[i] + (V(np.sin(a), 0, 0) + f_ * np.cos(a)) * NR[i] * 1.1   # a: 0 front of the neck, 90 its side, 180 the nape
thread([nk(.86, 60), nk(.78, 85), nk(.64, 100), nk(.46, 60), nk(.30, 85), nk(.14, 60), V(.075, 1.05, .22)], .0044, .0062, m=70)
B0 = V(.010, 1.055, .265)   # here the line enters the breast
for pts, w in (((B0, V(.05, 1.085, .24), V(.085, 1.09, .17), V(.10, 1.05, .09), V(.10, 1.02, .00), V(.09, 1.03, -.09)), .0034), ((B0, V(-.045, 1.075, .24), V(-.085, 1.02, .17), V(-.10, 1.05, .08), V(-.095, 1.00, -.02)), .0031), ((B0, V(-.035, .955, .23), V(-.075, .925, .15), V(-.085, .92, .06), V(-.092, .885, .005)), .0034)): thread(pts, w, .0085, m=46, mirror=False, taper=(1.15, .3))
# ------ bill: crystal, dark where it grows out of the head, light where it writes
K.pal('claw', ['#1c1746', '#3a3178'], rough=.5); K.pal('bill', ['#17123a', '#3c2f86', '#8a6fdc', '#cbb6f6', '#ffe9b4'], glow=(.02, .55), rough=.22); K.pal('billlow', ['#17123a', '#35297a', '#7a5fd0', '#c0a8f0'], glow=(.02, .30), rough=.25)
for p, d in TOE: K.hard2([p - d * .006, p + d * .014 + UP * .003, p + d * .030 - UP * .005], [.0080, .0056, .0008], 'claw', 'bdR', n=8, seg=7)
BL = [(0, .005, .26), (0, -.005, .52), (0, -.085, .84), (0, -.255, 1.12), (0, -.500, 1.32)]; K.hard2([h(*q) for q in BL], [.0225, .0180, .0132, .0088, .0016], 'bill', 'head', mirror=False, n=40, seg=14, up=(1, 0, 0)); K.hard2([h(0, y - .058 + .020 * i / 3., z - .02) for i, (_, y, z) in enumerate(BL[:4])] + [h(0, -.445, 1.285)], [.0165, .0122, .0088, .0058, .0012], 'billlow', 'jaw', mirror=False, n=36, seg=12, up=(1, 0, 0)); TIP = h(0, -.505, 1.325)
# ============================================================ pose: the neck in a deep S over the page, one step forward
K.pose = dict(chest=[.06, 0, 0]); NT = [NK[0], V(-.015, 1.215, .335), V(-.045, 1.385, .420), V(-.085, 1.555, .480), V(-.150, 1.640, .590), V(-.205, 1.610, .670)]
o_ = (posed(K)['neck'] @ np.r_[NK[0], 1])[:3] - NK[0]; follow(K, NN, NK, [q + o_ for q in NT]); face(K, 'head', (-.52, -.46, .72))
K.pose.update(baL=[-.34, 0, 0], bbL=[.16, 0, 0], bcL=[-.02, 0, 0], bdL=[.20, 0, 0], baR=[.24, 0, 0], bbR=[.10, 0, 0], bcR=[-.10, 0, 0], bdR=[-.24, 0, 0], waL=[0, .06, .05]); K.lift = -.020
TP = onto(K, 'head', TIP); BP = onto(K, 'chest', B0 + V(0, 0, .012)); print('tip', TP.round(3), 'breast', BP.round(3), 'feet', {q: onto(K, 'bd' + q, LJ[3] * V(1 if q == 'R' else -1, 1, 1)).round(3) for q in 'RL'})
# ============================================================ the line in the air: one swing of the hand that never lifts, back into the writer itself
FL = []
def flour(pts, w, m, bone='head', taper=(.0, .3)):   # a broad nib: thick in one direction of the hand, a hair in the other, and pointed where it is lifted
    Q = catmull(np.array(pts), m); FL.append((0, Q)); T = unit3(np.gradient(Q, axis=0)); view = unit(V(.50, .10, .86)); S = unit3(np.cross(T, view)); ex = unit(np.cross(UP, view)); ey = np.cross(view, ex); s_ = np.linspace(0, 1, m); an = np.arctan2(T @ ey, T @ ex); r = w * (.17 + .83 * np.abs(np.sin(an - .95)) ** 1.6) * smooth(-.004, .05, s_) ** .7 * lerp(1, smooth(1.0, .62, s_), taper[1]); r = np.convolve(np.pad(r, 3, 'edge'), np.ones(7) / 7, 'valid'); r[0] = r[-1] = .0004; N_ = np.cross(S, T)
    for Sa, Sb in ((S, N_), (N_, S)): P = np.stack([Q - Sa * r[:, None], Q + Sb * r[:, None] * .25, Q + Sa * r[:, None]], 1); C.sheet('line', P, np.tile(s_[:, None], (1, 3)), np.tile(np.linspace(0, 1, 3), (m, 1)), bone(s_) if callable(bone) else bone, posed=True)   # crossed, so that it is there from every side
R_ = lambda x, y, z: TP + V(x, y, z)
two = lambda s_: [('head', np.repeat((1 - smooth(.35, .95, s_))[:, None], 3, 1)), ('chest', np.repeat(smooth(.35, .95, s_)[:, None], 3, 1))]
DN = np.linalg.inv(posed(K)['head'][:3, :3]) @ (-UP); K.pal('drop', ['#ffe27a', '#f0a014', '#b05c06'], glow=(.9, .45), rough=.35); K.hard2([TIP + DN * q for q in (-.010, .006, .022, .034, .041)], [.0022, .0052, .0108, .0092, .0010], 'drop', 'head', mirror=False, n=16, seg=12)   # the drop at the bill
flour([TP - UP * .038, R_(.03, -.10, .03), R_(.12, -.17, .02), R_(.25, -.12, -.03), R_(.30, .00, -.08), R_(.23, .08, -.12), R_(.15, .02, -.14), R_(.18, -.07, -.18), lerp(R_(.18, -.05, -.18), BP, .45) + V(.05, -.05, .02), lerp(TP, BP, .85) + V(.03, -.015, .03), BP], .0118, 150, bone=two, taper=(0, .25))
flour([R_(.12, -.17, .02), R_(.02, -.24, .08), R_(-.14, -.21, .13), R_(-.23, -.09, .14), R_(-.18, .01, .12), R_(-.09, -.03, .10), R_(-.12, -.11, .11)], .0092, 80, taper=(0, 1.))
# ------ strokes that came loose: a column of gold birds, from the writing and from the wing tips
def bird(p, s_, n, roll, bone, k): n = unit(V(*n)); u = unit(UP - n * n[1]); r = np.cross(u, n); u, r = u * np.cos(roll) + r * np.sin(roll), r * np.cos(roll) - u * np.sin(roll); X = np.linspace(-1, 1, 3); C.sheet(f'gull{k}', np.array([[V(*p) + r * q * s_ + u * g * s_ * .55 - n * abs(q) * s_ * .25 for q in X] for g in (1, -1)]), np.array([[0.], [1.]]), (X[None] + 1) / 2, bone, posed=True)
def asign(p, s_, n, roll, bone, k): n = unit(V(*n)); u = unit(UP - n * n[1]); r = np.cross(u, n); u, r = u * np.cos(roll) + r * np.sin(roll), r * np.cos(roll) - u * np.sin(roll); r = -r; C.sheet(f'sg{k}', np.array([[V(*p) + r * q * s_ + u * g * s_ - n * abs(q) * s_ * .18 for q in (-1, 0, 1)] for g in (1, -1)]), np.array([[0.], [1.]]), np.array([[0., .5, 1.]]), bone, posed=True)
tpR, tpL = [onto(K, 'wc' + q, (WW + D0 * .60) * V(1 if q == 'R' else -1, 1, 1)) for q in 'RL']; print('wing tips', tpR.round(2), tpL.round(2)); ai = 0
ARC = [([tpR + V(.02, .10, .10), tpR + V(-.22, .20, .24), V(.22, tpR[1] + .10, .42), V(-.08, tpR[1] - .06, .46), V(-.36, tpR[1] + .02, .40)], 9, .076, .026, 4), ([tpR + V(.16, -.12, .10), tpR + V(.30, -.42, .22), tpR + V(.26, -.76, .40), tpR + V(.06, -1.04, .58)], 8, .068, .032, 0), ([tpL + V(-.12, -.06, .10), tpL + V(-.24, -.38, .24), tpL + V(-.18, -.72, .44)], 5, .060, .032, 0)]   # path, how many, half size first and last, how many of the last are birds
AS = []
for j, (pts, n_, z0, z1, nb) in enumerate(ARC):
    q_ = np.linspace(0, 1, n_); Q = catmull(np.array(pts), 100); bns = [f'orb{"abc"[j]}{i}' for i in range(2)]
    for i, bb in enumerate(bns): B(bb, 'chest', Q[30 + 40 * i])
    for i, q in enumerate(q_): g = np.random.default_rng(70 + ai); AS.append(dict(p=Q[int(q * 99)] + g.uniform(-.05, .05, 3), z=lerp(z0, z1, q ** .8) * g.uniform(.82, 1.15), n=(np.sin(A_(30 + g.uniform(-28, 28))), g.uniform(-.1, .2), .86), bird=i >= n_ - nb, bone=bns[int(q > .5)], roll=g.uniform(-.5, .5), i=ai)); ai += 1
SX, SY = unit(V(np.cos(A_(30)), 0, -np.sin(A_(30)))), UP; scr = lambda p: np.array([np.asarray(p) @ SX, np.asarray(p) @ SY]).T; ob = []   # seen from the hero view each one stands free: away from each other, from the wings, the head and the line
for sd in (1, -1):
    pt = scr([onto(K, ('wc' if a < 1 else 'wb' if a < 1.6 else 'wa') + 'RL'[sd < 0], wingpt(a, s_) * V(sd, 1, 1)) for a in np.linspace(0, 1.8, 24) for s_ in np.linspace(.02, .76 if sd > 0 else .70, 12)]); ob.append((pt, .055, scr(onto(K, 'wc' + 'RL'[sd < 0], (WW + D1 * .18) * V(sd, 1, 1)))))
ob.append((scr([lerp(onto(K, 'head', HC), TP, q) for q in np.linspace(-.3, 1, 12)]), .07, None)); ob.append((scr([o[1].reshape(-1, 3)[k] for o in FL for k in range(0, len(o[1].reshape(-1, 3)), 5)]), .035, None))
xy = scr([o['p'] for o in AS]); xy0 = xy.copy(); zz = np.array([o['z'] * (1.25 if o['bird'] else 1.) for o in AS])
for it in range(900):
    mv = .004 * (xy0 - xy)
    for a in range(len(xy)):
        d = xy[a] - xy; r_ = np.linalg.norm(d, axis=1) + 1e-6; over = np.clip(1.55 * (zz + zz[a]) - r_, 0, None); over[a] = 0; mv[a] += (d / r_[:, None] * over[:, None]).sum(0) * .3
        for pt, pad, cen in ob:
            d = xy[a] - pt; r_ = np.linalg.norm(d, axis=1); k = r_.argmin(); o_ = pad + 1.2 * zz[a] - r_[k]
            if o_ > 0: u = xy[a] - cen if cen is not None else d[k]; mv[a] += u / (np.linalg.norm(u) + 1e-6) * o_ * .3
    xy = xy + mv
gapm = min((np.linalg.norm(xy[a] - xy[c_]) - zz[a] - zz[c_]) for a in range(len(xy)) for c_ in range(a)); print('air signs: smallest gap', round(float(gapm), 3), 'moved', np.linalg.norm(xy - xy0, axis=1).round(2))
for o, m_ in zip(AS, xy - xy0):
    p = o['p'] + SX * m_[0] + SY * m_[1]
    if o['bird']: bird(p, o['z'] * 1.25, o['n'], -.3 + o['roll'] * .4, o['bone'], o['i'] % 2)
    else: asign(p, o['z'], o['n'], o['roll'], o['bone'], (o['i'] * 5 + 1) % 12)
if os.environ.get('LAYOUT'): sys.exit()
# ============================================================ skin
UC = {}; CK = lambda z: '#1c1746' if z[:3] == 'ink' else irc((int(z[2]) + 1) / 7) if z[:2] == 'ii' else dict(iv='#eee3cc', dk='#c4b6cc')[z[:2]]
def m_under(A, N, q, P):
    if not UC: UC['c'] = np.array([X_(CK(z)) for z in keyof(RP, RK)]) * .86; UC['t'] = RT_
    D, I = UC['t'].query(A, k=8); w = np.exp(-(D / .020) ** 2) + 1e-9; return smooth(.075, .045, D[:, 0]), (UC['c'][I] * w[..., None]).sum(1) / w.sum(1)[:, None], 0.
def m_ink(A, N, q, P): B_ = np.c_[np.abs(A[:, 0]), A[:, 1:]]; return np.where(B_[:, 1] > 1.80, 1., inkat(B_) * smooth(.06, .24, nkpos(B_)[0])), ramp(['#0f0b26', '#1c1746', '#2c2462'], np.clip(.35 + .4 * N[:, 1] + .7 * (noise3(P, 26., 3) - .5), 0, 1)), 0.
def m_arm(A, N, q, P): d = np.min([seg_d(A, x_, y_)[1] for x_, y_ in ((SHL, WE), (WE, WW), (WW, WW + D0 * .1))], 0); s = N @ NRM; c = mix(np.tile(X_('#efe4ce'), (len(A), 1)), X_('#1c1746'), smooth(-.05, .15, s)); return smooth(.055, .040, d) * smooth(.115, .140, A[:, 0]), c, 0.
def m_leg(A, N, q, P): return smooth(.735, .705, A[:, 1] + .02 * (noise3(P, 30., 2) - .5)), ramp(['#16113a', '#221b56', '#3a3084'], np.clip(.4 + .7 * (noise3(P, 40., 2) - .5) + .28 * np.sin(A[:, 1] * 420 + 2 * np.sin(A[:, 0] * 90)), 0, 1)), 0.
def m_lore(A, N, q, P): return smooth(.045, .015, np.abs(q[:, 1] - .03 + .05 * (np.abs(q[:, 0]) - .1))) * smooth(.14, .22, q[:, 2]) * smooth(.40, .30, q[:, 2]) * .7, '#8455d6', .10   # violet light where the bill grows out of the ink
K.coat('#e6dac2', '#dccfb4', '#ece0c8', 'hide', .020, .10, marks=[m_under, m_arm, m_leg, m_ink, m_lore], tone=.06, gap=.25, rough=.62)
def lift_(u, v, g): return mix(g, X_('#8455d6'), .30 * smooth(.2, .9, v))
iris_paint(['#fff0c0', '#ffcf62', '#ec9a2c', '#8a3a6a', '#2a1a4a'], pupil=.38, edge=.035, light=(-.30, .20), glint=.60, flecks=0, glow=.75, extra=lift_)
from wonder import wonder
wonder(K, power=tuple(TIP), reach=.5, colors=['#1c1746', '#e9b949', '#fff3cf'])
K.save(res=.0048, tris=30000, head_tex=1.8)
import json; j_ = json.load(open(sys.argv[1] + '.json')); j_.update(whole=['tips', 'signs'], lid='#120e2a'); json.dump(j_, open(sys.argv[1] + '.json', 'w'))
