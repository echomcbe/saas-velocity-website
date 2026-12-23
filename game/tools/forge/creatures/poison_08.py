"""POISON 08. ANOPHELIA, the Night Doctor, 1.2 m.
Power: the serum in the clear round belly; in the beam ("Full Dose") the fever clouds race through it, run up the body and leave through the glass needle.

ONE IDEA   A lantern of medicine on stilts: under a small silver body hangs a clear round belly, and every fever it ever cured swims in it as a cloud of colour.
STORY      It comes at night, when the window is a hand wide open. It has never hurried and it has never been called.
IMPOSSIBLE Little bottles circle the belly, fill themselves from it and cork themselves; the last one stays empty.
SHAPE      A cage of six long arched legs, one glowing globe in the middle, a small bowed head with two silver plumes, one long needle.
FACE       A small velvet head, large dark gentle eyes, no mouth at all, only the needle.
MOTIF      The round vessel (belly, bottles, eyes). COLOUR 55 pearl grey, 25 magenta light, 10 violet, 10 mint."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from poisonkit2 import *
K = Plumes('poison_08'); b = K.b; B = b.bone; K.alive = .04; ex = K.ex = Extra(K); rn = np.random.default_rng(8); J = lambda k: rn.uniform(1 - k, 1 + k)
pth = lambda P: (lambda t: np.stack([np.interp(t, np.linspace(0, 1, len(P)), P[:, q]) for q in range(3)], 1))
# ------------------------------------------------------------------ colours
K.vane('fur', ['#8a8b99', '#c0c3cf', '#e8eaf2', '#fffaff'], barb=.12, dark=.30, glow=.02); K.vane('fur2', ['#71717f', '#a6a8b5', '#d2d4de', '#f4eef6'], barb=.12, dark=.35); K.vane('ruff', ['#a7a3b4', '#e2dfe8', '#fbf6fa'], rim='#ffffff', rimw=.35, dark=.35, glow=.03)
K.vane('cap', ['#565664', '#8f929f', '#ccd0da', '#eef0f6'], rim='#ffffff', rimw=.25, shaft='#f6f6fa', dark=.4); K.vane('ant', ['#8a8c9a', '#cfd2dc', '#f4e6f2', '#ffb3de'], barb=.08, dark=.2, glow=.03); K.vane('boot', ['#7a7c8a', '#c9ccd6', '#f0dcea', '#e85cae'], barb=.14, dark=.3, glow=.03)
pals(K, 'leg', ['#3a3846', '#5d5e6c', '#9698a6', '#c8ccd6'], rough=.72); pals(K, 'knee', ['#e6e8ee', '#f4d6e6', '#e6e8ee'], rough=.7); pals(K, 'silver', ['#b4b8c4', '#e4e7ee', '#b4b8c4'], rough=.55); pals(K, 'cork', ['#7c5a40', '#b08a62', '#cfae84'], rough=.95); pals(K, 'thread', ['#e0269a', '#ff5cba', '#ffb3de'], rough=.6, glow=.7)
# ------------------------------------------------------------------ body: small, bowed, silver
H = 1.; hc = V(0, .872, .265); K.H, K.hc, K.S, K.L = H, hc, .6, .6; h = K.h; BC, BR = V(0, .505, -.155), V(.222, .222, .242)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .775, -.02]); B('chest', 'hips', [0, .800, .06]); B('neck', 'chest', [0, .845, .165]); B('head', 'neck', [0, .865, .225]); B('tail0', 'hips', [0, .765, -.085]); B('ring0', 'tail0', BC)
K.nk, K.nb, K.tail = [V(0, .845, .165), hc], V(0, .80, .06), [V(0, .765, -.085), V(0, .74, -.14)]
b.ell('chest', [0, .800, .065], [.092, .098, .118], .05); b.ell('hips', [0, .785, -.030], [.062, .060, .075], .05); b.cap('neck', V(0, .835, .150), hc + V(0, -.008, -.045), .046, .036, .03)
b.chain(['tail0', 'tail0'], [V(0, .775, -.06), V(0, .765, -.115), BC + V(0, BR[1] - .006, 0)], [.040, .032, .042], .04)
e, cc = K._e, K._c; K.nz = .10
e('head', (0, .004, -.004), (.060, .058, .066), .03); e('head', (.034, .006, .012), (.036, .040, .042), .02); e('head', (0, -.026, .046), (.026, .022, .034), .025); cc('head', (0, -.034, .060), (0, -.054, .090), .013, .0065, .014)
def eyepaint(x, y):
    """dark, large and kind: magenta at the bottom of a deep well, a mint gleam"""
    r = np.hypot(x - .02, y + .02) / .92; C = ramp2(['#ff9ad4', '#e0389e', '#8c1c70', '#3c1240', '#160a1e'], (r - .38) / .62); C = C * (1 - .42 * smooth(-.25, .55, y))[..., None]; pu = smooth(.56, .44, r); C = mix(C, X('#120714'), pu); mi = np.exp(-(((x + .30) / .22) ** 2 + ((y + .46) / .12) ** 2)); C = mix(C, X('#a6f4d4'), .55 * mi)
    return alive(C, C * (.05 + .20 * smooth(1., .5, r) * (1 - pu))[..., None], x, y, iris=(.02, -.02, .92), pupil=(.46, .46), top=.12)
K.eyeball((.052, .012, .030), (.80, .06, .60), 4, .040, 1.12, [(-1.02, -.05), (-.74, .40), (-.18, .57), (.44, .47), (.94, .08), (.78, -.46), (.16, -.76), (-.56, -.60)], sink=.001, hollow=(1.16, 1.06, .5), lift=.30, rim=(.0022, .0050), paint=lambda x, y: eyepaint(x, y))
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
    for i in range(27):      # a soft cuff of long silver down above the foot joint, dipped in magenta
        k = i // 9; a = TAU * (i % 9 + .33 * k) / 9; T = unit(C2[-1] - C2[-8]); s0 = unit(np.cross(T, V(.2, .3, 1))); s1 = np.cross(T, s0); d = s0 * np.cos(a) + s1 * np.sin(a); K.quill(C2[25 + 4 * k] + d * .003, T + d * (.13 + .07 * k), d, (.165, .135, .100)[k] * J(.22), .0080, 'boot', b_, 'lance', bend=.14, side=rn.normal() * .10, camber=.4, m=6, nx=3)
# ------------------------------------------------------------------ silver fur
g_ = PI * (3 - 5 ** .5)
for i in range(640):
    y = 1 - 2 * (i + .5) / 640; r = np.sqrt(1 - y * y); d = V(np.cos(i * g_) * r, y, np.sin(i * g_) * r)
    if d[0] < -.02: continue
    o = V(0, .800, .055); p, n = K.hit(o, d, .22)
    if np.linalg.norm(p - o) > .150: continue
    fr = smooth(.1, .8, d[2]) * smooth(.75, -.1, d[1]); fl = V(d[0] * .25, -.55 - .35 * fr, -.75 + 1.05 * fr); L_ = lerp(.060, .120, fr) * J(.25); K.quill(p - n * .006, fl + n * .34 + V(*rn.normal(size=3)) * .13, n, L_, .0100 * J(.25), 'fur' if rn.random() < .7 else 'fur2', 'chest' if p[2] > -.02 else 'hips', 'lock', bend=-.30, side=rn.normal() * .20, camber=.45, m=5, nx=3)
for r_, (k, L_, op) in enumerate(((11, .098, .95), (10, .080, .62))):      # the white collar
    for j in range(k):
        a = PI * (j + .5 * (r_ % 2)) / (k - 1); a = min(a, PI); T = unit(V(0, .28, 1)); s0 = V(1, 0, 0); s1 = np.cross(T, s0); d = s0 * np.sin(a) + unit(s1) * np.cos(a) * (-1 if s1[1] < 0 else 1); K.quill(V(0, .842, .158) + T * .010 * r_ + d * .034, d * op - T * .45, T, L_ * J(.10) * (1 + .25 * (a > 2.2)), .0190, 'ruff', 'neck', 'plume', bend=-.10, camber=.30, m=8, nx=3)
ey = K.ball_
for i in range(260):      # the head in velvet down, combed back from the needle, a soft wreath round the eyes
    y = 1 - 2 * (i + .5) / 260; r = np.sqrt(1 - y * y); d = V(np.cos(i * g_) * r, y, np.sin(i * g_) * r)
    if d[0] < -.02: continue
    p, n = K.hit(h(0, -.004, .000), d, .16); q = p - ey['c']; f_ = q @ ey['d'] > .2 * ey['R']; e2 = np.hypot(q @ ey['u'], q @ ey['v']) / ey['z']
    if (f_ and e2 < 1.12) or (p - hc)[2] > .066 or (p - hc)[2] < -.056: continue
    w = unit(ey['u'] * (q @ ey['u']) + ey['v'] * (q @ ey['v'])) * smooth(2., 1.1, e2) * f_; K.quill(p - n * .002, V(d[0] * .5, .12 * d[1], -1.) + w * 1.1 + n * .42 + V(*rn.normal(size=3)) * .08, n, .036 * J(.2) * (1 + .5 * (d[2] < -.2)), .0074, 'fur' if i % 5 else 'ruff', 'head', 'lock', bend=-.10, side=rn.normal() * .12, camber=.5, m=4, nx=3)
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
def ball(k, y1=PI / 2, n=20, m=36): a, q = np.linspace(-PI / 2, y1, n), np.linspace(0, TAU, m + 1); d = np.stack([np.outer(np.cos(a), np.sin(q)), np.outer(np.sin(a), np.ones(m + 1)), np.outer(np.cos(a), np.cos(q))], 2).reshape(-1, 3); return BC + d * BR * k, gridf(n, m + 1), np.c_[np.tile(np.linspace(0, 1, m + 1), n), 1 - (np.repeat(a, m + 1) / PI + .5)], d
LV = .50; v, f, uv, d = ball(.93, np.arcsin(LV)); ex.mesh('serum', v, f, uv, 'tail0', d, look=d)
S = 1024; yy, xx = np.mgrid[0:S, 0:S] / (S - 1.); la, lo = (.5 - yy) * PI, xx * TAU; D3 = np.stack([np.cos(la) * np.sin(lo), np.sin(la), np.cos(la) * np.cos(lo)], -1); nz = lambda q, f_, o, s_: noise3((q * V(1, 1.25, 1) + s_).reshape(-1, 3), f_, o).reshape(S, S)
wv = np.stack([nz(D3, 1.6, 3, 3.), nz(D3, 1.6, 3, 9.), nz(D3, 1.6, 3, 15.)], -1) - .5; Q = D3 + 1.05 * wv; Q = Q + .26 * (np.stack([nz(Q, 3.2, 3, 4.), nz(Q, 3.2, 3, 8.), nz(Q, 3.2, 3, 12.)], -1) - .5); m0, m1, m2, st = nz(Q, 1.3, 3, 21.), nz(Q, 1.25, 3, 33.), nz(Q, 1.4, 3, 47.), nz(Q, 5., 4, 60.)
c = ramp2(['#4a0a4e', '#96127a', '#e0269a', '#ff5cb4', '#ff9ad0'], .48 + 1.5 * (m0 - .5) + .35 * (st - .5) + .30 * D3[..., 1]); k1 = smooth(.48, .72, m1 + .12 * (st - .5)); k2 = smooth(.49, .72, m2 + .12 * (st - .5)) * (1 - .8 * k1); c = mix(c, ramp2(['#2c9c8a', '#7ce8c2', '#dcfff0'], .5 + 1.6 * (st - .5) + .8 * (m1 - .6)), .92 * k1); c = mix(c, ramp2(['#4a22a0', '#8a5ae0', '#d0b4ff'], .5 + 1.6 * (st - .5)), .90 * k2); rim = np.exp(-((D3[..., 1] - LV) / .035) ** 2); c = mix(c, X('#ffd0ea'), .75 * rim)
ex.picture('serum', c, c * (.42 + .30 * smooth(-.6, .5, D3[..., 1]) + .25 * rim)[..., None], rough=.8, double=False)
r_, q_ = np.linspace(0, 1, 8), np.linspace(0, TAU, 45); RR = np.sqrt(1 - LV * LV) * .93; v = BC + np.stack([np.outer(r_, np.sin(q_)) * RR * BR[0], np.full((8, 45), LV * .93 * BR[1]), np.outer(r_, np.cos(q_)) * RR * BR[2]], 2).reshape(-1, 3); ex.mesh('level', v, gridf(8, 45), np.c_[.5 + .49 * np.outer(r_, np.sin(q_)).ravel(), .5 - .49 * np.outer(r_, np.cos(q_)).ravel()], 'tail0', V(0, 1, 0), look=V(0, 1, 0))
S = 512; yy, xx = np.mgrid[0:S, 0:S] / (S - 1.); gx, gy = xx * 2 - 1, yy * 2 - 1; rr = np.hypot(gx, gy); sw = n2(gx * 2 + 1.2 * n2(gx * 2, gy * 2), gy * 2, 1., 4, 5); c = ramp2(['#ff6cc0', '#ffb3de', '#ffe6f4'], .3 + .9 * (sw - .3) + .5 * smooth(.8, 1., rr)); ex.picture('level', c, c * .62, rough=.7)
v, f, uv, d = ball(1.); ex.mesh('glass', v, f, uv, 'tail0', d, look=d)
yy, xx = np.mgrid[0:S, 0:S] / (S - 1.); la, lo = (.5 - yy) * PI, xx * TAU; hi = np.zeros((S, S))
for a0, l0, sa, sl, k in ((.62, .95, .26, .16, .85), (.30, 1.32, .16, .06, .6), (-.62, 2.3, .10, .34, .35), (.62, -.95, .26, .16, .85), (.30, -1.32, .16, .06, .6), (-.62, -2.3, .10, .34, .35), (.55, PI, .22, .20, .6)): dl = (lo - l0 + PI) % TAU - PI; hi = np.maximum(hi, k * np.exp(-(np.abs((la - a0) / sa) ** 3 + np.abs((dl + .35 * (la - a0)) / sl) ** 3)))
c = mix(np.tile(X('#e9e4f4'), (S, S, 1)), X('#ffffff'), hi); ex.picture('glass', c, c * (.03 + .30 * hi)[..., None], np.clip(.10 + .62 * hi, 0, 1), rough=.16, double=False)
for r_, (k, t1, w) in enumerate(((13, 1.02, .034), (12, .74, .031), (10, .48, .028))):      # a cap of silver feathers holds the glass like the cup of an acorn
    for j in range(k):
        a = TAU * (j + .5 * (r_ % 2)) / k; q = np.linspace(.06, t1 * J(.05), 7); o = BR + .008 + .006 * r_; P = BC + np.stack([np.sin(q) * np.sin(a) * o[0], np.cos(q) * o[1], np.sin(q) * np.cos(a) * o[2]], 1); K.quill(P[0], P[-1] - P[0], V(np.sin(a) * .8, .7, np.cos(a) * .8), .2, w, 'cap', 'tail0', 'plume', camber=.18, m=9, nx=5, mirror=False, path=pth(P))
def circle(y, k, r, pal, n=60): a = np.linspace(0, TAU, 13); R_ = np.sqrt(max(0, 1 - (y / BR[1]) ** 2)) * k; K.hard2([BC + V(np.sin(q) * R_ * BR[0], y, np.cos(q) * R_ * BR[2]) for q in a], [r, r, r], pal, 'tail0', mirror=False, n=n, seg=7, up=(0, 1, 0))
circle(.0, 1.022, .0050, 'silver')      # the dial: one thin ring with small marks, no figures
for i in range(24): a = TAU * i / 24; l = .017 if i % 6 == 0 else .009; p = BC + V(np.sin(a) * BR[0], 0, np.cos(a) * BR[2]) * 1.026; K.hard2([p - V(0, l, 0), p, p + V(0, l, 0)], [.0012, .0024, .0012], 'silver', 'tail0', mirror=False, n=5, seg=5)
TP = BC - V(0, BR[1], 0)      # the tip below
for j in range(9): a = TAU * j / 9; q = np.linspace(PI - .03, PI - .46, 6); o = BR + .007; P = BC + np.stack([np.sin(q) * np.sin(a) * o[0], np.cos(q) * o[1], np.sin(q) * np.cos(a) * o[2]], 1); K.quill(P[0], P[-1] - P[0], V(np.sin(a) * .7, -.7, np.cos(a) * .7), .1, .021, 'cap', 'tail0', 'plume', camber=.18, m=7, nx=3, mirror=False, path=pth(P))
K.hard2([TP + V(0, .006, 0), TP - V(0, .012, 0), TP - V(0, .040, 0), TP - V(0, .072, 0)], [.016, .014, .007, .0008], 'silver', 'tail0', mirror=False, n=12, seg=9)
# ------------------------------------------------------------------ the bottles that circle it
prof = np.array([(0, 0), (.80, 0), (.97, .04), (1, .10), (1, .58), (.86, .70), (.46, .78), (.40, .84), (.40, .95), (.52, .96), (.52, 1.)]); NV = 7; FILL = (.60, .55, .50, .46, .40, .24, .0); COL = (('#e0269a', '#ff8fd0'), ('#2fb892', '#b4ffe0'), ('#7a48d8', '#cdb0ff'), ('#e85a9a', '#ffd0e6'), ('#3aa8a0', '#c4fff0'), ('#c02ab0', '#ffb0f0'), ('#d9dde6', '#ffffff'))
C_, E_, A_ = np.zeros((512, 128 * NV, 3)), np.zeros((512, 128 * NV, 3)), np.zeros((512, 128 * NV)); y, x = np.mgrid[0:512, 0:128]; t = 1 - y / 511.; x = x / 127.
for i in range(NV):
    fl = smooth(FILL[i] + .006, FILL[i] - .006, t) if FILL[i] else 0 * t; hl = np.exp(-((x - .30) / .045) ** 2) * smooth(.04, .12, t) * smooth(.70, .56, t) + .6 * np.exp(-((x - .78) / .03) ** 2) * smooth(.04, .12, t) * smooth(.66, .5, t); sm = n2(np.sin(x * TAU) * 1.2 + 3 * i, t * 4 + np.cos(x * TAU), 1., 4, i * 3.)
    c = mix(np.tile(X('#eef0f8'), (512, 128, 1)), ramp2([COL[i][0], COL[i][1]], .25 + 1.3 * (sm - .3) + .5 * np.exp(-((t - FILL[i]) / .02) ** 2)), fl); c = mix(c, V(1, 1, 1), .8 * hl); z = slice(i * 128, i * 128 + 128); C_[:, z] = c; E_[:, z] = c * (.50 * fl + .06 + .3 * hl)[..., None]; A_[:, z] = np.clip(.20 + .74 * fl + .6 * hl + .35 * smooth(.92, .97, t) + .25 * smooth(.05, .0, t), 0, .97)
ex.picture('vial', C_.clip(0, 1), E_.clip(0, 1), A_, rough=.3)
for i in range(NV):
    a = TAU * i / NV + .35; R_ = .372; s_ = (1.3, 1.12, 1.4, 1.18, 1.3, 1.1, 1.36)[i]; p = BC + V(np.sin(a) * R_, -.105 + .035 * np.sin(a * 2 + 1), np.cos(a) * R_); tl = V(np.sin(a * 3) * .16, 1, np.cos(a * 2) * .14); Rm = align(unit(tl)); m = 11; q = np.arange(m + 1) / m * TAU; hh, rr_ = .108 * s_, .031 * s_
    v = np.stack([np.outer(prof[:, 0] * rr_, np.sin(q)), np.outer(prof[:, 1] * hh, np.ones(m + 1)), np.outer(prof[:, 0] * rr_, np.cos(q))], 2).reshape(-1, 3); ex.mesh('vial', p + v @ Rm.T, gridf(len(prof), m + 1), np.c_[(i + .02 + .96 * np.tile(np.arange(m + 1) / m, len(prof))) / NV, 1 - np.repeat(prof[:, 1], m + 1)], 'ring0', None, look=(v - V(0, hh * .45, 0)) @ Rm.T)
    if i < NV - 1: u_ = unit(tl); K.hard2([p + u_ * hh * .90, p + u_ * hh * 1.0, p + u_ * hh * 1.14], [rr_ * .36, rr_ * .42, rr_ * .46], 'cork', 'ring0', mirror=False, n=5, seg=9)
# ------------------------------------------------------------------ clear wings
for q, s_ in ((-1, 'L'), (1, 'R')): B('wa' + s_, 'chest', [q * .045, .872, .030])
W0 = V(.045, .872, .030); WD = unit(V(.62, .50, -.60)); WL = .66; WN = unit(np.cross(WD, V(0, 1, .25))); WQ = np.cross(WN, WD); t = np.linspace(0, 1, 26); wu = pch([0, .1, .35, .7, .9, 1], [.010, .024, .050, .058, .040, .004])(t); wl = pch([0, .1, .35, .7, .9, 1], [.010, .040, .092, .098, .060, .004])(t); G = np.zeros((9, 26, 3))
for i, k in enumerate(np.linspace(0, 1, 9)): off = lerp(-wl, wu, k); G[i] = W0 + WD * (t * WL)[:, None] + WQ * (off - .05 * t * t)[:, None] + WN * (.035 * np.sin(PI * t) - .05 * t ** 2 + .010 * np.sin(k * PI * 3) * np.sin(PI * t))[:, None]
ex.sheet('wing', G, 'waR', mirror=True); S = 1024; yy, xx = np.mgrid[0:S, 0:S] / (S - 1.); vv = 1 - yy; ve = np.zeros((S, S))
for x0, x1, a0, a1, w in ((.96, .97, 0, 1, .010), (.80, .90, .05, 1, .007), (.62, .74, .05, 1, .006), (.62, .52, .30, 1, .005), (.45, .36, .10, 1, .006), (.45, .20, .30, 1, .005), (.25, .06, .08, .85, .006)): xl = lerp(x0, x1, smooth(a0, a1, vv)); ve = np.maximum(ve, np.exp(-((xx - xl) / w) ** 2) * (vv > a0) * (vv < a1))
for y0, xa, xb in ((.34, .45, .75), (.52, .22, .50), (.60, .60, .85), (.72, .40, .66)): ve = np.maximum(ve, np.exp(-((vv - y0 - .05 * (xx - xa)) / .0035) ** 2) * (xx > xa) * (xx < xb))
ir = .5 + .5 * np.sin(vv * 7 + xx * 4 + 5 * (n2(xx * 2, vv * 3, 1., 3, 7) - .5)); c = mix(mix(ramp2(['#bff4e0', '#d9c8ff', '#ffc6e8'], ir), X('#ffffff'), .25), X('#8a8ca0'), .85 * ve); ed = np.maximum(smooth(.06, .0, xx), smooth(.94, 1., vv)); ex.picture('wing', c, c * (.10 + .10 * ir)[..., None], np.clip(.30 + .16 * ir + .55 * ve + .30 * ed, 0, .92), rough=.35)
# ------------------------------------------------------------------ skin
def _skin(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; x, y, z = K.hp(A).T; fine = noise3(P * V(1, 1, .4), 240., 3) - .5; big = noise3(P, 14., 3) - .5; hd = smooth(-.055, -.035, z) * (P[:, 1] > .78)
    c = ramp(['#84869a', '#a9acba', '#cdd0da', '#eceef4'], np.clip(.46 + .34 * N[:, 1] + .5 * big, 0, 1)); fc = ramp(['#a3a4b2', '#c8cbd6', '#e4e6ee', '#f6f4fa'], np.clip(.52 + .30 * N[:, 1] + .12 * big, 0, 1)); fc = mix(fc, X('#9a9ba8'), .35 * smooth(.030, .055, y) * smooth(.03, .0, x)); fc = mix(fc, X('#e9a6cc'), .40 * smooth(.055, .085, z)); c = mix(c, fc, hd)
    ey = K.ball_; r2 = np.linalg.norm(A - ey['c'], axis=1) / ey['z']; c = mix(c, X('#5a4a66'), .60 * np.exp(-((r2 - 1.16) / .16) ** 2) * hd); c = c * (.88 + .5 * fine)[:, None]; return c, .0010 * fine, np.full(n, .9), np.zeros((n, 3))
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
