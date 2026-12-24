"""MAGIC 11. IBISCRIBE, the Scribe of the First Spells. Size 1.7 m.
ONE IDEA: an ibis that is still writing itself. From the crystal bill one line of gold runs into its own breast and fills in feather after feather; what the line has not reached yet (a leg, half the tail, the wing tips, a part of the breast) is only drawn on pale paper.
BODY: a long calm drop of layered vellum, ivory outside, midnight in the wings; the bare head is wet ink, and it runs up the slim neck in drops and threads until it has turned into feathers.
CANNOT BE: it stands on a leg that is not finished. Strokes that came loose fly after it as a column of small gold birds.
IBIS: long down-curved bill, bare dark head, thin neck in an S, knobbly dark legs, both on the ground, one step ahead. FACE: narrow, exact, dangerous to a mistake.
Differs from sky_03 (folded white paper, a dancer on one leg): nothing here is folded, all is soft, layered and written.
Its ring: the line without an end. Colour: 60 ivory, 25 midnight, 10 gold, 5 violet; only the line glows.
Power: the tip of the bill, where the line comes from (Underline, The First Sentence).

STATE, 24 December (paused by order). Version 2 builds (35,650 triangles) but NO PICTURE OF IT HAS BEEN SEEN. "written" = in the script, not judged by eye yet.
 1. Neck long, slim, S; ink runs up in drops and threads, no border ....... written, open to check
 2. Longer calm drop body, feathers in even rows, small in front .......... written, open to check
 3. One flowing pen stroke with a few hairs per feather, no zigzag ........ written, open to check
 4. Bigger "writing itself": left leg from the knee, part of the breast,
    half the tail only drawn on pale paper; line enters the breast ....... written, open to check
 5. Legs: knobs, slight bend, slimmer below ............................... written, open to check
 6. Covert feathers instead of white pillows at the wrist ................. written, open to check
 7. Eye a third larger, with light ........................................ written, open to check
 8. Walk: foldMove 0 to 0.3; bite: wings pass through each other .......... OPEN (idea: foldIdle 0, foldMove 0; acts bite -> peckdown; W/magic_11_new/motion_line.json still has foldMove 0.6)
 9. Far model: whole ["pages", "drawnleg"], feathers cut to their outline .. written, open to check with far=1
10. Line and gold birds with a dark rim, deeper gold ...................... written, open to check
Next: full build, look, then parity and motion sheet. Version 1 is kept in the artist's scratchpad (magic_11.v1.py, keep/m11)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from magickit2 import *
GLOW = '#e9b949'
K = Beast('magic_11'); b = K.b; B = b.bone; K.alive = .05; K.shade = (.66, .60, .74); X_ = hexc; UP = V(0, 1, 0); A_ = D2R
K.H = H = .30; K.hc = HC = V(0, 1.800, .425); K.S, K.L = .98, .5; h = K.h; e, c = K._e, K._c
NK = [V(0, 1.10, .200), V(0, 1.235, .305), V(0, 1.405, .325), V(0, 1.565, .290), V(0, 1.700, .300), V(0, 1.775, .365)]; NN = ['neck', 'neck1', 'neck2', 'neck3', 'neck4']; SHL = V(.088, 1.110, .070)
for n, p, a in (('root', None, V(0, 0, 0)), ('hips', 'root', V(0, .985, -.120)), ('spine', 'hips', V(0, 1.000, -.030)), ('chest', 'spine', V(0, 1.035, .090))): B(n, p, a)
for i, q in enumerate(NN): B(q, NN[i - 1] if i else 'chest', NK[i])
for n, p, a in (('head', 'neck4', NK[5]), ('jaw', 'head', h(0, -.06, .22)), ('tail0', 'hips', V(0, .960, -.330)), ('tail1', 'tail0', V(0, .935, -.450))): B(n, p, a)
K.nk = [NK[0], HC]; K.nb = NK[0]
# ============================================================ body: one long drop, slim neck
b.ell('chest', V(0, 1.030, .080), (.104, .118, .185), .10); b.ell('spine', V(0, 1.005, -.060), (.098, .103, .230), .10); b.cap('hips', V(0, .985, -.160), V(0, .950, -.390), .082, .020, .08)
NV = catmull(NK, 26); NR = np.interp(np.linspace(0, 1, 26), [0, .12, .30, .55, .80, 1], [.088, .062, .041, .031, .029, .033])
for i in range(25): b.cap(NN[i // 5], NV[i], NV[i + 1], NR[i], NR[i + 1], .018 if i > 4 else .07)
e('head', (0, .015, -.02), (.160, .160, .235), .06); e('head', (0, .055, .080), (.115, .110, .170), .06); c('head', (0, -.005, .13), (0, -.030, .34), .114, .080, .06); e('head', (.078, .076, .100), (.074, .050, .110), .05)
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
WE, WW = V(.265, 1.330, -.120), V(.375, 1.560, .010)
for n, p, a in (('wa', 'chest', SHL), ('wb', 'wa', WE), ('wc', 'wb', WW)): K.pair(n, p, a)
b.cap('waR', SHL, WE, .038, .024, .03); b.cap('wbR', WE, WW, .023, .017, .010); D0 = unit(V(.42, .90, .10)); D1 = unit(V(.40, .30, -.86)); D2 = unit(V(.10, -.22, -.97)); b.cap('wcR', WW, WW + D0 * .10, .017, .008, .008)
K.freeze(); ARR = b.arrays(); NRM = unit(np.cross(D1, D0)); NRM = NRM if NRM[0] > 0 else -NRM   # NRM: the side that looks out and forward, the inside of the wing
KNEE = .668; wg0 = kit_.write_glb
def write_cut(path, bones, parts, quality=90):   # the left leg is not finished: the skin ends under its feathers, the drawn leg takes over
    for p in parts:
        if p['name'] in C.pics or p['name'] == 'eye': continue
        ce = np.asarray(p['v'])[p['f']].mean(1); p['f'] = p['f'][~((ce[:, 0] < -.01) & (ce[:, 1] < KNEE) & (np.abs(ce[:, 2]) < .30))]
    wg0(path, bones, [p for p in parts if len(p['f'])], quality)
kit_.write_glb = write_cut; C = Cloth(K)
# ============================================================ paint: vellum, ink and the pen
PAPER = '#eee3c8'
def pen(t, x, seed, asp, hairs=6, w=.006, a=.10, end=.86):
    """One stroke along the quill in one go, swelling and thinning, with a few hairs that leave it. No two alike: the seed is the hand. asp: half width / length of the feather."""
    g = np.random.default_rng(seed * 977 + 13); ts = np.linspace(.03, end * g.uniform(.86, 1.), 90); ph, f1 = g.uniform(0, 6.28), g.uniform(3.2, 5.6); us = a * (np.sin(ts * f1 + ph) - np.sin(ph) * (1 - ts)) * smooth(0, .3, ts); Q = np.c_[(2 * x - 1).ravel() * asp, t.ravel()]; m = np.zeros(t.size)
    def stroke(u_, t_, wd): D, I = cKDTree(np.c_[u_ * asp, t_]).query(Q, workers=-1); return np.exp(-(D / np.maximum(wd[I], 1e-5)) ** 2)
    m = stroke(us, ts, w * (.55 + .75 * np.sin(ts / ts[-1] * PI) ** .7 * (.7 + .3 * np.sin(ts * 11 + ph))))
    for k in range(hairs):
        i = int(lerp(10, 74, (k + g.uniform(.1, .9)) / hairs)); sd = (1 if k % 2 else -1) * (1 if g.random() > .15 else -1); q = np.linspace(0, 1, 40); L = g.uniform(.42, .78); m = np.maximum(m, .85 * stroke(us[i] + sd * L * q ** g.uniform(.75, 1.05), ts[i] + g.uniform(.10, .20) * q ** 1.25 + .012 * np.sin(q * 5 + ph), w * .55 * (1.05 - q) ** .6))
    return m.reshape(t.shape)
PRF = ([0, .06, .22, .55, .82, .94, 1], [.20, .46, .84, 1., .80, .46, .03])
def p_page(cols, ink, glow, seed, asp, hairs=6, w=.006, open_=None, rimg=0., gl=.6, drip=None):
    """One feather: soft barbs, a shaded edge, one stroke of the pen. open_: from there on only drawn, on pale paper; where the ink has just arrived it is still wet. drip: ink that runs down from the root."""
    def fn(t, x):
        u = 2 * x - 1; W = np.interp(t, *PRF) * .94; d = np.abs(u) / np.maximum(W, .02); bar = .5 + .5 * np.sin((np.abs(u) * 1.6 - t * 6) * 26); n1 = nz(t, x, 6, 3, seed, 3); li = pen(t, x, seed, asp, hairs, w) * smooth(1., .90, d); cc = R3(cols, np.clip(t + .16 * (n1 - .5), 0, 1)) * (.94 + .08 * bar)[..., None]; cc = cc * (1 - .20 * smooth(.25, .0, t) - .16 * np.exp(-((d - 1.0) / .09) ** 2) * (d < 1.02))[..., None]
        if drip: k_ = nz(t * .6, x, 1.2, 7, seed + 40, 2); r_ = smooth(.05, -.05, t - (.18 + 1.25 * np.clip(k_ - .28, 0, 1))); cc = mix(cc, R3(drip, .3 + .6 * t), r_)
        ed = rimg * np.exp(-((d - .95) / .05) ** 2) * (d < 1.02) * smooth(0, .15, t); k = np.clip(np.maximum(.92 * li, ed), 0, 1); cc = mix(cc, X_(ink), k); a = smooth(1.02, .96, d); em = X_(ink)[None, None] * (k * glow)[..., None]
        if open_ is not None:
            fr = open_ + .22 * (nz(t * .3, x, 1, 5, seed + 9, 2) - .5) + .03 * bar; f_ = smooth(-.035, .035, t - fr); wet = np.exp(-((t - fr) / .045) ** 2) * (d < .97); out = np.exp(-((d - .93) / .05) ** 2) * (d < 1.05); hat = np.exp(-(np.sin((np.abs(u) * 1.5 - t * 6) * 13) / .20) ** 2) * (d < .9) * smooth(.9, .3, d) * .55; wire = np.clip(np.maximum.reduce([out, li, hat, np.exp(-(u / .035) ** 2) * .8]), 0, 1)
            pap = X_(PAPER) * (.96 + .06 * n1)[..., None]; hot = mix(X_('#8a5410'), X_('#e2a02c'), smooth(.35, 1., wire)); cc = mix(cc, mix(pap, hot, wire), f_); a = a * (1 - f_) + f_ * np.clip(wire * .97 + .50 * (d < 1), 0, 1) * smooth(1.05, .97, d); em = em * (1 - f_)[..., None] + (hot * wire[..., None] * gl + pap * .05) * f_[..., None]; ww = np.clip(wet * (.35 + .65 * bar), 0, 1); cc = mix(cc, X_('#ffd878'), .85 * ww); em = em + X_('#ffc24a') * (.75 * ww)[..., None]
        return cc, a, em, 1.6 * (1 - d ** 2) + .5 * bar + 1.4 * li
    return fn
IV = ['#dccbab', '#f1e6d0', '#fbf6ea', '#fdf9f0']; MN = ['#141030', '#1c1746', '#2a2468', '#40359a']; IK = ['#0f0b26', '#1c1746', '#2c2462']; GI, GN = '#b07c28', '#f0b43c'; cell = lambda i, n, t0, t1, p: (i / n, t0, (i + 1) / n, t1, p)
C.atlas('pages', 2048, 2048, {**{q: cell(i, 8, 0, .56, p) for i, (q, p) in enumerate((('up0', p_page(IV, GI, .06, 1, .11, 7)), ('up1', p_page(IV, GI, .06, 2, .11, 6)), ('upo0', p_page(IV, GI, .06, 3, .10, 7, open_=.44)), ('upo1', p_page(IV, GI, .06, 4, .10, 6, open_=.56)), ('inn0', p_page(MN, GN, .55, 5, .11, 7, rimg=.30)), ('inn1', p_page(MN, GN, .55, 6, .11, 6, rimg=.30)), ('ino0', p_page(MN, GN, .55, 7, .10, 7, open_=.44, rimg=.3, gl=.8)), ('ino1', p_page(MN, GN, .55, 8, .10, 6, open_=.56, rimg=.3, gl=.8))))},
    **{q: cell(i, 8, .56, 1, p) for i, (q, p) in enumerate((('draw', p_page(IV, GN, .1, 9, .12, 8, w=.008, open_=-.2)), ('tl0', p_page(['#cdbfae', '#e4d8c8', '#f6eddc', '#cfc0dc', '#5a4c9c'], GI, .06, 10, .12, 7, w=.007, open_=.62)), ('tl1', p_page(['#cdbfae', '#e4d8c8', '#f6eddc'], GI, .06, 11, .12, 7, w=.007, open_=.40)), ('cov0', p_page(IV, GI, .05, 12, .17, 5, w=.008)), ('cov1', p_page(IV, GI, .05, 13, .17, 4, w=.008)), ('inc0', p_page(['#1c1746', '#2a2468', '#4a3da0'], GN, .40, 14, .17, 4, w=.008)), ('inc1', p_page(['#1c1746', '#2a2468', '#4a3da0'], GN, .40, 15, .17, 5, w=.008)), ('ledge', p_page(['#e4d8c0', '#f4ecdc'], GI, .0, 16, .3, 2, w=.006))))}}, rough=.8, bump=.5)
CP = {**{f'iv{i}': p_page(['#cfbd9b', '#ecdfc6', '#f8f1e2', '#fdf9f0'], GI, .03, 20 + i, .34, 4 if i % 2 else 3, w=.011) for i in range(5)}, **{f'dk{i}': p_page(['#b8a8b4', '#cfc0d4', '#ddd2e4', '#9486c8'], GI, .03, 26 + i, .34, 3, w=.010) for i in range(2)}, **{f'ink{i}': p_page(IK + ['#33296e'], '#6a4a8c', .0, 29 + i, .34, 2, w=.008) for i in range(2)}, **{f'ii{i}': p_page(['#e0d2b6', '#f1e6d0', '#fbf6ea'], GI, .02, 32 + i, .34, 2, w=.009, drip=IK) for i in range(3)}, 'dr0': p_page(IV, GN, .1, 36, .34, 4, w=.014, open_=-.2, gl=.35), 'dr1': p_page(IV, GN, .1, 37, .34, 3, w=.014, open_=-.2, gl=.35), 'wt0': p_page(IV, '#d89a2c', .3, 38, .34, 4, w=.013, open_=.50, gl=.4)}
CN = list(CP); C.atlas('coat', 2016, 1024, {q: (i % 8 / 8, i // 8 / 2, (i % 8 + 1) / 8, (i // 8 + 1) / 2, CP[q]) for i, q in enumerate(CN)}, rough=.85, bump=.5)
def page(p, d, n, L, w, keys, wt, bend=.10, side=0., cup=.22, m=9, gap=.0022, mirror=True):
    """A free feather in its own outline (no empty corners, the far model needs that). keys: picture on the side n looks to, picture on the other side."""
    d = unit(V(*d)); n = unit(V(*n) - d * (V(*n) @ d)); q = np.cross(d, n); t = np.r_[np.linspace(0, .84, m - 2), .94, 1.]; x = np.linspace(-1, 1, 3)[None] * (np.interp(t, *PRF) * .96)[:, None]; c_ = V(*p) + d * (t * L)[:, None] + n * (bend * L * t ** 2)[:, None] + q * (side * L * t ** 2)[:, None]; P = c_[:, None] + q * (w * x)[..., None] - n * (cup * w * x ** 2)[..., None]
    for key, s_, fl in ((keys[0], 1, False), (keys[1], -1, True)):
        if key: C.sheet(key, P + n * gap * s_, t[:, None], (x + 1) / 2, wt, mirror, flip=fl)
Cf = lambda a: lerp(D0, D1, smooth(0, 1, a)) if a <= 1 else lerp(D1, D2, smooth(0, 1, a - 1))
# ------ quills: nine at the hand, eight at the arm; the outer ones are still being drawn
for i in range(9): a = i / 8; p = lerp(WW + D0 * .10, WW, a ** .7); L = .60 + .10 * np.sin(PI * (a * .8 + .1)) - .05 * a; o_ = 'o' if i < 6 else ''; page(p - NRM * .0030 * i, Cf(a), NRM, L, .062, (f'in{o_ or "n"}{i % 2}', f'up{o_}{i % 2}'), [('wcR', 1.)], bend=-.10 - .05 * (1 - a), side=.05)
for i in range(8): a = i / 7; p = lerp(WW, lerp(SHL, WE, .55), a); page(p - NRM * (.027 + .0026 * i), Cf(1 + a * .85), NRM, .52 - .12 * a, .066, (f'inn{i % 2}', f'up{i % 2}'), [('wbR', 1.)] if a < .62 else [('waR', 1.)], bend=-.08, side=.03)
def armpt(s_): return (lerp(WW + D0 * .085, WW, s_ / .45), 'wcR', D0) if s_ < .45 else (lerp(WW, WE, (s_ - .45) / .75), 'wbR', unit(WW - WE)) if s_ < 1.2 else (lerp(WE, SHL, (s_ - 1.2) / .80), 'waR', unit(WE - SHL))
for row, (L, w, n_, o_, sh) in enumerate(((.30, .050, 13, .010, 0.), (.200, .040, 16, .016, -.004), (.125, .030, 22, .021, -.012), (.075, .022, 28, .024, -.021))):   # four rows of coverts, the last one lies over the arm itself
    for i in range(n_):
        a = (i + .5 * (row % 2)) / (n_ - .5); p, bn, ax = armpt(min(1.98, a * 2.)); d = unit(Cf(min(1.9, a * 1.95))); out = unit(d - ax * (d @ ax) * .6); l = L * (1 - .22 * a); r_ = .010 * smooth(1., 1.9, a * 2); f_ = o_ + r_
        page(p + NRM * f_ + out * sh, d, NRM, l, w, (f'inc{i % 2}', None), bn, bend=-.05, m=6); page(p - NRM * (f_ + .004) + out * sh, d, NRM, l, w, (None, f'cov{(i + row) % 2}'), bn, bend=.03, m=6)
# ------ tail: half of it is there
for i, (a, L) in enumerate(((0, .52), (10, .52), (21, .48), (33, .42), (46, .34))):
    for s_ in ((1,) if i == 0 else (1, -1)):
        d = unit(V(s_ * np.sin(D2R(a)), -.30 - .04 * i, -np.cos(D2R(a)))); p = V(s_ * .010 * i, .962 + .004 * (3 - i), -.335 + .014 * i); n = unit(V(.25 * s_ * np.sin(D2R(a)), 1, .3)); t = np.r_[np.linspace(0, .84, 7), .94, 1.]; u_ = np.repeat(smooth(.1, .5, t)[:, None], 3, 1); k = 'draw' if (s_ < 0 and i > 1) or i == 4 else ('tl0' if (i + (s_ < 0)) % 2 == 0 else 'tl1'); page(p, d, n, L, .056, (k, k), [('tail0', 1 - u_), ('tail1', u_)], bend=-.20, side=-.08 * s_, mirror=False)
# ============================================================ body feathers in even rows, from the head down to the tail and the thighs
hsh = lambda P, k=0: np.modf(np.abs(np.sin(P @ V(127.1, 311.7, 74.7) + k * 19.19)) * 43758.5453)[0]
def nkpos(P): D, i = cKDTree(NV).query(P); return np.where((D < .125) & (P[:, 1] > 1.105) & (P[:, 2] > .16), np.maximum(i, .5) / 25., 0.), D
def ang(P): D, i = cKDTree(NV).query(P); T = unit3(np.gradient(NV, axis=0))[i]; d = P - NV[i]; w = np.cross(T, V(1, 0, 0)); return np.arctan2(d[:, 0], (d * w).sum(1))
def inkness(P):   # wet ink runs from the head into the neck: threads of unlike length, and single drops ahead of them
    s, _ = nkpos(P); a = ang(P); th = noise3(np.c_[np.cos(a) * 1.7, np.sin(a) * 1.7, s * .9], 2.1, 3); lo = .93 - 1.05 * np.clip(th - .22, 0, .72); drop = smooth(.66, .72, noise3(P, 17., 2)) * smooth(lo - .26, lo - .06, s); return np.where(P[:, 1] > 1.70, 1., np.maximum(smooth(-.035, .035, s - lo), drop) * (s > .1))
BRP = V(.0, .985, .215)
def drawn(P): return smooth(1.12, .88, np.linalg.norm((P - BRP) / V(.105, .115, .16), axis=1) + .55 * (noise3(P, 9., 3) - .5))      # the part of the breast that is only drawn yet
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
    i = min(np.searchsorted(AXL, s_), 399); f_ = s_ / AXL[-1]; sp = np.interp(s_, [0, NECKL * .5, NECKL, NECKL + .20, AXL[-1]], [.0135, .0165, .022, .031, .036]); ring(AX[i], AXT[i], sp, k, V(0, .9, .45)); s_ += sp * .92; k += 1
for j in range(13):   # trousers: rings round the thigh, small below
    t = j / 12; o = lerp(LJ[0] + V(0, -.02, 0), LJ[1] + V(0, .012, 0), t); T = unit(LJ[1] - LJ[0]); sp = lerp(.029, .015, t); ring(o, T, sp, j, V(0, 0, 1), TAU, .12, 1)
RP, RD, RS, RK = np.array(RP), np.array(RD), np.array(RS), np.array(RK); ok = ~((RK == 0) & (np.min([seg_d(RP, x_, y_)[1] for x_, y_ in ((SHL, WE), (WE, WW))], 0) < .034) & (RP[:, 0] > .11)); thd = seg_d(RP, LJ[0], LJ[1])[1]; ok &= ~((RK == 0) & (RP[:, 1] < .885) & (thd < .058)); RP, RD, RS, RK = RP[ok], RD[ok], RS[ok], RK[ok]; RT_ = cKDTree(RP)
def keyof(P, tag):
    r1, r2 = hsh(P), hsh(P, 3); ik = inkness(P); ik2 = inkness(P - .012 * unit(V(0, -1, -.2))); dr = drawn(P) * (tag == 0); z = smooth(-.10, -.34, P[:, 2]) * (tag == 0); k = np.array([f'iv{int(q * 5) % 5}' for q in r1]); k = np.where(z + .35 * (r2 - .5) > .55, np.where(r1 > .5, 'dk0', 'dk1'), k); k = np.where((tag == 1) & (P[:, 1] < .765 + .03 * (r2 - .5)), np.where(r1 > .5, 'dk0', 'dk1'), k)
    k = np.where(dr > .25, 'wt0', k); k = np.where(dr > .55, np.where(r1 > .5, 'dr0', 'dr1'), k); k = np.where((ik > .15) | (ik2 > .5), np.char.add('ii', (r1 * 2.99).astype(int).astype(str)), k); return np.where(ik > .55, np.where(r1 > .5, 'ink0', 'ink1'), k)
def rule(P, n):
    _, i = RT_.query(P); sp, tg = RS[i], RK[i]; s, _ = nkpos(P); L = sp * 2.75; L = np.where(s > .80, L * smooth(1.02, .80, s), L); L = np.where((s > .86) & (hsh(P, 5) < (s - .86) / .13), 0, L); return dict(L=L, w=sp * .80, d=RD[i] + np.where(tg[:, None] == 0, 1., 0.) * V(0, -.10, 0), lift=np.where(tg == 1, .05, .055), key=keyof(P, tg))
sc0 = kit_.scatter; kit_.scatter = lambda v, f, size, seed: (RP.copy(), RS.copy()); FP = coatof(K, C, ARR, None, rule, base=.0025, res=.010, bow=.25, m=5, order=lambda P: -RT_.query(P)[1].astype(float)); kit_.scatter = sc0
# ============================================================ the drawn leg: paper that already carries, and the pen lines round it
def p_leg(t, x):
    a = np.abs(((x * 4) % 1) - .5) * 2; w1 = np.exp(-((np.sin(x * TAU * 2 + .5 * np.sin(t * 9))) / .16) ** 2); sc = np.exp(-(np.sin(t * 95 + 1.5 * np.cos(x * TAU)) / .22) ** 2) * smooth(.45, .60, .5 + .5 * np.cos(x * TAU + .4)) * .8; kn = sum(np.exp(-(np.sin((t - q) * 260) / .4) ** 2) * np.exp(-((t - q) / .028) ** 2) for q in (.0, .48, 1.)); li = np.clip(np.maximum.reduce([w1, sc, kn]), 0, 1) * (.75 + .25 * nz(t, x, 14, 3, 61, 2)); pap = X_(PAPER) * (.92 + .10 * nz(t, x, 5, 2, 62, 2))[..., None]; hot = mix(X_('#7a480c'), X_('#e2a02c'), smooth(.3, .95, li)); wet = smooth(.16, .0, t); cc = mix(mix(pap, hot, li), X_('#ffd070'), .6 * wet * li); return cc, np.clip(.62 + .4 * li, 0, 1), hot * (li * (.40 + .5 * wet))[..., None] + pap * .04
C.pic('drawnleg', 256, 1024, p_leg, rough=.85)
def tube(pts, rad, wt, m, t0, t1, seg=12):
    Q = catmull(np.array(pts) * V(-1, 1, 1), m); q = np.linspace(0, 1, m); r = PchipInterpolator(np.linspace(0, 1, len(rad)), rad)(q); T = unit3(np.gradient(Q, axis=0)); e1 = unit3(np.cross(T, V(1, 0, 0) if abs(T[m // 2, 0]) < .8 else V(0, 1, 0))); e2 = np.cross(T, e1); a = np.linspace(0, TAU, seg + 1); P = Q[:, None] + (e1[:, None] * np.cos(a)[None, :, None] + e2[:, None] * np.sin(a)[None, :, None]) * r[:, None, None]; fl = (np.cross(P[1, 1] - P[1, 0], P[2, 0] - P[1, 0]) @ (P[1, 0] - Q[1])) < 0
    C.sheet('drawnleg', P, np.tile(lerp(t0, t1, q)[:, None], (1, seg + 1)), np.tile(a / TAU, (m, 1)), wt(Q) if callable(wt) else wt, flip=fl)
def legw(Q): y = np.repeat(Q[:, 1:2], 13, 1); k1, k2, k3 = smooth(LJ[1][1] + .015, LJ[1][1] - .015, y), smooth(LJ[2][1] + .015, LJ[2][1] - .015, y), smooth(LJ[3][1] + .012, LJ[3][1] - .006, y); return [('baL', 1 - k1), ('bbL', k1 * (1 - k2)), ('bcL', k2 * (1 - k3)), ('bdL', k3)]
tube([LJ[1] + V(-.004, .045, -.010)] + LEGP + [LJ[3] - UP * .020], [.0235, .0245] + list(np.array(LEGR[1:4]) + .001) + [.0245] + list(np.array(LEGR[5:8]) + .001) + [.0165, .010], legw, 54, 0, 1)
for q in TQ: tube([q[0] - UP * .004, q[1], q[2], q[3], q[3] + unit(q[3] - q[2]) * .026 - UP * .004], [.0115, .0125, .0095, .0085, .001], [('bdL', 1.)], 12, .10, .46)
# ============================================================ the line: out of the bill, over the brow, down the neck, into breast, wing and leg
def p_line(t, x): a = np.abs(2 * x - 1); cc = mix(X_('#4a2806'), mix(X_('#d08a18'), X_('#ffe08a'), smooth(.30, .0, a)), smooth(.62, .40, a)); return cc, smooth(.98, .72, a) * smooth(0, .02, t) * smooth(1., .95, t), cc * (.95 * smooth(.60, .25, a))[..., None]
def gull(t, x, k): u = 2 * x - 1; y = .42 - k * (.55 * np.abs(u) ** .8 - .75 * u * u); r = np.abs(t - y - .06 * u) / (.105 * (1.12 - np.abs(u))); cc = mix(X_('#4a2806'), X_('#f0a828'), smooth(.95, .45, r)); return cc, smooth(1.15, .85, r) * smooth(1., .93, np.abs(u)), cc * (.7 * smooth(.9, .3, r))[..., None]
C.atlas('gold', 512, 512, dict(line=(0, 0, .25, 1, p_line), gull0=(.25, 0, 1, .5, lambda t, x: gull(t, x, 1.)), gull1=(.25, .5, 1, 1, lambda t, x: gull(t, x, .55))))
bn_ = [q[0] for q in b.bones]; bi_ = {q: i for i, q in enumerate(bn_)}; pr_ = lambda q, c_: bi_[q[:-1] + c_] if q[-1] in 'LR' and q[:-1] + 'R' in bi_ else bi_[q]
def thread(pts, w, off, m=40, mirror=True, taper=(1, .35)):
    Q = catmull(np.array(pts), m)
    for i in range(10):
        Q = Q - forge_.grads(ARR, Q) * np.clip(field(ARR, Q) - off, -.03, .03)[:, None]
        if i < 9: Q[1:-1] = (Q[:-2] + 2 * Q[1:-1] + Q[2:]) / 4
    n = unit3(forge_.grads(ARR, Q)); W = forge_.skin(ARR, Q, len(bn_), np.array([[pr_(q, 'L'), pr_(q, 'R')] for q in bn_])); T = unit3(np.gradient(Q, axis=0)); S = np.cross(T, n); r = w * np.linspace(*taper, m)[:, None] * (1 + .35 * np.sin(np.linspace(0, 9, m)))[:, None]; P = np.stack([Q - S * r, Q + n * r * .3, Q + S * r], 1); C.sheet('line', P, np.tile(np.linspace(0, 1, m)[:, None], (1, 3)), np.tile(np.linspace(0, 1, 3), (m, 1)), [(bn_[k], np.repeat(W[:, k:k + 1], 3, 1)) for k in range(len(bn_)) if W[:, k].max() > .01], mirror=mirror)
def nk(s_, a): i = int(s_ * 25); f_ = unit(np.cross(V(1, 0, 0), unit3(np.gradient(NV, axis=0))[i])); f_ = f_ if f_[2] > 0 else -f_; a = A_(a); return NV[i] + (V(np.sin(a), 0, 0) + f_ * np.cos(a)) * NR[i] * 1.1   # a: 0 front of the neck, 90 its side, 180 the nape
thread([h(.020, .055, .34), h(.030, .160, .16), h(.048, .180, -.02), h(.085, .110, -.16), nk(.94, 110), nk(.80, 70), nk(.64, 100), nk(.46, 60), nk(.30, 85), nk(.14, 60), V(.075, 1.05, .22)], .0044, .0065, m=90)
B0 = V(.012, 1.000, .262)   # here the line enters the breast
for pts, w in (((B0, V(.05, 1.045, .24), V(.085, 1.07, .17), V(.10, 1.05, .09), V(.10, 1.02, .00), V(.09, 1.03, -.09)), .0056), ((B0, V(.045, .97, .24), V(.085, .95, .17), V(.095, .97, .08), V(.09, .94, .02), V(.075, .97, -.05)), .0050), ((B0, V(-.045, 1.03, .24), V(-.085, 1.02, .17), V(-.10, 1.05, .08), V(-.095, 1.00, -.02)), .0052), ((B0, V(-.035, .955, .23), V(-.075, .925, .15), V(-.085, .92, .06), V(-.095, .86, .01), V(-.10, .78, .03), V(-.098, .72, .055)), .0056), ((B0, V(.004, 1.06, .27), V(-.030, 1.12, .28), V(-.01, 1.19, .345)), .0046)): thread(pts, w, .0085, m=46, mirror=False, taper=(1.15, .3))
# ------ bill: crystal, dark where it grows out of the head, light where it writes
K.pal('claw', ['#1c1746', '#3a3178'], rough=.5); K.pal('bill', ['#17123a', '#3c2f86', '#8a6fdc', '#cbb6f6', '#ffe9b4'], glow=(.02, .55), rough=.22); K.pal('billlow', ['#17123a', '#35297a', '#7a5fd0', '#c0a8f0'], glow=(.02, .30), rough=.25)
for p, d in TOE: K.hard2([p - d * .006, p + d * .014 + UP * .003, p + d * .030 - UP * .005], [.0080, .0056, .0008], 'claw', 'bdR', n=8, seg=7)
BL = [(0, .005, .26), (0, -.005, .52), (0, -.085, .84), (0, -.255, 1.12), (0, -.500, 1.32)]; K.hard2([h(*q) for q in BL], [.0225, .0180, .0132, .0088, .0016], 'bill', 'head', mirror=False, n=40, seg=14, up=(1, 0, 0)); K.hard2([h(0, y - .058 + .020 * i / 3., z - .02) for i, (_, y, z) in enumerate(BL[:4])] + [h(0, -.445, 1.285)], [.0165, .0122, .0088, .0058, .0012], 'billlow', 'jaw', mirror=False, n=36, seg=12, up=(1, 0, 0)); TIP = h(0, -.505, 1.325)
# ============================================================ pose: the neck in a deep S over the page, one step forward
K.pose = dict(chest=[.06, 0, 0]); NT = [NK[0], V(.00, 1.120, .365), V(.010, 1.245, .480), V(.030, 1.375, .580), V(.050, 1.375, .705), V(.055, 1.310, .770)]
o_ = (posed(K)['neck'] @ np.r_[NK[0], 1])[:3] - NK[0]; follow(K, NN, NK, [q + o_ for q in NT]); face(K, 'head', (-.20, -.52, .84))
K.pose.update(baL=[-.34, 0, 0], bbL=[.16, 0, 0], bcL=[-.02, 0, 0], bdL=[.20, 0, 0], baR=[.24, 0, 0], bbR=[.10, 0, 0], bcR=[-.10, 0, 0], bdR=[-.24, 0, 0], waL=[0, .06, .05]); K.lift = -.020
TP = onto(K, 'head', TIP); BP = onto(K, 'chest', B0 + V(0, 0, .012)); print('tip', TP.round(3), 'breast', BP.round(3), 'feet', {q: onto(K, 'bd' + q, LJ[3] * V(1 if q == 'R' else -1, 1, 1)).round(3) for q in 'RL'})
# ============================================================ the line in the air: one swing of the hand that never lifts, back into the writer itself
def flour(pts, w, m, bone='head', taper=(.0, .3)):
    Q = catmull(np.array(pts), m); T = unit3(np.gradient(Q, axis=0)); view = unit(V(.62, .10, .78)); S = unit3(np.cross(T, view)); s_ = np.linspace(0, 1, m); r = w * (.60 + .40 * np.sin(s_ * 23 + 1) ** 2) * smooth(-.02, .05, s_) * lerp(1, smooth(1.02, .75, s_), taper[1]); N_ = np.cross(S, T); P = np.stack([Q - S * r[:, None], Q + N_ * r[:, None] * .25, Q + S * r[:, None]], 1); C.sheet('line', P, np.tile(s_[:, None], (1, 3)), np.tile(np.linspace(0, 1, 3), (m, 1)), bone(s_) if callable(bone) else bone, posed=True)
R_ = lambda x, y, z: TP + V(x, y, z)
two = lambda s_: [('head', np.repeat((1 - smooth(.35, .95, s_))[:, None], 3, 1)), ('chest', np.repeat(smooth(.35, .95, s_)[:, None], 3, 1))]
flour([TP, R_(.03, -.10, .03), R_(.12, -.17, .02), R_(.25, -.12, -.03), R_(.30, .00, -.08), R_(.23, .08, -.12), R_(.15, .02, -.14), R_(.18, -.07, -.18), lerp(R_(.18, -.05, -.18), BP, .45) + V(.05, -.05, .02), lerp(TP, BP, .85) + V(.03, -.015, .03), BP], .0125, 120, bone=two, taper=(0, .25))
flour([R_(.12, -.17, .02), R_(.02, -.24, .08), R_(-.14, -.21, .13), R_(-.23, -.09, .14), R_(-.18, .01, .12), R_(-.09, -.03, .10), R_(-.12, -.11, .11)], .0095, 60, taper=(0, 1.))
# ------ strokes that came loose: a column of gold birds, from the writing and from the wing tips
def bird(p, s_, n, roll, bone, k): n = unit(V(*n)); u = unit(UP - n * n[1]); r = np.cross(u, n); u, r = u * np.cos(roll) + r * np.sin(roll), r * np.cos(roll) - u * np.sin(roll); X = np.linspace(-1, 1, 3); C.sheet(f'gull{k}', np.array([[V(*p) + r * q * s_ + u * g * s_ * .55 - n * abs(q) * s_ * .25 for q in X] for g in (1, -1)]), np.array([[0.], [1.]]), (X[None] + 1) / 2, bone, posed=True)
for i in range(3): B(f'orbf{i}', 'chest', V(0, 1.75 + .1 * i, -.3 - .1 * i))
for i in range(11): q = i / 10; bird((.50 - 1.00 * q + .05 * np.sin(i * 2.4), 1.50 + .66 * q ** .8 + .05 * np.cos(i * 3.1), .46 - 1.10 * q), .036 + .044 * np.sin(PI * (.15 + .8 * q)), (.5, .1, .8), -.35 + .25 * np.sin(i * 1.7), f'orbf{i % 3}', i % 2)
# ============================================================ skin
UC = {}; CK = dict(iv='#eee3cc', dk='#c4b6cc', in_='#1c1746', ii='#a99bac', dr='#e6dabd', wt='#eadfc6')
def m_under(A, N, q, P):
    if not UC: UC['c'] = np.array([X_(CK['in_' if z[:3] == 'ink' else z[:2]]) for z in keyof(RP, RK)]) * .86; UC['t'] = RT_
    D, I = UC['t'].query(A, k=8); w = np.exp(-(D / .020) ** 2) + 1e-9; return smooth(.075, .045, D[:, 0]), (UC['c'][I] * w[..., None]).sum(1) / w.sum(1)[:, None], 0.
def m_ink(A, N, q, P): return inkness(np.c_[np.abs(A[:, 0]), A[:, 1:]]), ramp(['#0f0b26', '#1c1746', '#2c2462'], np.clip(.35 + .4 * N[:, 1] + .7 * (noise3(P, 26., 3) - .5), 0, 1)), 0.
def m_arm(A, N, q, P): d = np.min([seg_d(A, x_, y_)[1] for x_, y_ in ((SHL, WE), (WE, WW), (WW, WW + D0 * .1))], 0); s = N @ NRM; c = mix(np.tile(X_('#efe4ce'), (len(A), 1)), X_('#1c1746'), smooth(-.05, .15, s)); return smooth(.055, .040, d) * smooth(.115, .140, A[:, 0]), c, 0.
def m_leg(A, N, q, P): return smooth(.735, .705, A[:, 1] + .02 * (noise3(P, 30., 2) - .5)), ramp(['#16113a', '#221b56', '#3a3084'], np.clip(.4 + .7 * (noise3(P, 40., 2) - .5) + .28 * np.sin(A[:, 1] * 420 + 2 * np.sin(A[:, 0] * 90)), 0, 1)), 0.
def m_lore(A, N, q, P): return smooth(.045, .015, np.abs(q[:, 1] - .03 + .05 * (np.abs(q[:, 0]) - .1))) * smooth(.14, .22, q[:, 2]) * smooth(.40, .30, q[:, 2]) * .7, '#8455d6', .10   # violet light where the bill grows out of the ink
K.coat('#e6dac2', '#dccfb4', '#ece0c8', 'hide', .020, .10, marks=[m_under, m_arm, m_leg, m_ink, m_lore], tone=.06, gap=.25, rough=.62)
def lift_(u, v, g): return mix(g, X_('#8455d6'), .30 * smooth(.2, .9, v))
iris_paint(['#fff0c0', '#ffcf62', '#ec9a2c', '#8a3a6a', '#2a1a4a'], pupil=.38, edge=.035, light=(-.30, .20), glint=.60, flecks=0, glow=.75, extra=lift_)
from wonder import wonder
wonder(K, power=tuple(TIP), reach=.5, colors=['#1c1746', '#e9b949', '#fff3cf'])
K.save(res=.0048, tris=30000, head_tex=1.8)
import json; j_ = json.load(open(sys.argv[1] + '.json')); j_.update(whole=['pages', 'drawnleg'], lid='#120e2a'); json.dump(j_, open(sys.argv[1] + '.json', 'w'))
