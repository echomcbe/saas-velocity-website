"""WATER 11. AXOLUVIA the axolotl, the One Who Stays Young: a little animal so clear that you can see its courage growing inside.

ONE IDEA: the coral gills grow inward too. Its back and tail are clear as rose water, and in them stands a tiny glowing reef with a drop of the old canals for a heart. The end of the tail was lost once: it is growing back, still only a drawing of light.
IMPOSSIBLE BODY: a body of living water with a skin like a petal, a reef inside, and drops that hang in its gills and never fall.
INVENTED OUTLINE: a huge soft head inside six great fans, a small body, a tail like a wide veil that rolls up.
FACE: broad and shy, big dark-aqua eyes, a smile that goes all the way round, freckles like small bubbles.
RING: none. Its drops hang in the coral of the gills and light up one after the other.
MOTIF: the branch. Big: six fans. Medium: the reef inside. Small: rays in the clear fin.
DIFFERENT from the class: the only tiny one, only few soft forms, all rose; magic is a clear body that heals from inside.
Power: the drop in its breast, it feeds the reef and the drops in the gills, Droplet Flick, Gill Fan and Ten Thousand Droplets.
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
b.ell('chest', (0, .345, .04), (.175, .172, .20), .10); b.ell('spine', (0, .335, -.14), (.185, .180, .23), .10); b.ell('hips', (0, .335, -.34), (.160, .158, .19), .10); b.cap('neck', (0, .37, .10), (0, .48, .27), .118, .135, .10)
tr = [.122, .108, .090, .068, .044, .012]; T = [V(0, .32, -.38)] + [V(*q) for q in TZ]
for i in range(4): b.cap('hips' if i == 0 else f'tail{i-1}', T[i], T[i + 1], ([.13] + tr)[i], ([.13] + tr)[i + 1] if i < 3 else .034, .05)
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
LN = lambda x: -.100 + .017 * (x / .158) ** 2      # the mouth: a short soft bow that ends under the eye
import plans; plans.EYES['round'] = [(float(-np.cos(a) * .92), float(np.sin(a) * .88)) for a in np.arange(12) / 12 * TAU]      # the lidless round eye of an axolotl
K.look('round', at=(.178, .046, .180), look=(.50, .06, .86), size=.066, top='#0c4a5e', low='#8ff4ee', tilt=0, lid=0, slit=0, lash='#b87488')
def eye(x, y, shape, **k):
    c, e = hero._ep(x, y, shape, top='#12657e', low='#7df0ea', pupil='#060a12', lash='#b87488', slit=0, iris=(.0, .0, .80), glow=.35, spark=0, edge=.035); r = np.hypot(x, y) / .80; c[..., :3] = mix(c[..., :3], CORAL, gauss(r - .95, .07) * .12); c, e = alive(c, e, x, y, iris=(.0, .0, .80), pupil=(.58, .58), edge=.035); rp = .5 + .5 * np.sin(r * 30. + 1.2 * np.sin(np.arctan2(y, x) * 3)); m = (smooth(.52, .62, r) * smooth(1., .9, r))[..., None]; c = np.array(c); c[..., :3] = c[..., :3] * (1 + m * (.55 * rp[..., None] - .22)); return pupil((c, e), x, y, (.0, .0), (.42, .42), '#0a1a2a')
hero._ep = hero.eye_paint; hero.eye_paint = eye
K.fold(.0035, .0035, .06); K.freeze(); K.eyeout = .010
MX = np.linspace(0, .158, 14); MP = []      # a fine groove for the smile, right round the snout, up at the corners
for x in MX: o = h(x, LN(x), .75)[None]; r = rays(K.base, o, V(0, 0, -1), .8, 160)[0]; MP.append(o[0] - V(0, 0, 0 if np.isnan(r) else r))
MP = np.array(MP)
A0 = b.arrays()
# ------------------------------------------------ six great fans: a bent stalk with two combs of soft threads
FANS = [((.175, .115, -.075), (.36, 1., -.30), .46, (.75, .25, -.5)), ((.235, .035, -.095), (.95, .55, -.32), .47, (.45, .45, -.4)), ((.215, -.055, -.085), (.95, -.05, .02), .25, (.2, -.7, -.3))]
rg = np.random.default_rng(3)
def hangpaint(t, q, P): return ramp(['#8ff2f2', '#d8fffb', '#ffffff'], q), 1, ramp(['#3fd4de', '#a8fff8', '#ffffff'], q) * .95
def fanpaint(t, q, P): c = ramp(['#c92f56', '#ff5f78', '#ff94a0', '#ffd9d2', '#fffaf6'], np.clip(t * 1.02 - .06, 0, 1)); return c * (.90 + .16 * q)[:, None], 1, c * lerp(.10, .42, smooth(.2, 1., t))[:, None]
for i, (o, d, L_, curl) in enumerate(FANS):
    p, nn = K.hit(h(*o) * V(.4, 1, 1), V(*d) * V(1, .6, .3) + V(.4, 0, -.2), .5); d = unit(V(*d)); cu = V(*curl); ax = [p - d * .03, p + d * L_ * .30, p + d * L_ * .62 + cu * L_ * .07, p + d * L_ * .88 + cu * L_ * .24, p + d * L_ * 1.02 + cu * L_ * .46]; C = polyline(ax, 30); TT = unit3(np.gradient(C, axis=0)); up = carry(TT, V(0, 0, 1)); sd = np.cross(TT, up); n0 = f'g{i}'
    K.pair(n0 + 'a', 'head', C[0]); K.pair(n0 + 'b', n0 + 'a', C[13]); bs = [n0 + 'aR', n0 + 'aR', n0 + 'bR', n0 + 'bR']
    W.tube(ax, [.036, .025, .016, .009, .002], lambda t, q, P: (ramp(['#f7a5b2', '#ff6f82', '#e8405f', '#ff8f9c'], t), 1, ramp(['#000000', '#5a1020', '#a02840'], t) * .3), bs, 'gill', 7, 11, 24, mirror=True)
    NB = 8
    for part, (a0, a1) in enumerate(((0, .5), (.5, 1.01))):      # broad coral feathers: few thick barbs in three rows, each forks into soft round tips
        it, DR, ends = [], [], []
        def twig(q0, dr, l_, r0, t0, dep, bend):
            sw = np.cross(dr, unit(bend)) * l_ * rg.uniform(-.16, .16); cv = lambda x: q0 + dr * l_ * (x - .16 * x ** 2.4) + bend * l_ * .44 * x ** 2.1 + sw * np.sin(np.pi * 1.25 * x) + V(0, .05 * l_, 0) * np.sin(np.pi * x)      # every branch hangs in a soft bow, as in slow water, and runs out to a fine point
            xs = np.array([0, .34, .64, .86, 1.]) if not dep else np.array([0, .42, .78, 1.]); v, f, u = thread([cv(x) for x in xs], r0 * (np.array([1.30, .98, .68, .40, .08]) if not dep else np.array([1.05, .80, .46, .08])), 5 if not dep else 4); u[:, 0] = t0 + (1 - t0) * u[:, 0] * (1. if dep else .85); it.append((v, f, u)); ends.append(cv(1.))
            if dep: return
            for g, at in ((1, .30), (-1, .50), (1, .68)): twig(cv(at), unit(dr + np.cross(dr, nrm) * g * .80), l_ * (.50 - .30 * at), r0 * (1.02 - .62 * at), t0 + .5 * at, 1, bend)
        for k in range(NB):
            s = (k + .5) / NB
            if not a0 <= s < a1: continue
            j = int(4 + s * 25); ln = L_ * .50 * np.sin(np.pi * (.20 + .66 * s)) ** .8
            for g in (-1, 0, 1): dr = unit(sd[j] * g * (1. - .5 * s) + TT[j] * (.55 + .5 * s) + up[j] * (.25 if g else -.9)); nrm = up[j] if g else sd[j]; ll = ln * (1 if g else .6) * rg.uniform(.92, 1.08); bd = TT[j] * .8 - V(0, .5, 0); ne = len(ends); twig(C[j], dr, ll, .0165 - .006 * s, .10, 0, bd); r_ = .021 - .006 * s; DR += [(ends[ne] - V(0, r_ * .8, 0), r_)] if g and (2 * k + (g > 0) + i) % 3 == 0 else []
        bn = n0 + 'ab'[part]
        for sd_ in 'RL':
            if DR: v, f, u = shoal([orb(q_ * V(1 if sd_ == 'R' else -1, 1, 1), r_, 7, 11) for q_, r_ in DR]); W.blobs(v, f, u, hangpaint, bn + sd_, 'light', 24)
        v, f, u = shoal(it); W.blobs(v, f, u, fanpaint, bn + 'R', 'gill', 24); W.blobs(v * V(-1, 1, 1), f[:, ::-1], u, fanpaint, bn + 'L', 'gill', 24)
# ------------------------------------------------ the clear fin: from the middle of the back round the tail and back below
def fin(sign, z0, hgt, n=70, m=9):
    z = np.linspace(z0, -1.33, n); y = np.interp(z, [q[2] for q in T][::-1], [q[1] for q in T][::-1]); r = np.interp(z, [q[2] for q in T][::-1], ([.13] + tr)[::-1]); s = np.linspace(0, 1, n); k = PI(np.linspace(0, 1, len(hgt)), hgt)(s); q = np.linspace(0, 1, m); G = np.zeros((m, n, 3)); G[..., 1] = (y + sign * r * .55) + sign * (k * q[:, None]); G[..., 2] = z - (k * .45 * q[:, None] ** 1.3); G[..., 0] = .020 * np.sin(s * 24.)[None] * q[:, None] ** 1.5 * smooth(0, .2, s); return G
def finpaint(t, q, P):
    n = noise3(np.c_[P[:, 2] * 16 + t * 2., t * 1.5, 0 * t], 1., 3); ry = np.abs((P[:, 2] * 17 + t * .7 + .4 * (n - .5)) % 1 - .5) * 2; ray = smooth(.80, .97, ry) * smooth(1., .55, t); c = ramp(['#ffb3be', '#ff9fb0', '#ffc9cc', '#fff6f2'], np.clip(t + .25 * (n - .5), 0, 1)); ed = gauss(t - .955, .035); c = mix(c, HOT, ray * .45); c = mix(c, PEARL, ed); al = np.clip(.40 + .30 * ray + .45 * ed + .25 * smooth(.2, 0, t), 0, 1) * smooth(1., .99, t) * smooth(1., .95, np.abs(q)); br = P[:, 2] + 1.0 + .07 * (n - .5) + .03 * np.sin(P[:, 1] * 60); al = al * smooth(-.03, .10, br); bg = gauss(br - .05, .05); c = mix(c, AQUA, bg * .7); return c, np.maximum(al, .03), c * (.14 + .30 * ed)[:, None] + AQUA * (bg * .5)[:, None]
seen = lambda G: G[:, G[0, :, 2] > -1.06]      # the sheet stops where it is quite clear, else the far model shows a dark board there
W.sheet(seen(fin(1, -.02, [.0, .10, .19, .25, .28, .25, .12])), finpaint, 'root', 'fin', 200); W.sheet(seen(fin(-1, -.50, [.0, .08, .17, .22, .20, .10])), finpaint, 'root', 'fin', 150)
# ------------------------------------------------ the lost end of the tail grows back as a drawing of light: outline, rays and a branch, thin lines with small knots
def lightpaint(t, q, P): return ramp(['#9ff0f0', '#ffffff'], q), 1, ramp(['#54dfe6', '#dffffb'], q) * 1.25
def draw(C, r, base):      # base: where the same column of the fin leaves the skin; the line moves with that place, exactly as the fin sheet does
    C, D = np.array(C), np.array(base); n = max(3, min(12, len(C))); i = np.linspace(0, len(C) - 1, n); I = lambda A: np.stack([np.interp(i, np.arange(len(A)), A[:, k]) for k in range(3)], 1); W.blobs(*filament(I(C), (r, r), 4), lightpaint, dict(at=np.repeat(I(D), 4, axis=0)), 'light', 16)
kn, kb = [], []
for g_ in (fin(1, -.02, [.0, .10, .19, .25, .28, .25, .12]), fin(-1, -.50, [.0, .08, .17, .22, .20, .10])):
    m_, n_ = g_.shape[:2]; j0 = int(np.argmax(g_[0, :, 2] < -.90)); draw(g_[-1, j0::2], .0060, g_[0, j0::2])
    for j in np.linspace(j0 + 1, n_ - 3, 9).astype(int): draw(g_[::2, j], .0036, np.repeat(g_[0, j][None], len(g_[::2, j]), 0)); kn.append(g_[-1, j]); kb.append(g_[0, j])
MD = catmull(np.array([(0, .333, -.95), (0, .345, -1.08), (0, .375, -1.22), (0, .405, -1.36)]), 8); draw(MD, .0060, MD)
W.blobs(*shoal([orb(p_, .0105, 4, 6) for p_ in kn]), lightpaint, dict(at=np.repeat(np.array(kb), 4 * 7, axis=0)), 'light', 16)
# ------------------------------------------------ the reef inside, and the drop in its breast
RP = lambda t, q, P: (ramp(['#e01f48', '#ff3f5c', '#ff6f66', '#ffc8a8'], t), 1, ramp(['#c01038', '#ff2848', '#ff4a48', '#ffb088'], t) * .8)
def branch(p, d, L_, r, dep, out):
    q = [p]; d = unit(d); k = rg.normal(size=3) * .22
    for i in range(3): d = unit(d + k * .5 + V(0, .10, 0)); q.append(q[-1] + d * L_ / 3)
    v, f, u = filament(np.array(q), (r, r * .72), 4); u[:, 0] = (dep + u[:, 0]) / 3; out.append((v, f, u))
    if dep == 2: v, f, u = orb(q[-1], r * 1.15, 4, 5); u[:, 0] = 1.; out.append((v, f, u)); return
    for a in (-.55, .55): s = unit(np.cross(d, V(1, .1, .2) if dep else V(.2, .1, 1))); branch(q[-1], d * np.cos(a) + s * np.sin(a) + rg.normal(size=3) * .18, L_ * .72, r * .74, dep + 1, out)
W.tube([(0, .36, .10), (0, .325, -.10), (0, .315, -.34), (0, .318, -.60), (0, .325, -.82), (0, .335, -.96)], [.010, .015, .014, .012, .009, .005], lambda t, q, P: (ramp(['#ff5a74', '#ffb0b0', '#fff0ea'], t), 1, ramp(['#ff4060', '#ff9a9a', '#ffe0d8'], t) * .5), ['chest', 'spine', 'hips', 'tail0', 'tail1', 'tail2', 'tail3'], 'reef', 6, 15, 16)
for z, bn, L_ in ((-.05, 'spine', .112), (-.17, 'spine', .118), (-.29, 'hips', .110), (-.41, 'hips', .094), (-.55, 'tail0', .076), (-.70, 'tail1', .062), (-.86, 'tail2', .046)):
    for sx in (-1, 1): o = []; branch(V(.0, .235 + .03 * (z < -.45), z), V(.80 * sx, .62, .1), L_, L_ * .165, 0, o); v, f, u = shoal(o); W.blobs(v, f, u, RP, bn, 'reef', 16)
for (o_, *_) in FANS:      # the gills go on inside the clear neck, down to the heart
    a_ = h(*o_); W.tube([a_ * V(.92, 1, 1), a_ * V(.55, .93, .85), V(.05, .40, .17), V(0, .355, .08)], [.026, .020, .014, .008], lambda t, q, P: (ramp(['#ff6f82', '#ff4f70', '#ffb8b0'], t), 1, ramp(['#c03050', '#ff4a68', '#ffc8b8'], t) * .7), ['head', 'neck', 'chest'], 'reef', 6, 9, 16, mirror=False); W.tube([a_ * V(-.92, 1, 1), a_ * V(-.55, .93, .85), V(-.05, .40, .17), V(0, .355, .08)], [.026, .020, .014, .008], lambda t, q, P: (ramp(['#ff6f82', '#ff4f70', '#ffb8b0'], t), 1, ramp(['#c03050', '#ff4a68', '#ffc8b8'], t) * .7), ['head', 'neck', 'chest'], 'reef', 6, 9, 16)
# ------------------------------------------------ the drop of the old canals, its heart
W.blobs(*orb((0, .350, .06), .050, 10, 14), lambda t, q, P: (ramp(['#bff8f4', '#f4fffd'], .5 + .5 * q), 1, ramp(['#6fe6ea', '#e8fffc'], .5 + .5 * q) * 1.1), 'chest', 'reef', 32)
# ------------------------------------------------ the skin: petal outside, light inside
FR = [(.115, .108, .205), (.090, .150, .150), (.150, .160, .110), (.285, -.020, .115), (.262, -.052, .160), (.300, -.062, .085)]; MT = KD((catmull(MP, 300))[:, :2])
VP, VS = [], []      # the gills go on inside: fine coral veins from the root of each fan into cheek and brow
def vein(p, d, L_, s0, dep):
    q = [V(*p)]; d = unit(V(*d)); bend = rg.uniform(-.5, .5)
    for i in range(8): d = unit(d + V(0, bend, .1) * .16); q.append(q[-1] + d * L_ / 8)
    c = catmull(np.array(q), 60); VP.append(np.array([K.hp(K.hit(h(0, -.01, .02), p_ - V(0, -.01, .02), .5)[0]) for p_ in c])); VS.append(np.linspace(s0, min(1., s0 + .34), 60))
    if dep < 2: [vein(c[k], d + V(0, g, 0), L_ * .66, s0 + .33, dep + 1) for k, g in ((38, .75), (59, -.6))]
for (o, *_), dd in zip(FANS, ((-.25, .25, .9), (0, .15, 1.), (.05, -.15, 1.))): vein(V(*o) + V(.02, 0, .03), dd, .115, 0., 0)
VP, VS = np.vstack(VP), np.concatenate(VS); VT = KD(VP)
def coat(A, N, q, P, Na):
    x, y, z = A.T; w1, w2, w3 = noise3(P, 4., 3) - .5, noise3(P + 5, 14., 3) - .5, noise3(P + 9, 60., 2) - .5; up = Na[:, 1]; hd = smooth(.18, .30, z + .5 * (y - .45))
    c = mix(ROSE, X('#ffe2d2'), smooth(.2, -.7, up + .5 * w1)); c = mix(c, X('#e583ad'), smooth(.30, .95, up + .5 * w1) * .80); c = mix(c, X('#c9d8ee'), smooth(.80, 1., up + .5 * w2) * smooth(.45, .6, noise3(P + 3, 7., 3)) * .40); c = mix(c, X('#ff8b9c'), (1 - hd) * .35)
    X_ = np.c_[np.abs(q[:, 0]), q[:, 1:]]; bl = np.exp(-(np.linalg.norm((X_ - V(.255, -.050, .110)) / V(.085, .055, .10), axis=1)) ** 2); c = mix(c, X('#f79bb0'), bl * .15); sn = np.exp(-(np.linalg.norm((X_ - V(0, -.055, .26)) / V(.20, .085, .10), axis=1)) ** 3); c = mix(c, PEARL, sn * .70)
    for o, *_ in FANS: g = np.exp(-(np.linalg.norm(X_ - V(*o), axis=1) / .095) ** 2); c = mix(c, CORAL, g * .8)
    vd, vj = VT.query(X_); vw = .0070 * (1 - .75 * VS[vj]); v_ = np.maximum(smooth(vw * 1.3, vw * .5, vd) * .75, .30 * np.exp(-(vd / (vw * 3)) ** 2)) * hd * (1 - VS[vj] ** 3); c = mix(c, X('#ff4f74'), v_)
    dt, dj = KD(np.array(FR)).query(X_); r = np.array([.0115, .0085, .010, .010, .0080, .0070])[dj]; k = smooth(1.15, .85, dt / r); c = mix(c, HOT, k * .75); ns = smooth(1.2, .8, np.hypot((X_[:, 0] - .040) / .010, (X_[:, 1] - .012) / .0065)) * (q[:, 2] > .15); c = mix(c, WINE, ns)
    dm, jm = MT.query(A[:, :2]); mw = .0040 * (1 - .80 * (jm / 299.) ** 2.5); mo = smooth(mw * 1.25, mw * .55, dm) * (z > .30) * (Na[:, 2] > .05); lipw = np.exp(-(dm / .014) ** 2) * (z > .30) * (Na[:, 2] > .05); c = mix(c, X('#d88a9c'), lipw * .30 * (1 - (jm / 299.) ** 3)); c = mix(c, X('#5e2238'), mo * .9)
    toe = smooth(.075, .015, y); c = mix(c, X('#ff7f90'), toe * .8); c = c * (1 + .14 * w2 + .08 * w3)[:, None]
    hh = np.exp(-(np.linalg.norm((A - V(0, .345, .10)) / V(.10, .09, .11), axis=1)) ** 2); rm = smooth(.62, .98, np.sqrt(np.clip(1 - Na[:, 0] ** 2, 0, 1))) ** 2 * smooth(.38, .20, z) * smooth(.12, .20, y); c = mix(c, X('#fff4f2'), rm * .85); em = c * (.05 + .10 * (1 - hd) + .75 * rm)[:, None] + AQUA * (hh * .30)[:, None] + X('#ff5a78') * (v_ * .16)[:, None]; return c, .0010 * w3 - .002 * k - .0030 * mo, em
K.paint(coat, mouthc='#5e2238')
def glass(P, N):      # clear in the middle, bright and dense at the edge; the legs turn from pink to glass on their way up
    rim = smooth(.60, .98, np.sqrt(np.clip(1 - N[:, 0] ** 2, 0, 1))); leg = smooth(.17, .22, np.abs(P[:, 0])); a = lerp(.09 + .86 * rim ** 2.2, lerp(.35, 1., smooth(.26, .09, P[:, 1])), np.maximum(leg, smooth(.17, .10, P[:, 1]))); return lerp(1., a, smooth(.42, .22, P[:, 2] + .15 * (P[:, 1] - .45)))
K.glass = glass
K.pose = dict(chest=[0, .06, 0], neck=[-.12, .32, 0], head=[.02, .42, -.13], faR=[-.488, -.097, .067], fbR=[.422, .106, -.022], faL=[.329, .075, -.19], fbL=[-.402, .05, .172], baR=[-.212, 0, -.067], bbR=[.152, 0, .065], baL=[.161, 0, -.066], bbL=[-.221, .01, .064], hips=[.06, -.04, 0], tail0=[.10, -.08, 0], tail1=[.12, -.10, 0], tail2=[.10, -.10, 0], tail3=[.04, -.10, 0], tail4=[-.04, -.08, 0])
W.done()
from wonder import wonder
wonder(K, trace='bubbles', power=(0, .345, .12), reach=.16)
K.save(res=.0060, tris=21000)      # near the packing budget: what the picture shows is what the game gets
