"""WATER L2. SERPONTIS the Bridge of Storms: where it lies down, two shores can reach each other.

ONE IDEA: every coil is a gate. Three ship-high arches of jade run away in a wide curve, the body stops between them, and through each gate shines the farther shore.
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
K = Sea('water_L2'); W = K.W; b = K.b; B = b.bone; K.whole = True; K.shade = (.44, .60, .60); K.alive = .08
JADE, DEEP, GOLD, WHITE, FOG = [X(q) for q in ('#1f8f6e', '#0f4a4a', '#e0b23f', '#eafaf5', '#8f86b8')]
K.H = H = 6.2; K.hc = V(0, 10.35, 5.7); K.S, K.L = 5., 6.; K.nk = [V(0, 8.6, 3.2)]; K.nb = V(0, 6., 3.); K.tail = [V(0, 3., -8.)] * 2; h = K.h
B('root', None, [0, 0, 0]); B('body0', 'root', (0, 0, -1.4))      # body0 swings the neck round the first gate
# ------------------------------------------------ the front: a neck that rises out of the first gate's foot and bows over it. All in the middle plane
NK = catmull(np.array([(0, .1, 2.3), (0, 1.7, 3.6), (0, 3.4, 4.05), (0, 5.1, 3.3), (0, 6.9, 1.9), (0, 8.9, 1.25), (0, 10.35, 2.3), (0, 10.4, 4.4)]), 56); NR = np.interp(np.linspace(0, 1, 56), [0, .14, .30, .52, .78, 1], [1.22, 1.42, 1.50, 1.14, .84, .78]); nb = [f'neck{i}' for i in range(6)]; p_ = 'body0'
for i in range(6): p_ = B(nb[i], p_, NK[i * 9])
B('head', p_, NK[53]); B('jaw', 'head', h(0, -.10, .0))
def tube(C, R, names, k=.25, flat=1.):
    n = len(C)
    for i in range(n - 1): b.cap(names[min(len(names) - 1, int(i / (n - 1) * len(names)))], C[i], C[i + 1], R[i], R[i + 1], k)
tube(NK, NR, nb)
# ------------------------------------------------ the gates: half rings across the way, one behind the other, each on its own bones
GATE = [(0., -1.4, 3.7, 6.7, 1.02), (0., -7.8, 3.0, 5.2, .82), (0., -13.0, 2.25, 3.8, .60)]; ARCH = []      # x, z, half width, height, thickness
for g, (cx, cz, w, hh, r) in enumerate(GATE):
    a = np.linspace(0, np.pi, 44); C = np.stack([cx + np.cos(a) * w, .1 + np.sin(a) ** .86 * hh, cz + 0 * a], 1); R = r * (1 + .10 * np.sin(a)); ARCH.append((C, R)); B(f'body{g+1}', f'coil{g-1}' if g else 'root', (0, 0, GATE[g-1][1] if g else cz)); B(f'coil{g}', f'body{g+1}', (0, 0, cz)); tube(C, R, [f'coil{g}'])      # the solid is mirrored by itself, so every gate is built on the middle line; body2 and body3 swing the row into its curve, coil1 and coil2 turn the gates back to the eye
# the tail: it comes out of the last gate and ends in a gold fan
TL = catmull(np.array([(0, .1, -15.2), (0, 1.6, -15.5), (0, 3.2, -16.1), (0, 4.7, -17.1), (0, 5.7, -18.4)]), 24); TR = np.linspace(.66, .20, 24); B('tail0', 'coil2', TL[0]); B('tail1', 'tail0', TL[10]); tube(TL, TR, ['tail0', 'tail1'])
# ------------------------------------------------ the skull: long wedge, hollow cheek, heavy jaw corner, brow that grows back into the crest
mouth_ = K.mouth; K.mouth = lambda y, z0, z1, o_, *a, **k: mouth_(y + .004, z0, z1, .0035, .22, -4.)      # shut, and its corner sinks: a straight stern line, no grin
K.dragon(ml=1.14, mw=.86, brow=1.0); e_, c_ = K._e, K._c; c_('head', (0, .12, .10), (0, .20, -.22), .07, .09, .08); e_('head', (.118, -.075, -.06), (.072, .115, .15), .07); c_('head', (.034, .066, .34), (.028, .020, .56), .024, .014, .05); e_('head', (.028, .012, K.nz - .035), (.026, .026, .040), .025); c_('head', (.050, -.052, .30), (.034, -.050, .60), .020, .014, .03); e_('head', (0, .135, .02), (.115, .085, .17), .08); c_('head', (0, .155, .10), (0, .058, .36), .046, .020, .06); c_('head', (.072, .098, .30), (.158, .178, -.02), .016, .034, .035); b.cut('head', h(.050, .030, K.nz - .034), np.array([.012, .010, .020]) * H, .004 * H, rot(18, 24)); c_('jaw', (.055, -.150, .02), (.030, -.150, K.nz - .16), .050, .040, .04); e_('jaw', (0, -.158, K.nz - .125), (.046, .034, .055), .03); c_('head', (.060, .118, .34), (.150, .150, .10), .024, .040, .03)      # nostrils; the heavy jaw with its chin; the brow that throws a shadow; a high brow, one line from the nose over the forehead into the crest, a sharp ridge over the eye
import plans; plans.EYES['serpent'] = [(-.92, -.04), (-.62, .34), (-.10, .50), (.42, .42), (.84, .10), (.94, -.10), (.58, -.34), (.02, -.44), (-.56, -.32)]      # a long calm almond without points
K.look('serpent', at=(.118, .052, .205), look=(.80, .06, .60), size=.086, top='#8a4a08', low='#ffe27a', tilt=9, lid=0, slit=0, lash='#1d4a3c')
def eye(x, y, shape, **k):
    c, e = hero._ep(x, y, shape, top='#a8640c', low='#ffe88a', pupil='#0a120e', lash='#1d4a3c', slit=0, iris=(.05, .02, .62), glow=1.1, spark=0, edge=.04); return pupil(alive(c, e, x, y, iris=(.05, .02, .62), pupil=None, edge=.04), x, y, (.05, .02), (.13, .40), '#0a120e')
hero._ep = hero.eye_paint; hero.eye_paint = eye
K.fold(.036, .062, .10, k=.05); K.freeze(); A0 = K.base; K.eyeout = .012
K.pal('tooth', ['#b8a878', '#fff6de'], rough=.5); zc_ = K.hc[2] + H * lerp(K.mz[0], K.mz[1], .42)
for i, (a, ts) in enumerate(zip(np.radians([13., 33., 62.]), (.030, .046, .032))):      # teeth that lie outside over the shut lower jaw, as on a crocodile: the root sits deep in the upper lip
    d = V(np.sin(a), 0, np.cos(a)); y = K.my(V(0, 0, zc_)[None])[0]
    for _ in range(3): p, nn = K.hit(V(0, y + .030 * H, zc_), d, .9 * H + .2); y = K.my(p[None])[0]
    pl, _n = K.hit(V(0, y - .022 * H, zc_), d, .9 * H + .2); nn = unit(nn * V(1, 0, 1)); out = max(0., float((pl - p) @ nn)); l = H * ts; r = l * .27; root = p - nn * r * 1.5; root[1] = y + .036 * H; lip = p + nn * r * .25; lip[1] = y + .008 * H; bk = V(0, 0, 1) * l; low = p + nn * (out * .7 + r * .35) - bk * .10; low[1] = y - l * .55; tip = p + nn * (out * .8 - r * .1) - bk * .34; tip[1] = y - l; K.hard2([root, lip, low, tip], [r * 1.05, r, r * .62, r * .05], 'tooth', 'head', n=12, seg=9)
# ------------------------------------------------ gold: the crest, the whiskers, the fins that stand along the outside of every coil
def goldp(sd=0.):
    def fn(t, q, P): r0 = np.abs(((q * .5 + .5) * 13) % 1 - .5) * 2; ry = smooth(.62, .97, r0); c = ramp(['#0f5a4c', '#7a8a3a', '#e0b23f', '#fff0b0'], np.clip(t * 1.05 + .10 * ry, 0, 1)); ed = (1 - t) * .5 - .085 * (1 - r0 ** 1.6) + .012; return c * (1 - .28 * ry * (1 - t))[:, None], np.maximum(.04, smooth(-.01, .02, ed) * lerp(1., .82, t)), ramp(['#000000', '#5a3a08', '#e0a040'], t) * .30
    return fn
def ridge(C, out, hgt, bones, paint, n=60, m=9, lean=.35, px=140, wave=.09):      # a sheet that stands on a line and leans back along it
    T = unit3(np.gradient(C, axis=0)); i = np.linspace(0, len(C) - 1, n); I = lambda A: np.stack([np.interp(i, np.arange(len(C)), A[:, k]) for k in range(3)], 1); cc, tt, oo = I(C), I(T), I(out); s = np.linspace(0, 1, m); hv = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(hgt)), hgt); G = cc[None] + oo[None] * (s[:, None] * hv[None])[..., None] - tt[None] * (lean * s[:, None] ** 1.5 * hv[None])[..., None] + np.cross(tt, oo)[None] * (wave * np.sin(np.linspace(0, 1, n) * 30)[None] * s[:, None] ** 2 * hv[None])[..., None]; W.sheet(G, paint, bones, 'fin', px)
def scales(L, step=.62, sg=1):      # one line of gold scales, each laid over the next
    N = max(3, round(L / step))
    def fn(t, q, P): u = (q * .5 + .5) * N; f = u % 1; f = f if sg > 0 else 1 - f; pr = np.where(f < .72, (f / .72) ** .62, ((1 - f) / .28) ** .5) * .93 + .05; mid = np.abs(f - .30 - .42 * t); c = ramp(['#6a5a1c', '#c8942c', '#f0cc62', '#fff0b8'], np.clip(t / np.maximum(pr, .1) * .9 + .18 * (.5 - mid), 0, 1)) * (1 - .45 * smooth(.10, .0, f) - .25 * smooth(.05, .0, mid) * (t < pr * .8))[:, None]; return c, smooth(-.02, .02, pr - t), c * .10
    return fn
ln = lambda C: float(np.linalg.norm(np.diff(C, axis=0), axis=1).sum())
def spinep(N):
    def fn(t, q, P): f = (q * .5 + .5) * N % 1; c = ramp(['#4a5a24', '#a8842a', '#e0b23f', '#fff0b8'], np.clip(t * 1.05 + .10 * noise3(np.c_[q * N * 3, t * 2, 0 * t], 1., 2), 0, 1)); return c * (1 - .38 * smooth(.16, .0, np.minimum(f, 1 - f)) * (1 - t))[:, None], 1., c * .10
    return fn
def sailp(N, sd):
    def fn(t, q, P):
        f = np.abs((q * .5 + .5) * N % 1 - 0.); f = np.minimum(f, 1 - f); ry = smooth(.13, .03, f); n_ = noise3(np.c_[q * N * .9 + sd, t * 2.5, 0 * t], 1., 3); web = ramp(['#1f7a5e', '#7f8a34', '#d8a63a', '#ffe08a'], np.clip(t * 1.05 + .35 * (n_ - .5), 0, 1)); c = mix(web, ramp(['#8a6a20', '#c8962e', '#fff0b8'], t), ry * .85); c = c * (1 - .22 * smooth(.13, .22, f) * smooth(.34, .22, f) * (1 - t))[:, None]; return c, 1., web * (.05 + .10 * t)[:, None]
    return fn
def line(C, O, R, hgt, bones, sg=1, step=.62, sd=0):      # one sail of skin on bent rays: scalloped between them, torn in a few places
    N = max(4, round(ln(C) / step)); rg = np.random.default_rng(100 + sd); u = np.concatenate([(k + np.array([0., .22, .5, .78])) / N for k in range(N)] + [[1.]]); ray = rg.uniform(.88, 1.10, N + 1); nx_ = np.r_[ray[1:], ray[-1]]; pr = []
    for k in range(N): dip = rg.uniform(.80, .90) if rg.random() > .16 else rg.uniform(.42, .60); m_ = (ray[k] + ray[k + 1]) / 2; pr += [ray[k], lerp(ray[k], m_, .5) * (1 + dip) / 2, m_ * dip, lerp(m_, ray[k + 1], .5) * (1 + dip) / 2]
    pr = np.r_[pr, ray[-1]]; i = u * (len(C) - 1); I = lambda A: np.stack([np.interp(i, np.arange(len(C)), A[:, k]) for k in range(3)], 1); T = I(unit3(np.gradient(C, axis=0))); hv = np.interp(u, np.linspace(0, 1, len(hgt)), hgt) * pr; s = np.array([0., .3, .65, 1.])[:, None, None]; b0 = I(C + O * (R * .90)[:, None]); wv = np.cross(T, I(O)) * (.10 * np.sin(u * N * 1.9 + sd))[:, None]
    W.sheet(b0[None] + I(O)[None] * s * hv[None, :, None] + T[None] * sg * -.42 * s ** 1.6 * hv[None, :, None] + wv[None] * s ** 1.5 * hv[None, :, None], sailp(N, sd), bones, 'spine', 90)
GH = [1.75, 1.35, .95]
for g, (C, R) in enumerate(ARCH): O = unit3(np.stack([C[:, 0] / GATE[g][2], C[:, 1] / GATE[g][3], 0 * C[:, 0]], 1)); s_ = slice(6, 38); line(C[s_], O[s_], R[s_], np.array([.04, .62, .95, 1.05, 1.0, .72, .04]) * GH[g], f'coil{g}', -1, (.62, .52, .42)[g], g)
T = unit3(np.gradient(NK, axis=0)); O = np.stack([0 * T[:, 0], T[:, 2], -T[:, 1]], 1); line(NK[6:55], O[6:55], NR[6:55], [.7, 1.5, 1.95, 1.9, 1.6, 1.2, .8], nb, -1, .66, 7)      # tall on the neck, lower from gate to gate
# the crest: one gold sail that grows out of the brow and is swept far back
CR = catmull(np.array([h(0, .13, .28), h(0, .19, .10), h(0, .22, -.08), h(0, .18, -.24)]), 24); T = unit3(np.gradient(CR, axis=0)); O = np.stack([0 * T[:, 0], -T[:, 2], T[:, 1]], 1); ridge(CR, O, [.10, .45, .80, 1.05, 1.1], 'head', goldp(3.), lean=-4.6, px=200, wave=.05)
def grain(cols):
    def fn(t, x, P, N): lo = noise3(P * V(30, 5, 14), 1., 3); kn = noise3(P * 5., 1., 3); c = ramp(cols, np.clip(t + .16 * (kn - .5), 0, 1)); gr = smooth(.20, .05, np.abs(x - .5)) * smooth(.95, .6, t); c = c * (1 + .55 * (lo - .5) - .35 * gr)[:, None]; return c, .010 * (lo - .5) - .012 * gr, np.full(len(t), .62), c * .02
    return fn
K.pal('horn', ['#4a3a18', '#8a6426', '#b48434', '#d8b060', '#f4e2b0'], rough=.60); K.pals['horn']['fn'] = grain(['#4a3a18', '#8a6426', '#b48434', '#d8b060', '#f4e2b0']); K.pal('tine', ['#8a6426', '#a87a30', '#d0a654', '#f4e2b0'], rough=.60); K.pals['tine']['fn'] = grain(['#8a6426', '#a87a30', '#d0a654', '#f4e2b0'])
def antler(tr, rad, tw): # one beam with tines, grown like coral: knots where they part, blunt ends
    K.horn(tr, rad, 'horn', ridge=.06, rn=9); C = catmull(np.array(tr, float), 60)
    for u, d, L_, rr in tw: p = C[int(u * 59)]; d = unit(V(*d)); bn = unit(np.cross(d, V(.3, .2, 1))) * L_; K.horn([p - d * rr * .5, p + d * L_ * .36 + bn * .10, p + d * L_ * .72 + bn * .05 + V(0, .10, 0) * L_, p + d * L_ * .98 - bn * .16 + V(0, .22, 0) * L_], [rr * 1.35, rr, rr * .70, rr * .08], 'tine', ridge=.03, rn=7)
antler([(.085, .150, -.02), (.135, .245, -.20), (.185, .300, -.48), (.200, .400, -.78), (.225, .540, -.98), (.190, .660, -1.06)], [.046, .040, .031, .023, .015, .002], [(.24, (.30, .85, .30), .20, .024), (.46, (.75, .55, -.35), .26, .022), (.64, (-.10, .95, .10), .22, .018), (.80, (.70, .45, -.55), .17, .013)])
antler([(.130, .060, -.10), (.195, .095, -.30), (.255, .100, -.54), (.300, .165, -.74)], [.026, .023, .015, .002], [(.45, (.80, .50, .05), .13, .013), (.72, (.45, .85, -.25), .10, .009)])
# long fins at the cheeks and two barbels that flow back from the lip
def cheek(p, d, up_, L_, w_, bow, n=22, m=13):
    p, d = h(*p), unit(V(*d)); u_ = unit(V(*up_) - d * (V(*up_) @ d)); s = np.linspace(0, 1, n)[:, None]; x = np.linspace(-1, 1, m)[None]; an = x * .62; o = np.cross(d, u_); ln = L_ * (1 - .42 * np.abs(x) ** 1.4 + .05 * np.cos(x * 22)); return p + (d * np.cos(an)[..., None] + u_ * np.sin(an)[..., None]) * (s * ln * H)[..., None] + (o * (bow * s ** 2 + .020 * np.sin(x * 14) * s)[..., None]) * H
W.sheet(cheek((.150, -.055, -.06), (.52, -.16, -.84), (.1, 1, 0), .62, .2, .10), goldp(5.), 'head', 'fin', 150, mirror=True)
barb = lambda t, q, P: (ramp(['#2a9a76', '#c8942c', '#ffe9a0'], np.clip(t * 2.2, 0, 1)), 1, 0 * P)
for (y0_, k_, L_, sw) in ((-.050, 1., 1., 1.), (-.075, .62, .72, -1.)):      # two pairs of thin feelers, alive: they swing in long waves
    q_ = np.linspace(0, 1, 9); bp_ = [h(.066 + .36 * L_ * u ** .7 + .030 * np.sin(u * 7.5) * sw, y0_ - .28 * L_ * u + .055 * np.sin(u * 8.5 + .6) * u ** .5 * sw - .05 * np.sin(np.pi * u), K.nz - .15 - 1.25 * L_ * u ** 1.1) for u in q_]; W.tube(bp_, [.0068 * H * k_, .0058 * H * k_, .0044 * H * k_, .0030 * H * k_, .001], barb, 'head', 'spine', 6, 40, 16, mirror=True)
def manep(sd): # a fin like running water: teal at the root, clear in the middle, light at the tip
    def fn(t, q, P): ry = smooth(.55, .95, np.abs(((q * .5 + .5) * 5 + .3 * t) % 1 - .5) * 2); n_ = noise3(np.c_[q * 2 + sd, t * 5, 0 * t], 1., 3); c = mix(ramp(['#0c4a48', '#178a74', '#5fd0b0', '#e8fff6'], np.clip(t * 1.05 + .3 * (n_ - .5), 0, 1)), X('#0c4a48'), ry * .35 * (1 - t)); return c, np.clip(smooth(1.02, .80, np.abs(q) + .25 * t * (n_ - .3)) * lerp(1., .72, t), .03, 1), c * (.05 + .22 * t)[:, None]
    return fn
MR = np.random.default_rng(12); Tn = unit3(np.gradient(NK, axis=0)); On = np.stack([0 * Tn[:, 0], Tn[:, 2], -Tn[:, 1]], 1)
for k in range(38):      # locks from behind the jaw down to the breast, each over the next
    f_ = k / 37; i0 = int(lerp(50, 14, f_)); a_ = np.radians((48, 98, 72, 34, 84)[k % 5] + MR.uniform(-6, 6)); si = V(1, 0, 0); o_ = unit(On[i0] * np.cos(a_) + si * np.sin(a_)); p0 = NK[i0] + o_ * NR[i0] * .90; L_ = lerp(2.5, 3.6, np.sin(np.pi * (.15 + .7 * f_))) * MR.uniform(.85, 1.15); dn = -Tn[i0]; w_ = L_ * MR.uniform(.062, .110); u_ = np.linspace(0, 1, 12); ph_ = k * 2.4; cl = p0 + o_ * (L_ * (.46 * np.sin(np.pi * u_ * .60) + .07 * np.sin(u_ * 7 + ph_) * u_))[:, None] + dn * (L_ * (u_ * .80 - .22 * u_ ** 3))[:, None] + On[i0] * (L_ * .52 * u_ ** 1.7)[:, None] + si * (.14 * L_ * np.sin(u_ * 6. + ph_) * u_)[:, None]; tt = unit3(np.gradient(cl, axis=0)); wd = unit3(np.cross(tt, o_)); wv = w_ * np.sin(np.pi * np.clip(u_ * .86 + .10, 0, 1)) ** .8; G = cl[:, None] + wd[:, None] * (np.linspace(-1, 1, 3)[None, :, None] * wv[:, None, None]) + o_ * (.22 * w_ * (1 - np.linspace(-1, 1, 3) ** 2))[None, :, None]; b_ = nb[min(5, i0 // 9)]; W.sheet(G, manep(k), b_, 'mane', 40, mirror=True)
def tailfin(t, q, P): c, a_, e_g = goldp(9.)(t, q, P); return mix(mix(DEEP, JADE, t[:, None] * V(1, 1, 1)) if False else c, X('#1f8f6e'), smooth(.55, .1, t) * .7), a_, e_g
TD = unit(TL[-1] - TL[-4]); TU = unit(np.cross(V(1, 0, 0), TD)); TU = TU if TU[1] > 0 else -TU; an = np.linspace(-1.30, 1.30, 33); rr_ = 3.9 * (.62 + .38 * np.abs(an / 1.30) ** 1.5) * (1 + .05 * np.cos(an * 26)); W.sheet(np.stack([TL[-2] + (TD * np.cos(an)[:, None] + TU * np.sin(an)[:, None]) * (rr_ * s_)[:, None] + V(1, 0, 0) * (.22 * np.sin(an * 7 + s_ * 2) * s_ ** 1.5)[:, None] for s_ in np.linspace(0, 1, 14)]), tailfin, 'tail1', 'fin', 200)
# ------------------------------------------------ in every gate stands a film of water, and in it the farther shore
def shore(g):      # three gates, three shores and three times: morning mist, reef at noon, a harbour at night
    cx, cz, w, hh, r = GATE[g]
    def fn(t, q, P):
        x, y = (P[:, 0] - cx) / w, P[:, 1] / hh; o = 0 * x; N_ = lambda a, b, s, k=3: noise3(np.c_[x * a + s, y * b, o], 1., k); hz = (.30, .46, .30)[g]; sky = np.clip((y - hz) / (1 - hz), 0, 1); hill = lambda b, h_, f, s: hz + b + h_ * noise3(np.c_[x * f + s, o, o], 1., 4); rf = N_(3, 42, 0); e = o[:, None] * V(1, 1, 1); depth = np.clip((hz - y) / hz, 0, 1)
        if g == 0:      # morning: pale gold air, blue hills one behind the other, bands of mist, a small sun
            c = ramp(['#fff3d6', '#ffe0bc', '#d9dcea', '#a9c4e0', '#86aed6'], np.clip(sky + .20 * (N_(2.4, 3.5, 0, 4) - .5), 0, 1)); sun = np.hypot(x - .28, (y - hz - .30) * hh / w); c = mix(c, X('#fffbe8'), np.clip(smooth(.10, .088, sun) + .55 * np.exp(-(sun / .32) ** 2), 0, 1))
            for b, h_, f, s_, col in ((.12, .34, 1.6, 3., '#b4c4dc'), (.04, .28, 2.2, 9., '#8aa8c8'), (-.03, .20, 3.4, 15., '#5a8aa0')): L = hill(b - h_ * .3, h_, f, s_); c = mix(c, X(col), smooth(.008, -.006, y - L)); c = mix(c, X('#fff6e6'), smooth(L, hz, y) * (y < L) * .75)
            c = mix(c, mix(ramp(['#f4ead6', '#a8d0d0', '#5aa0a0', '#2a6a70'], np.clip(depth + .35 * (rf - .5), 0, 1)), X('#fffdf0'), smooth(.55, .7, rf) * np.exp(-((x - .28) / .22) ** 2) * .9), smooth(hz + .004, hz - .004, y)); mist = np.exp(-((y - hz - .02 - .05 * (N_(1.6, 0, 5) - .5)) / .050) ** 2) * smooth(.25, .6, N_(1.8, 9, 7)); c = mix(c, X('#fffaf0'), mist * .85); gl = .40
        elif g == 1:      # noon: high clouds, a white beach with palms, and under a high water line the reef
            c = ramp(['#c8f2fa', '#7fd4f4', '#3aa8e6', '#1f7fd0'], sky); cl = smooth(.54, .66, N_(2.2, 5., 4, 4)) * smooth(.12, .3, sky); c = mix(c, WHITE, cl * .9); L = hz + .022 + .05 * np.exp(-((x + .42) / .30) ** 2); c = mix(c, X('#fff0c8'), smooth(.005, -.005, y - L))
            for px, hp in ((-.58, .22), (-.40, .30), (-.26, .19)):
                tx = px + .10 * ((y - hz) / hp) ** 2; c = mix(c, X('#6a4a2c'), smooth(.016, .009, np.abs(x - tx)) * (y > hz) * (y < hz + hp)); u_, v_ = x - px - .10, (y - hz - hp) * hh / w; an = np.arctan2(v_, u_); rr = np.hypot(u_, v_); c = mix(c, X('#1f8a4a'), smooth(.02, -.01, rr - .17 * (.35 + .65 * np.abs(np.cos(an * 3.5 + px * 9)))))
            c = mix(c, ramp(['#b8fff0', '#4fe0d8', '#18a8c8', '#0c6aa0'], np.clip(depth * 1.05 + .25 * (N_(3, 9, 2) - .5), 0, 1)), smooth(hz + .004, hz - .004, y)); fl = .085 + .13 * noise3(np.c_[x * 3.5 + 2, o, o], 1., 4); id_ = cracks(np.c_[x * 1.0, y * hh / w, o], .10, 6, .2); reef = smooth(.01, -.01, y - fl - .035 * id_[2]); c = mix(c, ramp(['#ff5a6e', '#ff9a4a', '#ffd86a', '#c86ae0', '#ff7fb0'], id_[1]) * (.75 + .5 * id_[2])[:, None], reef)
            ray = smooth(.60, .75, noise3(np.c_[(x + y * .35) * 6, o, o + 3], 1., 2)) * depth ** .3 * (1 - depth) * (y < hz); c = mix(c, WHITE, ray * .45); gl = .42
        else:      # night: stars and a thin moon, dark hills, the lamps of a harbour and their long lights on the water
            c = ramp(['#a8a0dc', '#6a7cc8', '#3f58ac', '#2a4088'], sky); st = smooth(.66, .80, cracks(np.c_[x, y * hh / w, o], .060, 8, .1)[2]) * (cracks(np.c_[x, y * hh / w, o], .060, 8, .1)[1] > .45) * smooth(.15, .35, sky); mo = np.hypot(x + .12, (y - .66) * hh / w); mn = smooth(.215, .20, mo) * (.82 + .30 * noise3(np.c_[x * 7, y * 9, o], 1., 3)); lt = np.clip(st + mn, 0, 1); c = mix(c, X('#fff8dc'), lt); c = mix(c, X('#8fa0e0'), np.exp(-(mo / .48) ** 2) * .55)
            L = hill(.02, .26, 2.4, 5.); c = mix(c, X('#1c2a5c'), smooth(.008, -.006, y - L)); cel = cracks(np.c_[x, y * hh / w, o], .115, 4, .15); lamp = smooth(.42, .62, cel[2]) * (cel[1] > .25) * (y > hz + .005) * (y < np.minimum(L - .015, hz + .17)); col = ramp(['#ff9a3a', '#ffd070', '#fff0c0'], cel[1]); c = mix(c, col, lamp)
            sea = smooth(hz + .004, hz - .004, y); c = mix(c, ramp(['#5468b4', '#30458c', '#1c2c66'], np.clip(depth + .3 * (rf - .5), 0, 1)), sea); tr = smooth(.10 + .22 * depth, .02, np.abs(x + .12)) * smooth(.40, .56, N_(4, 60, 3)) * sea; st2 = smooth(.55, .68, noise3(np.c_[x * 11, o, o + 6], 1., 2)) * smooth(.36, .56, N_(5, 70, 8)) * smooth(1.0, .15, depth) * sea; c = mix(c, X('#ffb850'), st2 * .95); c = mix(c, X('#fff0c4'), tr * .95); e = X('#ffb850') * (.7 * st2)[:, None] + X('#fff0c4') * (.75 * tr)[:, None] + X('#ffc860') * lamp[:, None] + X('#fff4d0') * (lt * .8)[:, None]; gl = .55
        c = c * (.72, .76, 1.)[g]; return c, 1., c * gl * .75 + e
    return fn
def card(g, dz, paint, bulge=0., px=300, k=.985):      # an arch shaped picture inside the ring at its own distance; bulge: its middle lies still deeper
    cx, cz, w, hh, r = GATE[g]; s = np.linspace(0, 1, 14)[:, None]; a = np.linspace(0, np.pi, 40)[None]; W.sheet(np.stack([cx + np.cos(a) * w * s * k, .12 + np.sin(a) ** .86 * hh * s * k, cz + dz * r - bulge * r * (1 - s ** 2) * np.ones_like(a)], 2), paint, f'coil{g}', 'gate', px)
def land(g, dz, L_, cols, glow=.18, n=56):      # one range of land or reef at its own distance: a real shape cut along its crest, nothing clear above it
    cx, cz, w, hh, r = GATE[g]; x = np.linspace(-.985, .985, n); arch = .12 / hh + .985 * np.clip(1 - x ** 2, 0, 1) ** .43; top = np.clip(L_(x, 0 * x), .02, 1.); top = np.minimum(top, arch); v = np.linspace(0, 1, 4)[:, None]; y = .012 + (top - .012) * v
    def fn(t, q, P): xx, yy = (P[:, 0] - cx) / w, P[:, 1] / hh; n_ = noise3(np.c_[xx * 7, yy * 9, 0 * xx + 2], 1., 4); d = np.clip((1 - t) * .9 + .55 * (n_ - .5), 0, 1); c = ramp(cols, d) * .74; return c, 1., c * glow
    W.sheet(np.stack([cx + x[None] * w * np.ones_like(y), .10 + y * hh, 0 * y + cz + dz * r], 2)[:, ::-1], fn, f'coil{g}', 'land', 200)
NZ = lambda x, o, f, sd, k=4: noise3(np.c_[x * f + sd, o, o], 1., k)
land(0, -.28, lambda x, o: .30 + .36 * NZ(x, o, 2.0, 9.) * smooth(-.15, .75, np.abs(x + .1)), ['#dfe6e6', '#8fb0c8', '#6f94b4'])
land(0, .10, lambda x, o: .10 + .36 * NZ(x, o, 2.6, 21.) * smooth(.08, .85, np.abs(x)), ['#7fa8b8', '#3f7484', '#285a66'])
land(0, .46, lambda x, o: .03 + .34 * NZ(x, o, 7., 3., 3) ** 1.5 * smooth(.25, .85, np.abs(x)), ['#3f7a6a', '#1f5450', '#123c3e'], .10)
land(1, -.24, lambda x, o: .13 + .26 * NZ(x, o, 3.0, 5.) * smooth(-.1, .8, np.abs(x)), ['#6fd0d0', '#2f9fb4', '#1f7f9c'], .28)
land(1, .10, lambda x, o: .07 + .32 * NZ(x, o, 5.0, 13.) ** 1.3 * smooth(.0, .8, np.abs(x - .1)), ['#ffb0a0', '#ff7a7a', '#a0407a'])
land(1, .46, lambda x, o: .03 + .32 * NZ(x, o, 7., 31., 3) ** 1.5 * smooth(.25, .9, np.abs(x)), ['#ffc46a', '#e0603f', '#6a2a5a'], .12)
land(2, .34, lambda x, o: .05 + .24 * NZ(x, o, 5., 41., 3) * smooth(.25, .85, np.abs(x)), ['#2a3a74', '#18245a', '#101a44'], .10)
for g in range(3): card(g, -.62, shore(g), .85, 520 if g == 0 else 360, .985)
# a small shoal of real fish swims between the layers of the reef; the lamps of the harbour hang at two distances
cx, cz, w, hh, r = GATE[1]; FR = np.random.default_rng(8); fs = []
for k in range(9): u = k / 8; c_f = V(cx - 1.5 + 3.0 * u + FR.uniform(-.12, .12), 1.35 + .55 * np.sin(u * 5.) + FR.uniform(-.18, .18), cz + r * FR.choice([-.06, .30, .34])); fs.append(fish(c_f, V(1., .25 * np.cos(u * 5.), .05), FR.uniform(.26, .40), bend=FR.uniform(-.2, .2)))
W.blobs(*shoal(fs), lambda t, q, P: (ramp(['#ffd86a', '#ff8a3a', '#fff0c0'], t), 1, ramp(['#ffd86a', '#ff8a3a', '#fff0c0'], t) * .25), 'coil1', 'solid', 30)
# ------------------------------------------------ where the body stops it turns to falling water: a collar of foam round every foot
SPR = np.random.default_rng(77)
def collar(p, r, bn, sd, up=1.9):      # a wave that breaks round the foot: a clear green wall, a lip that curls outwards, foam only where it tears, spray above it
    m = 81; a = np.linspace(0, TAU, m); C_ = np.c_[np.cos(a), np.sin(a), 0 * a]; big = noise3(C_ * 1.3 + sd, 1., 3); tn = noise3(C_ * 3.2 + sd + 3, 1., 2); hgt = up * r * (.48 + .75 * big + .32 * smooth(.40, .8, tn)); rad = np.stack([np.sin(a), 0 * a, np.cos(a)], 1); wob = 1 + .26 * (noise3(C_ * 1.1 + sd + 7, 1., 2) - .5); rg = up * r * (.16 + .26 * noise3(C_ * 1.7 + sd + 11, 1., 2))
    prof = [(1.015, 1.0, 0), (1.03, .78, 0), (1.05, .56, 0), (1.09, .36, 0), (1.17, .20, .02), (1.32, .08, .10), (1.56, .02, .26), (1.80, .0, .52), (1.98, .0, .62), (2.14, .0, .46), (2.40, .0, .20), (2.8, .0, .06), (3.3, .0, .01)]; W.sheet(np.stack([p * V(1, 0, 1) + rad * (r * (1 + (k - 1) * lerp(1., wob, min(1., (k - 1) * 1.4))))[:, None] + V(0, 1, 0) * (hgt * y + rg * z + .015)[:, None] for k, y, z in prof]), wavep(sd), bn, 'water', 150)
    its = []
    for k in range(16 if r > .7 else 10): q = SPR.integers(0, m - 1); k_ = SPR.uniform(1.06, 1.45); y = hgt[q] * SPR.uniform(.7, 1.7) * (1.5 - .5 * k_); its.append(orb(p * V(1, 0, 1) + rad[q] * r * k_ + V(0, max(.08, y), 0) + SPR.normal(size=3) * .06, SPR.uniform(.024, .060) * (r + .5), 3, 5))
    W.blobs(*shoal(its), lambda t, q, P: (mix(X('#bff2e2') * np.ones((len(t), 1)), FOAM, q * .5 + .5), 1, mix(X('#bff2e2') * np.ones((len(t), 1)), FOAM, q * .5 + .5) * .12), bn, 'solid', 16)
def wavep(sd):
    def fn(t, q, P):
        wz = 1 - smooth(.0, .42, t); st = noise3(np.c_[np.cos(q * np.pi) * 7 + sd, np.sin(q * np.pi) * 7, t * 1.2], 1., 4); lace = 1 - smooth(.015, .085, np.abs(noise3(P * V(1.7, .5, 1.7) + sd, 1., 4) - .5)); th = noise3(P * 5. + sd, 1., 2); cr = np.exp(-((t - .66) / .055) ** 2); la = np.abs(noise3(np.c_[np.cos(q * np.pi) * 2.6 + sd, np.sin(q * np.pi) * 2.6, t * 15.], 1., 3) - .5); ln_ = smooth(.055, .012, la) * smooth(.42, .58, noise3(np.c_[np.cos(q * np.pi) * 6 + sd, np.sin(q * np.pi) * 6, t * 5. + 9], 1., 2))
        jag = .035 + .05 * noise3(np.c_[np.cos(q * np.pi) * 9 + sd, np.sin(q * np.pi) * 9, 0 * t], 1., 2); run = smooth(.60, .74, noise3(np.c_[np.cos(q * np.pi) * 12 + sd, np.sin(q * np.pi) * 12, t * .7], 1., 2)) * wz; bub = 1 - smooth(.02, .16, cracks(P, .16, 3, .4)[2]); c = ramp(['#3fb89a', '#1f9480', '#147464', '#0f6458', '#1c8a78', '#0f6458'], np.clip(t + .12 * (st - .5), 0, 1)); c = mix(c, X('#8fe8cc'), cr * .30 + run * .35)
        up_ = smooth(jag + .045, jag * .5, t); out_ = smooth(.80, .86, t + .03 * st) * smooth(.95, .90, t) * smooth(.45, .60, th); fo = np.clip(up_ * .95 + out_ * bub * .8, 0, 1); c = mix(c, FOAM, fo); al = lerp(.30, .66, smooth(.12, .50, t)) * smooth(1., .66, t) + run * .22 + fo * .7; return c, np.clip(al, .03, 1), c * .03
    return fn
for g, (C, R) in enumerate(ARCH): collar(C[0], R[0], f'coil{g}', g * 2.); collar(C[-1], R[-1], f'coil{g}', g * 2. + 1)
collar(NK[0], NR[0], 'body0', 7.); collar(TL[0], TR[0], 'tail0', 9., 2.6)
# ------------------------------------------------ jade scales in rows, a pale ribbed belly, foam lines
AX = np.vstack([NK] + [c for c, _ in ARCH] + [TL]); AO = np.vstack([np.stack([0 * NK[:, 0], unit3(np.gradient(NK, axis=0))[:, 2], -unit3(np.gradient(NK, axis=0))[:, 1]], 1)] + [unit3(np.stack([(c[:, 0] - g[0]) / g[2], c[:, 1] / g[3], 0 * c[:, 0]], 1)) for (c, _), g in zip(ARCH, GATE)] + [np.tile(V(0, 1, 0), (len(TL), 1))]); SL = np.concatenate([np.r_[0, np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))] for c in [NK] + [c for c, _ in ARCH] + [TL]]); XT = KD(AX)
def plates(P, N):      # real scales: rows laid over one another from the snout to the tail, small on the head, broad on the coils
    global SC
    if SC is None:
        sd, fl, sz = [], [], []; k0 = np.r_[0, np.cumsum([len(c) for c in [NK] + [c for c, _ in ARCH] + [TL]])]
        for n_, C in enumerate([NK] + [c for c, _ in ARCH] + [TL]):
            R = [NR, *[r for _, r in ARCH], TR][n_]; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; T = unit3(np.gradient(C, axis=0)); O_ = AO[k0[n_]:k0[n_ + 1]]; sg = -1 if n_ in (0,) else 1; x = 0.; row = 0
            while x < L[-1]:
                I = lambda A: np.array([np.interp(x, L, A[:, k]) for k in range(3)]); r = float(np.interp(x, L, R)); c, t = I(C), unit(I(T)); o = unit(I(O_) - t * (I(O_) @ t)); s_ = np.cross(t, o); w = float(np.clip(r * .30, .13, .34)); m = max(8, int(round(TAU * r / (w * .92)))); au = (np.arange(m) + .5 * (row % 2)) / m * TAU; a = au + .42 * np.sin(au); sd.append(c + (np.cos(a)[:, None] * o + np.sin(a)[:, None] * s_) * r); fl.append(np.tile(t * sg, (m, 1))); sz.append(w * (1 + .40 * np.cos(au)) * SZR.uniform(.90, 1.12, m)); x += w * .86; row += 1
        SZ0 = 0; hs = []; v_ = h(0, 0, 0)
        for i in range(34):
            z = .72 - i * .034
            for a in (np.arange(26) + .5 * (i % 2)) / 26 * TAU: hs.append((np.sin(a), np.cos(a), z))
        hs = np.array(hs); o = np.stack([h(0, -.02 + .02 * (z > .3), z) for *_, z in hs]); d = np.c_[hs[:, 0], hs[:, 1], 0 * hs[:, 0]]; g = rays(A0, o, d, .32 * H, 120, inner=True); ok = np.isfinite(g); sd.append((o + d * np.nan_to_num(g)[:, None])[ok]); fl.append(np.tile(V(0, .10, -1), (ok.sum(), 1))); pq = (sd[-1] - K.hc) / H; ey = np.linalg.norm((np.c_[np.abs(pq[:, 0]), pq[:, 1:]] - V(.118, .052, .205)) / V(.12, .10, .15), axis=1); sz.append(np.interp(hs[ok, 2], [-.4, .1, .7], [.25, .165, .080]) * (1 + .55 * smooth(.3, .95, hs[ok, 1]) * smooth(.45, .15, hs[ok, 2])) * lerp(.58, 1., smooth(.7, 1.5, ey)))
        dd = np.array([V(np.sin(t) * np.sin(f), np.sin(t) * np.cos(f), np.cos(t)) for t in np.linspace(.05, 1.35, 9) for f in np.arange(max(1, int(20 * np.sin(t)))) / max(1, int(20 * np.sin(t))) * TAU]); o = np.tile(h(0, -.01, .64), (len(dd), 1)); g = rays(A0, o, dd, .25 * H, 120, inner=True); ok = np.isfinite(g); sd.append((o + dd * np.nan_to_num(g)[:, None])[ok]); fl.append(np.tile(V(0, .5, -1), (ok.sum(), 1)) + dd[ok] * V(1, 1, 0)); sz.append(np.full(ok.sum(), .135)); SC = np.vstack(sd), np.vstack(fl), np.concatenate(sz)
    far_ = KD(SC[0]).query(P)[0]
    h_, who, ed_ = shingles(P, N, SC[0], SC[2], SC[1], 1.35, 9, .10); ok_ = smooth(1.55, 1.15, far_ / SC[2][KD(SC[0]).query(P)[1]]); return lerp(.42, np.clip(h_, 0, 1.1), ok_), lerp(.5, np.random.default_rng(3).random(len(SC[0]))[who], ok_), smooth(.78, 1., ed_) * ok_
SC = None; SZR = np.random.default_rng(31)
def coat(A, N, q, P, Na):
    j = XT.query(P)[1]; out = np.einsum('ij,ij->i', N, AO[j]); hd = np.exp(-(np.linalg.norm((q - V(0, 0, .12)) / V(.36, .42, .92), axis=1)) ** 6); w1, w2, w3 = noise3(P, .7, 3) - .5, noise3(P + 5, 3., 3) - .5, noise3(P + 9, 14., 2) - .5; rise, idn, li = plates(P, N)
    bel = smooth(-.40, -.72, out + .12 * w1) * (1 - hd); c = mix(X('#178564'), X('#0b4a52'), smooth(-.1, .85, out + .5 * w1) * .92); c = mix(c, X('#4fc090'), smooth(.1, -.45, out) * .45); c = c * (.62 + .52 * rise + .26 * (idn - .5) - .30 * li + .14 * w2 + .10 * w3)[:, None]; c = mix(c, X('#3fb896'), smooth(.70, .95, rise) * .26 * (1 - bel)); c = mix(c, X('#e0b23f'), smooth(.76, 1.0, rise) * (.24 + .50 * smooth(-.2, .8, out)) * (1 - bel)); worn = (idn > .93) * (1 - bel); c = mix(c, X('#8fb8a0'), worn * .20 * smooth(.3, .6, w2 + .5)); K.wet = np.clip(.58 - .30 * smooth(.35, .9, rise) * (1 - bel) + .12 * worn - .14 * bel - .10 * smooth(2.2, .3, A[:, 1]), .20, .9); c = mix(c, GOLD, smooth(.90, .97, out) * (1 - hd) * .6); rf_ = (-SL[j] * .92 + .10 * w1 + .10 * np.abs(A[:, 0]) * (P[:, 2] > 1.5)) % 1; rib = smooth(.955, .985, rf_) + smooth(.030, .0, rf_); shd = smooth(.13, .02, rf_); lip = smooth(.84, .92, rf_) * smooth(.965, .94, rf_); bc = mix(mix(X('#d8dcb0'), X('#9accaa'), np.clip(.5 + .7 * w1, 0, 1)), X('#3f8068'), np.clip(rib * .62 + .24 * shd, 0, 1)); bc = mix(bc, X('#fff8dc'), lip * .55); bc = bc * (.92 + .16 * noise3(P * V(3, 9, 3), 1., 3))[:, None]; c = mix(c, bc, bel)
    un = smooth(-.05, -.14, q[:, 1]) * hd; c = mix(c, X('#cfe0b0'), un * .7); br = np.exp(-(np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.11, .125, .16)) / V(.05, .035, .16), axis=1)) ** 2); c = mix(c, X('#4fc094'), br * .30); wet = smooth(2.7, 1.3, A[:, 1] + .9 * (noise3(P * V(1, .25, 1) * 1.3, 1., 3) - .5)) * (1 - hd); c = c * (1 - .42 * wet)[:, None]; K.wet = np.clip(K.wet - .16 * wet, .14, .9); ns = np.exp(-(np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.050, .030, K.nz - .034)) / V(.016, .012, .022), axis=1)) ** 4); c = mix(c, X('#0c2420'), ns * .9); lgt = 0 * c      # light falls out of the gates on the inside of every ring
    for g, (cx_, cz_, w_, hh_, r_) in enumerate(GATE): e_ = np.abs(P[:, 2] - cz_); lgt += X(('#ffd9a0', '#6fe8e0', '#ffb45a')[g]) * (smooth(r_ * 1.25, r_ * .3, e_) * smooth(.05, -.75, out) * (.80, .74, .62)[g] * (P[:, 2] < 2.) * (P[:, 1] < hh_ + .1))[:, None] * (.35 + .8 * np.clip(rise, 0, 1))[:, None]
    c = np.asarray(c); return c, .068 * (rise - .5) * (1 - bel) * lerp(1., .45, hd) + (.16 * smooth(0, .9, rf_) * smooth(1., .955, rf_) - .02 * np.clip(rib, 0, 1)) * bel + .006 * w3 * (1 - bel), c * .03 + lgt * (.25 + c)
K.paint(coat, mouthc='#3a2028', rough=.88)
K.pose = dict(body0=[0, -.72, 0], neck1=[0, .10, .02], neck2=[0, .20, .04], neck3=[0, .22, .02], neck4=[0, .22, 0], neck5=[-.02, .18, 0], head=[.05, .46, -.05], jaw=[-.02, 0, 0], body2=[0, -.86, 0], coil1=[0, .70, 0], body3=[0, -.70, 0], coil2=[0, .62, 0], tail0=[0, -.5, 0])
W.rough = dict(gate=1., fin=.62, spine=.6, water=.22, mane=.30, solid=.4); W.done()
from wonder import wonder
wonder(K, trace='ripples', power=(0, 3.4, 3.4), reach=1.4)
from solid import solid; solid(K)
K.save(res=.060, tris=30000)
