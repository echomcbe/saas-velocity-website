"""WATER 09. POTAMOOR the hippopotamus, the Anchor of the River: it sat down once to hold six boats, and has been so still since that it became a pond.

ONE IDEA: its whole back is a still pond at dusk; the evening sky lies in it, and the skin becomes water along a soft shore of mud, reeds and lilies.
IMPOSSIBLE BODY: a hippo with a wide muzzle whose back has no surface, only a sky that lies upside down.
INVENTED OUTLINE: one enormous round hill, a broad low head at its foot.
FACE: a wide square muzzle, tiny patient eyes high on the skull, small round ears; heavy folds at the neck.
RING: none; round lily pads, each with one notch.
MOTIF: the round. Big: the hill. Medium: pads and flowers. Small: reeds, first stars.
DIFFERENT from the class: the only round one, the stillest; magic is a mirror. Violet, rose and sunset gold.
Power: the middle of the pond, it feeds the stillness, River Bellow, Tusks to the Ropes and Drop Anchor.
COLOUR: 50 slate violet, 25 rose and sunset gold in the mirror, 15 lily green.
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
e_, c_ = K._e, K._c; e_('head', (0, .040, -.02), (.225, .200, .260), .08); e_('head', (0, -.015, .22), (.165, .130, .20), .09); e_('head', (.140, -.055, .430), (.160, .140, .140), .07); e_('head', (.135, .085, .480), (.062, .050, .062), .04); c_('head', (.130, .195, .095), (.155, .215, -.010), .048, .052, .05); e_('head', (.170, -.075, .12), (.090, .130, .150), .08); e_('head', (0, -.050, .505), (.235, .120, .075), .06)
e_('jaw', (0, -.200, .27), (.205, .080, .250), .06); e_('jaw', (.130, -.210, .440), (.110, .068, .095), .05); b.cut('jaw', h(0, -.142, .42), np.array([.290, .010, .200]) * H, .020, rot(3))
b.cut('head', h(.140, .128, .510), np.array([.026, .018, .014]) * H, .02, rot(-40))
b.ell('head', h(.190, .270, -.120), V(.052, .062, .028) * H, .03, rot(0, 25, -20)); b.cut('head', h(.196, .273, -.098), V(.030, .038, .018) * H, .02, rot(0, 25, -20)); K.nos = []; K.nz = .5
K.look('calm', at=(.166, .205, .072), look=(.84, .20, .52), size=.050, top='#6a3a1c', low='#ffcf7a', tilt=-3, lid=0, slit=0, lash='#2a2440')
def eye(x, y, shape, **k):
    c, e = hero._ep(x, y, shape, top='#8a4a24', low='#ffdc8a', pupil='#120c14', lash='#3a3354', slit=0, iris=(.0, -.05, .62), glow=.35, spark=0); return pupil(alive(c, e, x, y, iris=(.0, -.05, .62), pupil=None), x, y, (.0, -.03), (.34, .24))
hero._ep = hero.eye_paint; hero.eye_paint = eye
K.fold(.014, .012, .10); K.freeze(); A0 = K.base; K.eyeout = .004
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
PADS = [(1.10, 1.9, .30), (.86, 1.45, .26), (.92, 2.45, .24), (.70, 1.85, .22), (1.05, -1.6, .28), (.80, -2.2, .24), (.95, -.9, .22), (.62, 2.30, .17)]
for i, (th, ph, r) in enumerate(PADS): p, n = onhill(th, ph); pad(p, unit(n), r, rg.uniform(0, 6), i * 3., hb(p[2]))
for i, (th, ph, r) in enumerate(((1.00, 1.66, .27), (.72, 2.05, .20), (.98, -1.3, .25))): p, n = onhill(th, ph); flower(p, unit(n), r, hb(p[2]), i)
# ------------------------------------------------ where the skin becomes water: a height line that wanders, not a cut. below 0: water
def edge(A, P):
    n = .30 * (noise3(P, 1.5, 3) - .5) + .16 * (noise3(P + 3, 5., 3) - .5); a = A[:, 1] - 1.36 + .25 * np.clip(-A[:, 2] - .9, 0, 1); c = (.62 - A[:, 2]) * .85; k = .12; m = np.minimum(a, c) - np.maximum(k - np.abs(a - c), 0) ** 2 / (4 * k); return -(m + n)
# reeds: they stand in the shallows all round the pond
rd = {'chest': [], 'spine': [], 'hips': []}; ths = np.linspace(-.25, 1.35, 60)
for ph in np.r_[rg.uniform(.15, 2.9, 40), -rg.uniform(.15, 2.9, 40)]:
    if noise3(np.array([[ph * 2.2, 0., 4.]]), 1., 2)[0] < .47: continue
    D = np.stack([np.sin(ph) * np.cos(ths), np.sin(ths), np.cos(ph) * np.cos(ths)], 1); o = V(0, 1.38, -.32) + D * 2.6; r_ = rays(A0, o, -D, 2.6, 160); Q = o - D * np.where(np.isnan(r_), 0, r_)[:, None]; e = np.abs(edge(np.abs(Q) * V(1, 1, 0) + Q * V(0, 0, 1), Q)) + 9 * np.isnan(r_); p = Q[np.argmin(e)]; d = D[np.argmin(e)]
    if e.min() > .06 or p[2] > .9: continue
    for _ in range(4): L_ = rg.uniform(.14, .34); u = unit(V(d[0] * .45, 1, d[2] * .30) + rg.normal(size=3) * .10); q = p + V(rg.uniform(-.05, .05), 0, rg.uniform(-.07, .07)) - d * .03; rd[hb(p[2])].append(filament(catmull(np.array([q, q + u * L_ * .55, q + u * L_ + V(d[0], -.2, d[2]) * L_ * .18]), 6), (.011, .002), 4))
for bn, it in rd.items():
    if it: W.blobs(*shoal(it), lambda t, q, P: (ramp(['#2f5a44', '#6f9a4e', '#e8cf7a'], t), 1, 0 * P), bn, 'leaf', 20)
# ------------------------------------------------ the skin: slate violet with rose folds; behind the shoulders it turns to water
def mirror(P, w):      # the dusk that lies in the water. w: metres from the shore. First the dark far bank, then gold, rose, violet, at the crest the first stars
    th = np.abs(np.arctan2(P[:, 0], -(P[:, 2] + .3))); y = P[:, 1]; n = noise3(np.c_[th * 1.6, w * 6., 0 * y], 1., 4) - .5; n2 = noise3(np.c_[th * 6, w * 9., 0 * y + 3], 1., 3) - .5; t = np.clip((w - .08) / .92, 0, 1); c = ramp(['#ffe2a0', '#ffb98a', '#f08aa0', '#a56ab8', '#4f4c98', '#232a5e'], np.clip(t ** .85 + .12 * n, 0, 1)); cl = smooth(.05, .18, n + .14 * n2) * smooth(.95, .5, t); c = mix(c, mix(X('#fff0cc'), X('#e06a94'), smooth(.1, .6, t)), cl * .7)
    top = .15 + .16 * (noise3(np.c_[th * 3., 0 * y, 0 * y + 5], 1., 4) - .3) + .10 * np.maximum(0, noise3(np.c_[th * 10., 0 * y, 0 * y + 8], 1., 2) - .5); c = mix(c, mix(X('#2a3f5c'), X('#5a5a86'), np.clip(w / .2, 0, 1)), smooth(.02, -.015, w - top) * .92); d = np.hypot((th - 1.32) * 1.2, w - .34); c = mix(c, X('#fffbe2'), np.clip(smooth(.105, .094, d) + .55 * np.exp(-(d / .22) ** 2), 0, 1)); gl = np.exp(-((th - 1.32) / .075) ** 2) * smooth(.52, .66, noise3(np.c_[th * 3, w * 40, 0 * y], 1., 2)) * smooth(.4, .1, w); c = mix(c, X('#fff0c0'), gl * .8); st_ = smooth(.74, .84, cracks(P, .13, 6, .1)[2]) * smooth(.62, .85, t); return mix(c, X('#ffffff'), st_), st_
def coat(A, N, q, P, Na):
    x, y, z = A.T; w1, w2, w3 = noise3(P, 2.2, 3) - .5, noise3(P + 5, 9., 3) - .5, noise3(P + 9, 60., 2) - .5; up = Na[:, 1]; li, idn, e = cracks(P, .085, 3, .3); li2, id2, _ = cracks(P, .034, 5, .3); hd = smooth(1.15, 1.35, z)
    c = mix(VIO, DEEPV, smooth(.1, .95, up + .6 * w1) * .7); c = mix(c, X('#d98aa2'), smooth(.0, -.75, up + .5 * w1) * .75); mz = np.exp(-(np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.10, -.09, .46)) / V(.16, .13, .16), axis=1)) ** 2); c = mix(c, ROSE, mz * .55); ey = np.exp(-(np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.166, .200, .07)) / V(.075, .055, .09), axis=1)) ** 2); c = mix(c, X('#e79ab0'), ey * .55); c = mix(c, ROSE, (np.abs(z - 1.06) < .16) * smooth(.4, .8, li) * .3)
    wr = lerp(li2, li, .5); c = c * (1 + .22 * (idn - .5) - .26 * wr + .16 * w2 + .12 * w3)[:, None]; sp = smooth(.60, .72, noise3(P + 4, 13., 2)); c = mix(c, DEEPV, sp * .30); ed = edge(A, P); toe = smooth(.16, .06, y) * smooth(.3, .6, np.sin(np.arctan2(x - .67, z) * 1.) * 0 + 1); c = mix(c, X('#cdbba6'), toe * .5); w = -ed; mud = smooth(.26, .02, ed); c = c * (1 - .42 * mud)[:, None]; c = mix(c, X('#4a5a48'), mud * smooth(.45, .7, noise3(P + 6, 7., 3)) * .55); pw = smooth(-.02, .16, w + .05 * w2); mc, st_ = mirror(P, np.maximum(w, 0)); shal = smooth(-.03, .02, w) * (1 - pw); c = mix(c, c * .6 + X('#5a7a86') * .4, shal * .8); c = mix(c, mc, pw); rim_ = gauss(w - .012, .010) * smooth(.48, .62, noise3(P + 8, 9., 2)); c = mix(c, X('#ffe0c8'), rim_ * .5); K.wet = lerp(lerp(.80, .30, mud), .10, smooth(-.02, .05, w)); return c, (-.007 * li - .003 * li2 + .0015 * w3) * (1 - smooth(-.02, .10, w)), c * (.02 + .40 * pw)[:, None] + X('#fff6e0') * (st_ * pw * .8)[:, None]
K.paint(coat, mouthc='#c25a78', rough=.78)
K.pose = dict(neck=[.06, .16, 0], head=[.04, .20, .04], jaw=[.10, 0, 0], faR=[-.10, 0, 0], faL=[.12, 0, 0], baL=[-.10, 0, 0], tail0=[.1, .4, 0])
W.rough = dict(leaf=.75, petal=.8); W.done()
from wonder import wonder
wonder(K, trace='ripples', power=(0, 1.6, -.30), reach=.9)
from solid import solid; solid(K)
K.save(res=.0105, tris=32000)
