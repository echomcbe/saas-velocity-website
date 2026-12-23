"""WATER 08. CROCASCADE the crocodile, the Patient River: the old log of the ferry family, and a river has its source on its back.

ONE IDEA: a wet meadow grows on its back. Three springs rise in it, and their brooks run down both flanks, find each other and leave the body as one thin running sheet.
IMPOSSIBLE BODY: a crocodile that is a river bank; the water never ends, and its skin is ripples, not scales.
INVENTED OUTLINE: a long low wedge, the jaw first, the green line of a hill behind it, the falling edge of water under it.
FACE: long flat jaw, nearly shut, old patient tiny eyes under a mossy bark brow.
MOTIF: the running line. Big: the sheet on the flank. Medium: the brooks. Small: rings of drops in the hide.
DIFFERENT from the class: the only long low one, jaw towards us; magic is a source. No rose, no stars.
Power: the middle spring on its back, it feeds the brooks, Back-Plate Falls and The Log Wakes.
COLOUR: 60 bottle green to black green, 25 jade water with foam, 15 moss.
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from water_a_kit import *
GLOW = '#9fe8c8'
K = Sea('water_08'); W = K.W; b = K.b; B = b.bone; K.shade = (.50, .62, .56); K.alive = .12
DARK, GREEN, MOSS, GOLD, CREAM, JADE, LAMP = [X(q) for q in ('#17332a', '#40735a', '#4a7a58', '#a8944a', '#c4c49a', '#5fcfae', '#ff9a3c')]
S = .60; K.H = H = 1.25; K.hc = V(0, .74, 1.72); K.S, K.L = S, 1.2; h = K.h; K.nk = [V(0, .74, 1.10)]; K.nb = V(0, .74, 1.05); K.tail = [V(0, .6, -1.7)] * 2
B('root', None, [0, 0, 0]); B('hips', 'root', [0, S, -1.40]); B('spine', 'hips', [0, S, -.45]); B('chest', 'spine', [0, S + .02, .45]); B('neck', 'chest', [0, S + .06, 1.02]); B('head', 'neck', h(0, -.05, -.18)); B('jaw', 'head', h(0, -.10, .0)); p_ = 'hips'
TZ = [(0, .59, -1.85), (0, .50, -2.38), (0, .41, -2.95), (0, .35, -3.52), (0, .32, -4.08), (0, .34, -4.62)]
for i in range(6): p_ = B(f'tail{i}', p_, TZ[i])
# ------------------------------------------------ the trunk: long and low, a deep chest, a tight waist, full hips
ZT = [.95, .60, .10, -.40, -.85, -1.25, -1.62]; WT = [.285, .355, .385, .375, .340, .345, .285]; HT = [.235, .275, .280, .265, .245, .265, .240]; YT = [.03, .0, -.015, -.01, .015, .01, .0]
for z in np.linspace(.95, -1.62, 27): w_, e, y = (float(np.interp(-z, [-q for q in ZT], a)) for a in (WT, HT, YT)); b.ell('chest' if z > .0 else 'spine' if z > -.92 else 'hips', V(0, S + y, z), (w_, e, .20), .10)
b.slab('neck', V(0, S + .03, .85), h(0, -.02, -.05), .285, .255, V(0, 1, 0), .84, .14); b.ell('neck', (0, S - .10, 1.18), (.225, .150, .38), .12)
TT = [V(0, .60, -1.50)] + [V(*q) for q in TZ]; tr = [.265, .235, .190, .145, .100, .062, .016]
for i in range(6): b.slab('hips' if i == 0 else f'tail{i-1}', TT[i], TT[i + 1], tr[i], tr[i + 1], V(1, 0, 0), .74, .09)
ABODY = b.arrays()      # trunk without legs: meadow and water follow this line
# legs of a real crocodile: the upper arm goes out and back, the elbow stands high, the forearm comes down steep to a flat hand; the thigh goes forward to the knee, the long shin back to the heel
def foot(bn, j, d, k, n=5):
    d = unit(V(*d)); sd = unit(np.cross(V(0, 1, 0), d)); b.ell(bn, V(*j) + d * .045 * k, V(.078, .046, .105) * k, .045)
    for i in range(n): a = (i - (n - 1) / 2) * (.33 if n == 5 else .30); e = unit(d * np.cos(a) + sd * np.sin(a)); p = V(*j) + e * .07 * k; L_ = ((.13, .18, .20, .18, .13) if n == 5 else (.19, .24, .24, .18))[i] * k; q = p + e * L_; q[1] = .026; m = (p + q) / 2 + V(0, .030, 0); b.cap(bn, p, m, .030 * k, .025 * k, .025); b.cap(bn, m, q, .025 * k, .017 * k, .012); b.cap(bn, q, q + e * .055 * k - V(0, .010, 0), .013 * k, .003, .004)
K.limb('f', 'chest', [(.27, S - .03, .62), (.565, .440, .40), (.600, .100, .600)], [.130, .085, .052], None, bulge=(1.20, 1.20)); b.ell('faR', (.565, .455, .39), (.075, .070, .075), .05); foot('fbR', (.605, .070, .63), (.40, 0, 1), 1.10)
K.limb('b', 'hips', [(.25, S - .02, -1.36), (.560, .500, -1.04), (.590, .125, -1.46)], [.165, .098, .056], None, bulge=(1.28, 1.25)); b.ell('baR', (.565, .505, -1.03), (.080, .080, .085), .05); foot('bbR', (.597, .080, -1.42), (.45, 0, 1), 1.22, 4)
# ------------------------------------------------ the head: long jaw, broad cheeks, eye towers under a bark brow
K.reptile(ml=2.02, mw=1.36, flat=.80, brow=1.2, snout=1.15); e_, c_ = K._e, K._c
e_('head', (.155, .085, .010), (.075, .085, .130), .05); c_('head', (.105, .125, .150), (.205, .165, -.085), .034, .046, .035); e_('head', (0, .035, K.nz - .05), (.070, .030, .055), .04); c_('head', (.075, .030, .30), (.055, .020, .70), .024, .020, .04); e_('head', (.205, -.075, -.040), (.070, .090, .120), .06)
import plans; plans.EYES['round'] = [(float(-np.cos(a) * .92), float(np.sin(a) * .74)) for a in np.arange(12) / 12 * TAU]
K.look('round', at=(.178, .100, .085), look=(.72, .16, .66), size=.026, top='#5a3c08', low='#ffd45e', tilt=6, lid=.012, slit=0, lash='#0c1c14')
def eye(x, y, shape, **k):
    c, e = hero._ep(x, y, shape, top='#8a5a10', low='#ffdf7a', pupil='#0b0f0a', lash='#0c1c14', slit=0, iris=(.10, .02, .74), glow=.30, spark=0); return pupil(alive(c, e, x, y, iris=(.10, .02, .74), pupil=None), x, y, (.10, .02), (.11, .52), '#0b0f0a')
hero._ep = hero.eye_paint; hero.eye_paint = eye
K.fold(.010, .011, .10); K.freeze(); A0 = K.base
K.pal('tooth', ['#a89a70', '#efe6c8', '#fffbea'], rough=.55); fangs(K, [9, 40, 66, 84, 97], [.034, .046, .030, .040, .026])
# rows of real tiles on neck, flanks and tail
K.pal('tile', ['#14281f', '#3d5a44', '#9aa878'], rim='#c4d0a0', rough=.9)
TLz = [q[2] for q in TT]
for i, z in enumerate(np.linspace(-1.80, -4.40, 21)):      # the double comb of the tail
    y = np.interp(z, TLz[::-1], [q[1] for q in TT][::-1]); r = np.interp(z, TLz[::-1], tr[::-1]); bn = 'hips' if z > -1.85 else f'tail{int(np.clip(np.searchsorted([1.85, 2.38, 2.95, 3.52, 4.08], -z) - 1, 0, 5))}'
    p, n = K.hit((r * .30 * (z > -3.5), y, z), (.25 * (z > -3.5), 1, 0), .6); K.lock(p, V(0, .55, -1), n, .13 + .5 * r, .045 + .14 * r, bn, .55, .30, flat=.30, tint=K.T('tile'))
rg = np.random.default_rng(8); bz = lambda z: 'neck' if z > 1.0 else 'chest' if z > .0 else 'spine' if z > -.92 else 'hips'
from scipy.interpolate import RegularGridInterpolator as RG
TA_, TZ_ = np.linspace(0, 2.0, 41), np.linspace(-2.05, 1.25, 67); g1, g2 = np.meshgrid(TA_, TZ_, indexing='ij'); g1, g2 = g1.ravel(), g2.ravel(); ds_ = np.stack([np.sin(g1), np.cos(g1), 0 * g1], 1); rs_ = rays(ABODY, np.stack([0 * g1, 0 * g1 + .50, g2], 1), ds_, .8, 90, inner=True); TAB = RG((TA_, TZ_), np.where(np.isnan(rs_), .2, rs_).reshape(41, 67), bounds_error=False, fill_value=None)
def skin(a, z): a, z = np.broadcast_arrays(np.asarray(a, float), np.asarray(z, float)); return TAB(np.stack([np.clip(np.abs(a), 0, 2.), np.clip(z, -2.05, 1.25)], -1).reshape(-1, 2)).reshape(a.shape)      # the outline of the trunk at angle a from the spine, at length z
at_ = lambda a, z, r: np.stack([r * np.sin(a), .50 + r * np.cos(a), z * np.ones_like(a)], -1)
EDGE = lambda z: (.62 + .42 * noise3(np.stack([z * 2.3, 0 * z, 0 * z], -1).reshape(-1, 3), 1., 3).reshape(np.shape(z))) * smooth(-1.98, -1.55, z) * smooth(1.18, .85, z)
def moss(a, z): n = noise3(np.stack([a * 2.2, z * 3.4, 0 * z], -1).reshape(-1, 3), 1., 3).reshape(np.shape(z)); E = EDGE(z) + .22 * (n - .5); return .085 * smooth(E + .02, E - .30, np.abs(a)) * (.45 + 1.0 * n) - .012
# ------------------------------------------------ the meadow: moss that grows on the skin itself, thick on the spine, thin and torn at its edge
MA, MZ = np.meshgrid(np.linspace(-1.12, 1.12, 27), np.linspace(1.18, -1.98, 84)); MG = at_(MA, MZ, skin(MA, MZ) + moss(MA, MZ))
def mossp(t, q, P): n1, n2, n3 = noise3(P, 3.5, 3), noise3(P, 14., 3), noise3(P + 7, 46., 2); c = ramp(['#1c4a28', '#3a7436', '#7fa848', '#d2c460'], np.clip(.10 + .55 * n2 + .55 * (n3 - .4) + .45 * (n1 - .45), 0, 1)); fl = smooth(.76, .82, noise3(P + 3, 22., 2)); c = mix(c, X('#f6f2d0'), fl * .8); return c, 1, c * .04
W.blobs(MG.reshape(-1, 3), np.concatenate([np.c_[a_, a_ + 1, a_ + 27] for a_ in [(np.arange(83)[:, None] * 27 + np.arange(26)[None]).ravel()]] + [np.c_[a_ + 27, a_ + 1, a_ + 28] for a_ in [(np.arange(83)[:, None] * 27 + np.arange(26)[None]).ravel()]]), np.c_[np.repeat(np.linspace(0, 1, 84), 27), np.tile(np.linspace(0, 1, 27), 84)], mossp, 'skin', 'raft', 1)
W.g['raft']['q'][-1].update(t=(84, 27), px=300)
gr, gb = [], []
for _ in range(230):      # grass in tufts
    z = rg.uniform(-1.75, 1.0); a = rg.normal(0, .34); 
    if abs(a) > EDGE(np.array(z)) - .08: continue
    p = at_(np.array(a), z, skin(a, z) + moss(np.array([a]), np.array([z]))[0] - .012); nn = unit(V(np.sin(a), np.cos(a), 0)); L_ = rg.uniform(.07, .17) * (1.3 if noise3(np.array([[z * 3, a * 3, 1.]]), 1., 2)[0] > .5 else .7)
    for k in range(3): e = unit(nn + V(*rg.normal(0, .22, 3))); v_, f_, u_ = thread([p, p + e * L_ * .55, p + e * L_ + V(0, -.10, -.18) * L_], [.0085, .006, .0008], 3); gr.append((v_, f_, u_)); gb.append(np.tile(p, (len(v_), 1)))
W.blobs(*shoal(gr), lambda t, q, P: (ramp(['#33652f', '#74a043', '#e0d068'], t), 1, 0 * P), dict(at=np.vstack(gb)), 'raft', 24)
for k, a in enumerate((.17, .43, .69)):      # the old back plates stand out of the moss like stones in rows
    for z in np.arange(1.02 - .05 * k, -1.72, -.205) + (.10 if k == 1 else 0):
        q = rg.uniform(.8, 1.15); r = float(skin(a, z)); p = at_(np.array(a), z, r); n = unit(V(np.sin(a), np.cos(a), 0)); K.lock(p, V(0, .38, -1), n, (.170, .145, .115)[k] * q, (.062, .054, .042)[k] * q, bz(z), .50, .30, flat=.55, tint=K.T('tile'))
# ------------------------------------------------ three springs in the meadow, their brooks and the one sheet they become
POOL = [-1.16, -.34, .48]
for i, zp in enumerate(POOL):
    r = np.linspace(0, 1, 9)[:, None]; a = np.linspace(0, TAU, 25)[None]; x = np.sin(a) * r * .150 * (1 + .12 * np.sin(a * 3 + i)); z = zp + np.cos(a) * r * .175; aa = np.arctan2(x, .36); G = at_(aa, z, skin(aa, z) + np.maximum(moss(aa, z), .02) + .020 + .055 * np.exp(-(r * 3.4) ** 2)); W.sheet(G[::-1], lambda t, q, P: (mix(ramp(['#e8fff4', '#4fbf9c', '#c9f7e4', '#5fcfae'], 1 - t), FOAM, gauss(t - .45, .05) * .7), smooth(0, .14, t) * .88, ramp(['#2f9c80', '#c9fff0'], t) * lerp(.15, .7, t ** 2)[:, None]), 'skin', 'water', 60)
def flank(n=32, m=58):      # from the spine over the widest place of the flank, there it lets go and falls free
    z = np.linspace(1.02, -1.70, m); a = np.linspace(.04, 1.95, 64)[:, None]; Z = np.broadcast_to(z, (64, m)); A_ = np.broadcast_to(a, (64, m)); r = skin(A_, Z); G = np.zeros((n, m, 3))
    from scipy.ndimage import gaussian_filter1d as gf
    L = at_(A_, Z, gf(r, 2.5, axis=1) + np.maximum(moss(A_, Z), 0.) + .018)
    for j in range(m): l = L[:, j]; k = int(np.argmax(l[:, 0])); x0, y0 = l[k, 0], l[k, 1]; end = .235 + .05 * np.sin(z[j] * 6.1) + .03 * np.sin(z[j] * 15.); C = np.vstack([l[:k + 1:3], [[x0 + .018, y0 - .07, z[j]], [x0 + .028, (y0 + end) / 2, z[j]], [x0 + .040, end, z[j]]]]); G[:, j] = catmull(C, n)
    G[..., 2] += .02 * np.sin(np.linspace(0, 1, n)[:, None] * 9 + z[None] * 5); G[..., 0] += .010 * np.sin(z[None] * 24 + np.linspace(0, 4, n)[:, None]) * smooth(.5, .9, np.linspace(0, 1, n))[:, None]; return G
def flankp(t, q, P):
    z = P[:, 2]; w = 0 * t - 1.; n = noise3(np.c_[z * 9, t * 2.0, 0 * t], 1., 3); th = smooth(.54, .72, noise3(np.c_[z * 30 + 1.5 * n, t * 3.2, 0 * t + 5], 1., 2))
    for i, zp in enumerate(POOL):
        for s_ in (-1, 1): zk = zp + s_ * (.045 + .185 * smooth(.02, .75, t)) + .045 * np.sin(t * 11 + i * 2.1 + s_) * smooth(.9, .4, t); w = np.maximum(w, np.interp(t, [0, .12, .4, .66, 1.], [.035, .040, .075, .185, .27]) * (1 + .35 * np.sin(i * 1.7 + s_)*smooth(.7,.2,t)) - np.abs(z - zk))
    d = w - .055 * (n - .35) - .015 * th; free = smooth(.60, .74, t); c = ramp(['#1f7a62', '#2f9c80', '#63cfae', '#c9f7e4'], np.clip(.12 + .55 * n + .30 * free, 0, 1)); c = mix(c, X('#effff6'), th * (.22 + .50 * free)); fo = lace(d, P, .022, .026, 4); hole = smooth(.34, .52, noise3(np.c_[z * 15, t * 2.4, 0 * t + 9], 1., 3) + .30 * (1 - free)); al = np.maximum(smooth(.0, .035, d) * lerp(.60, .22 + .66 * hole, free), fo * smooth(-.008, .004, d)); low = smooth(1.02, .80, t + .34 * (n - .5) + .10 * (th - .5)); fo = np.clip(fo + smooth(.80, .98, t + .2 * (n - .5)) * .7, 0, 1); return mix(c, FOAM, fo), al * low, c * .16 + FOAM * (fo * .14)[:, None]
W.sheet(flank(), flankp, 'root', 'water', 560, mirror=True)
dp, db = [], []
for _ in range(34): z = rg.uniform(-1.45, .8); y0 = rg.uniform(.05, .22); r = rg.uniform(.007, .015); x = float(skin(1.45, z)) + .035 + rg.normal(0, .02); [(dp.append(tuple([o_ * V(1, 1.35, 1) + V(sg * x, y0, z) if k == 0 else o_ for k, o_ in enumerate(orb((0, 0, 0), r, 5, 6))])), db.append(np.tile(V(sg * .2, .85, z), (len(dp[-1][0]), 1)))) for sg in (1, -1)]
W.blobs(*shoal(dp), lambda t, q, P: (ramp(['#8fe8cc', '#effff6'], .5 + .5 * q), 1, 0 * P + .10), dict(at=np.vstack(db)), 'drops', 16)
# ------------------------------------------------ the hide
DR = np.array([(.42, .80, .62), (.50, .52, -.10), (.46, .78, -.78), (.40, .50, -1.25), (.30, .60, 1.10), (.22, .50, -1.9), (.16, .40, -2.7), (.26, .72, 1.45), (.72, .40, .50), (.70, .40, -.70)])      # where drops have fallen
def ripple(A):      # rings that run out from every drop and cross each other
    d = np.linalg.norm(A[:, None] - DR[None], axis=2); k = np.exp(-(d / .52) ** 2); f = (np.cos(d * 78) * k * smooth(.02, .06, d)).sum(1); return np.clip(f / np.maximum(.55, k.sum(1)), -1, 1)
def hideseeds():      # the plates of a real crocodile: straight rows round trunk and tail, square on the back, rounder on the flank, broad bands under the belly
    sd, fl, sz = [], [], []; zt = np.array(TLz + [1.4]); z = 1.35; row = 0
    while z > -4.5:
        yc = np.interp(-z, [-1.4, 0., 1.5] + [-q[2] for q in TZ], [S + .02, S - .01, .60] + [q[1] for q in TZ]); r0 = np.interp(-z, [-1.4, 1.5] + [-q[2] for q in TZ], [.30, .30] + tr[1:]); w = float(np.clip(r0 * .30, .026, .088)); m = max(8, int(TAU * r0 * 1.12 / w)); a = (np.arange(m) + .5 * (row % 2)) / m * TAU; o = np.tile(V(0, yc, z), (m, 1)); d = np.stack([np.sin(a), np.cos(a), 0 * a], 1); g = rays(ABODY, o, d, .8, 90, inner=True); ok = np.isfinite(g); sd.append((o + d * np.nan_to_num(g)[:, None])[ok]); fl.append(np.tile(V(0, .0, -1), (ok.sum(), 1))); sz.append(np.full(ok.sum(), w)); z -= w * .86; row += 1
    return np.vstack(sd), np.vstack(fl), np.concatenate(sz)
HS = None
def coat(A, N, q, P, Na):
    global HS
    if HS is None: HS = hideseeds(); HS += (KD(HS[0]),)
    x, y, z = A.T; w1, w2, w3 = noise3(P, 2.4, 3) - .5, noise3(P + 5, 9., 3) - .5, noise3(P + 9, 60., 2) - .5; up = Na[:, 1]; hd = z > 1.55; cell = np.where(hd, .060, .085); li, idn, e = cracks(P, .075, 3, .22); li2, id2, e2 = cracks(P, .032, 5, .25); fine = smooth(1.3, 1.6, z) * .8 + smooth(.40, .20, y) * .8; fine = np.clip(fine, 0, 1); li = lerp(li, li2, fine); idn = lerp(idn, id2, fine)
    f = smooth(-.85, -.25, up + .5 * w1); c = mix(CREAM, GREEN, f); c = mix(c, DARK, smooth(.2, .9, up + .6 * w1) * .55); ms = smooth(.55, .72, noise3(P + 2, 3.2, 4) + .22 * up); c = mix(c, ramp(['#1c4632', '#3a6a48', '#7c8648'], np.clip(.5 + 1.2 * w2, 0, 1)), ms * f * .45)
    far_ = HS[3].query(P)[0]; hide = smooth(.13, .07, far_); hb_, hw_, he_ = shingles(P, N, HS[0], HS[2], HS[1], 1.10, 9, .22); hb_ = np.clip(hb_, 0, 1.1); hr_ = np.random.default_rng(5).random(len(HS[0]))[hw_]; rp = ripple(A + .030 * np.c_[w1, w2, w1]) * lerp(1., .45, hd); ln_ = np.sin((y * 34 + 5 * w1 + 1.5 * np.sin(z * 5)) ) * hd * .5; rp = rp + ln_ * smooth(.0, -.10, q[:, 1]); c = c * (1 + .20 * w2 + .12 * w3 + .10 * rp)[:, None]; c = c * (1 + hide * (-.48 + .62 * hb_ + .22 * (hr_ - .5) - .25 * smooth(.80, 1., he_)))[:, None]; c = mix(c, X('#a8c890'), hide * smooth(.80, 1.05, hb_) * .28); c = mix(c, X('#6fd8b8'), smooth(.55, .95, rp) * f * .30); li = li * np.maximum(hd * .45, (1 - hide) * .6); c = mix(c, DARK * .5, li * .6); br = np.exp(-(np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.155, .160, .03)) / V(.075, .045, .15), axis=1)) ** 2); c = mix(c, MOSS, br * .7)
    sp = np.sin(z * 7.5 + 2 * w1); c = mix(c, DARK, smooth(.45, .8, sp) * smooth(-.9, -1.4, z) * f * .55); ns = smooth(1.2, .8, np.hypot((np.abs(q[:, 0]) - .040) / .018, (q[:, 2] - K.nz + .05) / .013)) * (q[:, 1] > .03); c = mix(c, X('#0a140e'), ns); wet = smooth(-.6, .3, up) * smooth(1.05, .8, z) * smooth(-1.75, -1.45, z) * (1 - hd); return c, .020 * hide * (hb_ - .5) + .003 * rp - .007 * li + .003 * w3 + .004 * ms * w2, c * .03 + JADE * (wet * .10)[:, None]
K.paint(coat, mouthc='#5a2a2c', rough=.55)
K.pose = dict(chest=[0, .0, 0], neck=[-.02, -.12, 0], head=[-.02, -.16, .04], jaw=[-.012, 0, 0], faR=[-.30, .10, 0], fbR=[.15, 0, 0], faL=[.30, 0, 0], baR=[.22, 0, 0], baL=[-.26, 0, 0], tail0=[0, .14, 0], tail1=[0, .22, 0], tail2=[0, .28, 0], tail3=[0, .28, 0], tail4=[-.04, .26, 0])
W.rough = dict(raft=.95); W.done()
from wonder import wonder
wonder(K, trace='ripples', power=(0, .93, -.34), reach=.55)
from solid import solid; solid(K)
K.save(res=.0092, tris=36000)
