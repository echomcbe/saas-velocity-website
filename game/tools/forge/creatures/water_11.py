"""WATER 11. AXOLUVIA the axolotl, the One Who Stays Young: a little animal so clear that you can see its courage growing inside.

ONE IDEA: the coral gills grow inward too. Its back and tail are clear as rose water, and in them stands a tiny glowing reef with a drop of the old canals for a heart; whatever is hurt grows back from there.
IMPOSSIBLE BODY: a body of living water with a skin like a petal, a reef inside, and ten drops that never fall.
INVENTED OUTLINE: a huge soft head inside six great fans, a small body, a tail like a wide veil that rolls up.
FACE: broad and shy, big dark-aqua eyes, a smile that goes all the way round, freckles like small bubbles.
RING: the drops circle behind the head, through the fans.
MOTIF: the branch. Big: six fans. Medium: the reef inside. Small: rays in the clear fin.
DIFFERENT from the class: the only tiny one, only few soft forms, all rose; magic is a clear body that heals from inside.
Power: the drop in its breast, it feeds the reef and the ten drops, Droplet Flick, Gill Fan and Ten Thousand Droplets.
COLOUR: 60 shell rose, 25 coral, 15 aqua and pearl.
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from water_a_kit import *
GLOW = '#ff9fae'
K = Sea('water_11'); W = K.W; b = K.b; B = b.bone; K.shade = (.92, .58, .62); K.alive = .30
ROSE, BLUSH, CORAL, HOT, PEARL, AQUA, WINE = [X(q) for q in ('#f7bcc6', '#ffdcd8', '#ff6f7c', '#e8405f', '#fff4f1', '#7fe6ea', '#8c2747')]
K.H = H = 1.; K.hc = V(0, .56, .40); K.S, K.L = .3, .4; K.nk = [V(0, .42, .2)]; K.nb = V(0, .42, .2); K.tail = [V(0, .34, -.5)] * 2; h = K.h
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .32, -.34]); B('spine', 'hips', [0, .33, -.10]); B('chest', 'spine', [0, .34, .06]); B('neck', 'chest', [0, .40, .18]); B('head', 'neck', [0, .47, .26]); B('jaw', 'head', h(0, -.09, .02)); p_ = 'hips'
TZ = [(0, .325, -.46), (0, .315, -.62), (0, .315, -.80), (0, .33, -.98), (0, .36, -1.16), (0, .40, -1.34)]
for i in range(6): p_ = B(f'tail{i}', p_, TZ[i])
# ------------------------------------------------ a small soft body
b.ell('chest', (0, .335, .06), (.135, .125, .17), .10); b.ell('spine', (0, .315, -.12), (.140, .125, .20), .10); b.ell('hips', (0, .32, -.32), (.118, .110, .16), .10); b.cap('neck', (0, .37, .10), (0, .48, .27), .118, .135, .10)
tr = [.102, .092, .078, .060, .040, .012]; T = [V(0, .32, -.38)] + [V(*q) for q in TZ]
for i in range(6): b.cap('hips' if i == 0 else f'tail{i-1}', T[i], T[i + 1], ([.108] + tr)[i], ([.108] + tr)[i + 1], .05)
# legs: plump at the shoulder, slim wrists, four long finger tips it walks on
def hand(bn, j, d, k, spread=.42):
    d = unit(V(*d)); sd = unit(np.cross(V(0, 1, 0), d)); b.ell(bn, V(*j) + d * .022 * k, V(.036, .022, .034) * k, .02)
    for i in range(4): a = (i - 1.5) * spread; e = unit(d * np.cos(a) + sd * np.sin(a)); L_ = (.066, .084, .082, .060)[i] * k; p = V(*j) + e * .030 * k; m = p + e * L_ * .55 + V(0, .012 * k, 0); q = p + e * L_; q[1] = max(.012, j[1] - .030 * k); b.cap(bn, p, m, .0135 * k, .0120 * k, .012); b.cap(bn, m, q, .0120 * k, .0145 * k, .008)
K.limb('f', 'chest', [(.075, .345, .10), (.205, .240, .12), (.255, .045, .205)], [.050, .037, .025], None, bulge=(1.0, 1.12)); hand('fbR', (.257, .042, .210), (.35, 0, 1), 1.12)
K.limb('b', 'hips', [(.085, .30, -.34), (.215, .215, -.29), (.245, .045, -.37)], [.062, .044, .026], None, bulge=(1.15, 1.15)); hand('bbR', (.247, .042, -.365), (.55, 0, 1), 1.12)
# ------------------------------------------------ the head: broad, soft, with real planes
e_, c_ = K._e, K._c
e_('head', (0, .020, -.02), (.255, .180, .225), .08); e_('head', (0, -.020, .130), (.205, .118, .130), .08); e_('head', (.165, -.035, .030), (.130, .118, .150), .08); e_('head', (.140, .110, .030), (.095, .060, .080), .09); c_('head', (0, .060, .19), (0, .150, .02), .060, .070, .09)
e_('jaw', (0, -.105, .085), (.200, .062, .150), .06); K.nos = []; K.nz = .26
LN = lambda x: -.098 + .9 * x ** 2 + 6. * x ** 4      # the smile
K.look('big', at=(.178, .048, .180), look=(.50, .06, .86), size=.100, top='#0c4a5e', low='#8ff4ee', tilt=4, lid=.009, slit=0, lash='#5a1530')
def eye(x, y, shape, **k):
    c, e = hero._ep(x, y, shape, top='#12657e', low='#7df0ea', pupil='#060a12', lash='#6a1c3a', slit=0, iris=(-.04, -.02, .76), glow=.35, spark=0, edge=.10); r = np.hypot(x + .04, y + .02) / .76; c[..., :3] = mix(c[..., :3], CORAL, gauss(r - .95, .07) * .7); return pupil(alive(c, e, x, y, iris=(-.04, -.02, .76), pupil=(.60, .64), edge=.10), x, y, (-.04, .02), (.44, .47), '#07121f')
hero._ep = hero.eye_paint; hero.eye_paint = eye
K.freeze(); K.eyeout = .007
MX = np.linspace(0, .225, 14); MP = []      # a fine groove for the smile, right round the snout, up at the corners
for x in MX: o = h(x, LN(x), .75)[None]; r = rays(K.base, o, V(0, 0, -1), .8, 160)[0]; MP.append(o[0] - V(0, 0, 0 if np.isnan(r) else r))
MP = np.array(MP)
for i in range(13): b.slab('head', MP[i], MP[i + 1], .013, .013, unit(np.cross(MP[i + 1] - MP[i], V(0, .2, 1))), .42, .010, -1)
A0 = b.arrays()
# ------------------------------------------------ six great fans: a bent stalk with two combs of soft threads
FANS = [((.175, .115, -.075), (.36, 1., -.30), .46, (.75, .25, -.5)), ((.235, .035, -.095), (.95, .55, -.32), .47, (.45, .45, -.4)), ((.215, -.055, -.085), (.95, -.10, -.36), .28, (.2, -.6, -.3))]
rg = np.random.default_rng(3)
def fanpaint(t, q, P): c = ramp(['#c92f56', '#ff5f78', '#ff94a0', '#ffd9d2', '#fffaf6'], np.clip(t * 1.02 - .06, 0, 1)); return c * (.90 + .16 * q)[:, None], 1, c * lerp(.10, .42, smooth(.2, 1., t))[:, None]
for i, (o, d, L_, curl) in enumerate(FANS):
    p, nn = K.hit(h(*o) * V(.4, 1, 1), V(*d) * V(1, .6, .3) + V(.4, 0, -.2), .5); d = unit(V(*d)); cu = V(*curl); ax = [p - d * .03, p + d * L_ * .30, p + d * L_ * .62 + cu * L_ * .07, p + d * L_ * .88 + cu * L_ * .24, p + d * L_ * 1.02 + cu * L_ * .46]; C = polyline(ax, 30); TT = unit3(np.gradient(C, axis=0)); up = carry(TT, V(0, 0, 1)); sd = np.cross(TT, up); n0 = f'g{i}'
    K.pair(n0 + 'a', 'head', C[0]); K.pair(n0 + 'b', n0 + 'a', C[13]); bs = [n0 + 'aR', n0 + 'aR', n0 + 'bR', n0 + 'bR']
    W.tube(ax, [.036, .025, .016, .009, .002], lambda t, q, P: (ramp(['#f7a5b2', '#ff6f82', '#e8405f', '#ff8f9c'], t), 1, ramp(['#000000', '#5a1020', '#a02840'], t) * .3), bs, 'gill', 8, 22, 24, mirror=True)
    for part, (a0, a1) in enumerate(((0, .5), (.5, 1.))):
        it = []
        for k in range(30):
            s = (k + .5 + rg.uniform(-.25, .25)) / 30
            if not a0 <= s < a1: continue
            j = int(3 + s * 25.5); ln = L_ * .50 * np.sin(np.pi * (.16 + .74 * s)) ** .8
            for g in (-1, 0, 1):
                dr = unit(sd[j] * g * 1. + TT[j] * (.50 if g else .62) + up[j] * (.12 if g else -.75)); l_ = ln * (1 if g else .55) * rg.uniform(.86, 1.08); q = np.array([C[j], C[j] + dr * l_ * .36, C[j] + dr * l_ * .70 + TT[j] * l_ * .10 - V(0, .10, 0) * l_, C[j] + dr * l_ * .96 + TT[j] * l_ * .30 - V(0, .34, 0) * l_ + up[j] * l_ * rg.uniform(-.20, .20)]); it.append(filament(catmull(q, 6), (.0095 - .002 * s, .0022), 4))
        v, f, u = shoal(it); bn = n0 + 'ab'[part]; W.blobs(v, f, u, fanpaint, bn + 'R', 'gill', 24); W.blobs(v * V(-1, 1, 1), f[:, ::-1], u, fanpaint, bn + 'L', 'gill', 24)
# ------------------------------------------------ the clear fin: from the middle of the back round the tail and back below
def fin(sign, z0, hgt, n=70, m=9):
    z = np.linspace(z0, -1.33, n); y = np.interp(z, [q[2] for q in T][::-1], [q[1] for q in T][::-1]); r = np.interp(z, [q[2] for q in T][::-1], ([.108] + tr)[::-1]); s = np.linspace(0, 1, n); k = PI(np.linspace(0, 1, len(hgt)), hgt)(s); q = np.linspace(0, 1, m); G = np.zeros((m, n, 3)); G[..., 1] = (y + sign * r * .55) + sign * (k * q[:, None]); G[..., 2] = z - (k * .45 * q[:, None] ** 1.3); G[..., 0] = .020 * np.sin(s * 24.)[None] * q[:, None] ** 1.5 * smooth(0, .2, s); return G
def finpaint(t, q, P):
    n = noise3(np.c_[P[:, 2] * 16 + t * 2., t * 1.5, 0 * t], 1., 3); ry = np.abs((P[:, 2] * 17 + t * .7 + .4 * (n - .5)) % 1 - .5) * 2; ray = smooth(.80, .97, ry) * smooth(1., .55, t); c = ramp(['#ffb3be', '#ff9fb0', '#ffc9cc', '#fff6f2'], np.clip(t + .25 * (n - .5), 0, 1)); ed = gauss(t - .955, .035); c = mix(c, HOT, ray * .45); c = mix(c, PEARL, ed); al = np.clip(.40 + .30 * ray + .45 * ed + .25 * smooth(.2, 0, t), 0, 1) * smooth(1., .99, t) * smooth(1., .95, np.abs(q)); return c, al, c * (.14 + .30 * ed)[:, None]
W.sheet(fin(1, -.02, [.0, .10, .19, .24, .25, .20, .08]), finpaint, 'root', 'fin', 200); W.sheet(fin(-1, -.50, [.0, .08, .16, .20, .17, .06]), finpaint, 'root', 'fin', 150)
# ------------------------------------------------ the reef inside, and the drop in its breast
RP = lambda t, q, P: (ramp(['#ff4f70', '#ff7a88', '#ffc0b8', '#fffaf0'], t), 1, ramp(['#ff3058', '#ff6a7c', '#ffb8a8', '#fff4e8'], t) * .62)
def branch(p, d, L_, r, dep, out):
    q = [p]; d = unit(d); k = rg.normal(size=3) * .22
    for i in range(3): d = unit(d + k * .5 + V(0, .10, 0)); q.append(q[-1] + d * L_ / 3)
    v, f, u = filament(np.array(q), (r, r * .72), 5); u[:, 0] = (dep + u[:, 0]) / 3; out.append((v, f, u))
    if dep == 2: v, f, u = orb(q[-1], r * 1.15, 5, 6); u[:, 0] = 1.; out.append((v, f, u)); return
    for a in (-.55, .55): s = unit(np.cross(d, V(1, .1, .2) if dep else V(.2, .1, 1))); branch(q[-1], d * np.cos(a) + s * np.sin(a) + rg.normal(size=3) * .18, L_ * .72, r * .74, dep + 1, out)
W.tube([(0, .36, .10), (0, .325, -.10), (0, .315, -.34), (0, .318, -.60), (0, .325, -.85), (0, .36, -1.12)], [.010, .013, .012, .010, .007, .002], lambda t, q, P: (ramp(['#ff5a74', '#ffb0b0', '#fff0ea'], t), 1, ramp(['#ff4060', '#ff9a9a', '#ffe0d8'], t) * .5), ['chest', 'spine', 'hips', 'tail0', 'tail1', 'tail2', 'tail3'], 'reef', 6, 30, 16)
for z, bn, L_ in ((-.02, 'spine', .056), (-.13, 'spine', .062), (-.25, 'hips', .054), (-.37, 'hips', .044), (-.50, 'tail0', .042), (-.66, 'tail1', .038), (-.82, 'tail2', .032)):
    for sx in (-1, 1): o = []; branch(V(.0, .30, z), V(.75 * sx, .62, .1), L_, .0085, 0, o); v, f, u = shoal(o); W.blobs(v, f, u, RP, bn, 'reef', 16)
# ------------------------------------------------ ten drops, each a small moon on its own bone
def dropaint(t, q, P): d = np.stack([np.cos(q * np.pi / 2) * np.sin(t * TAU), np.sin(q * np.pi / 2), np.cos(q * np.pi / 2) * np.cos(t * TAU)], 1); s = d @ unit(V(.4, .75, .55)); u = d @ unit(V(-.35, -.75, -.1)); c = ramp(['#fff6f4', '#9beef0', '#46b9cc', '#c8fbf6'], np.clip(.5 + .5 * u, 0, 1)); hi = smooth(.86, .93, s); c = mix(c, PEARL, hi); return c, .62 + .38 * hi, c * (.16 + .30 * smooth(.3, .9, u) + .4 * hi)[:, None]
RO = rot(-24, 0, 14); RCe = h(0, .06, -.14)
for i in range(10): a = (i + .35) / 10 * TAU; c = RCe + RO @ V(np.sin(a) * .74, 0, np.cos(a) * .56); r = (.040, .026, .033, .022, .036)[i % 5]; B(f'orb{i}', 'neck', c); W.blobs(*orb(c, r, 9, 12), dropaint, f'orb{i}', 'drops', 48, solid=False)
# ------------------------------------------------ the skin: petal outside, light inside
FR = [(.115, .108, .205), (.090, .150, .150), (.150, .160, .110), (.285, -.020, .115), (.262, -.052, .160), (.300, -.062, .085)]; MT = KD(catmull(MP, 300))
VP, VS = [], []      # the gills go on inside: fine coral veins from the root of each fan into cheek and brow
def vein(p, d, L_, s0, dep):
    q = [V(*p)]; d = unit(V(*d)); bend = rg.uniform(-.5, .5)
    for i in range(8): d = unit(d + V(0, bend, .1) * .16); q.append(q[-1] + d * L_ / 8)
    c = catmull(np.array(q), 60); VP.append(c); VS.append(np.linspace(s0, min(1., s0 + .34), 60))
    if dep < 2: [vein(c[k], d + V(0, g, 0), L_ * .66, s0 + .33, dep + 1) for k, g in ((38, .75), (59, -.6))]
for (o, *_), dd in zip(FANS, ((-.25, .25, .9), (0, .15, 1.), (.05, -.15, 1.))): vein(V(*o) + V(.02, 0, .03), dd, .115, 0., 0)
VP, VS = np.vstack(VP), np.concatenate(VS); VT = KD(VP)
def coat(A, N, q, P, Na):
    x, y, z = A.T; w1, w2, w3 = noise3(P, 4., 3) - .5, noise3(P + 5, 14., 3) - .5, noise3(P + 9, 60., 2) - .5; up = Na[:, 1]; hd = smooth(.18, .30, z + .5 * (y - .45))
    c = mix(ROSE, X('#ffe2d2'), smooth(.2, -.7, up + .5 * w1)); c = mix(c, X('#e583ad'), smooth(.30, .95, up + .5 * w1) * .80); c = mix(c, X('#c9d8ee'), smooth(.80, 1., up + .5 * w2) * smooth(.45, .6, noise3(P + 3, 7., 3)) * .40); c = mix(c, X('#ff8b9c'), (1 - hd) * .35)
    X_ = np.c_[np.abs(q[:, 0]), q[:, 1:]]; bl = np.exp(-(np.linalg.norm((X_ - V(.255, -.050, .110)) / V(.085, .055, .10), axis=1)) ** 2); c = mix(c, X('#ff7288'), bl * .75); sn = np.exp(-(np.linalg.norm((X_ - V(0, -.055, .26)) / V(.20, .085, .10), axis=1)) ** 3); c = mix(c, PEARL, sn * .70)
    for o, *_ in FANS: g = np.exp(-(np.linalg.norm(X_ - V(*o), axis=1) / .095) ** 2); c = mix(c, CORAL, g * .8)
    vd, vj = VT.query(X_); vw = .0070 * (1 - .75 * VS[vj]); v_ = np.maximum(smooth(vw * 1.3, vw * .5, vd) * .75, .30 * np.exp(-(vd / (vw * 3)) ** 2)) * hd * (1 - VS[vj] ** 3); c = mix(c, X('#ff4f74'), v_)
    dt, dj = KD(np.array(FR)).query(X_); r = np.array([.0115, .0085, .010, .010, .0080, .0070])[dj]; k = smooth(1.15, .85, dt / r); c = mix(c, HOT, k * .75); ns = smooth(1.2, .8, np.hypot((X_[:, 0] - .040) / .010, (X_[:, 1] - .012) / .0065)) * (q[:, 2] > .15); c = mix(c, WINE, ns)
    dm, jm = MT.query(A); mw = .0095 * (1 - .75 * (jm / 299.) ** 3); mo = smooth(mw * 1.2, mw * .7, dm); c = mix(c, WINE, mo * .9); c = mix(c, X('#ff8fa0'), smooth(.035, .010, dm) * .35 * (1 - mo))
    toe = smooth(.075, .015, y); c = mix(c, X('#ff7f90'), toe * .8); c = c * (1 + .14 * w2 + .08 * w3)[:, None]
    hh = np.exp(-(np.linalg.norm((A - V(0, .345, .10)) / V(.10, .09, .11), axis=1)) ** 2); em = c * (.05 + .07 * (1 - hd))[:, None] + AQUA * (hh * .30)[:, None] + X('#ff5a78') * (v_ * .16)[:, None]; return c, .0010 * w3 - .002 * k, em
K.paint(coat, mouthc='#8c2747')
K.glass = lambda P, N: lerp(1., lerp(.30, .85, smooth(.125, .20, np.abs(P[:, 0]))), smooth(.22, .06, P[:, 2] + .35 * (P[:, 1] - .33)))
K.pose = dict(chest=[-.04, .06, .03], neck=[-.10, .10, 0], head=[.04, .16, -.13], faR=[-.95, -.25, .30], fbR=[-.75, .1, .2], faL=[.25, .05, 0], fbL=[-.20, 0, 0], baR=[-.30, 0, 0], bbR=[.30, 0, 0], baL=[.25, 0, 0], bbL=[-.25, 0, 0], hips=[.10, -.15, 0], tail0=[.22, -.30, 0], tail1=[.26, -.36, 0], tail2=[.20, -.40, 0], tail3=[.10, -.40, 0], tail4=[-.10, -.40, 0])
W.done()
from wonder import wonder
wonder(K, trace='bubbles', power=(0, .345, .12), reach=.16)
K.save(res=.0060, tris=70000)
