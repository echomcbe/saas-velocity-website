"""POISON 08. ANOPHELIA, the Night Doctor, 1.2 m.
Power: the serum in the clear round belly; in the beam ("Full Dose") the fever clouds race through it, run up the body and leave through the glass needle.

ONE IDEA   A lantern of medicine on stilts: under a small silver body hangs a clear round belly, and every fever it ever cured swims in it as a cloud of colour.
STORY      It comes at night, when the window is a hand wide open. It has never hurried and it has never been called.
IMPOSSIBLE Clear drops of the same skin hang by threads from a living ring and circle the belly, each with a fever of its own; the last one stays empty.
SHAPE      A cage of six long arched legs, one glowing globe in the middle, a small bowed head with two silver plumes, one long needle.
FACE       A small round head in fine silver scales, two large dark honeycomb eyes at its sides, no mouth at all, only the needle.
MOTIF      The round clear vessel (belly, drops, eyes). COLOUR 55 pearl grey, 25 magenta light, 10 violet, 10 mint."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from poisonkit2 import *
K = Plumes('poison_08'); b = K.b; B = b.bone; K.alive = .04; ex = K.ex = Extra(K); rn = np.random.default_rng(8); J = lambda k: rn.uniform(1 - k, 1 + k)
pth = lambda P: (lambda t: np.stack([np.interp(t, np.linspace(0, 1, len(P)), P[:, q]) for q in range(3)], 1))
# ------------------------------------------------------------------ colours
K.vane('fur', ['#8a8b99', '#c0c3cf', '#e8eaf2', '#fffaff'], barb=.12, dark=.30, glow=.02); K.vane('fur2', ['#71717f', '#a6a8b5', '#d2d4de', '#f4eef6'], barb=.12, dark=.35); K.vane('ruff', ['#a7a3b4', '#e2dfe8', '#fbf6fa'], rim='#ffffff', rimw=.35, dark=.35, glow=.03)
K.vane('cap', ['#565664', '#8f929f', '#ccd0da', '#eef0f6'], rim='#ffffff', rimw=.25, shaft='#f6f6fa', dark=.4); K.vane('ant', ['#8a8c9a', '#cfd2dc', '#f4e6f2', '#ffb3de'], barb=.08, dark=.2, glow=.03); K.vane('boot', ['#7a7c8a', '#c9ccd6', '#f0dcea', '#e85cae'], barb=.14, dark=.3, glow=.03)
pals(K, 'leg', ['#3a3846', '#5d5e6c', '#9698a6', '#c8ccd6'], rough=.72); pals(K, 'knee', ['#e6e8ee', '#f4d6e6', '#e6e8ee'], rough=.7); pals(K, 'silver', ['#b4b8c4', '#e4e7ee', '#b4b8c4'], rough=.55); pals(K, 'ring', ['#ff9ad8', '#ffd8f0', '#ff9ad8'], rough=.6, glow=.55); pals(K, 'hair', ['#f4b8dc', '#ffe6f4', '#ffffff'], rough=.6, glow=.35); pals(K, 'thread', ['#e0269a', '#ff5cba', '#ffb3de'], rough=.6, glow=.7)
# ------------------------------------------------------------------ body: small, bowed, silver
H = 1.; hc = V(0, .872, .265); K.H, K.hc, K.S, K.L = H, hc, .6, .6; h = K.h; BC, BR = V(0, .505, -.155), V(.222, .222, .242)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .775, -.02]); B('chest', 'hips', [0, .800, .06]); B('neck', 'chest', [0, .845, .165]); B('head', 'neck', [0, .865, .225]); B('tail0', 'hips', [0, .765, -.085]); B('ring0', 'tail0', BC); B('ring1', 'tail0', BC)
K.nk, K.nb, K.tail = [V(0, .845, .165), hc], V(0, .80, .06), [V(0, .765, -.085), V(0, .74, -.14)]
b.ell('chest', [0, .800, .065], [.092, .098, .118], .05); b.ell('hips', [0, .785, -.030], [.062, .060, .075], .05); b.cap('neck', V(0, .835, .150), hc + V(0, -.008, -.045), .046, .036, .03)
b.chain(['tail0', 'tail0'], [V(0, .775, -.06), V(0, .765, -.115), BC + V(0, BR[1] - .006, 0)], [.040, .032, .042], .04)
e, cc = K._e, K._c; K.nz = .10
e('head', (0, .006, -.006), (.056, .060, .066), .03); e('head', (0, .000, .034), (.034, .036, .040), .03); e('head', (0, -.026, .050), (.022, .020, .032), .025); cc('head', (0, -.034, .060), (0, -.054, .090), .013, .0065, .014)
def eyepaint(x, y):
    """a deep violet dome of a thousand small windows; the light swims in it, kind and quiet"""
    r = np.hypot(x, y); q = 10.; gx, gy = x * q, y * q / .866; row = np.floor(gy + .5); best = np.full(x.shape, 9.); sec = best.copy(); idx = np.zeros(x.shape)
    for dr in (-1, 0, 1):
        rw = row + dr; off = .5 * (rw % 2); cx = np.floor(gx - off + .5)
        for dc in (-1, 0, 1): px, py = cx + dc + off, rw; d = np.hypot(gx - px, (gy - py) * .866); id_ = np.sin(px * 12.98 + py * 78.2) * 43758.5; id_ = id_ - np.floor(id_); sw = d < best; sec = np.where(sw, best, np.minimum(sec, d)); idx = np.where(sw, id_, idx); best = np.where(sw, d, best)
    seam = smooth(.16, .02, sec - best); C = ramp2(['#150a26', '#2a1450', '#5a2a9a', '#a04ad0', '#f07cd0', '#ffc4e6'], .10 + .62 * smooth(.35, -1.0, y + .25 * x) + .30 * (idx - .5) + .20 * smooth(.6, 1.05, r)); mi = np.exp(-(((x - .42) / .34) ** 2 + ((y + .50) / .22) ** 2)); C = mix(C, X('#8af0d8'), .55 * mi)
    gz = smooth(.46, .30, np.hypot(x - .06, y - .02)); C = mix(C, X('#0e0618'), .86 * gz); C = C * (1 - .85 * seam * (1 - .5 * gz))[..., None]; E = C * (.16 + .34 * smooth(.2, -.8, y))[..., None] * (1 - .9 * gz)[..., None]
    for px, py, s_, k in ((-.30, .40, .150, 1.), (-.02, .56, .060, .8), (.36, -.34, .075, .45)): w = k * smooth(1.15, .75, np.hypot(x - px, y - py) / s_); C = mix(C, V(1, 1, 1), w); E = E + .55 * w[..., None]
    return C, np.clip(E, 0, 1)
K.eyeball((.050, .012, .014), (.93, .10, .36), 0, .046, 1.06, [(np.cos(q) * .93, np.sin(q) * .90) for q in np.linspace(0, TAU, 14)[:-1]], sink=-.020, hollow=(.98, .96, .30), lift=.05, rim=(.0012, .0016), paint=lambda x, y: eyepaint(x, y))
K.freeze(); FULL = K.base
# ------------------------------------------------------------------ six long legs, arched like the ribs of a vault
LEG = {'fa': [V(.055, .775, .120), V(.290, 1.045, .265), V(.400, .520, .385), V(.475, .012, .500)], 'l2a': [V(.066, .765, .050), V(.345, 1.090, -.205), V(.500, .500, -.310), V(.600, .012, -.330)], 'ba': [V(.050, .755, -.010), V(.215, 1.130, -.430), V(.320, .550, -.690), V(.420, .012, -.900)]}
for n_, P in LEG.items():
    q0 = n_[:-1]
    for q, s_ in ((-1, 'L'), (1, 'R')):
        p_ = 'chest' if n_ != 'ba' else 'hips'
        for l, p in zip('abc', P[:3]): p_ = B(q0 + l + s_, p_, p * V(q, 1, 1))
    a_, b_, c_ = [q0 + l + 'R' for l in 'abc']; out = unit(V(P[1][0], 0, P[1][2] - .05)); up = V(0, 1, 0)
    F1 = [P[0], lerp(P[0], P[1], .5) + up * .055 - out * .030, P[1]]; F2 = [P[1], lerp(P[1], P[2], .45) + out * .050 + up * .02, P[2]]; F3 = [P[2], lerp(P[2], P[3], .5) - out * .034, P[3] - V(0, .0, 0), P[3] + out * .045 + V(0, -.004, 0)]
    K.hard2(F1, [.0135, .0105, .0082], 'leg', a_, n=11, seg=7); K.hard2(F2, [.0082, .0070, .0056], 'leg', b_, n=12, seg=7); K.hard2(F3, [.0058, .0046, .0038, .0012], 'leg', c_, n=12, seg=6)
    for p, r, bn in ((P[1], .0125, b_), (P[2], .0090, c_)): K.hard2([p - up * r * 1.05, p - up * r * .6, p, p + up * r * .6, p + up * r * 1.05], [.001, r * .82, r, r * .82, .001], 'knee', bn, n=9, seg=9)
    C1, C2 = catmull(F1, 40), catmull(F2, 40)
    C3 = catmull(F3, 40)
    for C, bn, t, r in ((C1, a_, .62, .0112), (C2, b_, .30, .0088), (C2, b_, .52, .0080), (C3, c_, .30, .0066), (C3, c_, .50, .0060)): j = int(t * 39); T = unit(C[j + 1] - C[j - 1]); K.hard2([C[j] - T * .021, C[j] - T * .014, C[j] + T * .014, C[j] + T * .021], [r * .7, r, r, r * .7], 'knee', bn, n=4, seg=7)      # the pale bands of its kind
    T = unit(C2[-1] - C2[-8]); s0 = unit(np.cross(T, V(.2, .3, 1))); s1 = np.cross(T, s0); kk = np.arange(40) // 8; an = TAU * (np.arange(40) % 8 + .5 * (kk % 2)) / 8; D = np.outer(np.cos(an), s0) + np.outer(np.sin(an), s1); LL = np.array([.150, .135, .115, .092, .070])[kk] * rn.uniform(.85, 1.15, 40)      # a soft cuff of long silver down above the foot joint, dipped in magenta
    locks(K, 'cuff', C2[20 + 4 * kk] + D * .003, unit3(T + D * (.10 + .05 * kk)[:, None]), D, LL, .021, b_, np.minimum(3, kk * .8), lift=.12, m=4, sag=.02)
# ------------------------------------------------------------------ silver fur
g_ = PI * (3 - 5 ** .5)
Y_, Z_ = V(0, 1, 0), V(0, 0, 1); fr_ = lambda P: smooth(.03, .14, P[:, 2]) * smooth(.86, .78, P[:, 1])
down(K, 'down', (0, .66, -.12), (.14, .95, .225), lambda P, N: (P[:, 2] > -.105) & (P[:, 2] < .215), lambda P, N: -Z_ * (1 - 1.1 * fr_(P))[:, None] - Y_ * (.35 + .75 * fr_(P))[:, None], lambda P, N: .046 + .046 * fr_(P) + .022 * smooth(.12, .20, P[:, 2]), .0118, lambda P, N: np.where(P[:, 2] > .150, 'neck', np.where(P[:, 2] > -.02, 'chest', 'hips')), lambda P, N: np.clip(1.2 + 1.6 * N[:, 1] + 1.4 * smooth(.10, .20, P[:, 2]), 0, 3), lift=.24, width=.30, m=4, sway=.22)
P = np.array([V(np.sin(a), np.cos(a), 0) for a in np.linspace(.06, PI - .06, 13)]); T = unit(V(0, .28, 1)); Q = unit3(P - np.outer(P @ T, T))      # a white scarf of longer down round the neck
for r_, (z_, L_) in enumerate(((.0, .100), (.012, .085), (.024, .066))): locks(K, 'down', V(0, .846, .160) + T * z_ + Q * .036, unit3(Q * .80 - T * .62 - Y_ * .30), unit3(Q + T * .5), L_ * rn.uniform(.85, 1.15, 13), .026, 'neck', 3, lift=.10, m=4, seed=r_)
downpic(K, 'down', (('#a5a3ba', '#d6d4e4'), ('#b8b7ca', '#e8e6f2'), ('#cdccdb', '#f8f6fc'), ('#e2dcec', '#ffffff')), hairs=22); downpic(K, 'cuff', (('#c4c4d4', '#f0a6d6'), ('#d8d6e4', '#f7bfe2'), ('#e8e4f0', '#fbd8ee'), ('#f4f0f8', '#ffffff')), hairs=16)
ey = K.ball_
# ------------------------------------------------------------------ the two plumes
AN = catmull([h(.020, .052, .022), h(.052, .130, .070), h(.104, .215, .070), h(.170, .262, .000), h(.232, .262, -.095)], 60); AT = unit3(np.gradient(AN, axis=0)); B('ant0R', 'head', AN[0]); B('ant0L', 'head', AN[0] * V(-1, 1, 1))
K.hard2(AN[::6], np.linspace(.0052, .0012, 10), 'silver', 'ant0R', n=22, seg=6)
for i in range(25):
    t = .10 + .88 * i / 24; j = int(t * 59); T = AT[j]; s0 = unit(np.cross(T, V(.35, .2, 1))); L_ = .078 * float(np.sin(PI * np.clip(.12 + .84 * t, 0, 1)) ** .7)
    for q in (-1, 1): K.quill(AN[j], s0 * q + T * .85, np.cross(T, s0), L_ * J(.06), .0048, 'ant', 'ant0R', 'lance', bend=.12, side=-.18 * q, camber=.2, m=5, nx=3)
# ------------------------------------------------------------------ the glass needle
N0 = h(0, -.048, .082); ND = unit(V(0, -.66, .75)); NL = .36; v, f, q = sweep([N0 - ND * .012, N0 + ND * NL * .4, N0 + ND * NL * .8, N0 + ND * NL], np.array([.0082, .0070, .0052, .0008]), n=20, seg=12); S = 512; yy, xx = np.mgrid[0:S, 0:S] / (S - 1.); vv = 1 - yy
ex.mesh('needle', v, f, np.c_[np.tile(np.arange(12) / 12, 20)[:len(v)] if len(v) == 240 else np.resize(np.arange(12) / 12, len(v)), 1 - q], 'head', look=v - (N0 + np.outer((v - N0) @ ND, ND))); hl = np.exp(-((xx - .25) / .06) ** 2) + .5 * np.exp(-((xx - .70) / .05) ** 2); c = mix(ramp2(['#d9dde6', '#f0f4fa', '#ffffff'], vv), X('#ffffff'), hl); ex.picture('needle', c, c * (.10 + .25 * hl)[..., None], np.clip(.26 + .5 * hl + .3 * smooth(.9, 1., vv), 0, 1), rough=.3)
K.hard2([N0, N0 + ND * NL * .5, N0 + ND * NL * .90], [.0034, .0028, .0008], 'thread', 'head', mirror=False, n=12, seg=6)
for t, r in ((.0, .0130), (.10, .0100)): K.hard2([N0 + ND * (NL * t - r * .8), N0 + ND * (NL * t - r * .4), N0 + ND * (NL * t + r * .4), N0 + ND * (NL * t + r * .8)], [r * .4, r, r, r * .4], 'silver', 'head', mirror=False, n=7, seg=10)
# ------------------------------------------------------------------ the belly: serum in clear glass, every fever a cloud
def ball(k, y1=PI / 2, n=20, m=36, BR=BR): a, q = np.linspace(-PI / 2, y1, n), np.linspace(0, TAU, m + 1); d = np.stack([np.outer(np.cos(a), np.sin(q)), np.outer(np.sin(a), np.ones(m + 1)), np.outer(np.cos(a), np.cos(q))], 2).reshape(-1, 3); return BC + d * BR * k, gridf(n, m + 1), np.c_[np.tile(np.linspace(0, 1, m + 1), n), 1 - (np.repeat(a, m + 1) / PI + .5)], d
S = 1024; yy, xx = np.mgrid[0:S, 0:S] / (S - 1.); la, lo = (.5 - yy) * PI, xx * TAU; D3 = np.stack([np.cos(la) * np.sin(lo), np.sin(la), np.cos(la) * np.cos(lo)], -1); nz = lambda q, f_, o, s_: noise3((q * V(1, 1.25, 1) + s_).reshape(-1, 3), f_, o).reshape(S, S)
FEV = [('#5a1bb0', '#9a5cf0', '#e2ccff'), ('#0f9a86', '#58e2bc', '#e4fff2'), ('#c80f84', '#ff4cb4', '#ffd0ec'), ('#e8703c', '#ffb46a', '#fff0cc'), ('#2f6fd0', '#7ab8ff', '#e0f4ff')]
def fevers(seed, k, size, soft):
    """clouds with a colour of their own that lie apart in the serum: billows bright above, deep below"""
    g = np.random.default_rng(seed); wv = np.stack([nz(D3, 1.9, 3, seed + 3. * i) for i in range(3)], -1) - .5; w2 = np.stack([nz(D3, 5.5, 3, seed + 20 + 3. * i) for i in range(3)], -1) - .5; Q = D3 + .75 * wv + .12 * w2; bl = nz(Q, 5., 4, seed + 9.); C = np.zeros((S, S, 3)); A = np.zeros((S, S)); i_ = np.arange(k) + .5; ph = i_ * PI * (3 - 5 ** .5) + seed; y_ = 1 - 2 * i_ / k; ce = np.stack([np.sqrt(1 - y_ ** 2) * np.sin(ph), y_ * .92, np.sqrt(1 - y_ ** 2) * np.cos(ph)], 1)
    for j in range(k):
        d = Q - ce[j]; s_ = size * g.uniform(.8, 1.2); r = np.linalg.norm(d * V(.85, 1.35, .85), axis=-1) / s_ - .34 * (bl - .5); a = smooth(1., 1. - soft, r); c = ramp2(FEV[(j * 2 + seed) % 5], .42 + .55 * d[..., 1] / s_ + 1.1 * (bl - .5) + .25 * (1 - np.clip(r, 0, 1))); C = mix(C, c, np.where(A > .01, a, 1.)); A = np.maximum(A, a)
    return C, A
c0 = ramp2(['#8e1482', '#c22a96', '#e84aac', '#fb7cc4', '#ffb0dc'], .36 + .30 * D3[..., 1] + 1.0 * (nz(D3 * V(1, .8, 1), 1.7, 3, 5.) - .5)); cl, al = fevers(3, 11, .46, .60); c = mix(c0, cl, .80 * al); lg = .5 + .5 * smooth(-1., .6, D3[..., 1])
v, f, uv, d = ball(1., BR=V(.188, .191, .194)); ex.mesh('serum', v, f, uv, 'tail0', d, look=d); ex.picture('serum', c, c * (.26 + .16 * lg)[..., None], rough=.8, double=False)
cl, al = fevers(8, 9, .47, .50); v, f, uv, d = ball(1., BR=V(.206, .206, .206)); ex.mesh('fever', v, f, uv, 'ring1', d, look=d); ex.picture('fever', cl, cl * .26, .94 * al, rough=.8, double=False)
v, f, uv, d = ball(1.); ex.mesh('glass', v, f, uv, 'tail0', d, look=d); S = 512
yy, xx = np.mgrid[0:S, 0:S] / (S - 1.); la, lo = (.5 - yy) * PI, xx * TAU; hi = np.zeros((S, S))
for a0, l0, sa, sl, k in ((.50, .95, .24, .20, .95), (.10, 1.36, .20, .05, .7), (-.62, 2.2, .07, .50, .6), (.50, -.95, .24, .20, .95), (.10, -1.36, .20, .05, .7), (-.62, -2.2, .07, .50, .6), (-.70, .2, .06, .45, .5), (.45, PI, .20, .24, .7)): dl = (lo - l0 + PI) % TAU - PI; hi = np.maximum(hi, k * np.exp(-(np.abs((la - a0) / sa) ** 4 + np.abs((dl + .35 * (la - a0)) / sl) ** 4)))
c = mix(ramp2(['#ffd2ee', '#e9dcff', '#d2fff0'], .5 + .5 * np.sin(la * 3 + lo)), X('#ffffff'), hi); ex.picture('glass', c, c * (.12 + .45 * hi)[..., None], np.clip(.15 + .75 * hi, 0, 1), rough=.14, double=False)
for r_, (k, t1, w) in enumerate(((12, .70, .026), (10, .46, .024))):      # a cap of silver feathers holds the glass like the cup of an acorn
    for j in range(k):
        a = TAU * (j + .5 * (r_ % 2)) / k; q = np.linspace(.06, t1 * J(.05), 7); o = BR + .008 + .006 * r_; P = BC + np.stack([np.sin(q) * np.sin(a) * o[0], np.cos(q) * o[1], np.sin(q) * np.cos(a) * o[2]], 1); K.quill(P[0], P[-1] - P[0], V(np.sin(a) * .8, .7, np.cos(a) * .8), .2, w, 'cap', 'tail0', 'plume', camber=.18, m=9, nx=5, mirror=False, path=pth(P))
def circle(y, k, r, pal, n=60): a = np.linspace(0, TAU, 13); R_ = np.sqrt(max(0, 1 - (y / BR[1]) ** 2)) * k; K.hard2([BC + V(np.sin(q) * R_ * BR[0], y, np.cos(q) * R_ * BR[2]) for q in a], [r, r, r], pal, 'tail0', mirror=False, n=n, seg=7, up=(0, 1, 0))
TP = BC - V(0, BR[1], 0)      # the tip below
K.hard2([TP + V(0, .006, 0), TP - V(0, .012, 0), TP - V(0, .040, 0), TP - V(0, .072, 0)], [.013, .010, .005, .0008], 'ring', 'tail0', mirror=False, n=12, seg=9)
# ------------------------------------------------------------------ a living ring; clear drops hang from it by threads and circle the belly
NV = 7; RR = .268; COL = (('#c80f84', '#ff5cba', '#ffd6ee'), ('#0f9a86', '#5ce6be', '#e8fff4'), ('#5a1bb0', '#a468f4', '#e8d6ff'), ('#e8703c', '#ffb46a', '#fff2d2'), ('#2f6fd0', '#7ab8ff', '#e6f6ff'), ('#a01a9a', '#e86ae6', '#ffd8fa'), None)
an = np.linspace(0, TAU, 25); wob = lambda a: .006 * np.sin(3 * a) + .004 * np.sin(5 * a + 1); RP = lambda a: BC + V(np.sin(a) * (RR + wob(a)), .012 * np.sin(2 * a), np.cos(a) * (RR + wob(a)))
K.hard2([RP(a) for a in an], np.array([.0034 + .0010 * np.sin(4 * a) for a in an]), 'ring', 'ring0', mirror=False, n=56, seg=6, up=(0, 1, 0))
for i in range(28):      # small buds of light on it
    a = TAU * i / 28; p = RP(a); s_ = .0088 if i % 4 == 0 else .0058; K.hard2([p - V(0, s_, 0), p - V(0, s_ * .5, 0), p + V(0, s_ * .5, 0), p + V(0, s_, 0)], [s_ * .1, s_ * .8, s_ * .8, s_ * .1], 'hair', 'ring0', mirror=False, n=4, seg=6)
C_, E_, A_ = np.zeros((512, 128 * NV, 3)), np.zeros((512, 128 * NV, 3)), np.zeros((512, 128 * NV)); y, x = np.mgrid[0:512, 0:128]; t = 1 - y / 511.; x = x / 127.
for i in range(NV):
    hl = np.exp(-((x - .30) / .07) ** 4 - ((t - .50) / .13) ** 4) + .6 * np.exp(-((x - .74) / .035) ** 2 - ((t - .34) / .16) ** 4); sm = n2(np.cos(x * TAU) * 1.1 + 3 * i, np.sin(x * TAU) * 1.1 + t * 3.2, 1., 4, i * 3.); z = slice(i * 128, i * 128 + 128)
    if COL[i]: fl = smooth(.70, .60, t + .10 * (sm - .5)); c = mix(np.tile(X('#fff0fa'), (512, 128, 1)), ramp2(COL[i], .10 + .75 * t + 1.5 * (sm - .5)), fl); e_ = .10 + .46 * fl; a_ = .34 + .58 * fl
    else: c = np.tile(X('#eef0ff'), (512, 128, 1)); e_ = .16 + 0 * t; a_ = .26 + .30 * smooth(.16, .02, t) + .3 * smooth(.75, .95, t)
    c = mix(c, V(1, 1, 1), .92 * hl); C_[:, z] = c; E_[:, z] = c * (e_ + .4 * hl)[..., None]; A_[:, z] = np.clip(a_ + .7 * hl, 0, .97)
ex.picture('vial', C_.clip(0, 1), E_.clip(0, 1), A_, rough=.2, double=False)
pr = np.array([(.0, .0), (.34, .025), (.66, .10), (.90, .22), (1., .36), (.95, .50), (.76, .64), (.48, .78), (.24, .90), (.07, 1.)])
for i in range(NV):
    a = TAU * i / NV + .35; s_ = (1., .84, 1.1, .90, .98, .80, 1.06)[i]; p0 = RP(a); ln = (.052, .086, .046, .100, .064, .090, .058)[i]; hh, rr_ = .098 * s_, .0325 * s_; top = p0 - V(0, ln, 0) + V(np.sin(a), 0, np.cos(a)) * .006; m = 12; q = np.arange(m + 1) / m * TAU
    v = np.stack([np.outer(pr[:, 0] * rr_, np.sin(q)), np.outer((pr[:, 1] - 1) * hh, np.ones(m + 1)), np.outer(pr[:, 0] * rr_, np.cos(q))], 2).reshape(-1, 3); look = v + V(0, hh * .6, 0); ex.mesh('vial', top + v, gridf(len(pr), m + 1), np.c_[(i + .02 + .96 * np.tile(np.arange(m + 1) / m, len(pr))) / NV, 1 - np.repeat(np.linspace(.01, .99, len(pr)), m + 1)], 'ring0', None, look=look)
    K.hard2([p0, lerp(p0, top, .5) + V(.003, 0, .002), top - V(0, .006, 0)], [.0015, .0011, .0019], 'hair', 'ring0', mirror=False, n=5, seg=4)
# ------------------------------------------------------------------ clear wings
for q, s_ in ((-1, 'L'), (1, 'R')): B('wa' + s_, 'chest', [q * .045, .872, .030])
W0 = V(.045, .872, .030); WD = unit(V(.62, .50, -.60)); WL = .70; WN = unit(np.cross(WD, V(0, 1, .25))); WQ = np.cross(WN, WD); t = np.linspace(0, 1, 26); wu = pch([0, .1, .35, .7, .9, 1], [.010, .026, .056, .068, .048, .004])(t); wl = pch([0, .1, .35, .7, .9, 1], [.010, .046, .110, .122, .078, .004])(t); G = np.zeros((9, 26, 3))
for i, k in enumerate(np.linspace(0, 1, 9)): off = lerp(-wl, wu, k); G[i] = W0 + WD * (t * WL)[:, None] + WQ * (off - .05 * t * t)[:, None] + WN * (.035 * np.sin(PI * t) - .05 * t ** 2 + .010 * np.sin(k * PI * 3) * np.sin(PI * t))[:, None]
ex.sheet('wing', G, 'waR', mirror=True); S = 1024; yy, xx = np.mgrid[0:S, 0:S] / (S - 1.); vv = 1 - yy; ve = np.zeros((S, S))
for x0, x1, a0, a1, w in ((.96, .97, 0, 1, .010), (.80, .90, .05, 1, .007), (.62, .74, .05, 1, .006), (.62, .52, .30, 1, .005), (.45, .36, .10, 1, .006), (.45, .20, .30, 1, .005), (.25, .06, .08, .85, .006)): xl = lerp(x0, x1, smooth(a0, a1, vv)); ve = np.maximum(ve, np.exp(-((xx - xl) / w) ** 2) * (vv > a0) * (vv < a1))
for y0, xa, xb in ((.34, .45, .75), (.52, .22, .50), (.60, .60, .85), (.72, .40, .66)): ve = np.maximum(ve, np.exp(-((vv - y0 - .05 * (xx - xa)) / .0035) ** 2) * (xx > xa) * (xx < xb))
for w0, y0 in ((.12, .80), (.30, .86), (.50, .88), (.70, .86), (.88, .82)): ve = np.maximum(ve, .8 * np.exp(-((xx - w0 - .10 * (vv - y0)) / .005) ** 2) * (vv > .55) * (vv < .985))
w_ = n2(xx * 2, vv * 3, 1., 3, 7) - .5; ir = (vv * 1.9 + .75 * np.abs(xx - .55) + .9 * w_) % 1.; rb = ramp2(['#5ff0c8', '#66b8ff', '#a47cff', '#ff72cc', '#ffc27a', '#d8ff9a', '#5ff0c8'], ir); c = mix(rb, X('#ffffff'), .16); c = mix(c, X('#4a3a78'), .92 * np.clip(ve, 0, 1)); ed = np.maximum(smooth(.05, .0, xx), smooth(.95, 1., xx)); ed = np.maximum(ed, smooth(.965, 1., vv)); c = mix(c, X('#fff0ff'), .5 * ed)
ex.picture('wing', c, c * (.30 * (1 - ve))[..., None], np.clip(.42 + .16 * w_ + .62 * ve + .35 * ed, 0, .96), rough=.3)
# ------------------------------------------------------------------ skin
def _skin(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; x, y, z = K.hp(A).T; fine = noise3(P * V(1, 1, .4), 240., 3) - .5; big = noise3(P, 14., 3) - .5; hd = smooth(-.055, -.035, z) * (P[:, 1] > .78)
    c = ramp(['#84869a', '#a9acba', '#cdd0da', '#eceef4'], np.clip(.46 + .34 * N[:, 1] + .5 * big, 0, 1)); fc = ramp(['#a3a4b2', '#c8cbd6', '#e4e6ee', '#f6f4fa'], np.clip(.52 + .30 * N[:, 1] + .12 * big, 0, 1)); pt, po = pebbles(P * V(1, 1, .72), .0062, 5, hd > .01); fc = ramp(['#8f8ca8', '#b9b8cc', '#e2e0ee', '#ffffff'], np.clip(.40 + .30 * N[:, 1] + .55 * (po - .5) + .25 * smooth(-.03, .05, y), 0, 1)); fc = mix(fc, X('#c79ae0'), .45 * smooth(.62, .95, po)); fc = mix(fc, X('#f08cc8'), .55 * smooth(.050, .085, z)); fc = fc * (.62 + .42 * pt)[:, None]; c = mix(c, fc, hd)
    ey = K.ball_; r2 = np.linalg.norm(A - ey['c'], axis=1) / ey['z']; c = mix(c, X('#6a4a90'), .45 * np.exp(-((r2 - 1.05) / .12) ** 2) * hd); c = c * (.92 + .3 * fine)[:, None]; return c, .0008 * fine + .0016 * smooth(0, 1, pt) * hd, lerp(np.full(n, .9), .5, hd * .8), np.zeros((n, 3))
K._skin = _skin
# ------------------------------------------------------------------ the visit: head bowed to the patient
K.pose = dict(chest=[.04, .06, 0], neck=[.10, .12, 0], head=[.06, .14, -.07], tail0=[-.05, 0, .03], faR=[-.22, -.42, 0], fbR=[-.38, 0, 0], fcR=[.62, 0, 0])
K.vanes(); ex.done()
from wonder import wonder
wonder(K, trace='none', power=tuple(BC), reach=.30, colors=['#2c2a36', '#e0269a', '#ffb3de'])
_fin = K.finish
def finish(*a, **k): k.update(res=.0034, tris=14000); return _fin(*a, **k)      # it is so small that the draft grid (9 mm) would lose the face
K.finish = finish
K.save(res=.0034, tris=14000, head_tex=2.0)
