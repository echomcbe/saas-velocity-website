"""POISON 07. KOMIASMA, the One Who Walks After You, 5.5 m.
Power: the sulphur lantern in the crooked tree over its shoulders; all the mist on its back is lit by it, and in the bite the glow runs down the tree, along the neck and into the jaws ("It Will Come to You", "Bog Breath").

ONE IDEA   A swamp at dusk gets up and walks after you: every plate of its back is a small island, and the mist between them flows over its flanks like a slow tide.
STORY      It bit a wheel in spring, forty miles away. It is in no hurry; somebody has hung out a lantern so that you can see it coming.
IMPOSSIBLE The water on its back stays where it is, the reeds grow, the lantern never goes out.
SHAPE      One long low line, belly just off the ground, elbows out; a crooked skyline of trees and reeds; one lantern leaning forward.
FACE       A broad flat old head, small patient eyes under heavy lids, a forked violet tongue.
MOTIF      The cracked island (back, tail, brow). COLOUR 60 moss olive and peat, 20 violet mist, 12 lime, 8 sulphur (the only light)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from poisonkit2 import *
K = Plumes('poison_07'); b = K.b; B = b.bone; K.alive = .04; ex = K.ex = Extra(K); rn = np.random.default_rng(7); J = lambda k: rn.uniform(1 - k, 1 + k)
# ------------------------------------------------------------------ colours
K.vane('reed', ['#3a4320', '#66762c', '#9aa83c', '#d6d27a'], shaft='#c9cf6a', barb=.12, fine=330, dark=.35); K.vane('reed2', ['#33391f', '#566428', '#88963a', '#c0a860'], shaft='#b0b45a', barb=.12, fine=330, dark=.35)
K.vane('moss', ['#39451d', '#5f7328', '#93a63a', '#cfe06a'], barb=.30, fine=270, dark=.45); K.vane('moss2', ['#2f3a1a', '#4c5e24', '#788a33', '#a9b84c'], barb=.30, fine=270, dark=.45); K.vane('beard', ['#55642c', '#7f9040', '#a8b45c', '#c9cd86'], barb=.30, fine=270, dark=.30)
pals(K, 'isle', ['#17131a', '#2a2020', '#4a3a26', '#5b6a2a', '#86983a', '#bccb52'], rough=.95); pals(K, 'bark', ['#241c1e', '#43342c', '#6b5640', '#8d7a58'], rough=.92); pals(K, 'cat', ['#4a2c1c', '#744a2a', '#94683c'], rough=.95); pals(K, 'claw', ['#6a6248', '#40382c', '#1e1a18'], rough=.55); pals(K, 'tongue', ['#5a2c86', '#8a4cc4', '#b884e6'], rough=.45); pals(K, 'cap', ['#4c5a24', '#7f8c34', '#b8a63c'], rough=.8)
# ------------------------------------------------------------------ body: a heavy belly slung between bent legs
H = 1.; hc = V(0, .600, 1.270); K.H, K.hc, K.S, K.L = H, hc, .5, .5; h = K.h
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .46, -.50]); B('spine', 'hips', [0, .46, -.02]); B('chest', 'spine', [0, .47, .42]); B('neck', 'chest', [0, .51, .70]); B('neck1', 'neck', [0, .555, .93]); B('head', 'neck1', hc + V(0, -.005, -.15)); B('jaw', 'head', hc + V(0, -.050, -.08))
TL = [V(0, .45, -.74), V(0, .37, -1.06), V(0, .26, -1.40), V(0, .155, -1.76), V(0, .085, -2.12), V(0, .050, -2.44), V(0, .034, -2.70)]; p_ = 'hips'
for i in range(6): p_ = B(f'tail{i}', p_, TL[i])
K.nk, K.nb, K.tail = [V(0, .51, .70), V(0, .555, .93)], V(0, .51, .70), TL
b.ell('chest', [0, .480, .44], [.255, .235, .33], .10); b.ell('spine', [0, .405, -.02], [.325, .262, .46], .14); b.ell('hips', [0, .465, -.52], [.235, .215, .31], .12)
b.chain(['chest', 'neck', 'neck1'], [V(0, .49, .62), V(0, .535, .84), V(0, .580, 1.06), hc + V(0, -.012, -.08)], [.200, .160, .138, .118], .10); b.ell('neck1', [0, .465, 1.02], [.098, .085, .20], .07)
b.chain([f'tail{i}' for i in range(6)], TL, [.180, .145, .108, .076, .047, .028, .008], .08)
TRUNK = b.arrays()
# legs of a real monitor: upper arm out, forearm down, the hand turned outwards
FL, HL = [V(.185, .475, .50), V(.430, .470, .325), V(.495, .185, .455), V(.535, .050, .545)], [V(.165, .465, -.52), V(.440, .490, -.270), V(.515, .185, -.520), V(.555, .050, -.430)]
for n_, par, P in (('f', 'chest', FL), ('b', 'hips', HL)):
    for q, s_ in ((-1, 'L'), (1, 'R')):
        p_ = par
        for l, p in zip('abc', P[:3]): p_ = B(n_ + l + s_, p_, p * V(q, 1, 1))
CLAW, TOES = [], []
for n_, P, r, base in (('f', FL, (.130, .098, .088, .058), 22), ('b', HL, (.155, .112, .092, .060), 30)):
    a_, b_, c_ = [n_ + q + 'R' for q in 'abc']; b.cap(a_, P[0], P[1], r[0], r[1], .08); b.ell(b_, P[1] + V(.006, -.01, -.01), V(1, 1.05, 1.05) * r[1], .04); b.cap(b_, P[1], P[2], r[2], r[3], .05); b.ell(b_, lerp(P[1], P[2], .32), [r[2] * .98, .115, r[2] * 1.12], .05); b.cap(c_, P[2], P[3], r[3], r[3] * .98, .04); b.ell(c_, P[3] + V(.010, -.004, .020), [.074, .044, .078], .03)
    for a, l, w in ((-46, .115, .0205), (-20, .165, .0225), (4, .190, .0235), (30, .170, .0225), (66, .120, .0205)):
        d = V(np.sin(rad(base + a)), 0, np.cos(rad(base + a))); g = lambda t, y: V(P[3][0], y, P[3][2] + .01) + d * (.035 + l * t); Q = [g(.05, .052), g(.36, .060), g(.72, .038), g(1., .028)]; TOES.append((Q[0], Q[3]))
        for i in range(3): b.cap(c_, Q[i], Q[i + 1], w * (1.12 - .1 * i), w * (1. - .1 * i), .014)
        for t in (.36, .72): b.ell(c_, g(t, .062 - .022 * (t > .5)), V(1.08, .74, 1.0) * w, .010)
        CLAW.append((Q[3], d, l, c_))
# ------------------------------------------------------------------ head: long, broad and flat, the lids heavy
e, cc = K._e, K._c; K.nz = .33
e('head', (0, .012, -.045), (.128, .092, .150), .05); e('head', (0, .004, .110), (.090, .060, .175), .06); e('head', (0, -.002, .255), (.064, .044, .085), .04); e('head', (.092, -.030, -.075), (.060, .070, .100), .05); e('head', (0, .036, .262), (.040, .022, .052), .03)
e('jaw', (0, -.066, .120), (.066, .026, .190), .022); e('jaw', (.030, -.070, -.050), (.090, .046, .120), .05); b.cut('jaw', h(0, -.0460, .165), np.array([.20, .0022, .200]), .010, rot(-5))
for p_, q_, r0, r1 in (((.058, .052, .150), (.084, .060, .070), .010, .018), ((.084, .060, .070), (.098, .046, -.005), .018, .013), ((.098, .046, -.005), (.100, .012, -.085), .013, .005)): cc('head', p_, q_, r0, r1, .022)
def eyepaint(x, y):
    """old sulphur, a tall soft pupil: it has all day"""
    S = x.shape; dx, dy = x - .02, y + .04; r = np.hypot(dx, dy) / .80; C = ramp2(['#fff4a0', '#f2dc4a', '#c9ac2a', '#7c7a24', '#36401c', '#141a10'], (r - .26) / .76); C = C * (1 - .30 * smooth(-.05, .45, y))[..., None]; pu = smooth(1.06, .92, np.hypot(dx / .30, dy / .50)); C = mix(C, X('#140c18'), pu)
    return alive(C, C * (.05 + .22 * smooth(.98, .5, r) * (1 - pu))[..., None], x, y, iris=(.02, -.04, .80), pupil=(.30, .50), top=.16)
K.eyeball((.0940, .026, .070), (.80, .16, .58), -4, .045, 1.30, [(-1.18, -.10), (-.78, .16), (-.25, .28), (.30, .26), (.80, .10), (1.18, -.16), (.78, -.46), (.15, -.60), (-.50, -.50)], sink=.000, hollow=(1.30, 1.10, .50), lift=.36, rim=(.0034, .0095), paint=lambda x, y: eyepaint(x, y))
b.cut('head', h(.042, .032, .300), [.013, .010, .017], .006, rot(-20, 30))
for i, (z, y, w) in enumerate(((.66, .335, .15), (.74, .345, .145), (.82, .37, .135), (.905, .385, .125), (.98, .39, .118), (1.06, .41, .11))):      # loose skin under the throat, folded crosswise
    a = np.linspace(0, 1.35, 7); pts = [K.b and V(np.sin(q) * w, y + (1 - np.cos(q)) * w * .95, z + .035 * np.sin(q * 1.4 + i)) for q in a]
    for q in range(6): b.cap('neck' if z < .85 else 'neck1', pts[q], pts[q + 1], .017 * (1 - .12 * q), .017 * (1 - .12 * (q + 1)), .014)
K.freeze(); FULL = K.base
for p, d, l, bn in CLAW: K.hard2([p - d * .012 + V(0, .003, 0), p + d * .024 + V(0, .012, 0), p + d * .056 + V(0, .000, 0), p + d * .074 - V(0, .022, 0)], [.0165, .0155, .0095, .0012], 'claw', bn, n=9, seg=8)
# the tongue: out to the left, tasting the air
T0 = h(0, -.046, .285); TQ = [T0, T0 + V(.006, -.010, .07), T0 + V(.022, -.040, .13), T0 + V(.045, -.082, .165)]
K.hard2(TQ, [.0085, .0085, .0072, .0058], 'tongue', 'jaw', mirror=False, flat=.5, n=16, seg=8)
for a_ in ([V(.034, -.034, .012), V(.074, -.044, .004), V(.104, -.028, -.010)], [V(.004, -.040, .020), V(.012, -.076, .052), V(.034, -.094, .086)]): K.hard2([TQ[3] - V(.002, -.004, .002)] + [TQ[3] + q for q in a_], [.0050, .0042, .0028, .0007], 'tongue', 'jaw', mirror=False, n=14, seg=7)
# ------------------------------------------------------------------ islands: the plates of its back, each a little land of its own
yc = lambda z: float(np.interp(z, [-2.7, -2.12, -1.76, -1.40, -1.06, -.74, -.5, 0, .44, .84, 1.06], [.034, .085, .155, .26, .37, .45, .465, .43, .48, .535, .58])); bone_ = lambda z: 'neck1' if z > .98 else 'neck' if z > .76 else 'chest' if z > .22 else 'spine' if z > -.28 else 'hips' if z > -.80 else f'tail{int(np.clip(np.searchsorted([1.06, 1.40, 1.76, 2.12, 2.44], -z), 0, 5))}'
def skin_at(z, a, base=None):
    o = V(0, yc(z), z); d = V(np.sin(a), np.cos(a), 0); q = np.linspace(0, .6, 600); f = field(TRUNK if base is None else base, o + d * q[:, None]); i = np.nonzero(f > 0)[0]; p = o + d * q[i[0] if len(i) else -1]; return p, grads(TRUNK, p[None])[0]
ISL = []
def isle(z, a, s, seed, ht=.46):
    p, n = skin_at(z, a); g = np.random.default_rng(seed); n = unit(n + V(0, .25, 0)); f = unit(V(0, 0, 1) - n * n[2]); sd = np.cross(n, f); m = 26; an = np.arange(m) / m * TAU; k = g.integers(5, 8); va = (np.arange(k) + g.uniform(-.28, .28, k)) / k * TAU + g.uniform(0, 6); vr = g.uniform(.86, 1.14, k)
    V2 = np.stack([np.cos(va) * vr, np.sin(va) * vr], 1); R_ = np.ones(m)
    for j, q in enumerate(an):      # a cracked polygon with rounded corners
        d = np.array([np.cos(q), np.sin(q)]); best = 1.3
        for i in range(k):
            A0, E0 = V2[i], V2[(i + 1) % k] - V2[i]; den = d[0] * E0[1] - d[1] * E0[0]
            if abs(den) < 1e-6: continue
            t = (A0[0] * E0[1] - A0[1] * E0[0]) / den; u = (A0[0] * d[1] - A0[1] * d[0]) / den
            if t > 0 and -.001 <= u <= 1.001: best = min(best, t)
        R_[j] = best
    R_ = .25 * np.roll(R_, 1) + .5 * R_ + .25 * np.roll(R_, -1); rows = [(.82, -.55, .05), (.96, -.12, .16), (1.02, .22, .30), (.98, .48, .42), (.88, .64, .58), (.66, .80, .72), (.40, .92, .84), (.16, .98, .90)]; hh = s * ht; v, q = [], []
    for r, y, t in rows:
        for j in range(m): w = R_[j] * r * s; x_ = sd * np.cos(an[j]) * w + f * np.sin(an[j]) * w * 1.08; nz = float(noise3((p + x_)[None] * 1. + seed, 14., 3)[0] - .5); v.append(p + x_ + n * (hh * y + nz * hh * .9 * (y > 0) - .9 * w * w / max(.26, yc(z) * .62) * (r > .3) * .5)); q.append(np.clip(t + .55 * nz + g.normal() * .02, 0, .98))
    v.append(p + n * hh); q.append(.9); v, q = np.array(v), np.array(q); F = []
    for i in range(len(rows) - 1):
        for j in range(m): a_, b_ = i * m + j, i * m + (j + 1) % m; F += [[a_, b_, a_ + m], [b_, b_ + m, a_ + m]]
    F += [[(len(rows) - 1) * m + j, (len(rows) - 1) * m + (j + 1) % m, len(v) - 1] for j in range(m)]; F = np.array(F); nn = kit.normals(v, F); F = F if (nn @ n).sum() > 0 else F[:, ::-1]
    K.parts.append(((v, F, np.c_[q + 2 * K.T('isle'), np.zeros(len(q))]), 8, bone_(z), False)); ISL.append(dict(p=p, n=n, s=s, h=hh, f=f, sd=sd, z=z, bone=bone_(z), g=g)); return ISL[-1]
def on(I, x, y): r = np.hypot(x, y); return I['p'] + (I['sd'] * x + I['f'] * y) * I['s'] + I['n'] * I['h'] * (1 - .30 * r * r - .1)
S_ = [isle(z, a, s, i * 3 + 1) for i, (z, a, s) in enumerate(((.36, .02, .185), (-.02, -.04, .200), (-.40, .05, .190), (-.74, -.02, .150), (.68, .0, .130), (.52, .80, .120), (.20, .86, .150), (-.16, .88, .155), (-.50, .92, .135), (.56, -.78, .125), (.24, -.84, .145), (-.12, -.88, .160), (-.48, -.86, .140), (.10, 1.50, .115), (-.17, 1.46, .125), (.10, -1.48, .115), (-.17, -1.50, .12), (-1.00, .03, .118), (-1.24, -.03, .100), (-1.46, .03, .083), (-1.67, 0, .068), (-1.86, .02, .054), (-2.03, 0, .043), (-.80, .85, .085), (-1.04, .95, .070), (-.80, -.85, .080), (-1.04, -.95, .072), (-1.28, .95, .055), (-1.28, -.95, .055), (.90, .0, .080), (.86, .85, .055), (.86, -.85, .055), (1.03, .0, .052)))]
# ------------------------------------------------------------------ trees: crooked, bent by the wind of its walking
def tree(I, x, y, ht, lean, seed, r0=.024, twist=1., crown=5, bone=None):
    g = np.random.default_rng(seed); bn = bone or I['bone']; p = on(I, x, y); up = unit(V(0, 1, 0) + .25 * I['n']); C = [p - up * .03]; d = unit(up + V(*lean) * .4); l = ht / 6
    for i in range(6): d = unit(d + V(*lean) * .22 + V(g.normal(), .10, g.normal()) * .62 * twist); C.append(C[-1] + d * l)
    R_ = r0 * np.array([1.7, 1.05, .86, .74, .58, .40, .16]); K.hard2(C, R_, 'bark', bn, mirror=False, n=30, seg=9); C = np.array(C); L_ = catmull(C, 60)
    for i in range(5): a = TAU * (i + g.uniform(-.2, .2)) / 5; o = V(np.cos(a), 0, np.sin(a)); K.hard2([p + up * r0 * 1.6, p + o * r0 * 1.5 + up * r0 * .4, p + o * r0 * 3.2 - up * r0 * .9], [r0 * .75, r0 * .5, r0 * .1], 'bark', bn, mirror=False, n=8, seg=6)
    ends = [(L_[-1], unit(L_[-1] - L_[-6]))]
    for i in range(crown):
        t = lerp(.46, .93, i / max(1, crown - 1)); o = L_[int(t * 59)]; a = g.uniform(0, TAU) if i else np.arctan2(lean[2], lean[0]) + PI; q = V(np.cos(a), .35, np.sin(a)); l = ht * g.uniform(.20, .34) * (1.15 - .5 * t); P = [o, o + q * l * .45 + V(0, .10 * l, 0), o + q * l * .8 + V(g.normal() * .1, .30, g.normal() * .1) * l, o + q * l * 1.05 + V(g.normal() * .2, .42, g.normal() * .2) * l]; K.hard2(P, r0 * np.array([.48, .36, .24, .08]), 'bark', bn, mirror=False, n=12, seg=6); ends.append((P[-1], unit(P[-1] - P[-2]))); ends.append((P[2], unit(q)))
    for o, q in ends:      # flat mossy crowns, a few beards hanging down
        for j in range(9): a = TAU * j * .618; e_ = g.uniform(.0, .9); w = V(np.cos(a) * (1.1 - .6 * e_), .15 + e_, np.sin(a) * (1.1 - .6 * e_)); K.quill(o + V(w[0], .25 * e_, w[2]) * ht * .030, w + .2 * q, V(0, 1, 0) + .3 * w, ht * g.uniform(.050, .080), ht * g.uniform(.028, .038), 'moss' if e_ > .4 else 'moss2', bn, 'cov', bend=-.35, camber=.4, mirror=False, m=5, nx=3)
        for j in range(4): K.quill(o + V(g.normal(), -.2, g.normal()) * ht * .035, V(g.normal() * .08, -1, g.normal() * .08), V(np.cos(j * 2.1), 0, np.sin(j * 2.1)), ht * g.uniform(.10, .30), ht * .013, 'beard', bn, 'lock', bend=.05, side=g.normal() * .12, camber=.2, mirror=False, m=7, nx=3)
    return L_, ends
L0, E0 = tree(S_[0], .05, -.25, .62, (.10, .30, .95), 4, .032, .75, 7)
tree(S_[1], -.30, -.10, .40, (-.6, .2, -.3), 12, .021, 1.1, 6); tree(S_[2], .25, .10, .52, (.35, .2, -.5), 21, .025, 1.1, 7); tree(S_[3], -.10, -.1, .28, (-.2, .2, -.7), 33, .016, 1.1, 5); tree(S_[7], .1, .0, .25, (.7, .3, .1), 41, .014, 1.1, 5); tree(S_[10], .1, .0, .25, (-.7, .3, .2), 52, .014, 1.1, 5); tree(S_[17], .0, .0, .20, (.2, .2, -.6), 61, .012, 1.1, 5)
# ------------------------------------------------------------------ reeds and cattails, moss over the rims
for I in S_:
    g, s = I['g'], I['s']; big = s > .10
    for c_ in range(3 if big else 1):
        a, r = g.uniform(0, TAU), g.uniform(.45, .72); x, y = np.cos(a) * r, np.sin(a) * r; o = on(I, x, y) - I['n'] * .008; ht = g.uniform(.10, .20) * (1. if big else .5 + 4 * s)
        for j in range(7 if big else 5): w = V(g.normal(), 0, g.normal()) * .28 + V(0, 1, 0) + I['n'] * .25; K.quill(o + V(g.normal(), 0, g.normal()) * .012, w, V(g.normal(), .1, g.normal()), ht * g.uniform(.6, 1.15), .0062 + .003 * big, 'reed' if j % 2 else 'reed2', I['bone'], 'lance', bend=g.uniform(-.1, .45), camber=.3, mirror=False, m=8, nx=3)
        if big and c_ < 2: w = unit(V(g.normal() * .16, 1, g.normal() * .16)); q = o + w * ht * 1.12; K.hard2([o, o + w * ht * .6 + V(.004, 0, 0), q, q + w * .075], [.0032, .0028, .0026, .0010], 'cap', I['bone'], mirror=False, n=8, seg=5); K.hard2([q - w * .004, q + w * .004, q + w * .040, q + w * .046], [.002, .0095, .0095, .002], 'cat', I['bone'], mirror=False, n=8, seg=8)
    for j in range(int(7 + 55 * s)):
        a = g.uniform(0, TAU); r = g.uniform(.70, .96); d = I['sd'] * np.cos(a) + I['f'] * np.sin(a); o = I['p'] + d * r * s + I['n'] * I['h'] * (.66 - .5 * (r - .7)); K.quill(o - I['n'] * .008, d + I['n'] * g.uniform(-.7, .2), I['n'], s * g.uniform(.20, .40) + .012, s * .080 + .006, 'moss' if g.random() < .55 else 'moss2', I['bone'], 'cov', bend=-.45, camber=.35, mirror=False, m=5, nx=3)
# ------------------------------------------------------------------ the lantern: one ripe husk full of sulphur light
tip = E0[0][0]; LP = tip + V(.0, -.150, .035); B('lamp0', 'chest', tip); K.hard2([tip, tip + V(.004, -.045, .022), LP + V(0, .058, 0)], [.0045, .0036, .0040], 'cap', 'lamp0', mirror=False, n=10, seg=6)
S = 512; yy, xx = np.mgrid[0:S, 0:S] / (S - 1.); vv = 1 - yy
a, q = np.linspace(-PI / 2, PI / 2, 17), np.linspace(0, TAU, 41); wd = np.cos(a) ** .8 * (1 + .20 * np.sin(a)); wd = wd[:, None] * (1 + .085 * np.cos(6 * q)[None]); vy = np.sin(a) * 1.10 - .42 * smooth(.62, 1., -np.sin(a)); v = np.stack([wd * np.sin(q), np.outer(vy, np.ones(41)), wd * np.cos(q)], 2).reshape(-1, 3) * .058
ex.mesh('husk', LP + v, gridf(17, 41), np.c_[np.tile(np.linspace(0, 1, 41), 17), 1 - np.repeat(np.linspace(0, 1, 17), 41)], 'lamp0', look=v)
rb = np.exp(-(((xx * 6 + .0) % 1 - .5) / .5) ** 2 * 60) * 0 + np.exp(-((np.abs((xx * 6) % 1 - .5) - .5) / .07) ** 2); ve = smooth(.06, .0, np.abs(n2(xx * 14, vv * 9, 1., 2, 3) - .5)); c = ramp2(['#c98a14', '#f0b828', '#fbe468', '#ecd840', '#9aa834'], vv); c = mix(c, X('#a86a14'), .55 * np.clip(rb + .5 * ve, 0, 1)); ex.picture('husk', c, c * (.80 - .42 * rb)[..., None], rough=.9, double=False)
for j in range(6): a = TAU * j / 6; K.quill(LP + V(0, .060, 0), V(np.cos(a) * .75, -.42, np.sin(a) * .75), V(0, 1, 0), .040, .013, 'moss', 'lamp0', 'cov', bend=-.5, camber=.4, mirror=False, m=6, nx=3)
rr = np.hypot(xx * 2 - 1, yy * 2 - 1); q = np.linspace(-1, 1, 5); HD = unit(V(.62, .1, .78)); hs = unit(np.cross(V(0, 1, 0), HD)); hu = np.cross(HD, hs)
for k_, (r_, al) in enumerate(((.26, .55),)): ex.sheet('halo', np.stack([np.stack([LP - HD * .075 + hs * x * r_ + hu * y * r_ for y in q]) for x in q]), 'lamp0', look=HD, n=HD, soft=1.); c = ramp2(['#fff3a0', '#f4dc4a', '#c8c83a'], rr); ex.picture('halo', c, c * .8, al * np.clip(1 - rr, 0, 1) ** 2., rough=1.)
# ------------------------------------------------------------------ the tide of mist: lies between the islands and falls over the flanks
def tidepic(seed, dens=1.):
    u_, v_ = xx, vv; w0 = n2(u_ * 1.4, v_ * 1.3, 1., 3, seed) - .5; w1 = n2(u_ * 3.2, v_ * 2.6, 1., 3, seed + 7) - .5; x = (u_ - .5) * 2 + .50 * w0 + .24 * w1; st = n2(x * 2.4, v_ * 1.5 + .6 * w0, 1., 4, seed + 3)
    a = np.exp(-(np.abs(x) / .52) ** 2.) * smooth(0, .20, v_ + .14 * w1) * smooth(1.24, .74, v_ + .50 * (st - .5)) * lerp(.45, 1.35, smooth(.30, .68, st)) * .62 * dens; a = a * smooth(0, .22, u_) * smooth(1, .78, u_) * smooth(1, .84, v_)
    c = ramp2(['#efe6b0', '#d9cbd8', '#bba6d4', '#c6b8dc', '#e0d8ea'], v_ * 1.02 + .24 * (st - .5)); c = c * (.86 + .28 * st)[..., None]; return c, c * (.14 + .14 * st)[..., None], np.clip(a, 0, .66)
for i in range(3): ex.picture(f'tide{i}', *tidepic(5. + 13 * i), rough=1.)
def fall(z, sg, w, reach, name, drift=0., a0=.35, off=.045, low=.03):
    n_, m_ = 9, 18; G = np.zeros((n_, m_, 3))
    for i in range(n_):
        zz = z + lerp(-w, w, i / (n_ - 1)); base = [skin_at(zz, sg * a, FULL)[0] for a in np.linspace(a0, 1.42, 9)]; o = [skin_at(zz, sg * a)[0] for a in np.linspace(a0, 1.42, 9)]; o = [q if np.linalg.norm(p - q) < .06 else q for p, q in zip(base, o)]; last = o[-1]
        P = [q + unit(q - V(0, yc(zz), zz)) * (off + .020 * k / 8) for k, q in enumerate(o)] + [last + V(sg * (.045 + .03 * reach), -.12, drift * .3), last + V(sg * (.08 + .07 * reach), -(last[1] - low) * .72, drift * .7), last + V(sg * (.17 + .20 * reach), -(last[1] - low), drift)]; C = catmull(np.array(P), m_ * 3)[::3][:m_]; G[i] = C + np.outer(np.linspace(0, 1, m_), V(sg * .02 * np.sin(i * 1.7), 0, (i / (n_ - 1) - .5) * w * .5))
    ex.sheet(name, G, bone_(z), n=V(sg * .8, .5, .2), soft=.7)
for i, (z, w, rc, dr) in enumerate(((.22, .30, .9, -.05), (-.08, .32, 1., -.08), (.70, .22, .5, -.04), (-.86, .28, .7, -.10), (-1.22, .26, .5, -.12), (-.42, .28, .8, -.10))):
    for sg in (1, -1): fall(z + .02 * sg, sg, w, rc, f'tide{(i + (sg > 0)) % 3}', dr)
def lake(z0, z1, seed, off=.030):      # mist lying low between the islands
    n_, m_ = 15, 22; G = np.zeros((n_, m_, 3))
    for i, a in enumerate(np.linspace(-1.15, 1.15, n_)):
        for j, z in enumerate(np.linspace(z0, z1, m_)): p, n = skin_at(z, a); G[i, j] = p + n * (off + .008 * np.sin(z * 17 + a * 5 + seed))
    return G
u_, v_ = xx, vv
def lakepic(seed): st = n2(u_ * 4 + 1.2 * n2(u_ * 3, v_ * 3, 1., 2, seed), v_ * 7, 1., 4, seed + 1); a = smooth(.34, .70, st) * .62 * smooth(0, .14, u_) * smooth(1, .86, u_) * smooth(0, .10, v_) * smooth(1, .90, v_); c = ramp2(['#8a62bc', '#b294dc', '#dccbe8'], st * 1.2 - .1); return c, c * .22, a
for i, (z0, z1, bn) in enumerate(((.80, .20, 'chest'), (.26, -.32, 'spine'), (-.26, -.84, 'hips'))): G = lake(z0, z1, i); ex.sheet(f'lake{i}', G, bn, n=V(0, 1, .1), soft=.6); ex.picture(f'lake{i}', *lakepic(20. + i * 9), rough=1.)
# ------------------------------------------------------------------ skin
from scipy.spatial import cKDTree
IP = np.array([I['p'] for I in S_]); IS = np.array([I['s'] for I in S_])
def _skin(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(A); x, y, z = q.T; fine = noise3(P, 90., 3) - .5; big = noise3(P, 4.5, 3) - .5; mid = noise3(P, 13., 3) - .5; hd = smooth(-.17, -.10, z) * (P[:, 1] > .42)
    pt, po = pebbles(P, .027, 3); ph, qh = pebbles(P, .0150, 5, hd > .01); pt = lerp(pt, ph, hd); po = lerp(po, qh, hd)
    up = np.clip(.52 + .42 * N[:, 1] + .30 * big + .16 * mid + .9 * (P[:, 1] - .42), 0, 1); c = ramp(['#cdbf80', '#a69c5e', '#7a7643', '#626236', '#5f6a34', '#70803a'], up); bl = smooth(.05, .60, mid + .35 * big + .25); c = mix(c, X('#3b3326'), .45 * bl * smooth(.1, .6, up)[()])
    bz = np.abs(((P[:, 2] * 5.2 + .9 * big + .35 * mid) % 1) - .5) * 2; oc = smooth(.62, .80, bz) * smooth(.36, .56, po + .5 * mid) * smooth(-.5, .1, N[:, 1] + .5) * (1 - hd); c = mix(c, X('#b9ac52'), .62 * oc); c = mix(c, X('#2c2436'), .42 * smooth(.42, .22, bz) * smooth(.3, .7, up) * (1 - hd))
    c = c * (.50 + .52 * pt + .30 * (po - .5))[:, None]; hm = .0044 * smooth(0, 1, pt) * (1 - .55 * hd) + .0010 * fine; ro = np.full(n, .84); em = np.zeros((n, 3))
    f = field(TRUNK, P); D, j = cKDTree(IP).query(P, k=1); near = D / IS[j]; bk = smooth(.05, .02, np.abs(f)) * smooth(-.10, .35, N[:, 1]) * smooth(1.95, 1.35, near) * smooth(1.10, 1.0, P[:, 2]) * smooth(-2.1, -1.9, P[:, 2])      # the water between the islands
    lt = np.exp(-(np.linalg.norm((P - V(0, .72, .46)) * V(1, 1, .8), axis=1) / .36) ** 2); rp = .5 + .5 * np.sin(near * 26 + 6 * mid); w = mix(np.tile(X('#1c1830'), (n, 1)), X('#4a3a68'), .5 * rp); w = mix(w, X('#c9b02a'), np.clip(.95 * lt * (.55 + .45 * rp), 0, 1)); c = mix(c, w, bk); hm = hm * (1 - bk) + .0007 * rp * bk; ro = lerp(ro, .34, bk); em = em + X('#e0c832') * (.50 * lt * bk * (.5 + .5 * rp))[:, None] + X('#6a4a9c') * (.10 * bk * (1 - lt))[:, None]
    fc = ramp(['#cbbd80', '#a39c58', '#7d8044', '#75803c', '#8f9c48'], np.clip(.42 + .34 * N[:, 1] + .5 * (y + .02) + .34 * big + .12 * mid, 0, 1)) * (.52 + .50 * pt + .34 * (po - .5))[:, None]; c = mix(c, fc, hd); st = np.exp(-((y - .018 + .42 * (.05 - z)) / .011) ** 2) * smooth(.06, .0, z) * smooth(-.17, -.12, z) * (x > .05); c = mix(c, X('#2c2a1c'), .7 * st * hd)
    my = -.0460 + np.tan(rad(5)) * (z - .150); mo = np.exp(-((y - my) / .0050) ** 2) * smooth(-.075, -.05, z) * hd; c = c * (1 - .72 * mo)[:, None]; hm = hm - .003 * mo; lb = smooth(.026, .018, np.abs(y - my)) * smooth(-.06, -.03, z) * hd; sc = np.abs(((z * 1.0 + .3 * x) / .021) % 1 - .5) * 2; c = c * (1 - .28 * lb * smooth(.80, .98, sc))[:, None]; hm = hm - .0012 * lb * smooth(.80, .98, sc)
    nd = np.linalg.norm((q - V(.046, .034, .310)) / V(.016, .013, .019), axis=1); c = c * (1 - .80 * smooth(1.15, .75, nd))[:, None]
    ey = K.ball_; r2 = np.linalg.norm(A - ey['c'], axis=1) / ey['z']; c = mix(c, c * V(.62, .56, .60), smooth(2.6, 1.3, r2) * .8); fo_ = np.exp(-(((r2 - 1.95 + .1 * np.sin(np.arctan2(y - .02, z - .06) * 5)) / .09) ** 2)) + np.exp(-(((r2 - 2.35) / .08) ** 2)); hm = hm - .0014 * fo_ * hd; c = c * (1 - .28 * np.clip(fo_, 0, 1) * hd)[:, None]
    wk = np.abs(noise3(P * V(1, 1, 3.2), 7., 3) - .5) * 2; wk = smooth(.10, 0, wk) * (1 - hd) * (1 - bk) * smooth(.35, -.2, N[:, 1]); c = c * (1 - .26 * wk)[:, None]; hm = hm - .003 * wk
    for a_, e_ in TOES: tt, dd = kit.seg_d(A, a_, e_); s_ = np.abs((tt * np.linalg.norm(e_ - a_) / .024) % 1 - .5) * 2; t_ = smooth(.80, .98, s_) * smooth(.034, .028, dd) * (N[:, 1] > .1); c = c * (1 - .30 * t_)[:, None]; hm = hm - .0016 * t_
    return c, hm, ro, em
K._skin = _skin
# ------------------------------------------------------------------ on its way: the body bends as it walks, the head turned to you
K.pose = dict(root=[0, .10, 0], spine=[0, .08, 0], chest=[0, .10, 0], neck=[-.06, .12, 0], neck1=[-.02, .14, 0], head=[.10, .16, -.05], jaw=[.035, 0, 0], faR=[0, .26, 0], faL=[0, .22, 0], baR=[0, -.20, 0], baL=[0, -.16, 0], tail0=[0, -.24, 0], tail1=[0, -.34, 0], tail2=[0, -.38, 0], tail3=[0, -.34, 0], tail4=[0, -.10, 0], tail5=[0, .40, 0])
K.vanes(); ex.done()
from wonder import wonder
wonder(K, shed=[K.m_region(0, (.30, .35, .0), (.40, .40, .80))], into='mist', trace='none', power=tuple(LP), reach=.35, colors=['#7a4bb0', '#e0d23a', '#c9e85a'])
K.save(res=.0072, tris=34000, head_tex=2.4)
