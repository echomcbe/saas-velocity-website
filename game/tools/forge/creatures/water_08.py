"""WATER 08. CROCASCADE the crocodile, the Patient River: the old log of the ferry family, and the whole river lies on its back.

ONE IDEA: its back plates are mossy rafts that float a hand above the body. The river comes up over the hips and falls from raft to raft towards us, down to the nape, in calm clear steps.
IMPOSSIBLE BODY: a crocodile whose back is a flight of floating rafts with a river falling down it; a ferry lantern crosses there by itself.
INVENTED OUTLINE: a long low wedge, the jaw first, behind it a stair of five rafts that climbs towards the tail.
FACE: long flat jaw, open a hand wide, old patient eyes under a mossy bark brow.
MOTIF: the step. Big: five rafts. Medium: four falls. Small: tiles of hide in rows.
DIFFERENT from the class: the only long low one, jaw towards us; magic is a stair of water. No rose, no stars.
Power: the spring on the first raft, it feeds the falls, Back-Plate Falls and The Log Wakes.
COLOUR: 60 bottle green and moss, 25 jade water with foam, 10 moss gold, one spot of lantern orange.
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from water_a_kit import *
GLOW = '#9fe8c8'
K = Sea('water_08'); W = K.W; b = K.b; B = b.bone; K.shade = (.50, .62, .56); K.alive = .12
DARK, GREEN, MOSS, GOLD, CREAM, JADE, LAMP = [X(q) for q in ('#12291f', '#24503a', '#6fa06a', '#b9a24a', '#9aa678', '#5fcfae', '#ff9a3c')]
S = .66; K.H = H = 1.25; K.hc = V(0, .86, 1.62); K.S, K.L = S, 1.2; h = K.h; K.nk = [V(0, .76, 1.05)]; K.nb = V(0, .74, 1.0); K.tail = [V(0, .6, -1.3)] * 2
B('root', None, [0, 0, 0]); B('hips', 'root', [0, S, -1.05]); B('spine', 'hips', [0, S, -.3]); B('chest', 'spine', [0, S + .02, .45]); B('neck', 'chest', [0, S + .06, .95]); B('head', 'neck', h(0, -.05, -.18)); B('jaw', 'head', h(0, -.10, .0)); p_ = 'hips'
TZ = [(0, .60, -1.40), (0, .50, -1.90), (0, .40, -2.42), (0, .33, -2.95), (0, .30, -3.45), (0, .33, -3.95)]
for i in range(6): p_ = B(f'tail{i}', p_, TZ[i])
# ------------------------------------------------ the trunk: broad, flat, heavy between the legs
b.slab('chest', V(0, S, .78), V(0, S - .02, .30), .40, .47, V(0, 1, 0), .74, .16); b.slab('spine', V(0, S - .03, .30), V(0, S - .04, -.65), .48, .47, V(0, 1, 0), .72, .16); b.slab('hips', V(0, S - .02, -.65), V(0, S - .04, -1.30), .46, .33, V(0, 1, 0), .78, .16)
b.slab('neck', V(0, S + .02, .75), h(0, -.02, -.05), .37, .30, V(0, 1, 0), .80, .16); b.ell('neck', (0, S - .14, 1.12), (.27, .16, .40), .14)
TT = [V(0, .62, -1.15)] + [V(*q) for q in TZ]; tr = [.31, .245, .19, .14, .098, .062, .016]
for i in range(6): b.slab('hips' if i == 0 else f'tail{i-1}', TT[i], TT[i + 1], tr[i], tr[i + 1], V(1, 0, 0), .78, .10)
# legs: bent, thick upper arm, wrist, long webbed toes
def foot(bn, j, d, k):
    d = unit(V(*d)); sd = unit(np.cross(V(0, 1, 0), d)); b.ell(bn, V(*j) + d * .05 * k, V(.105, .060, .12) * k, .05)
    for i in range(4): a = (i - 1.5) * .36; e = unit(d * np.cos(a) + sd * np.sin(a)); p = V(*j) + e * .09 * k; q = p + e * (.17, .22, .21, .16)[i] * k; q[1] = .035; m = (p + q) / 2 + V(0, .035, 0); b.cap(bn, p, m, .042 * k, .036 * k, .03); b.cap(bn, m, q, .036 * k, .022 * k, .02)
    return d, sd
K.limb('f', 'chest', [(.36, S - .02, .55), (.70, .44, .42), (.78, .10, .74)], [.175, .115, .080], None, bulge=(1.15, 1.15)); foot('fbR', (.785, .075, .78), (.35, 0, 1), 1.15)
K.limb('b', 'hips', [(.32, S - .04, -.95), (.68, .46, -.62), (.76, .11, -1.02)], [.205, .125, .085], None, bulge=(1.2, 1.15)); foot('bbR', (.765, .075, -.98), (.45, 0, 1), 1.25)
# ------------------------------------------------ the head: long jaw, broad cheeks, eye towers under a bark brow
K.reptile(ml=2.45, mw=1.30, flat=.80, brow=1.2, snout=1.15); e_, c_ = K._e, K._c
e_('head', (.155, .085, .010), (.075, .085, .130), .05); c_('head', (.105, .125, .150), (.205, .165, -.085), .034, .046, .035); e_('head', (0, .035, K.nz - .05), (.085, .040, .060), .04); c_('head', (.075, .030, .30), (.055, .020, .85), .024, .020, .04); e_('head', (.205, -.075, -.040), (.070, .090, .120), .06)
K.look('sly', at=(.178, .098, .085), look=(.72, .16, .66), size=.066, top='#5a3c08', low='#ffd45e', tilt=6, lid=.020, slit=0, lash='#0c1c14')
def eye(x, y, shape, **k):
    c, e = hero._ep(x, y, shape, top='#8a5a10', low='#ffdf7a', pupil='#0b0f0a', lash='#0c1c14', slit=0, iris=(.10, .02, .74), glow=.30, spark=0); return pupil(alive(c, e, x, y, iris=(.10, .02, .74), pupil=None), x, y, (.10, .02), (.11, .52), '#0b0f0a')
hero._ep = hero.eye_paint; hero.eye_paint = eye
K.freeze(); A0 = K.base
K.pal('tooth', ['#a89a70', '#efe6c8', '#fffbea'], rough=.55); K.teeth('tooth', 15, .036, .0115, True, 8, 104, 4, 1.6); K.teeth('tooth', 13, .032, .0105, False, 12, 100, 3, 1.6)
# rows of real tiles on neck, flanks and tail
K.pal('tile', ['#16301f', '#2d5a3c', '#5f8a4e'], rim='#93a860', rough=.8)
for z in np.linspace(1.00, -1.10, 14):
    for a in (.62, .95, 1.25): p, n = K.hit((0, S, z), (np.sin(a), np.cos(a), 0), .9); K.lock(p, V(0, -.05, -1), n, .20, .062, 'chest' if z > .35 else 'spine' if z > -.6 else 'hips', .20, .06, flat=.45, tint=K.T('tile'))
TLz = [q[2] for q in TT]
for i, z in enumerate(np.linspace(-1.45, -3.75, 19)):
    y = np.interp(z, TLz[::-1], [q[1] for q in TT][::-1]); r = np.interp(z, TLz[::-1], tr[::-1]); bn = f'tail{int(np.clip(np.searchsorted([1.4, 1.9, 2.42, 2.95, 3.45], -z) - 1, 0, 5))}'
    p, n = K.hit((r * .30 * (z > -3.0), y, z), (.25 * (z > -3.0), 1, 0), .6); K.lock(p, V(0, .55, -1), n, .13 + .5 * r, .045 + .14 * r, bn, .55, .30, flat=.30, tint=K.T('tile'))
# ------------------------------------------------ five mossy rafts, a stair that comes down to the nape
RAFT = [(2.30, -1.52, .56, .36), (2.02, -.92, .66, .35), (1.73, -.32, .70, .35), (1.45, .27, .64, .34), (1.20, .82, .52, .32)]      # height, z, half width, half length
rg = np.random.default_rng(8); RB = []
def raftpaint(t, q, P):
    d = np.stack([np.cos(q * np.pi / 2) * np.sin(t * TAU), np.sin(q * np.pi / 2), np.cos(q * np.pi / 2) * np.cos(t * TAU)], 1); n1, n2, n3 = noise3(d + 3, 3.5, 3), noise3(d, 12., 3), noise3(d + 7, 34., 2); top = smooth(-.10, .22, q + .35 * (n1 - .5)); wood = ramp(['#1d130b', '#4a3620', '#7a5f38'], np.clip(.5 + .9 * (noise3(np.c_[d[:, 0] * 14, d[:, 1] * 3, d[:, 2] * 3], 1., 3) - .5) + .5 * q, 0, 1)); moss = ramp(['#1f4a26', '#3f7a3a', '#86b04e', '#cdbf58'], np.clip(.15 + .75 * n2 + .35 * (n3 - .5) + .25 * (n1 - .5), 0, 1)); c = mix(wood, moss, top); return c, 1, c * .05
def raft(i):
    y, z, wx, lz = RAFT[i]; v, f, u = orb((0, 0, 0), 1., 15, 40); a = np.arctan2(v[:, 0], v[:, 2]); up = v[:, 1]; rr = np.hypot(v[:, 0], v[:, 2]); nz = noise3(np.c_[np.sin(a) * 1.5 + i * 3, np.cos(a) * 1.5, 0 * a], 1., 3) - .5; flat = np.sign(rr) * rr ** .45; k = 1 + .30 * nz + .035 * np.sin(a * 9 + i); X_ = np.sin(a) * flat * k * wx; Z_ = np.cos(a) * flat * k * lz; bump = noise3(np.c_[X_ * 5, Z_ * 5, 0 * X_ + i], 1., 3) - .5; Y_ = np.where(up > 0, .075 * up ** .6 + 1. * .07 * bump * up, .10 * up * (1 - .35 * rr) + .05 * bump * -up); return np.c_[X_, Y_ + y, Z_ + z], f, u
for i in range(5):
    n_ = f'ring{i}'; B(n_, 'hips' if i < 2 else 'spine' if i < 3 else 'chest', [0, RAFT[i][0], RAFT[i][1]]); v, f, u = raft(i); W.blobs(v, f, u, raftpaint, n_, 'raft', 150); RB.append(v)
    it, gr = [], []; y, z, wx, lz = RAFT[i]
    for a in np.linspace(0, TAU, 22, endpoint=False) + rg.uniform(-.1, .1, 22):      # moss that trails over the edge, short and soft
        if abs(np.cos(a)) > .72: continue
        d = np.linalg.norm(np.c_[v[:, 0], v[:, 2] - z] - 1.2 * V(np.sin(a) * wx, np.cos(a) * lz)[None][:, :2], axis=1); p = v[np.argmin(d + 9 * (v[:, 1] < y - .03))]; L_ = rg.uniform(.10, .26); it.append(filament(catmull(np.array([p + V(-.03 * np.sin(a), .01, 0), p + V(.02 * np.sin(a), -.03, 0), p + V(.03 * np.sin(a), -L_ * .6, .01), p + V(.02 * np.sin(a), -L_, 0)]), 6), (.024, .003), 5))
    for _ in range(26): a, r = rg.uniform(0, TAU), rg.uniform(.45, .85); p = V(np.sin(a) * wx * r, y + .06, z + np.cos(a) * lz * r); L_ = rg.uniform(.07, .16); gr.append(filament(catmull(np.array([p, p + V(rg.uniform(-.02, .02), L_ * .6, 0), p + V(rg.uniform(-.06, .06), L_, rg.uniform(-.05, .05))]), 5), (.010, .001), 4))
    W.blobs(*shoal(it), lambda t, q, P: (ramp(['#4f8038', '#2f5c30', '#8fae4c'], t), 1, 0 * P), n_, 'raft', 24); W.blobs(*shoal(gr), lambda t, q, P: (ramp(['#33652f', '#74a043', '#e0d068'], t), 1, 0 * P), n_, 'raft', 24)
# ------------------------------------------------ the river: over every raft and down to the next, one wide sheet each, foam where it lands
def fall(i, n=34, m=17):
    y0, z0, w0, l0 = RAFT[i]; y1, z1, w1, l1 = RAFT[i + 1] if i < 4 else (.93, 1.30, .30, .2); w0 *= .74; w1 = w1 * .80 if i < 4 else .34
    line = catmull(np.array([(0, y0 + .100, z0 - l0 * .62), (0, y0 + .112, z0), (0, y0 + .100, z0 + l0 * .80), (0, y0 + .03, z0 + l0 * 1.14), (0, (y0 + y1) / 2 + .06, z0 + l0 * 1.32), (0, y1 + .12, z0 + l0 * 1.45), (0, y1 + .104, z0 + l0 * 1.45 + .12)]), n); s = np.linspace(0, 1, n); x = np.linspace(-1, 1, m); wd = np.interp(s, [0, .15, .5, .8, 1.], [w0 * .35, w0 * .85, w0, w1 * 1.05, w1 * 1.2]); G = np.zeros((n, m, 3)); G[..., 0] = x[None] * wd[:, None] * (1 + .05 * np.sin(s * 9 + i)[:, None]); G[..., 1] = line[:, 1:2] - .05 * np.abs(x[None]) ** 3 * smooth(.35, .5, s)[:, None] + .012 * np.sin(x * 13 + i)[None] * smooth(.45, .6, s)[:, None]; G[..., 2] = line[:, 2:3] + (.055 * np.cos(x * 7 + i * 2) + .05 * (1 - np.abs(x)))[None] * (np.sin(np.pi * np.clip((s - .4) / .55, 0, 1)))[:, None]; return G[:, ::-1]
def fallpaint(t, q, P):
    n = noise3(np.c_[P[:, 0] * 13, t * 2.2, 0 * t], 1., 3); th = smooth(.56, .74, noise3(np.c_[P[:, 0] * 34, t * 3.0, 0 * t + 5], 1., 2)); drop = smooth(.42, .56, t) * smooth(.90, .76, t); c = ramp(['#1f7a62', '#2f9c80', '#63cfae', '#c9f7e4'], np.clip(.15 + .5 * n + .35 * drop, 0, 1)); c = mix(c, X('#effff6'), th * (.25 + .55 * drop)); d = (1 - np.abs(q)) * .42 - .16 * (n - .22) - .05 * th; fo = lace(d, P, .020, .030, 4) * lerp(.35, 1., drop); land = smooth(.78, .90, t + .10 * (n - .5)) * (.55 + .6 * noise3(P * 26, 1., 2)); lip = gauss(t - .47 - .02 * n, .018) * .6; fo = np.clip(np.maximum(np.maximum(fo, land), lip), 0, 1); strand = smooth(.30, .62, noise3(np.c_[P[:, 0] * 22, t * 1.6, 0 * t + 9], 1., 3)); al = np.maximum(smooth(.0, .06, d) * lerp(.62, .30 + .55 * strand, drop), fo * smooth(-.01, .004, d)) * smooth(0, .06, t) * smooth(1., .96, t); return mix(c, FOAM, fo), al, c * .22 + FOAM * (fo * .20)[:, None]
for i in range(5): W.sheet(fall(i), fallpaint, [f'ring{i}', f'ring{i}', f'ring{i+1}', f'ring{i+1}'] if i < 4 else ['ring4', 'ring4', 'neck'], 'water', 210)
# splash beads where the water lands: few, round, on the raft
for i in range(1, 5): y, z, wx, lz = RAFT[i]; W.blobs(*shoal([orb((rg.uniform(-.7, .7) * wx, y + rg.uniform(.13, .30), z - lz * rg.uniform(.45, .85)), rg.uniform(.012, .028), 6, 8) for _ in range(9)]), lambda t, q, P: (ramp(['#9fe8cf', '#ffffff'], .5 + .5 * q), 1, ramp(['#3f9c84', '#c0ffe8'], .5 + .5 * q) * .4), f'ring{i}', 'raft', 16)
# ------------------------------------------------ the spring: the river comes up on the first raft
def spring(n=16, m=25): r = np.linspace(0, 1, n)[:, None]; a = np.linspace(0, TAU, m)[None]; return np.stack([np.sin(a) * r * .26, 2.415 + .10 * np.exp(-(r * 3.2) ** 2) * np.ones_like(a) + .012 * np.sin(r * 20), -1.52 + np.cos(a) * r * .22], 2)[::-1]
W.sheet(spring(), lambda t, q, P: (mix(ramp(['#e8fff4', '#4fbf9c', '#c9f7e4', '#5fcfae'], 1 - t), FOAM, gauss(t - .45, .05) * .7), smooth(0, .12, t) * .85, ramp(['#2f9c80', '#c9fff0'], t) * lerp(.2, 1., t ** 2)[:, None]), 'ring0', 'water', 60)
# ------------------------------------------------ the ferry: a flat boat no longer than a hand, with a lantern on a bent pole
FC = V(.30, 1.88, -.30); B('orbferry', 'ring2', FC); fy = lambda x, y, z: FC + V(x, y, z)
g = np.zeros((14, 9, 3)); s_ = np.linspace(-1, 1, 14); wv = (1 - np.abs(s_) ** 2.6) * .070 + .004; a = np.linspace(-1, 1, 9); g[..., 0] = wv[:, None] * a[None]; g[..., 1] = (.070 * np.abs(a[None]) ** 2.2 - .02 + .055 * np.abs(s_[:, None]) ** 3); g[..., 2] = s_[:, None] * .20
wood_ = lambda t, q, P: (ramp(['#3a2412', '#8a5c2c', '#4a2f16'], .5 + .5 * q) * (.8 + .4 * noise3(np.c_[P[:, 0] * 60, 0 * t, P[:, 2] * 6], 1., 2))[:, None], 1, 0 * P)
W.sheet(g @ rot(0, 62).T + FC, wood_, 'orbferry', 'raft', 40, solid=True); W.sheet(((g * V(1.06, 1, 1.03) - V(0, .006, 0)) @ rot(0, 62).T + FC)[:, ::-1], wood_, 'orbferry', 'raft', 40, solid=True)
W.tube([fy(-.14, .0, .06), fy(-.13, .18, .06), fy(-.08, .29, .04), fy(-.01, .285, .01)], [.010, .008, .006, .004], lambda t, q, P: (np.tile(X('#5a3a1c'), (len(t), 1)), 1, 0 * P), 'orbferry', 'raft', 6, 14, 12)
W.blobs(*orb(fy(-.01, .225, .01), .046, 10, 12), lambda t, q, P: (ramp(['#ff7a1c', '#ffd27a', '#ff8a2c'], .5 + .5 * q), 1, ramp(['#ff6a10', '#ffd080', '#ff7a1c'], .5 + .5 * q) * 1.5), 'orbferry', 'lamp', 24); W.blobs(*orb(fy(-.01, .272, .01), .022, 6, 8), lambda t, q, P: (np.tile(X('#3a2412'), (len(t), 1)), 1, 0 * P), 'orbferry', 'raft', 10)
# ------------------------------------------------ the hide
def coat(A, N, q, P, Na):
    x, y, z = A.T; w1, w2, w3 = noise3(P, 2.4, 3) - .5, noise3(P + 5, 9., 3) - .5, noise3(P + 9, 60., 2) - .5; up = Na[:, 1]; hd = z > 1.45; cell = np.where(hd, .060, .085); li, idn, e = cracks(P, .075, 3, .22); li2, id2, e2 = cracks(P, .032, 5, .25); fine = smooth(1.3, 1.6, z) * .8 + smooth(.40, .20, y) * .8; fine = np.clip(fine, 0, 1); li = lerp(li, li2, fine); idn = lerp(idn, id2, fine)
    f = smooth(-.85, -.25, up + .5 * w1); c = mix(CREAM, GREEN, f); c = mix(c, DARK, smooth(.2, .9, up + .6 * w1) * .55); ms = smooth(.55, .72, noise3(P + 2, 3.2, 4) + .22 * up); c = mix(c, ramp(['#33602f', '#6fa04a', '#b9b050'], np.clip(.5 + 1.2 * w2, 0, 1)), ms * f * .85)
    c = c * (1 + .45 * (idn - .5) + .25 * w2 + .15 * w3)[:, None]; c = mix(c, DARK * .5, li * .55 * lerp(.25, 1., f)); br = np.exp(-(np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.155, .160, .03)) / V(.075, .045, .15), axis=1)) ** 2); c = mix(c, MOSS, br * .7)
    sp = np.sin(z * 7.5 + 2 * w1); c = mix(c, DARK, smooth(.45, .8, sp) * smooth(-.9, -1.4, z) * f * .55); ns = smooth(1.2, .8, np.hypot((np.abs(q[:, 0]) - .040) / .018, (q[:, 2] - K.nz + .05) / .013)) * (q[:, 1] > .03); c = mix(c, X('#0a140e'), ns); wet = smooth(.5, .9, up) * smooth(1.0, .6, np.abs(z)) * smooth(.45, .25, x); return c, -.006 * li + .003 * w3 + .004 * ms * w2, c * .03 + JADE * (wet * .10)[:, None]
K.paint(coat, mouthc='#6a2a30')
K.pose = dict(root=[0, 0, 0], chest=[-.03, .10, 0], neck=[-.02, .20, 0], head=[-.02, .20, .05], jaw=[.24, 0, 0], faR=[-.30, .10, 0], fbR=[.15, 0, 0], faL=[.35, 0, 0], baR=[.25, 0, 0], baL=[-.30, 0, 0], tail0=[0, .16, 0], tail1=[0, .24, 0], tail2=[0, .30, 0], tail3=[0, .30, 0], tail4=[-.06, .28, 0], ring0=[0, .06, .05], ring1=[0, -.05, -.05], ring2=[0, .05, .04], ring3=[0, 0, -.05])
W.rough = dict(raft=.95); W.done()
from wonder import wonder
wonder(K, trace='ripples', power=(0, 2.42, -1.52), reach=.55)
K.save(res=.0092, tris=80000)
