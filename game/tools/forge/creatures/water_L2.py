"""WATER L2. SERPONTIS the Bridge of Storms: where it lies down, two shores can reach each other.

ONE IDEA: every coil is a gate. Three ship-high arches of jade stand one behind another, the body stops between them, and through each gate shines the farther shore.
IMPOSSIBLE BODY: a serpent that is only there where it is a bridge; it dives into one gate of water and comes out of the next.
INVENTED OUTLINE: a crested head high over a row of vast arches, each smaller than the one before.
FACE: long stern sea-dragon skull, deep-set gold eye, a tall crest that runs back like a sail.
RING: none; the arches are its rings.
MOTIF: the arch. Big: the gates. Medium: gold fins along the outside of each coil. Small: rows of scales, lamps on the far shore.
DIFFERENT from the class: the only one built like architecture; magic is a passage. No stars, no plants.
Power: the breast under the head, it feeds the gates, Sinking Ring, Fathom Strike and Nine Bridges.
COLOUR: 55 jade, 20 gold, 15 foam white, 10 fog violet.
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from water_a_kit import *
GLOW = '#e0b23f'
K = Sea('water_L2'); W = K.W; b = K.b; B = b.bone; K.shade = (.44, .60, .60); K.alive = .08
JADE, DEEP, GOLD, WHITE, FOG = [X(q) for q in ('#1f8f6e', '#0f4a4a', '#e0b23f', '#eafaf5', '#8f86b8')]
K.H = H = 2.7; K.hc = V(0, 8.7, 5.0); K.S, K.L = 5., 6.; K.nk = [V(0, 7., 3.2)]; K.nb = V(0, 6., 3.); K.tail = [V(0, 3., -8.)] * 2; h = K.h
B('root', None, [0, 0, 0])
# ------------------------------------------------ the front: a neck that rises out of the first gate's foot and bows over it. All in the middle plane
NK = catmull(np.array([(0, .1, 1.4), (0, 1.6, 1.9), (0, 3.4, 2.1), (0, 5.2, 1.7), (0, 6.9, 1.6), (0, 8.2, 2.4), (0, 8.8, 3.7), (0, 8.75, 4.7)]), 56); NR = np.interp(np.linspace(0, 1, 56), [0, .2, .5, .8, 1], [1.12, 1.12, 1.0, .80, .66]); nb = [f'neck{i}' for i in range(6)]; p_ = 'root'
for i in range(6): p_ = B(nb[i], p_, NK[i * 9])
B('head', p_, NK[53]); B('jaw', 'head', h(0, -.10, .0))
def tube(C, R, names, k=.25, flat=1.):
    n = len(C)
    for i in range(n - 1): b.cap(names[min(len(names) - 1, int(i / (n - 1) * len(names)))], C[i], C[i + 1], R[i], R[i + 1], k)
tube(NK, NR, nb)
# ------------------------------------------------ the gates: half rings across the way, one behind the other, each on its own bones
GATE = [(0., -1.4, 3.9, 6.6, 1.04), (0., -6.2, 3.3, 5.3, .84), (0., -10.4, 2.6, 4.0, .62)]; ARCH = []      # x, z, half width, height, thickness
for g, (cx, cz, w, hh, r) in enumerate(GATE):
    a = np.linspace(0, np.pi, 44); C = np.stack([cx + np.cos(a) * w, .1 + np.sin(a) ** .86 * hh, cz + 0 * a], 1); R = r * (1 + .10 * np.sin(a)); ARCH.append((C, R)); B(f'ring{g}', 'root', (0, 0, cz)); tube(C, R, [f'ring{g}'])      # the solid is mirrored by itself, so every gate stands on the middle line
# the tail: it comes out of the last gate and ends in a gold fan
TL = catmull(np.array([(0, .1, -12.6), (0, 1.7, -13.2), (0, 2.9, -14.0), (0, 3.2, -15.0), (0, 2.7, -15.9)]), 24); TR = np.linspace(.50, .10, 24); B('tail0', 'root', TL[0]); B('tail1', 'tail0', TL[10]); tube(TL, TR, ['tail0', 'tail1'])
# ------------------------------------------------ the skull: long wedge, hollow cheek, heavy jaw corner, brow that grows back into the crest
K.dragon(ml=1.35, mw=1.45, brow=1.5); e_, c_ = K._e, K._c; c_('head', (0, .12, .10), (0, .20, -.22), .07, .09, .08); e_('head', (.13, -.09, -.05), (.085, .13, .16), .07); c_('head', (.055, .055, .42), (.050, .015, .66), .030, .018, .04)
K.look('fierce', at=(.128, .066, .175), look=(.80, .10, .58), size=.070, top='#8a4a08', low='#ffe27a', tilt=8, lid=0, slit=0, lash='#0c2a28')
def eye(x, y, shape, **k):
    c, e = hero._ep(x, y, shape, top='#a8640c', low='#ffe88a', pupil='#0a120e', lash='#0f3a38', slit=0, iris=(.10, .02, .62), glow=.45, spark=0); return pupil(alive(c, e, x, y, iris=(.10, .02, .62), pupil=None), x, y, (.10, .02), (.10, .46), '#0a120e')
hero._ep = hero.eye_paint; hero.eye_paint = eye
K.fold(.040, .040, .10, k=.05); K.freeze(); A0 = K.base; K.eyeout = .012
K.pal('tooth', ['#b8a878', '#fff6de'], rough=.5); K.teeth('tooth', 10, .045, .013, True, 8, 100, 2, 1.7)
# ------------------------------------------------ gold: the crest, the whiskers, the fins that stand along the outside of every coil
def goldp(sd=0.):
    def fn(t, q, P): ry = smooth(.60, .95, np.abs(((q * .5 + .5) * 22 + .5 * t) % 1 - .5) * 2); c = ramp(['#0f5a4c', '#7a8a3a', '#e0b23f', '#fff0b0'], np.clip(t * 1.05 + .10 * ry, 0, 1)); ed = (1 - t) * .5 - .16 * noise3(np.c_[q * 24 + sd, 0 * t, 0 * t], 1., 2) * 1.0 + .03; return c * (1 - .28 * ry * (1 - t))[:, None], smooth(-.01, .02, ed) * lerp(1., .82, t), ramp(['#000000', '#5a3a08', '#e0a040'], t) * .30
    return fn
def ridge(C, out, hgt, bones, n=60, m=9, lean=.35, px=140):      # a sheet that stands on a line and leans back along it
    T = unit3(np.gradient(C, axis=0)); i = np.linspace(0, len(C) - 1, n); cc = np.stack([np.interp(i, np.arange(len(C)), C[:, k]) for k in range(3)], 1); tt = np.stack([np.interp(i, np.arange(len(C)), T[:, k]) for k in range(3)], 1); oo = np.stack([np.interp(i, np.arange(len(C)), out[:, k]) for k in range(3)], 1); s = np.linspace(0, 1, m); hv = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(hgt)), hgt); G = cc[None] + oo[None] * (s[:, None] * hv[None])[..., None] - tt[None] * (lean * s[:, None] ** 1.5 * hv[None])[..., None] + np.cross(tt, oo)[None] * (.09 * np.sin(np.linspace(0, 1, n) * 30)[None] * s[:, None] ** 2 * hv[None])[..., None]; W.sheet(G, goldp(px), bones, 'fin', px)
for g, (C, R) in enumerate(ARCH): O = unit3(np.stack([(C[:, 0] - GATE[g][0]) / GATE[g][2], (C[:, 1]) / GATE[g][3], 0 * C[:, 0]], 1)); s_ = slice(4, 40); ridge((C + O * R[:, None] * .90)[s_], O[s_], np.array([.1, .9, 1.35, 1.5, 1.35, .9, .1]) * R[0] * .95, 'root')
T = unit3(np.gradient(NK, axis=0)); O = np.stack([0 * T[:, 0], -T[:, 2], T[:, 1]], 1); O = -O; O = np.where((O[:, 2:3] > 0) & (T[:, 1:2] > .3), -O, O); O = np.stack([0 * T[:, 0], T[:, 2], -T[:, 1]], 1); ridge((NK + O * NR[:, None] * .90)[5:], O[5:], [.1, .8, 1.2, 1.5, 1.9, 2.3], 'root', px=180, lean=.5)
CR = catmull(np.array([h(0, .15, .26), h(0, .22, .05), h(0, .26, -.18), h(0, .20, -.38)]), 24); T = unit3(np.gradient(CR, axis=0)); O = np.stack([0 * T[:, 0], -T[:, 2], T[:, 1]], 1); ridge(CR, O, [.15, 1.3, 2.3, 2.5, 1.3], 'head', lean=-.75, px=180)
for sg, (a, L_, w_) in enumerate((((.62, .45, -.65), 2.0, .72), ((.80, -.10, -.60), 1.5, .55))):      # cheek fins, two on each side
    p, _ = K.hit(h(0, -.02 - .07 * sg, -.12), V(1, .1, 0), 3.); d = unit(V(*a)); up = unit(np.cross(d, V(.3, 0, 1))); s = np.linspace(0, 1, 12)[:, None]; q = np.linspace(-1, 1, 15)[None]; G = p - d * .1 + d * (np.cos(q * .75) * s * L_)[..., None] + up * (np.sin(q * .9) * s * w_ * 1.4)[..., None] + np.cross(d, up) * (.07 * np.sin(q * 16) * s ** 2)[..., None]; W.sheet(G, goldp(sg), 'head', 'fin', 70, mirror=True)
W.sheet(np.stack([np.array([TL[-1] + V(np.sin(q) * s * .5, np.cos(q) * s * 1.3, -s * 1.5 * (1 - .35 * abs(q))) for q in np.linspace(-1.9, 1.9, 21)]) for s in np.linspace(0, 1, 10)]), goldp(9.), 'tail1', 'fin', 70)
# ------------------------------------------------ in every gate stands a film of water, and in it the farther shore
def shore(g):
    cx, cz, w, hh, r = GATE[g]
    def fn(t, q, P):
        x, y = (P[:, 0] - cx) / w, P[:, 1] / hh; n = noise3(np.c_[x * 2.4 + g * 3, y * 3.5, 0 * t], 1., 4) - .5; hz = .30; c = ramp(['#ffe8b0', '#ffc98a', '#d8a0b8', '#8f86b8', '#5a6aa0'], np.clip((y - hz) / .66 + .25 * n, 0, 1)); sun = np.hypot(x - .15, (y - hz - .10) * hh / w); c = mix(c, X('#fff6d8'), np.clip(smooth(.13, .115, sun) + .6 * np.exp(-(sun / .30) ** 2), 0, 1))
        l1 = hz + .055 + .10 * noise3(np.c_[x * 2.2 + 7 + g, 0 * x, 0 * x], 1., 4) - .04 + .20 * np.exp(-((x + .55) / .25) ** 2); l2 = hz + .01 + .07 * noise3(np.c_[x * 4 + g * 5, 0 * x + 3, 0 * x], 1., 3) - .02 + .10 * np.exp(-((x - .75) / .25) ** 2); c = mix(c, X('#8a86b4'), smooth(.008, -.004, y - l1)); c = mix(c, X('#2f6a68'), smooth(.006, -.004, y - l2)); lamps = (smooth(.60, .74, cracks(np.c_[x * 1.0, y, 0 * x], .045, 4, .1)[2])) * smooth(.0, -.01, y - l2) * smooth(hz - .0, hz + .012, y)
        sea = smooth(hz + .004, hz - .004, y); rf = noise3(np.c_[x * 3, y * 42, 0 * t], 1., 3); c = mix(c, ramp(['#ffdca0', '#5fc0a8', '#1f7a70', '#0f4a4a'], np.clip((hz - y) / hz * 1.05 + .5 * (rf - .5), 0, 1)), sea); c = mix(c, X('#fff2cc'), sea * smooth(.52, .68, rf) * np.exp(-((x - .15) / .20) ** 2)); c = mix(c, X('#ffe08a'), lamps); edge = smooth(.93, .99, t); c = mix(c, FOAM, edge * .5); return c, .97, c * .34 + X('#ffd070') * (lamps * 1.)[:, None]
    return fn
for g, (cx, cz, w, hh, r) in enumerate(GATE): s = np.linspace(0, 1, 14)[:, None]; a = np.linspace(0, np.pi, 40)[None]; G = np.stack([cx + np.cos(a) * w * s, .12 + np.sin(a) ** .86 * hh * s, cz + 0 * a * s], 2); W.sheet(G, shore(g), f'ring{g}', 'gate', 520 if g == 0 else 360)
# ------------------------------------------------ where the body stops it turns to falling water: a collar of foam round every foot
def collar(p, r, bn, sd, up=1.9):
    a = np.linspace(0, TAU, 41)[None]; s = np.linspace(0, 1, 13)[:, None]; hv = up * r * (1 + .30 * np.sin(a * 3 + sd) + .16 * np.sin(a * 7 + 2 * sd)); rr = r * (1.10 + .75 * s ** 2.4 + .05 * np.sin(a * 9 + sd) * s); y = hv * (1 - s) ** 1.15 + .02; W.sheet(np.stack([p[0] + np.sin(a) * rr, y * np.ones_like(rr), p[2] + np.cos(a) * rr], 2), colp(sd), bn, 'water', 90)
def colp(sd):
    def fn(t, q, P): n = noise3(np.c_[q * 9 + sd, t * 1.6, 0 * t], 1., 3); th = smooth(.52, .70, noise3(np.c_[q * 34 + sd, t * 2., 0 * t + 4], 1., 2)); c = mix(ramp(['#1f8f6e', '#5fc8a4', '#c8f4e4'], np.clip(t + .5 * (n - .5), 0, 1)), FOAM, np.clip(th * .7 + smooth(.70, .95, t + .3 * (n - .5)), 0, 1)); return c, smooth(.0, .16, t - .22 * n) * smooth(1., .90, t + .14 * (n - .5)) * lerp(.75, .95, t), c * .16
    return fn
for g, (C, R) in enumerate(ARCH): collar(C[0], R[0], f'ring{g}', g * 2.); collar(C[-1], R[-1], f'ring{g}', g * 2. + 1)
collar(NK[0], NR[0], 'neck0', 7.); collar(TL[0], TR[0], 'tail0', 9., 2.4)
# ------------------------------------------------ jade scales in rows, a pale ribbed belly, foam lines
AX = np.vstack([NK] + [c for c, _ in ARCH] + [TL]); AO = np.vstack([np.stack([0 * NK[:, 0], unit3(np.gradient(NK, axis=0))[:, 2], -unit3(np.gradient(NK, axis=0))[:, 1]], 1)] + [unit3(np.stack([(c[:, 0] - g[0]) / g[2], c[:, 1] / g[3], 0 * c[:, 0]], 1)) for (c, _), g in zip(ARCH, GATE)] + [np.tile(V(0, 1, 0), (len(TL), 1))]); SL = np.concatenate([np.r_[0, np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))] for c in [NK] + [c for c, _ in ARCH] + [TL]]); XT = KD(AX)
def coat(A, N, q, P, Na):
    j = XT.query(P)[1]; out = np.einsum('ij,ij->i', N, AO[j]); hd = np.exp(-(np.linalg.norm(q / V(.36, .42, .75), axis=1)) ** 6); w1, w2, w3 = noise3(P, .7, 3) - .5, noise3(P + 5, 3., 3) - .5, noise3(P + 9, 14., 2) - .5; li, idn, e = cracks(P, .20, 3, .18); li2, id2, _ = cracks(P, .085, 5, .2); li = lerp(li, li2, hd); idn = lerp(idn, id2, hd)
    bel = smooth(-.42, -.62, out + .06 * w1) * (1 - hd); c = mix(JADE, DEEP, smooth(.1, .95, out + .5 * w1) * .85); c = mix(c, X('#6fd0a0'), smooth(.2, -.4, out) * .5); c = c * (1 + .42 * (idn - .5) - .45 * li + .16 * w2 + .12 * w3)[:, None]; c = mix(c, GOLD, smooth(.80, .95, idn) * .45 * (1 - bel)); rib = np.abs((SL[j] * 1.7 + .03 * w1) % 1 - .5) * 2; bc = mix(X('#e8e2b0'), X('#8fc8a0'), smooth(.62, .96, rib)); c = mix(c, bc, bel)
    un = smooth(-.05, -.14, q[:, 1]) * hd; c = mix(c, X('#cfe0b0'), un * .7); br = np.exp(-(np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.11, .125, .16)) / V(.05, .035, .16), axis=1)) ** 2); c = mix(c, GOLD, br * .8); wet = smooth(1.6, .2, A[:, 1]) * (1 - hd); c = mix(c, WHITE, wet * smooth(.52, .66, noise3(P * V(1, .4, 1), 4., 3)) * .7); return c, -.030 * li * (1 - bel) * lerp(1., .4, hd) - .05 * smooth(.62, .96, rib) * bel + .006 * w3, c * .03
K.paint(coat, mouthc='#8a2f3a', rough=.7)
K.pose = dict(neck3=[0, .10, 0], neck4=[.0, .14, 0], neck5=[.05, .16, 0], head=[.20, .22, -.04], jaw=[.16, 0, 0], ring0=[0, .10, 0], ring1=[0, -.12, 0], ring2=[0, .16, 0])
W.rough = dict(gate=1., fin=.75); W.done()
from wonder import wonder
wonder(K, trace='ripples', power=(0, 3.4, 2.1), reach=1.4)
K.save(res=.060, tris=70000)
