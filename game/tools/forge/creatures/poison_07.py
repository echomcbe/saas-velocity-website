"""POISON 07. KOMIASMA, the One Who Walks After You, 5.5 m.
Power: the will-o'-the-wisp in the seed pod that hangs from the crooked tree over its shoulders; all the mist on its back is lit by it, and in the bite the glow runs down the tree, along the neck and into the jaws ("It Will Come to You", "Bog Breath").

ONE IDEA   A swamp at dusk gets up and walks after you: every plate of its back is a small island, and the mist between them flows over its flanks like a slow tide.
STORY      It bit a wheel in spring, forty miles away. It is in no hurry; somebody has hung out a lantern so that you can see it coming.
IMPOSSIBLE The water on its back stays where it is, the reeds grow, the lantern never goes out.
SHAPE      One long low line, belly just off the ground, elbows out; a crooked skyline of trees and reeds; one lantern leaning forward.
FACE       A broad flat old head, small patient eyes under heavy lids, a forked violet tongue.
MOTIF      The cracked island (back, tail, brow). COLOUR 55 peat brown and sulphur hide, 20 violet water and mist, 17 moss, 8 sulphur light (the only light)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from poisonkit2 import *
K = Plumes('poison_07'); b = K.b; B = b.bone; K.alive = .04; ex = K.ex = Extra(K); rn = np.random.default_rng(7); J = lambda k: rn.uniform(1 - k, 1 + k)
# ------------------------------------------------------------------ colours
K.vane('reed', ['#3a4320', '#66762c', '#9aa83c', '#d6d27a'], shaft='#c9cf6a', barb=.12, fine=330, dark=.35); K.vane('reed2', ['#33391f', '#566428', '#88963a', '#c0a860'], shaft='#b0b45a', barb=.12, fine=330, dark=.35)
K.vane('moss', ['#39451d', '#5f7328', '#93a63a', '#cfe06a'], barb=.30, fine=270, dark=.45); K.vane('moss2', ['#2f3a1a', '#4c5e24', '#788a33', '#a9b84c'], barb=.30, fine=270, dark=.45); K.vane('beard', ['#55642c', '#7f9040', '#a8b45c', '#c9cd86'], barb=.30, fine=270, dark=.30)
pals(K, 'isle', ['#17131a', '#2a2020', '#4a3a26', '#5b6a2a', '#86983a', '#bccb52'], rough=.95); pals(K, 'bark', ['#2c2024', '#54403a', '#7e6650', '#a08a68'], rough=.92); pals(K, 'cat', ['#4a2c1c', '#744a2a', '#94683c'], rough=.95); pals(K, 'claw', ['#6a6248', '#40382c', '#1e1a18'], rough=.55); pals(K, 'tongue', ['#5a2c86', '#8a4cc4', '#b884e6'], rough=.45); pals(K, 'pod', ['#6a4a26', '#a07a34', '#cfae52', '#8a9a3a'], rough=.9); pals(K, 'cap', ['#4c5a24', '#7f8c34', '#b8a63c'], rough=.8)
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
FL, HL = [V(.185, .475, .50), V(.430, .470, .325), V(.495, .185, .455), V(.535, .050, .545)], [V(.120, .455, -.52), V(.440, .490, -.270), V(.515, .185, -.520), V(.555, .050, -.430)]
for n_, par, P in (('f', 'chest', FL), ('b', 'hips', HL)):
    for q, s_ in ((-1, 'L'), (1, 'R')):
        p_ = par
        for l, p in zip('abc', P[:3]): p_ = B(n_ + l + s_, p_, p * V(q, 1, 1))
CLAW, TOES = [], []
for n_, P, r, base in (('f', FL, (.130, .098, .088, .058), 22), ('b', HL, (.134, .108, .092, .060), 30)):
    a_, b_, c_ = [n_ + q + 'R' for q in 'abc']; b.cap(a_, P[0], P[1], r[0], r[1], .08); b.ell(b_, P[1] + V(.006, -.01, -.01), V(1, 1.05, 1.05) * r[1], .04); b.cap(b_, P[1], P[2], r[2], r[3], .05); b.ell(b_, lerp(P[1], P[2], .32), [r[2] * .98, .115, r[2] * 1.12], .05); b.cap(c_, P[2], P[3], r[3], r[3] * .98, .04); b.ell(c_, P[3] + V(.010, -.004, .020), [.074, .044, .078], .03)
    for a, l, w in ((-46, .115, .0205), (-20, .165, .0225), (4, .190, .0235), (30, .170, .0225), (66, .120, .0205)):
        d = V(np.sin(rad(base + a)), 0, np.cos(rad(base + a))); g = lambda t, y: V(P[3][0], y, P[3][2] + .01) + d * (.035 + l * t); Q = [g(.05, .052), g(.36, .060), g(.72, .038), g(1., .028)]; TOES.append((Q[0], Q[3]))
        for i in range(3): b.cap(c_, Q[i], Q[i + 1], w * (1.12 - .1 * i), w * (1. - .1 * i), .014)
        for t in (.36, .72): b.ell(c_, g(t, .062 - .022 * (t > .5)), V(1.08, .74, 1.0) * w, .010)
        CLAW.append((Q[3], d, l, c_))
# ------------------------------------------------------------------ head: long, broad and flat, the lids heavy
e, cc = K._e, K._c; K.nz = .33; s_drop = lambda p, d: K.drop(b.arrays(), np.asarray(p)[None], d)[0] - d * .0035
e('head', (0, .012, -.045), (.128, .092, .150), .05); e('head', (0, .004, .110), (.090, .060, .175), .06); e('head', (0, -.002, .255), (.064, .044, .085), .04); e('head', (.092, -.030, -.075), (.060, .070, .100), .05); e('head', (0, .036, .262), (.040, .022, .052), .03)
e('jaw', (0, -.064, .095), (.060, .024, .172), .022); e('jaw', (.030, -.070, -.050), (.090, .046, .120), .05); b.cut('jaw', h(0, -.0460, .165), np.array([.20, .0022, .200]), .010, rot(-8))
for p_, q_, r0, r1 in (((.058, .052, .150), (.084, .060, .070), .010, .018), ((.084, .060, .070), (.098, .046, -.005), .018, .013), ((.098, .046, -.005), (.100, .012, -.085), .013, .005)): cc('head', p_, q_, r0, r1, .022)
def eyepaint(x, y):
    """old sulphur, a tall soft pupil: it has all day"""
    S = x.shape; dx, dy = x - .02, y + .04; r = np.hypot(dx, dy) / .80; C = ramp2(['#f2c040', '#d89a28', '#a86c20', '#6a4020', '#301a14', '#140c10'], (r - .26) / .76); C = C * (1 - .22 * smooth(-.05, .45, y))[..., None]; pu = smooth(1.06, .92, np.hypot(dx / .13, dy / .58)); C = mix(C, X('#140c18'), pu)
    al_ = alive(C, C * (.05 + .22 * smooth(.98, .5, r) * (1 - pu))[..., None], x, y, iris=(.02, -.04, .80), pupil=(.15, .60), top=.20); C, E = [np.array(q, float) for q in al_]
    for px, py, a_, b_, k in ((-.30, .10, .13, .10, 1.), (.40, -.32, .20, .055, .5)): w = k * smooth(1.2, .7, np.hypot((x - px) / a_, (y - py) / b_)); C[..., :3] = mix(C[..., :3], V(1, 1, 1), w); E[..., :3] = E[..., :3] + .5 * w[..., None]
    lo_ = smooth(-.36, -.60, y + .25 * x * x); C[..., :3] = mix(C[..., :3], X('#ffe9c0'), .40 * lo_); return C, np.clip(E, 0, 1)      # wet: the lamp, the ground, and a line of water on the lower lid
K.eyeball((.0890, .028, .084), (.70, .17, .69), -4, .046, 1.26, [(-1.12, -.12), (-.76, .22), (-.25, .38), (.30, .36), (.80, .14), (1.14, -.18), (.78, -.50), (.15, -.64), (-.50, -.54)], sink=.000, hollow=(1.30, 1.10, .50), lift=.36, rim=(.0042, .0088), paint=lambda x, y: eyepaint(x, y))
ey_ = K.ball_
for m_, a0, a1, r0 in ((1.62, .15, .90, .0090), (2.05, .20, .82, .0075), (1.50, 1.12, 1.88, .0070), (1.88, 1.16, 1.84, .0060)):      # old lids in folds
    for q in range(8):
        P_ = []
        for t in (lerp(a0, a1, q / 8), lerp(a0, a1, (q + 1) / 8)): p_ = ey_['c'] + (ey_['u'] * np.cos(t * PI) * 1.12 + ey_['v'] * np.sin(t * PI) * .62) * m_ * ey_['z']; P_.append(s_drop(p_, ey_['d']))
        b.cap('head', P_[0], P_[1], r0 * np.sin(PI * (q + .35) / 8.7) ** .5, r0 * np.sin(PI * min(1, (q + 1.35) / 8.7)) ** .5 if q < 7 else .001, .008)
b.cut('head', h(.042, .032, .300), [.013, .010, .017], .006, rot(-20, 30))
for i, (z, y, w) in enumerate(((.66, .335, .15), (.74, .345, .145), (.82, .37, .135), (.905, .385, .125), (.98, .39, .118), (1.06, .41, .11))):      # loose skin under the throat, folded crosswise
    a = np.linspace(0, 1.35, 7); pts = [K.b and V(np.sin(q) * w, y + (1 - np.cos(q)) * w * .95, z + .035 * np.sin(q * 1.4 + i)) for q in a]
    for q in range(6): b.cap('neck' if z < .85 else 'neck1', pts[q], pts[q + 1], .017 * (1 - .12 * q), .017 * (1 - .12 * (q + 1)), .014)
yc = lambda z: float(np.interp(z, [-2.7, -2.12, -1.76, -1.40, -1.06, -.74, -.5, 0, .44, .84, 1.06], [.034, .085, .155, .26, .37, .45, .465, .43, .48, .535, .58])); bone_ = lambda z: 'neck1' if z > .98 else 'neck' if z > .76 else 'chest' if z > .22 else 'spine' if z > -.28 else 'hips' if z > -.80 else f'tail{int(np.clip(np.searchsorted([1.06, 1.40, 1.76, 2.12, 2.44], -z), 0, 5))}'
def skin_at(z, a, base=None):
    o = V(0, yc(z), z); d = V(np.sin(a), np.cos(a), 0); q = np.linspace(0, .6, 600); f = field(TRUNK if base is None else base, o + d * q[:, None]); i = np.nonzero(f > 0)[0]; p = o + d * q[i[0] if len(i) else -1]; return p, grads(TRUNK, p[None])[0]
def fold(pts, rad, bone, k=.014):
    for q in range(len(pts) - 1): b.cap(bone, pts[q], pts[q + 1], rad[q], rad[q + 1], k)
for z, sl, a0, a1, bn in ((.70, .05, .50, 1.75, 'neck'), (.775, .045, .55, 1.8, 'neck'), (.85, .04, .60, 1.8, 'neck'), (.925, .035, .65, 1.8, 'neck1'), (1.0, .02, .75, 1.8, 'neck1')):      # loose hide in folds round the neck
    P_ = [skin_at(z + sl * np.sin(3 * t), lerp(a0, a1, t)) for t in np.linspace(0, 1, 7)]; fold([p - n * .006 for p, n in P_], .019 * np.array([.3, .75, 1., 1., 1., .8, .4]), bn)
for z, dz, a0, a1, bn in ((.26, -.10, 1.25, 2.25, 'spine'), (.17, -.12, 1.30, 2.3, 'spine'), (.07, -.10, 1.35, 2.35, 'spine'), (-.05, -.06, 1.35, 2.35, 'spine'), (-.17, .02, 1.30, 2.3, 'spine')):      # the heavy flank hangs in folds
    P_ = [skin_at(z + dz * t ** 1.5, lerp(a0, a1, t)) for t in np.linspace(0, 1, 7)]; fold([p - n * .009 for p, n in P_], .022 * np.array([.3, .7, 1., 1.05, 1., .7, .3]), bn, .02)
for P, r0, (a_, b_) in ((FL, .092, ('faR', 'fbR')), (HL, .096, ('baR', 'bbR'))):      # creases at the elbow and the knee
    for t, bn, k_ in ((.80, a_, 1.02), (.93, a_, 1.0)):
        c0 = lerp(P[0], P[1], t); ax = unit(P[1] - P[0]); u0 = unit(np.cross(ax, V(0, 1, 0))); w0 = np.cross(ax, u0); fold([c0 + (u0 * np.cos(q) + w0 * np.sin(q)) * r0 * k_ for q in np.linspace(0, TAU, 11)], [.012] * 11, bn, .012)
PL = []; g = np.random.default_rng(11)
SPOT = ((.40, .0, .205), (-.03, -.02, .225), (-.47, .02, .215), (-.84, .0, .160), (.70, .0, .120), (.52, .86, .115), (.24, .92, .150), (-.14, .90, .165), (-.52, .94, .140), (.56, -.88, .115), (.20, -.92, .155), (-.20, -.90, .160), (-.56, -.92, .135), (.05, 1.50, .110), (.02, -1.52, .110), (-1.13, .0, .125), (-1.37, .0, .098), (-1.57, .0, .076), (-1.74, 0, .058), (-1.88, .0, .044), (-.88, .92, .080), (-.90, -.92, .080), (-1.14, 1.0, .055), (-1.14, -1.0, .055), (.90, .0, .070), (.80, .80, .060), (.80, -.80, .060))
for z, a, s_ in SPOT:      # the hide itself lifts into plates: broken, flat-topped, leaning, with steep edges
    p, n = skin_at(z, a); n = unit(n + V(0, .12, 0)); f = unit(V(0, 0, 1) - n * n[2]); sd = np.cross(n, f); ht = .040 + .16 * s_; g_ = np.random.default_rng(int(abs(z) * 1000 + 50 * a + 99)); BL = []
    for j in range(5 if s_ > .1 else 3):
        q = TAU * j / (5 if s_ > .1 else 3) + g_.uniform(-.4, .4); o = (sd * np.cos(q) + f * np.sin(q)) * s_ * .40; p2, n2_ = skin_at(z + o[2], np.arctan2((p + o)[0], (p + o)[1] - yc(z + o[2]))); nn_ = unit(n2_ * .75 + n * .25 + sd * g_.normal() * .10 + f * g_.normal() * .10); c_ = p2 + nn_ * ht * .28; r0 = s_ * g_.uniform(.46, .60); R_ = np.stack([unit(np.cross(nn_, f)), nn_, unit(np.cross(unit(np.cross(nn_, f)), nn_))], 1); R_ = R_ @ rot(0, g_.uniform(0, 180), 0)
        BL.append((p2, nn_, r0)); b.ell(bone_(z), c_, [r0 * .92, ht * .90, r0 * g_.uniform(.72, .95)], .008, R_)
    PL.append(dict(p=p, n=n, f=f, sd=sd, s=s_, h=ht, z=z, bone=bone_(z), g=g_, blobs=BL))
K.freeze(); FULL = K.base
for p, d, l, bn in CLAW: K.hard2([p - d * .012 + V(0, .003, 0), p + d * .024 + V(0, .012, 0), p + d * .056 + V(0, .000, 0), p + d * .074 - V(0, .022, 0)], [.0165, .0155, .0095, .0012], 'claw', bn, n=9, seg=8)
# the tongue: out to the left, tasting the air
T0 = h(0, -.048, .250); TC = catmull([T0, T0 + V(.004, -.004, .045), T0 + V(.012, -.018, .085), T0 + V(.022, -.040, .115)], 16); TW = np.linspace(.0044, .0030, 16)
for q in (-1, 1):      # thin, dark and flat; it splits along its own middle, so both tips are one piece with it
    e0 = TC[-1]; dr = unit(TC[-1] - TC[-3]); tip = catmull([e0, e0 + dr * .026 + V(.009 * q, 0, 0), e0 + dr * .046 + V(.026 * q, .000, 0), e0 + dr * .058 + V(.046 * q, .016, 0)], 14)[1:]; t = np.linspace(0, 1, 13)
    IN = np.vstack([TC, tip]); OUT = np.vstack([TC + V(1, 0, 0) * (q * TW)[:, None], tip + (V(q * .8, .1, -.6) * .0030) * ((1 - t) ** .8)[:, None]]); MID = (IN + OUT) / 2 + V(0, .0014, 0); ex.sheet('tongue', np.stack([IN, MID, OUT][::q]), 'jaw', n=V(0, 1, .2), soft=.3)
yy, xx = np.mgrid[0:128, 0:32] / V(127., 31.)[:, None, None]; c = ramp2(['#6a3a94', '#54287a', '#3e1a5c', '#2a1040'], 1 - yy) * (1 + .5 * np.exp(-((xx - .5) / .2) ** 2))[..., None]; ex.picture('tongue', c.clip(0, 1), c * .04, rough=.30)
# ------------------------------------------------------------------ on the plates: moss that joins them, two crooked trees, reeds
Y_ = V(0, 1, 0)
def top(p0, d=V(0, 1, 0), far=.35):
    """from outside down onto the finished body: the real ground of the island"""
    o = p0 + d * .30; q = np.linspace(0, far + .30, 500); f = field(FULL, (o - d * q[:, None]) * V(1, 1, 1)); i = np.nonzero(f <= 0)[0]; p = o - d * q[i[0] if len(i) else -1]; return p, grads(FULL, p[None])[0]
LAMP = V(.05, 1.02, .86)
def lamp_(P): return np.exp(-(np.linalg.norm((P - LAMP) * V(1, .75, .9), axis=1) / .42) ** 2)
hgt = lambda P: field(TRUNK, P)      # how far a point stands above the old skin: 0 = water between the plates
down(K, 'moss', (-.45, .20, -2.05), (.45, 1.0, 1.10), lambda P, N: (hgt(P) > .020) & (N[:, 1] > .25) & (noise3(P, 9., 2) > .50), lambda P, N: N * .1 - Y_ * .55 + (P - V(0, .5, 0)) * V(1, 0, 0) * 1.6 + V(0, 0, -.35), lambda P, N: .046 + .03 * noise3(P, 6., 2), lambda P, N: .030 + .012 * (P[:, 2] < -.8), lambda P, N: np.array([bone_(z) for z in P[:, 2]]), lambda P, N: np.clip(.4 + 1.6 * noise3(P, 7., 2) + 2.6 * lamp_(P), 0, 3), lift=.24, width=.40, m=3, sway=.9, half=False)
downpic(K, 'moss', (('#2e3c1a', '#5a6e2c'), ('#3c4e1e', '#70843a'), ('#4c5e24', '#8c9c48'), ('#6e6e26', '#c8bc5a')), hairs=20)
S = 1024; yy, xx = np.mgrid[0:S, 0:S] / (S - 1.); vv = 1 - yy
def strokes(L, C0, A0):
    """L: (points in the picture, half width at the root and the tip, colour)"""
    for P, w0, w1, c_ in L:
        C = catmull(np.c_[np.array(P, float), np.zeros(len(P))], 26)[:, :2]; W = np.linspace(w0, w1, 26)
        for a, e_, wa in zip(C[:-1], C[1:], W): x0, x1 = sorted((a[0], e_[0])); y0, y1 = sorted((a[1], e_[1])); m = 3 * wa + 3. / S; ix = slice(max(0, int((x0 - m) * S)), min(S, int((x1 + m) * S) + 1)); iy = slice(max(0, int((1 - y1 - m) * S)), min(S, int((1 - y0 + m) * S) + 1)); X0, Y0 = xx[iy, ix], vv[iy, ix]; d = e_ - a; t = np.clip(((X0 - a[0]) * d[0] + (Y0 - a[1]) * d[1]) / (d @ d + 1e-12), 0, 1); r = np.hypot(X0 - a[0] - d[0] * t, Y0 - a[1] - d[1] * t); k = np.clip((wa - r) * S + .5, 0, 1); C0[iy, ix] = mix(C0[iy, ix], X(c_) * (1 + .25 * (1 - r / max(wa, 1e-6)).clip(0, 1))[..., None], k); A0[iy, ix] = np.maximum(A0[iy, ix], k)
g = np.random.default_rng(4); C0, A0 = np.tile(X('#5a6a2a'), (S, S, 1)), np.zeros((S, S)); L = []; lf = []
def twig(p, a, l, w, k):
    q = [p + V(np.cos(a + bend * t), np.sin(a + bend * t), 0)[:2] * l * t for bend in (g.uniform(-.5, .5),) for t in (0, .35, .7, 1.)]; L.append((q, w, w * .45, '#4a3830'))
    if k:
        for t in (.30, .48, .66, .84, 1.): i = min(3, int(t * 3.01)); o = lerp(q[min(i, 2)], q[min(i, 2) + 1], t * 3 - min(i, 2)); twig(o, a + g.choice([-1, 1]) * g.uniform(.4, .95) * (t < 1), l * g.uniform(.42, .58) * (1.15 - .4 * t), w * .55, k - 1)
    else:
        for t in np.linspace(.15, 1., 6): i = min(2, int(t * 3)); o = lerp(q[i], q[i + 1], t * 3 - i); b_ = a + g.choice([-1, 1]) * g.uniform(.4, 1.3); l_ = g.uniform(.020, .038); lf.append(([o, o + np.array([np.cos(b_), np.sin(b_)]) * l_ * .5, o + np.array([np.cos(b_), np.sin(b_)]) * l_], g.uniform(.0050, .0085), .0015, g.choice(['#4c6424', '#66802c', '#88a03a', '#b0b84a', '#c8b048'])))
twig(np.array([.5, .02]), PI / 2, .56, .0085, 2); strokes(L, C0, A0); strokes(lf, C0, A0); ex.picture('twig', C0.clip(0, 1), C0.clip(0, 1) * .05, A0, rough=.95)
C0, A0 = np.tile(X('#8a9850'), (S, S, 1)), np.zeros((S, S)); L = []
for i in range(46): x0 = g.uniform(.08, .92); l_ = g.uniform(.35, .95) * (1 - 1.1 * abs(x0 - .5)); q = [np.array([x0 + g.normal() * .012 * k, 1 - l_ * k / 4]) for k in range(5)]; L.append((q, .0052, .0014, g.choice(['#5c6e34', '#7c8c46', '#9aa85c', '#b8c07a']))); L += [([q[k], q[k] + np.array([g.normal() * .02, -.045])], .0028, .0010, '#94a258') for k in (1, 2, 3)]
strokes(L, C0, A0); ex.picture('beard', C0.clip(0, 1), C0.clip(0, 1) * .05, A0, rough=.95)
def card(name, p, d, n, l, w, bn, bow=.12, m=4):
    d = unit(d); sd = unit(np.cross(n, d)); nn = np.cross(d, sd); t = np.linspace(0, 1, m); G = np.stack([p + np.outer(t, d) * l + np.outer(bow * l * t * t, nn) + sd * w * x - nn * (.18 * w * x * x) for x in (-1, 0, 1)]); ex.sheet(name, G, bn, v=(0, 1) if name == 'twig' else (1, 0), n=V(0, 1, .3), soft=.5)
def tree(I, off, ht, lean, seed, r0, nb):
    """a crooked trunk, roots that grip over the edge of the plate into the hide, thin boughs that fork again, twigs with small leaves, long moss"""
    g = np.random.default_rng(seed); bn = I['bone']; p, n = top(I['p'] + I['sd'] * off[0] * I['s'] + I['f'] * off[1] * I['s']); d = unit(V(0, 1, 0) + V(*lean) * .2); C = [p - Y_ * .02]; l = ht / 7
    for i in range(7): d = unit(d + V(*lean) * .20 + V(g.normal(), .16, g.normal()) * .62); C.append(C[-1] + d * l)
    K.hard2(C, r0 * np.array([1.55, 1.05, .88, .78, .64, .50, .34, .14]), 'bark', bn, mirror=False, n=22, seg=8); L_ = catmull(np.array(C), 80)
    for i in range(7):
        a = TAU * (i + g.uniform(-.25, .25)) / 7; Q = [p + Y_ * r0 * 1.9]; w = a
        for r_ in (1.5, 3.4, 5.6, 7.6): w = w + g.normal() * .22; o, on_ = top(p + V(np.cos(w), 0, np.sin(w)) * r0 * r_); Q.append(o + on_ * r0 * (.42 if r_ < 4 else .10 if r_ < 7 else -.25))
        K.hard2(Q, r0 * np.array([.72, .60, .42, .28, .10]), 'bark', bn, mirror=False, n=11, seg=5)
    ends = [(L_[-1], unit(L_[-1] - L_[-8]), .30)]
    for i in range(nb):
        t = lerp(.42, .95, i / (nb - 1)); o = L_[int(t * 79)]; a = i * 2.4 + g.uniform(-.3, .3) + np.arctan2(lean[2], lean[0]); q = V(np.cos(a), .30, np.sin(a)); l = ht * g.uniform(.24, .36) * (1.2 - .5 * t); P = catmull([o, o + q * l * .35 + V(0, -.03 * l, 0), o + q * l * .70 + V(g.normal() * .12, .16, g.normal() * .12) * l, o + q * l * 1.05 + V(g.normal() * .2, .22, g.normal() * .2) * l], 30); K.hard2(P[::5], np.linspace(r0 * .42, r0 * .07, 6), 'bark', bn, mirror=False, n=8, seg=5); ends.append((P[-1], unit(P[-1] - P[-6]), .26))
        for t2, sg in ((.45, 1), (.72, -1)): o2 = P[int(t2 * 29)]; q2 = unit(unit(P[-1] - P[0]) + np.cross(Y_, q) * sg * .9 + V(0, .25, 0)); l2 = l * .42; e2 = o2 + q2 * l2 + V(0, .10 * l2, 0); K.hard2([o2, o2 + q2 * l2 * .5, e2], [r0 * .20, r0 * .13, r0 * .05], 'bark', bn, mirror=False, n=5, seg=4); ends.append((e2, q2, .22))
        for t2 in (.55, .85): card('beard', P[int(t2 * 29)] + Y_ * .004, -Y_ + V(g.normal() * .05, 0, .05), V(np.cos(a + 1.3 * t2), 0, np.sin(a + 1.3 * t2)), ht * g.uniform(.24, .42), ht * .055, bn, .03)
    for o, q, s_ in ends:
        for j in range(3): w = unit(q + V(g.normal(), abs(g.normal()) * .5, g.normal()) * .55); card('twig', o - q * ht * .03, w, unit(V(g.normal() * .5, 1, g.normal() * .5)) if j else unit(np.cross(w, Y_) + V(0, .2, 0)), ht * s_ * g.uniform(.85, 1.2), ht * s_ * .55, bn, g.uniform(-.2, .1))
    return L_, ends
L0, E0 = tree(PL[0], (.05, -.30), .66, (.08, .25, .85), 4, .026, 6)
tree(PL[2], (-.10, .05), .52, (-.35, .30, -.55), 23, .022, 6)
for k, (i, x, y, ht, nb) in enumerate(((0, -.45, .35, .17, 13), (0, .55, .1, .13, 9), (1, .35, .30, .20, 15), (1, -.45, -.25, .16, 11), (2, .50, -.35, .18, 12), (3, -.1, .1, .17, 13), (7, .0, .1, .13, 9), (10, .0, .0, .14, 9), (8, .0, .0, .11, 8), (12, .0, .0, .11, 8), (15, .0, .0, .13, 10), (17, 0, 0, .08, 6), (4, .1, .0, .11, 8))):      # reeds stand in groups
    I = PL[i]; g = np.random.default_rng(80 + k); c_ = I['p'] + (I['sd'] * x + I['f'] * y) * I['s']
    for j in range(nb): r = np.sqrt(g.random()) * .16 * ht; a = g.uniform(0, TAU); o, on_ = top(c_ + V(np.cos(a) * r, 0, np.sin(a) * r)); w = V(np.cos(a) * r / ht * 1.6 + g.normal() * .06, 1, np.sin(a) * r / ht * 1.6 - .05 + g.normal() * .06); K.quill(o - Y_ * .008, w, V(np.cos(a), .1, np.sin(a)), ht * g.uniform(.6, 1.15), .0062, 'reed' if j % 2 else 'reed2', I['bone'], 'lance', bend=g.uniform(-.05, .42), camber=.3, mirror=False, m=6, nx=2)
    for j in range(3 if nb > 10 else 1): a = g.uniform(0, TAU); o, on_ = top(c_ + V(np.cos(a), 0, np.sin(a)) * .05 * ht); w = unit(V(g.normal() * .14, 1, g.normal() * .14)); q = o + w * ht * g.uniform(.95, 1.25); K.hard2([o, lerp(o, q, .6) + V(.004, 0, 0), q, q + w * .05], [.0026, .0022, .0020, .0008], 'cap', I['bone'], mirror=False, n=4, seg=4); K.hard2([q - w * .003, q + w * .004, q + w * .030, q + w * .035], [.002, .0068, .0068, .002], 'cat', I['bone'], mirror=False, n=4, seg=6)
# ------------------------------------------------------------------ the will-o'-the-wisp: a soft sulphur flame in an open seed pod
tip = E0[0][0]; LP = tip + V(.0, -.165, .035); B('lamp0', 'chest', tip); K.hard2([tip, tip + V(.006, -.050, .024), LP + V(0, .066, 0)], [.0042, .0030, .0050], 'pod', 'lamp0', mirror=False, n=10, seg=6)
for j in range(6):      # six dry husks, open below, one of them curled away
    a = TAU * j / 6 + .3; o = V(np.cos(a), 0, np.sin(a)); op = 1.25 if j == 1 else 1.; t = np.linspace(0, 1, 9); R_ = .060 * np.sin(PI * np.clip(.06 + .80 * t, 0, 1)) ** .85 * lerp(1., op, t); P = LP + np.outer(R_, o) + np.outer(.070 - .150 * t * (.86 if j == 1 else 1.), Y_); w = .021 * np.sin(PI * np.clip(.10 + .88 * t, 0, 1)) ** .8; sd = np.cross(o, Y_); G = np.stack([P + np.outer(w * x, sd) - np.outer(w * .30 * x * x, o) for x in (-1, -.5, 0, .5, 1)]); ex.sheet('husk', G, 'lamp0', v=(0, 1))
S = 512; yy, xx = np.mgrid[0:S, 0:S] / (S - 1.); vv = 1 - yy
ve = np.maximum(np.exp(-((xx - .5) / .035) ** 2), .8 * smooth(.10, .0, np.abs(((vv - .9 * np.abs(xx - .5)) * 9) % 1 - .5))); c = ramp2(['#8a6a2c', '#c89a34', '#e8c650', '#c8a040'], vv + .3 * (n2(xx * 4, vv * 5, 1., 3, 2) - .5)); c = mix(c, X('#5a3a1c'), .60 * ve); ex.picture('husk', c, c * (.34 * smooth(.0, .35, vv) * smooth(1.1, .5, vv) * (1 - .6 * ve))[..., None], rough=.95)
w0 = n2(xx * 2, vv * 2.2, 1., 3, 5) - .5; fx = (xx - .5 + .16 * w0 * vv) * 2; wd = pch([0, .12, .32, .60, .85, 1], [.10, .44, .52, .30, .10, .01])(np.clip(vv, 0, 1)); k_ = np.abs(fx) / np.maximum(wd, .01); a = smooth(1.15, .25, k_) * smooth(0, .08, vv) * smooth(1., .80, vv); c = ramp2(['#fffbe0', '#fff2a0', '#f4dc4a', '#d8c02c', '#a8a83a'], .85 * k_ ** 1.3 + .30 * vv - .10); ex.picture('flame', c, c * .95, .95 * a, rough=1.)
for j in range(3): a_ = PI * j / 3 + .35; sd = V(np.cos(a_), 0, np.sin(a_)); t = np.linspace(0, 1, 8); C = LP + np.outer(-.062 + .150 * t, Y_) + np.outer(.010 * np.sin(t * 5 + j), V(1, 0, .4)); ex.sheet('flame', np.stack([C + sd * .056 * x for x in (-1, -.5, 0, .5, 1)]), 'lamp0', n=V(0, 1, .2), soft=.9)
rr = np.hypot(xx * 2 - 1, yy * 2 - 1); q = np.linspace(-1, 1, 5); HD = unit(V(.62, .1, .78)); hs = unit(np.cross(V(0, 1, 0), HD)); hu = np.cross(HD, hs)
for k_, (r_, al) in enumerate(((.26, .55),)): ex.sheet('halo', np.stack([np.stack([LP - HD * .075 + hs * x * r_ + hu * y * r_ for y in q]) for x in q]), 'lamp0', look=HD, n=HD, soft=1.); c = ramp2(['#fff3a0', '#f4dc4a', '#c8c83a'], rr); ex.picture('halo', c, c * .8, al * np.clip(1 - rr, 0, 1) ** 2., rough=1.)
# ------------------------------------------------------------------ the tide of mist: low violet falls of fog out of the gaps, torn below, flowing on along the ground behind it
S = 768; v_ = 1 - np.mgrid[0:S, 0:S][0] / (S - 1.); u_ = np.mgrid[0:S, 0:S][1] / (S - 1.)
for i in range(3):
    w0 = n2(u_ * 1.4, v_ * 2.0, 1., 3, 80 + i * 5) - .5; w1 = n2(u_ * 3.4, v_ * 5., 1., 3, 60 + i * 5) - .5; x = (u_ - .5) * 2 + (.80 * w0 + .34 * w1) * smooth(0, .35, v_); st = n2(x * 1.7 + 1.5 * w1, v_ * 3.0 + w0, 1., 4, 90 + i * 3); bl = n2(u_ * 3 + w0, v_ * 6. + w1, 1., 4, 20 + i)
    a = np.exp(-(np.abs(x) / (.34 + .34 * v_)) ** 2.) * smooth(1.0, .45, v_ + .70 * (bl - .5) + .3 * (st - .5)) * lerp(.85, -.10 + 1.7 * st, smooth(.0, .30, v_)).clip(0) * smooth(0, .14, v_) * .86; a = a * smooth(0, .16, u_) * smooth(1, .84, u_) * smooth(1., .90, v_)
    c = ramp2(['#6c569c', '#8672b0', '#a392c8', '#beb0da', '#d4cae8', '#e0daee'], .05 + v_ * .75 + .9 * (st - .5) + .3 * (bl - .5)); ex.picture(f'tide{i}', c, c * (.10 + .12 * st)[..., None], np.clip(a * .86, 0, .62), rough=1.)
def fall(z, sg, w, a0, run, name, off=.030, out=.16, ph=0.):
    """from the water between two plates over the flank, off the belly, down to the ground and away behind"""
    n_, m_ = 7, 24; G = np.zeros((n_, m_, 3)); W = []
    for i in range(n_):
        x = i / (n_ - 1) - .5; zz = z + 2 * w * x; o = [skin_at(zz, sg * a, FULL) for a in np.linspace(a0, 1.50, 6)]; P = [p + unit(p - V(0, yc(zz), zz)) * (off + .010 * k) for k, (p, n) in enumerate(o)]; l = P[-1]; sp = 1 + .5 * run; e_ = V(sg, 0, 0)
        P += [V(l[0] + sg * .05, l[1] * .55, zz - .03 * run), V(l[0] + sg * (.10 + .4 * out), .060 + .02 * np.sin(5 * x + ph), zz - .16 * run), V(l[0] + sg * (.12 + out * (1 + 1.2 * x * -sg * 0) + .16 * x), .040 + .025 * np.sin(4 * x + ph + 1), z + 2 * w * x * sp - .48 * run), V(l[0] + sg * (.12 + out * .8 + .34 * x), .055 + .02 * np.sin(6 * x + ph), z + 2 * w * x * sp - .92 * run)]
        G[i] = catmull(np.array(P), m_ * 3)[1::3][:m_]
    ex.sheet(name, G, bone_(z), n=V(sg * .5, .8, .2), soft=.75)
for i, (z, w, a0, rn_) in enumerate(((.17, .085, .92, .45), (-.08, .10, .75, .70), (-.33, .12, .80, .85), (-.74, .13, .55, .95), (-1.02, .13, .50, 1.0), (-1.30, .12, .55, 1.0))):
    for sg in (1, -1):
        fall(z + .03 * sg, sg, w, a0, rn_ * (.4 if i < 2 else 1), f'tide{(i + (sg > 0)) % 3}', out=.02 if i < 2 else .16, ph=i)
        if i % 2 and i > 1: fall(z - .05 + .02 * sg, sg, w * 1.15, a0 + .1, rn_ * 1.25, f'tide{(i + 1 + (sg > 0)) % 3}', .055, .28, ph=i + 2)
# ------------------------------------------------------------------ skin
def _skin(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(A); x, y, z = q.T; fine = noise3(P, 90., 3) - .5; big = noise3(P, 4.5, 3) - .5; mid = noise3(P, 13., 3) - .5; hd = smooth(-.17, -.10, z) * (P[:, 1] > .42); hg = field(TRUNK, P); leg = (A[:, 0] > .30) & (P[:, 1] < .60) & (hg > .02)
    lip = np.abs(y + .046 - np.tan(rad(8)) * (z - .165)) < .030; siz = np.where(hd > .01, np.where(lip & (z > -.06), 2, 0), np.where((N[:, 1] + .5 * mid > .38) & ~leg, 3, np.where((N[:, 1] < -.35), 2, 1)))      # beads: fine on the flank, larger along the back, round the jaw and under the belly
    pt, po = np.ones(n), np.full(n, .5)
    for k, sz in enumerate((.0088, .0165, .0190, .0360)):
        on = siz == k
        if on.any(): a_, b_ = pebbles(P * (V(1, 1, .8) if k == 2 else V(1, 1, 1)), sz, 3 + k, on); pt[on], po[on] = a_[on], b_[on]
    up = np.clip(.50 + .46 * N[:, 1] + .22 * big + .14 * mid + .13 * (po - .5), 0, 1); c = ramp(['#ead9a0', '#d4b468', '#b08a4a', '#8c6440', '#74503c', '#604438'], up)
    row = np.abs(((P[:, 2] * 5.0 + .35 * big) % 1) - .5) * 2; bd = smooth(.55, .85, row + .5 * (po - .5)) * smooth(-.35, .1, N[:, 1] + .3) * (1 - hd); c = mix(c, X('#54385e'), .45 * bd)      # violet dusk in bands across it
    ph_ = (P[:, 2] * 15.0 + .5) % 1 - .5; an_ = np.arctan2(A[:, 0], P[:, 1] - .45); qh = ((an_ * 3.4 + .5 * (np.floor(P[:, 2] * 15. + .5) % 2)) % 1) - .5; oc = smooth(.34, .22, np.hypot(ph_, qh * 1.1) + .22 * (po - .5)) * (1 - bd) * (1 - hd) * smooth(-.5, 0., N[:, 1] + .25); c = mix(c, X('#e0bc58'), .55 * oc * (1 - .8 * smooth(.28, .36, A[:, 0]) * (P[:, 1] < .55)))      # rows of sulphur beads, as real monitors wear them
    c = c * (.60 + .42 * pt + .15 * (po - .5))[:, None]; c = mix(c, X('#2e2036'), .42 * (1 - pt) * smooth(.2, .8, up)); hm = .0060 * smooth(0, 1, pt) * np.array([.34, .7, .62, 1.25])[siz] + .0008 * fine; wet = smooth(.30, .12, P[:, 1] + .10 * mid) + smooth(-.2, -.7, N[:, 1]); ro = np.clip(.82 - .24 * np.clip(wet, 0, 1), .30, 1); em = np.zeros((n, 3))
    vf = np.abs(noise3(P * V(1, .55, .8), 5.5, 3) - .5) * 2 + .10 * (noise3(P, 30., 2) - .5); vn = smooth(.095, .01, vf) * smooth(.38, .58, noise3(P + 7., 3., 2)); vw = smooth(.17, .0, vf) * smooth(.38, .58, noise3(P + 7., 3., 2)); seam = 1 - pt; tv = np.clip(.5 + 1.6 * big + .9 * (.30 - P[:, 1]), 0, 1); vc = ramp(['#7446b0', '#8c5cc0', '#b89a52', '#e4d048'], tv)      # the marsh light: it runs from the water of the back through the seams between the beads, down flanks and legs, up into the brow
    zone = smooth(1.14, 1.04, P[:, 2]) * smooth(-2.02, -1.90, P[:, 2]); D = np.min([np.linalg.norm(P - I['p'], axis=1) / I['s'] for I in PL], axis=0); lt = lamp_(P)
    pl = smooth(.008, .020, hg) * zone * (~leg) * smooth(1.6, 1.25, D); edge = smooth(.003, .012, hg) * smooth(.034, .020, hg) * zone * (~leg) * smooth(1.6, 1.25, D); ck = np.abs(noise3(P * V(1, .5, 1), 26., 3) - .5) * 2; ck = smooth(.09, .0, ck)      # plates: old horn with broken, wet dark edges
    pc = ramp(['#4a3438', '#7a5440', '#96704a', '#b89460'], np.clip(.25 + 9 * (hg - .01) + .5 * mid + .3 * (po - .5), 0, 1)) * (.62 + .42 * pt)[:, None]; pc = mix(pc, X('#24162e'), .8 * ck); c = mix(c, pc, .85 * pl); hm = hm - .006 * ck * pl; ms = smooth(.48, .60, noise3(P, 9., 2) + .35 * (N[:, 1] - .5) + .12 * fine + 1.2 * np.clip(hg - .02, 0, .1)) * pl * smooth(.0, .4, N[:, 1]); mc = ramp(['#2c3a1a', '#4a5c26', '#728238', '#b4ac4c'], np.clip(.35 + 1.1 * mid + .5 * fine + .9 * lt, 0, 1)); c = mix(c, mc, .92 * ms); hm = hm * (1 - .6 * ms) + .003 * fine * ms; ro = lerp(ro, .95, ms)
    cr = smooth(.30, .75, N[:, 1] * .5 + .5) * smooth(1.45, 1.05, D + .5 * mid + .5 * (noise3(P * V(1, .3, 1), 20., 2) - .5)) * smooth(.05, .25, N[:, 1] + .2) * (1 - pl) * (~leg)      # moss creeping down from the plates
    bk = smooth(.012, .004, hg) * smooth(.10, .42, N[:, 1] + .25 * mid) * smooth(1.50, 1.22, D) * zone * (~leg)      # the water that lies between them, dark violet, with the evening sky in it
    c = mix(c, mc, .75 * cr * (1 - bk)); ro = lerp(ro, .95, .7 * cr * (1 - bk)); rp = noise3(P * V(1, 1, .35), 16., 3); sk = smooth(.60, .72, rp); w = mix(np.tile(X('#24124a'), (n, 1)), X('#5a3a9a'), smooth(.36, .54, rp)); w = mix(w, X('#9a88e4'), .70 * sk); w = mix(w, X('#ffe25a'), np.clip(.7 * lt * smooth(.58, .70, rp), 0, .5)); c = mix(c, w, bk); hm = hm * (1 - bk) + .0009 * rp * bk; ro = lerp(ro, .16, bk)
    em = em + w * (bk * (.10 + .18 * sk))[:, None] + X('#e8cc3a') * (.20 * lt * (.35 * ms + .25 * pl + .5 * bk * sk + .10))[:, None]
    fc = ramp(['#f0dc96', '#dcb85a', '#b98a42', '#94643c', '#7a5242'], np.clip(.42 + .34 * N[:, 1] + 1.2 * (y + .02) + .24 * big + .12 * mid + .08 * (po - .5), 0, 1)); fc = mix(fc, X('#e2c060'), .22 * smooth(.78, .90, po)); fc = mix(fc, X('#5a3a72'), .50 * smooth(.62, .85, np.abs(((z * 5.5 + .5 * big) % 1) - .5) * 2) * smooth(-.02, .05, y)); fc = fc * (.66 + .38 * pt + .12 * (po - .5))[:, None]; fc = mix(fc, X('#3a2450'), .35 * (1 - pt)); c = mix(c, fc, hd); st = np.exp(-((y - .018 + .42 * (.05 - z)) / .011) ** 2) * smooth(.06, .0, z) * smooth(-.17, -.12, z) * (x > .05); c = mix(c, X('#2c2a1c'), .7 * st * hd)
    my = -.0460 + np.tan(rad(8)) * (z - .165); mo = np.exp(-((y - my) / .0050) ** 2) * smooth(-.075, -.05, z) * hd; c = c * (1 - .72 * mo)[:, None]; hm = hm - .003 * mo; lb = smooth(.026, .018, np.abs(y - my)) * smooth(-.06, -.03, z) * hd; sc = np.abs(((z * 1.0 + .3 * x) / .021) % 1 - .5) * 2; c = c * (1 - .28 * lb * smooth(.80, .98, sc))[:, None]; hm = hm - .0012 * lb * smooth(.80, .98, sc)
    nd = np.linalg.norm((q - V(.046, .034, .310)) / V(.016, .013, .019), axis=1); c = c * (1 - .80 * smooth(1.15, .75, nd))[:, None]
    ey = K.ball_; r2 = np.linalg.norm(A - ey['c'], axis=1) / ey['z']; c = mix(c, c * V(.62, .56, .60), smooth(2.2, 1.2, r2) * .55); fo_ = np.exp(-(((r2 - 1.95 + .1 * np.sin(np.arctan2(y - .02, z - .06) * 5)) / .09) ** 2)) + np.exp(-(((r2 - 2.35) / .08) ** 2)); hm = hm - .0014 * fo_ * hd; c = c * (1 - .28 * np.clip(fo_, 0, 1) * hd)[:, None]
    wk = np.abs(noise3(P * V(1, 1, 3.2), 7., 3) - .5) * 2; wk = smooth(.07, 0, wk) * (1 - hd) * (1 - bk) * (1 - pl) * smooth(.35, -.2, N[:, 1]); c = c * (1 - .26 * wk)[:, None]; hm = hm - .003 * wk
    mg = (1 - bk) * (1 - pl) * (1 - .7 * cr); c = mix(c, vc * .8, (.75 * vn * smooth(.15, .75, seam) + .14 * vw) * mg); em = em + vc * ((.50 * vn * smooth(.15, .75, seam) + .035 * vw) * mg)[:, None]
    for a_, e_ in TOES: tt, dd = kit.seg_d(A, a_, e_); s_ = np.abs((tt * np.linalg.norm(e_ - a_) / .024) % 1 - .5) * 2; t_ = smooth(.80, .98, s_) * smooth(.034, .028, dd) * (N[:, 1] > .1); c = c * (1 - .30 * t_)[:, None]; hm = hm - .0016 * t_
    return c, hm, ro, em
K._skin = _skin
# ------------------------------------------------------------------ on its way: the body bends as it walks, the head turned to you
K.pose = dict(root=[0, .10, 0], spine=[0, .05, 0], chest=[0, -.02, 0], neck=[-.06, -.02, 0], neck1=[-.02, .0, 0], head=[.10, .06, -.05], jaw=[.0, 0, 0], faR=[0, .26, 0], faL=[0, .22, 0], baR=[0, -.20, 0], baL=[0, -.16, 0], tail0=[0, -.22, 0], tail1=[0, -.36, 0], tail2=[0, -.44, 0], tail3=[0, -.46, 0], tail4=[0, -.40, 0], tail5=[0, -.30, 0])
K.vanes(); ex.done()
from wonder import wonder
wonder(K, shed=[K.m_region(0, (.30, .35, .0), (.40, .40, .80))], into='mist', trace='none', power=tuple(LP), reach=.35, colors=['#7a4bb0', '#e0d23a', '#c9e85a'])
K.save(res=.0072, tris=34000, head_tex=2.4)
