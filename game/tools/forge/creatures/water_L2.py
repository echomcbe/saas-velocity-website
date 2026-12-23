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
K.H = H = 6.2; K.hc = V(0, 8.75, 5.5); K.S, K.L = 5., 6.; K.nk = [V(0, 7., 3.2)]; K.nb = V(0, 6., 3.); K.tail = [V(0, 3., -8.)] * 2; h = K.h
B('root', None, [0, 0, 0]); B('body0', 'root', (0, 0, -1.4))      # body0 swings the neck round the first gate
# ------------------------------------------------ the front: a neck that rises out of the first gate's foot and bows over it. All in the middle plane
NK = catmull(np.array([(0, .1, 2.6), (0, 1.5, 3.5), (0, 3.0, 3.6), (0, 4.5, 2.6), (0, 6.1, 1.5), (0, 7.7, 1.5), (0, 8.75, 2.7), (0, 8.75, 4.3)]), 56); NR = np.interp(np.linspace(0, 1, 56), [0, .2, .5, .8, 1], [1.20, 1.15, 1.00, .82, .74]); nb = [f'neck{i}' for i in range(6)]; p_ = 'body0'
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
TL = catmull(np.array([(0, .1, -14.6), (0, 1.5, -15.1), (0, 2.6, -15.8), (0, 2.9, -16.7), (0, 2.4, -17.6)]), 24); TR = np.linspace(.50, .10, 24); B('tail0', 'coil2', TL[0]); B('tail1', 'tail0', TL[10]); tube(TL, TR, ['tail0', 'tail1'])
# ------------------------------------------------ the skull: long wedge, hollow cheek, heavy jaw corner, brow that grows back into the crest
mouth_ = K.mouth; K.mouth = lambda y, z0, z1, o_, *a, **k: mouth_(y + .004, z0, z1, .0035, .22, -4.)      # shut, and its corner sinks: a straight stern line, no grin
K.dragon(ml=1.35, mw=1.45, brow=1.5); e_, c_ = K._e, K._c; c_('head', (0, .12, .10), (0, .20, -.22), .07, .09, .08); e_('head', (.13, -.09, -.05), (.085, .13, .16), .07); c_('head', (.055, .055, .42), (.050, .015, .66), .030, .018, .04)
K.look('wild', at=(.122, .058, .190), look=(.70, .06, .72), size=.082, top='#8a4a08', low='#ffe27a', tilt=8, lid=0, slit=0, lash='#0c2a28')
def eye(x, y, shape, **k):
    c, e = hero._ep(x, y, shape, top='#a8640c', low='#ffe88a', pupil='#0a120e', lash='#0f3a38', slit=0, iris=(.10, .02, .62), glow=.45, spark=0); return pupil(alive(c, e, x, y, iris=(.10, .02, .62), pupil=None), x, y, (.10, .02), (.10, .46), '#0a120e')
hero._ep = hero.eye_paint; hero.eye_paint = eye
K.fold(.035, .035, .10, k=.06); K.freeze(); A0 = K.base; K.eyeout = .012
K.pal('tooth', ['#b8a878', '#fff6de'], rough=.5); zc_ = K.hc[2] + H * lerp(K.mz[0], K.mz[1], .42)
for i, a in enumerate(np.radians(np.linspace(14, 104, 9))):      # teeth that lie outside over the shut lower jaw, as on a crocodile: the root sits deep in the upper lip
    d = V(np.sin(a), 0, np.cos(a)); y = K.my(V(0, 0, zc_)[None])[0]
    for _ in range(3): p, nn = K.hit(V(0, y + .030 * H, zc_), d, .9 * H + .2); y = K.my(p[None])[0]
    pl, _n = K.hit(V(0, y - .022 * H, zc_), d, .9 * H + .2); nn = unit(nn * V(1, 0, 1)); out = max(0., float((pl - p) @ nn)); l = H * (.040, .030, .044, .028, .036, .025, .031, .022, .018)[i]; r = l * .27; root = p - nn * r * 1.5; root[1] = y + .036 * H; lip = p + nn * r * .25; lip[1] = y + .008 * H; low = p + nn * (out * .7 + r * .35); low[1] = y - l * .55; tip = p + nn * (out * .8 - r * .1); tip[1] = y - l; K.hard2([root, lip, low, tip], [r * 1.05, r, r * .62, r * .05], 'tooth', 'head', n=12, seg=9)
# ------------------------------------------------ gold: the crest, the whiskers, the fins that stand along the outside of every coil
def goldp(sd=0.):
    def fn(t, q, P): ry = smooth(.60, .95, np.abs(((q * .5 + .5) * 22 + .5 * t) % 1 - .5) * 2); c = ramp(['#0f5a4c', '#7a8a3a', '#e0b23f', '#fff0b0'], np.clip(t * 1.05 + .10 * ry, 0, 1)); ed = (1 - t) * .5 - .16 * noise3(np.c_[q * 24 + sd, 0 * t, 0 * t], 1., 2) * 1.0 + .03; return c * (1 - .28 * ry * (1 - t))[:, None], smooth(-.01, .02, ed) * lerp(1., .82, t), ramp(['#000000', '#5a3a08', '#e0a040'], t) * .30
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
def line(C, O, R, hgt, bones, sg=1, step=.80):      # a row of pointed gold spines with skin between them: real edges, not a picture with holes
    N = max(3, round(ln(C) / step)); u = np.concatenate([(k + np.array([0., .30, .62, .80])) / N for k in range(N)] + [[1.]]); pr = np.r_[np.tile([.34, .62, 1.12, .55], N), .34]; i = u * (len(C) - 1); I = lambda A: np.stack([np.interp(i, np.arange(len(C)), A[:, k]) for k in range(3)], 1); T = I(unit3(np.gradient(C, axis=0))); hv = np.interp(u, np.linspace(0, 1, len(hgt)), hgt) * pr; s = np.array([0., .45, 1.])[:, None, None]; b0 = I(C + O * R[:, None] * .93); W.sheet(b0[None] + I(O)[None] * s * hv[None, :, None] + T[None] * sg * -.30 * s ** 1.6 * hv[None, :, None], spinep(N), bones, 'spine', 40)
for g, (C, R) in enumerate(ARCH): O = unit3(np.stack([C[:, 0] / GATE[g][2], C[:, 1] / GATE[g][3], 0 * C[:, 0]], 1)); s_ = slice(7, 37); line(C[s_], O[s_], R[s_], np.array([.05, .6, .9, .95, .9, .6, .05]) * R[0] * .85, f'coil{g}', -1)
T = unit3(np.gradient(NK, axis=0)); O = np.stack([0 * T[:, 0], T[:, 2], -T[:, 1]], 1)
for i in range(6): lo, hi = (i * 9 if i else 5), min(len(NK), i * 9 + 10); line(NK[lo:hi], O[lo:hi], NR[lo:hi], [.62, .62], nb[i], -1)
# the crest: one gold sail that grows out of the brow and is swept far back
CR = catmull(np.array([h(0, .13, .28), h(0, .19, .10), h(0, .22, -.08), h(0, .18, -.24)]), 24); T = unit3(np.gradient(CR, axis=0)); O = np.stack([0 * T[:, 0], -T[:, 2], T[:, 1]], 1); ridge(CR, O, [.08, .40, .75, 1.05, 1.2], 'head', goldp(3.), lean=-3.0, px=200, wave=.05)
K.pal('horn', ['#5a4a18', '#c8942c', '#ffedb0'], rough=.55); K.horn([(.085, .125, -.02), (.165, .185, -.20), (.215, .175, -.44), (.215, .215, -.70)], [.040, .034, .020, .003], 'horn'); K.horn([(.135, -.03, -.06), (.205, -.02, -.20), (.245, -.05, -.36), (.250, -.03, -.50)], [.030, .024, .014, .003], 'horn')
W.sheet(np.stack([np.array([TL[-1] + V(np.sin(q) * s * .5, np.cos(q) * s * 1.3, -s * 1.5 * (1 - .35 * abs(q))) for q in np.linspace(-1.9, 1.9, 21)]) for s in np.linspace(0, 1, 10)]), goldp(9.), 'tail1', 'fin', 70)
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
            for k, (fx, fy, s_) in enumerate(((.30, .30, 1), (.42, .26, 1), (.20, .24, 1), (-.30, .33, -1), (-.42, .29, -1), (.02, .36, 1))): u_, v_ = (x - fx) * s_, (y - fy) * hh / w; body = smooth(1.1, .9, np.hypot(u_ / .055, v_ / .026)) + smooth(.004, -.004, np.abs(v_) - .75 * (-u_ - .045)) * (u_ > -.085) * (u_ < -.045); c = mix(c, X(('#ffd23a', '#ff7a3a')[k % 2]), np.clip(body, 0, 1))
            ray = smooth(.60, .75, noise3(np.c_[(x + y * .35) * 6, o, o + 3], 1., 2)) * depth ** .3 * (1 - depth) * (y < hz); c = mix(c, WHITE, ray * .45); gl = .42
        else:      # night: stars and a thin moon, dark hills, the lamps of a harbour and their long lights on the water
            c = ramp(['#3a4a8a', '#24306c', '#141c4a', '#0a1030'], sky); st = smooth(.66, .80, cracks(np.c_[x, y * hh / w, o], .060, 8, .1)[2]) * (cracks(np.c_[x, y * hh / w, o], .060, 8, .1)[1] > .45) * smooth(.15, .35, sky); mo = np.hypot(x - .34, (y - .72) * hh / w); mn = smooth(.145, .13, mo) * smooth(.115, .13, np.hypot(x - .285, (y - .745) * hh / w)); lt = np.clip(st + mn, 0, 1); c = mix(c, X('#fff8dc'), lt); c = mix(c, X('#8fa0e0'), np.exp(-(mo / .30) ** 2) * .30)
            L = hill(.02, .26, 2.4, 5.); c = mix(c, X('#0c1434'), smooth(.008, -.006, y - L)); cel = cracks(np.c_[x, y * hh / w, o], .075, 4, .15); lamp = smooth(.52, .72, cel[2]) * (cel[1] > .35) * (y > hz + .005) * (y < np.minimum(L - .015, hz + .17)); col = ramp(['#ff9a3a', '#ffd070', '#fff0c0'], cel[1]); c = mix(c, col, lamp)
            sea = smooth(hz + .004, hz - .004, y); c = mix(c, ramp(['#2a3a78', '#141f50', '#0a1234'], np.clip(depth + .3 * (rf - .5), 0, 1)), sea); tr = smooth(.60, .74, noise3(np.c_[x * 13, o, o + 6], 1., 2)) * smooth(.40, .62, rf) * smooth(1.05, .1, depth) * sea; c = mix(c, X('#ffc860'), tr * .95); e = X('#ffc860') * (lamp + .8 * tr)[:, None] + X('#fff4d0') * (lt * .8)[:, None]; gl = .30
        c = mix(c, FOAM, smooth(.93, .99, t) * .5); return c, .97, c * gl + e
    return fn
for g, (cx, cz, w, hh, r) in enumerate(GATE): s = np.linspace(0, 1, 14)[:, None]; a = np.linspace(0, np.pi, 40)[None]; G = np.stack([cx + np.cos(a) * w * s, .12 + np.sin(a) ** .86 * hh * s, cz + 0 * a * s], 2); W.sheet(G, shore(g), f'coil{g}', 'gate', 520 if g == 0 else 360)
# ------------------------------------------------ where the body stops it turns to falling water: a collar of foam round every foot
def collar(p, r, bn, sd, up=1.9):
    a = np.linspace(0, TAU, 41)[None]; s = np.linspace(0, 1, 13)[:, None]; hv = up * r * (1 + .30 * np.sin(a * 3 + sd) + .16 * np.sin(a * 7 + 2 * sd)); rr = r * (1.10 + .75 * s ** 2.4 + .05 * np.sin(a * 9 + sd) * s); y = hv * (1 - s) ** 1.15 + .02; W.sheet(np.stack([p[0] + np.sin(a) * rr, y * np.ones_like(rr), p[2] + np.cos(a) * rr], 2), colp(sd), bn, 'water', 90)
def colp(sd):
    def fn(t, q, P): n = noise3(np.c_[q * 9 + sd, t * 1.6, 0 * t], 1., 3); th = smooth(.52, .70, noise3(np.c_[q * 34 + sd, t * 2., 0 * t + 4], 1., 2)); c = mix(ramp(['#1f8f6e', '#5fc8a4', '#c8f4e4'], np.clip(t + .5 * (n - .5), 0, 1)), FOAM, np.clip(th * .7 + smooth(.70, .95, t + .3 * (n - .5)), 0, 1)); return c, smooth(.0, .16, t - .22 * n) * smooth(1., .90, t + .14 * (n - .5)) * lerp(.75, .95, t), c * .16
    return fn
for g, (C, R) in enumerate(ARCH): collar(C[0], R[0], f'coil{g}', g * 2.); collar(C[-1], R[-1], f'coil{g}', g * 2. + 1)
collar(NK[0], NR[0], 'body0', 7.); collar(TL[0], TR[0], 'tail0', 9., 2.4)
# ------------------------------------------------ jade scales in rows, a pale ribbed belly, foam lines
AX = np.vstack([NK] + [c for c, _ in ARCH] + [TL]); AO = np.vstack([np.stack([0 * NK[:, 0], unit3(np.gradient(NK, axis=0))[:, 2], -unit3(np.gradient(NK, axis=0))[:, 1]], 1)] + [unit3(np.stack([(c[:, 0] - g[0]) / g[2], c[:, 1] / g[3], 0 * c[:, 0]], 1)) for (c, _), g in zip(ARCH, GATE)] + [np.tile(V(0, 1, 0), (len(TL), 1))]); SL = np.concatenate([np.r_[0, np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))] for c in [NK] + [c for c, _ in ARCH] + [TL]]); XT = KD(AX)
def coat(A, N, q, P, Na):
    j = XT.query(P)[1]; out = np.einsum('ij,ij->i', N, AO[j]); hd = np.exp(-(np.linalg.norm(q / V(.36, .42, .75), axis=1)) ** 6); w1, w2, w3 = noise3(P, .7, 3) - .5, noise3(P + 5, 3., 3) - .5, noise3(P + 9, 14., 2) - .5; li, idn, e = cracks(P, .20, 3, .18); li2, id2, _ = cracks(P, .085, 5, .2); li = lerp(li, li2, hd); idn = lerp(idn, id2, hd)
    bel = smooth(-.40, -.72, out + .12 * w1) * (1 - hd); c = mix(JADE, DEEP, smooth(.1, .95, out + .5 * w1) * .85); c = mix(c, X('#6fd0a0'), smooth(.2, -.4, out) * .5); c = c * (1 + .42 * (idn - .5) - .45 * li + .16 * w2 + .12 * w3)[:, None]; c = mix(c, X('#4fc094'), smooth(.6, .95, idn) * .30 * (1 - bel)); c = mix(c, GOLD, smooth(.90, .97, out) * (1 - hd) * .6); rib = np.abs((SL[j] * 1.25 + .10 * w1) % 1 - .5) * 2; bc = mix(mix(X('#d8dcb0'), X('#9accaa'), np.clip(.5 + w1 + w2, 0, 1)), X('#6fb090'), smooth(.55, 1., rib) * .55); c = mix(c, bc, bel)
    un = smooth(-.05, -.14, q[:, 1]) * hd; c = mix(c, X('#cfe0b0'), un * .7); br = np.exp(-(np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.11, .125, .16)) / V(.05, .035, .16), axis=1)) ** 2); c = mix(c, GOLD, br * .8); wet = smooth(1.6, .2, A[:, 1]) * (1 - hd); c = mix(c, WHITE, wet * smooth(.52, .66, noise3(P * V(1, .4, 1), 4., 3)) * .7); return c, -.030 * li * (1 - bel) * lerp(1., .4, hd) - .035 * smooth(.55, 1., rib) * bel + .006 * w3, c * .03
K.paint(coat, mouthc='#8a2f3a', rough=.88)
K.pose = dict(body0=[0, -.72, 0], neck1=[0, .10, .02], neck2=[0, .20, .04], neck3=[0, .22, .02], neck4=[0, .22, 0], neck5=[.04, .18, 0], head=[.10, .20, -.05], jaw=[-.02, 0, 0], body2=[0, -1.02, 0], coil1=[0, .80, 0], body3=[0, -.86, 0], coil2=[0, .74, 0], tail0=[0, -.5, 0])
W.rough = dict(gate=1., fin=.75, spine=.7); W.done()
from wonder import wonder
wonder(K, trace='ripples', power=(0, 3.4, 3.4), reach=1.4)
from solid import solid; solid(K)
K.save(res=.060, tris=70000)
