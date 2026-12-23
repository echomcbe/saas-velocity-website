"""WATER 09. POTAMOOR the hippopotamus, the Anchor of the River: it sat down once to hold six boats, and has been so still since that it became a pond.

ONE IDEA: from the shoulders back it is not skin but standing water, so still that the evening sky lies in it. Lilies root on it, and six small boats float in the mirror, upside down.
IMPOSSIBLE BODY: a round hill whose flank is the surface of a pond, upright, without a ripple.
INVENTED OUTLINE: one enormous round hill, a broad low head at its foot, two tusks like anchors.
FACE: a wide square muzzle, tiny patient eyes high on the skull, small round ears; heavy folds at the neck.
RING: none; round lily pads, each with one notch.
MOTIF: the round. Big: the hill. Medium: pads and flowers. Small: boats, ripples of one drop.
DIFFERENT from the class: the only round one, the stillest; magic is a mirror. Violet, rose and sunset gold.
Power: the middle of the pond, it feeds the stillness, River Bellow, Tusks to the Ropes and Drop Anchor.
COLOUR: 50 slate violet, 25 rose and sunset gold in the mirror, 15 lily green, 10 ivory.
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from water_a_kit import *
GLOW = '#f2a3b8'
K = Sea('water_09'); W = K.W; b = K.b; B = b.bone; K.shade = (.58, .48, .62); K.alive = .12
VIO, DEEPV, ROSE, LILY, IVORY, GOLD = [X(q) for q in ('#6a5f86', '#3a3354', '#f2a3b8', '#7fbf6a', '#efe6d2', '#ffc06a')]
K.H = H = 1.5; K.hc = V(0, 1.12, 1.62); K.S, K.L = 1.2, 1.; K.nk = [V(0, 1.2, 1.)]; K.nb = V(0, 1.2, .95); K.tail = [V(0, 1.2, -1.5)] * 2; h = K.h
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.25, -.75]); B('spine', 'hips', [0, 1.35, -.15]); B('chest', 'spine', [0, 1.25, .50]); B('neck', 'chest', [0, 1.18, .95]); B('head', 'neck', h(0, .02, -.22)); B('jaw', 'head', h(0, -.10, -.02)); B('tail0', 'hips', [0, 1.35, -1.60])
# ------------------------------------------------ the hill, folds at the neck, four pillars
b.ell('spine', (0, 1.40, -.22), (1.10, 1.14, 1.30), .30); b.ell('hips', (0, 1.24, -.78), (1.00, 1.00, .92), .30); b.ell('chest', (0, 1.16, .55), (.92, .88, .72), .28); b.cap('neck', (0, 1.14, .85), h(0, .0, -.05), .66, .52, .22)
for i, z in enumerate((.98, 1.14)): b.ell('neck', (0, 1.02 - .05 * i, z), (.74 - .05 * i, .66 - .03 * i, .085), .05, rot(-14))      # two heavy folds
b.cap('tail0', (0, 1.42, -1.62), (0, 1.02, -1.80), .075, .040, .08); b.ell('tail0', (0, .96, -1.81), (.055, .10, .035), .04)
def foot(bn, x, z, k):
    b.ell(bn, V(x, .13, z + .03), V(.285, .15, .30) * k, .06)
    for i in range(4): a = (i - 1.5) * .50; b.ell(bn, V(x + np.sin(a) * .25 * k, .085, z + .06 + np.cos(a) * .27 * k), V(.085, .088, .095) * k, .030)
K.limb('f', 'chest', [(.56, .92, .66), (.66, .52, .62), (.64, .16, .70)], [.36, .275, .235], None, bulge=(1.05, 1.0)); foot('fbR', .64, .72, 1.)
K.limb('b', 'hips', [(.62, .96, -.95), (.72, .54, -.86), (.70, .16, -1.00)], [.42, .295, .245], None, bulge=(1.05, 1.0)); foot('bbR', .70, -.98, 1.04)
# ------------------------------------------------ the head: skull, a waist, the great square muzzle with lips that hang over
e_, c_ = K._e, K._c; e_('head', (0, .040, -.02), (.225, .200, .260), .08); e_('head', (0, -.015, .22), (.180, .135, .20), .10); e_('head', (.105, -.050, .400), (.150, .150, .150), .08); e_('head', (.120, .060, .470), (.060, .045, .060), .05); c_('head', (.120, .165, .100), (.150, .185, -.020), .042, .048, .05); e_('head', (.170, -.075, .12), (.090, .130, .150), .08); e_('head', (0, -.03, .505), (.150, .110, .050), .06)
e_('jaw', (0, -.190, .27), (.190, .080, .240), .06); e_('jaw', (.080, -.200, .430), (.095, .070, .090), .05); b.cut('jaw', h(0, -.142, .42), np.array([.290, .010, .200]) * H, .020, rot(3))
b.cut('head', h(.120, .098, .500), np.array([.020, .016, .012]) * H, .02, rot(-40))
b.ell('head', h(.180, .235, -.120), V(.060, .075, .030) * H, .03, rot(0, 25, -20)); b.cut('head', h(.186, .238, -.098), V(.034, .046, .018) * H, .02, rot(0, 25, -20)); K.nos = []; K.nz = .5
K.look('calm', at=(.158, .165, .078), look=(.84, .20, .52), size=.046, top='#6a3a1c', low='#ffcf7a', tilt=-3, lid=0, slit=0, lash='#2a2440')
def eye(x, y, shape, **k):
    c, e = hero._ep(x, y, shape, top='#8a4a24', low='#ffdc8a', pupil='#120c14', lash='#3a3354', slit=0, iris=(.0, -.05, .62), glow=.35, spark=0); return pupil(alive(c, e, x, y, iris=(.0, -.05, .62), pupil=None), x, y, (.0, -.03), (.34, .24))
hero._ep = hero.eye_paint; hero.eye_paint = eye
K.fold(.014, .012, .10); K.freeze(); A0 = K.base; K.eyeout = .004
# tusks: two ivory anchors: a shank that comes up out of the lip, a crown, two arms with flukes
K.pal('ivory', ['#a88f66', '#e6d8b8', '#fff8e6'], rough=.5)
K.horn([(.185, -.150, .420), (.235, -.060, .520), (.262, .060, .560), (.258, .175, .545)], [.040, .036, .030, .026], 'ivory', 'jaw')
for g in (1, -1): K.horn([(.258, .165, .546), (.258 + g * .050, .172, .552), (.258 + g * .098, .135, .558), (.258 + g * .115, .070, .560)], [.026, .024, .020, .003], 'ivory', 'jaw')
K.pal('peg', ['#c9b68e', '#fff3d8'], rough=.5); K.horn([(.060, -.165, .520), (.066, -.110, .565), (.068, -.070, .580)], [.018, .015, .006], 'peg', 'jaw')
# ------------------------------------------------ the lilies: pads that lie on the standing water, flowers that open
rg = np.random.default_rng(9)
def onhill(th, ph): d = V(np.sin(ph) * np.cos(th), np.sin(th), np.cos(ph) * np.cos(th)); o = V(0, 1.38, -.32); return K.hit(o, d, 2.)
def padp(sd): return lambda t, q, P: ((lambda r, a, n: (mix(ramp(['#d8f0a0', '#7fbf6a', '#3f8a4c', '#2f6a44'], np.clip(r * .95 + .3 * (n - .5), 0, 1)), X('#ffb0b8'), smooth(.90, .98, r) * .8) * (1 - .22 * smooth(.75, .97, np.abs((a * 7) % 1 - .5) * 2) * smooth(.1, .3, r))[:, None], 1, 0 * P))(t, q * .5 + .5, noise3(np.c_[t * 3, q * 4 + sd, 0 * t], 1., 2)))
def pad(p, n, r, turn, sd, bn):      # a round leaf with one notch, its rim turned up a little
    R = align(n); s = np.linspace(.02, 1, 8)[:, None]; a = turn + np.linspace(.16, TAU - .16, 30)[None]; e = 1 + .035 * np.sin(a * 5 + sd); G = V(*p) + n * .020 + (R[:, 0] * (np.cos(a) * s * e * r)[..., None] + R[:, 2] * (np.sin(a) * s * e * r)[..., None]) + n * ((.05 * s ** 5 + .012 * np.sin(a * 4) * s ** 2 - .10 * r * s ** 2) * r / .2 * .8)[..., None]; W.sheet(G, padp(sd), bn, 'leaf', 60, solid=True); W.sheet((G - n * .010)[:, ::-1], padp(sd), bn, 'leaf', 60, solid=True)
def flower(p, n, r, bn, sd):
    R = align(n); pt = lambda t, q, P: (ramp(['#fff2c0', '#ffd0d8', '#f58fb0', '#d85a92'], np.clip(t * .9 + .1 * np.abs(q), 0, 1)), 1, ramp(['#ffd070', '#f2a3b8', '#c04a80'], t) * .22)
    for ring_, (N, lift, l) in enumerate(((9, .30, 1.), (8, .75, .82), (6, 1.35, .62))):
        for i in range(N): a = (i + .5 * ring_) / N * TAU + sd; o = R[:, 0] * np.cos(a) + R[:, 2] * np.sin(a); sd_ = np.cross(n, o); s = np.linspace(0, 1, 7); C = V(*p) + n * .03 + (o * np.cos(lift * (1 - .25 * 0)) )[None] * (s * r * l)[:, None] + n * (np.sin(lift) * s * r * l + .10 * r * s ** 2)[:, None]; w = np.interp(s, [0, .5, .8, 1], [.10, .27, .20, .01]) * r; x = np.linspace(-1, 1, 5); G = C[:, None] + sd_ * (x[None] * w[:, None])[..., None] + (n * .5 - o * .5) * (.10 * r * x[None] ** 2 * np.sin(np.pi * s)[:, None])[..., None]; W.sheet(G, pt, bn, 'petal', 14)
    W.blobs(*orb(V(*p) + n * r * .20, r * .17, 7, 10), lambda t, q, P: (ramp(['#ffb040', '#fff0a0'], .5 + .5 * q), 1, ramp(['#ff9a30', '#ffe890'], .5 + .5 * q) * .7), bn, 'leaf', 14)
hb = lambda z: 'chest' if z > .35 else 'spine' if z > -.55 else 'hips'
PADS = [(1.36, .5, .30), (1.18, 2.2, .24), (1.05, .72, .27), (1.02, -1.2, .26), (.86, 1.15, .30), (.80, -.80, .28), (1.0, 1.75, .24), (1.22, -2.3, .22), (-.30, 1.62, .22), (-.24, 1.30, .17), (-.28, 2.1, .20), (-.30, -1.5, .22)]
for i, (th, ph, r) in enumerate(PADS): p, n = onhill(th, ph); pad(p, unit(n), r, rg.uniform(0, 6), i * 3., hb(p[2]))
for i, (th, ph, r) in enumerate(((1.42, 1.0, .30), (.95, .95, .26), (1.05, -.9, .24), (-.27, 1.46, .17), (1.05, 2.05, .20))): p, n = onhill(th, ph); flower(p, unit(n), r, hb(p[2]), i)
# ------------------------------------------------ six boats that float in the mirror, upside down, with one lit window each
def boat(k, th, ph, s):
    p, n = onhill(th, ph); n = unit(n); up = -unit(V(0, 1, 0) - n * n[1]); fw_ = np.cross(up, n); M = lambda x, y, z: p + n * (.022 + z) + fw_ * x * s + up * y * s; bn = hb(p[2])      # up points down: a reflection
    x = np.linspace(-1, 1, 14); y = np.linspace(0, 1, 5); G = np.array([[M(a * (1 - .22 * (1 - q)), -.16 + .30 * q + .14 * abs(a) ** 3 * q, .020 * np.sin(np.pi * q)) for a in x] for q in y]); W.sheet(G, lambda t, q, P: (ramp(['#2a1c3a', '#7a3a4a', '#f0b070'], t), 1, ramp(['#000000', '#402030', '#c07040'], t) * .3), bn, 'boats', 24)
    G = np.array([[M(a, .14 + .001 * q + q * (.92 * (1 - abs((a - .05) / .75)) + .02), .012 + .03 * np.sin(np.pi * q)) for a in np.linspace(-.68, .78, 9)] for q in np.linspace(0, 1, 7)]); W.sheet(G, lambda t, q, P: (ramp(['#ffb27a', '#ffe2b8', '#fff4dc'], np.clip(t + .2 * q, 0, 1)), .92, ramp(['#ff9a5a', '#ffd8a0'], t) * .38), bn, 'boats', 24); W.blobs(*orb(M(-.70, .30, .03), .10 * s, 6, 8), lambda t, q, P: (np.tile(X('#ffd070'), (len(t), 1)), 1, np.tile(X('#ffb040'), (len(t), 1)) * 1.5), bn, 'boats', 10)
for k, (th, ph, s) in enumerate(((.40, 1.98, .24), (.14, 1.42, .27), (-.08, 1.86, .20), (.30, 1.10, .17), (.25, -1.2, .24), (.05, -1.8, .20))): boat(k, th, ph, s)
# ------------------------------------------------ the skin: slate violet with rose folds; behind the shoulders it turns to water
edge = lambda A, P: A[:, 2] - .42 - .16 * np.sin(A[:, 1] * 3.2 + .6) - .10 * (noise3(P, 2.4, 3) - .5)      # below 0: water
def mirror(P):      # the evening upside down: the far bank at the top, its trees hanging into a sky of gold and rose, a low sun with its path
    th = np.arctan2(P[:, 0], -(P[:, 2] + .3)); y = P[:, 1]; n = noise3(np.c_[th * 1.4, y * 4.5, 0 * y], 1., 4) - .5; n2 = noise3(np.c_[th * 5, y * 2., 0 * y + 3], 1., 3) - .5; t = np.clip((2.05 - y) / 1.55, 0, 1); c = ramp(['#fff0c0', '#ffd089', '#f7a0a0', '#b77fc0', '#5f5aa4', '#2c2f66'], np.clip(t + .10 * n, 0, 1)); cl = smooth(.06, .20, n + .10 * n2) * smooth(.02, .2, t); c = mix(c, mix(X('#ffe6d0'), X('#e87f9a'), smooth(.3, .7, t)), cl * .75)
    bank = 2.03 - .10 * noise3(np.c_[np.abs(th) * 3., 0 * y, 0 * y + 5], 1., 4) - .20 * np.maximum(0, noise3(np.c_[np.abs(th) * 9., 0 * y, 0 * y + 8], 1., 2) - .45); c = mix(c, X('#24465a'), smooth(-.012, .012, y - bank)); c = mix(c, X('#4f8a72'), smooth(.12, .30, y - bank)); d = np.hypot((np.abs(th) - 1.50) * 1.15, y - 1.66); c = mix(c, X('#fffbe6'), np.clip(smooth(.125, .112, d) + .55 * np.exp(-(d / .26) ** 2), 0, 1)); st_ = smooth(.80, .86, cracks(np.c_[th * 1.2, y, 0 * y], .11, 6, .1)[2]) * smooth(.75, .95, t); return mix(c, X('#ffffff'), st_)
def coat(A, N, q, P, Na):
    x, y, z = A.T; w1, w2, w3 = noise3(P, 2.2, 3) - .5, noise3(P + 5, 9., 3) - .5, noise3(P + 9, 60., 2) - .5; up = Na[:, 1]; li, idn, e = cracks(P, .085, 3, .3); li2, id2, _ = cracks(P, .034, 5, .3); hd = smooth(1.15, 1.35, z)
    c = mix(VIO, DEEPV, smooth(.1, .95, up + .6 * w1) * .7); c = mix(c, X('#d98aa2'), smooth(.0, -.75, up + .5 * w1) * .75); mz = np.exp(-(np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.10, -.09, .46)) / V(.16, .13, .16), axis=1)) ** 2); c = mix(c, ROSE, mz * .55); ey = np.exp(-(np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.160, .165, .07)) / V(.075, .055, .09), axis=1)) ** 2); c = mix(c, X('#e79ab0'), ey * .55); c = mix(c, ROSE, (np.abs(z - 1.06) < .16) * smooth(.4, .8, li) * .3)
    wr = lerp(li2, li, .5); c = c * (1 + .22 * (idn - .5) - .26 * wr + .16 * w2 + .12 * w3)[:, None]; sp = smooth(.60, .72, noise3(P + 4, 13., 2)); c = mix(c, DEEPV, sp * .30); ed = edge(A, P); toe = smooth(.16, .06, y) * smooth(.3, .6, np.sin(np.arctan2(x - .67, z) * 1.) * 0 + 1); c = mix(c, X('#cdbba6'), toe * .5); damp = smooth(.22, .0, ed) * smooth(.45, .75, y); c = c * (1 - .45 * damp)[:, None]; shore = gauss(ed - .012, .012) * smooth(.45, .7, y); c = mix(c, X('#ffe6d0'), shore * .9); pw = smooth(.012, -.012, ed) * smooth(.42, .60, y - .10 * np.sin(z * 4)); mc = mirror(P); c = mix(c, mc, pw); K.wet = lerp(.80, .10, pw); return c, (-.007 * li - .003 * li2 + .0015 * w3) * (1 - pw), c * (.02 + .42 * pw)[:, None] + X('#ffc0a0') * (shore * .35)[:, None]
K.paint(coat, mouthc='#c25a78', rough=.78)
_pond = lambda A, N, q, P: (smooth(.012, -.012, edge(A, P)) * smooth(.42, .60, A[:, 1] - .10 * np.sin(A[:, 2] * 4)), 0, 0)
K.pose = dict(neck=[.06, .16, 0], head=[.04, .20, .04], jaw=[.10, 0, 0], faR=[-.10, 0, 0], faL=[.12, 0, 0], baL=[-.10, 0, 0], tail0=[.1, .4, 0])
W.rough = dict(leaf=.75, petal=.8, boats=.9); W.done()
from wonder import wonder
wonder(K, trace='ripples', power=(0, 1.6, -.30), reach=.9)
K.save(res=.0105, tris=80000)
