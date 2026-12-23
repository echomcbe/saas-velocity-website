"""LEAF 08. LILIMERE, the pond keeper.

One idea: a pond that has no shore any more. Clear green water in the shape of a manatee floats over the ground, and the lilies on top have not noticed.
Power: the water of its own body, it rolls its weight over and the swell runs out through the arena, The Whole Lagoon
Real animal, still readable: a manatee, by the heavy drop of a body, the broad soft muzzle, the two paddles and the round tail. Everything else is pond: a back of lily pads, roots that hang down under the belly, whiskers of reed.
What cannot be: water that keeps its shape without a bed; one lily holds a lost straw hat that is on its way home.
For the effects builder: reeds spring up out of the ground a step before it, sway once as it passes over them, and sink away behind it.
Motif: the round pad. Big: the drop. Medium: pads and three great lilies. Small: buds, roots, drops.
Colour: jade and deep green water, lily pink, honey light. The light: low sun inside the water.
Differs from the others of the class: the only one of water, the only one that floats; horizontal and heavy, flowers on top."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from leaf_a_kit import *
from fairykit import borrow
borrow(globals(), 'sky_02', 'PROF', 'along', 'Plume')
from eyes import alive
GLOW = '#ffd890'
class Mn(Leafy, Plume): hugs = []
K = Mn('leaf_08'); b = K.b; B = b.bone; X_ = V(1, 0, 0); rr = np.random.default_rng(8)
# ---- colours
def padart(P, N, t, x, c, e): c, h, e = veined('#e4f2a0', 7, .06, rim='#c85a7a', rimw=.05, amt=.45)(P, N, t, x, c, e); return c * (.82 + .36 * noise3(P, 2.2, 3))[:, None], h * 4, e
K.paint('pad', ['#d8e87a', '#6fb84a', '#2f8a4a', '#1f6a4a'], padart, rough=.45); K.paint('padu', ['#a8405a', '#7a2a4a'], rough=.6)
K.paint('lily', ['#fff2c8', '#ffd0dc', '#f490b8', '#e05a96'], veined('#ffffff', 9, .05, amt=.35), glow=(.10, .06), rough=.5); K.paint('lilyw', ['#ffeab0', '#fff6e8', '#ffd8e0', '#f7a8c4'], veined('#ffffff', 9, .05, amt=.35), glow=(.10, .06), rough=.5)
K.paint('gold', ['#e88a1e', '#ffc84a', '#fff0a0'], glow=(.15, .55), rough=.5); K.paint('stem', ['#8ac83a', '#3f9a4a', '#1f6a5a'], rough=.5); K.paint('root', ['#8ad8a0', '#3f9a7a', '#c8f0c0'], glow=(.04, .20), rough=.5); K.paint('reed', ['#4a8a6a', '#a8d8a8', '#e8f0c8'], rough=.6)
K.paint('drop', ['#1f9a7a', '#7af0c0', '#e8fff0'], glow=(.10, .20), rough=.12); K.paint('straw', ['#d89a3a', '#f4cc6a', '#fff0b0'], lambda P, N, t, x, c, e: (c * (.8 + .3 * np.cos(P[:, 1] * 160))[:, None], 0 * t, e), rough=.8); K.paint('band', ['#c8324a', '#f0607a'], rough=.6)
# ---- body: one heavy drop of water, a hand above the grass
H = 1.25; Y0 = 1.72; hc = V(0, Y0 - .10, 1.78); K.H, K.hc, K.S, K.L = H, hc, 2., 5.; M = lambda x, y, z: hc + V(x, y, z); K.nk, K.nb = [V(0, Y0 - .02, 1.20), hc], V(0, Y0 - .02, 1.20)
ZS = [-2.05, -1.55, -1.0, -.4, .25, .85, 1.35]; YS = [Y0 - .02, Y0 - .02, Y0, Y0 + .02, Y0 + .02, Y0, Y0 - .04]; RS = [.23, .37, .62, .85, .92, .78, .58]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, Y0, -.7]); B('spine', 'hips', [0, Y0, -.1]); B('chest', 'spine', [0, Y0, .55]); B('neck', 'chest', [0, Y0 - .02, 1.15]); B('head', 'neck', M(0, .0, -.34)); B('jaw', 'head', M(0, -.22, .05)); B('tail0', 'hips', [0, Y0, -1.25]); B('tail1', 'tail0', [0, Y0 - .02, -1.75]); B('tail2', 'tail1', [0, Y0 - .02, -2.15]); K.tail = [V(0, Y0, -1.25), V(0, Y0, -2.7)]
SB = ['tail1', 'tail0', 'hips', 'spine', 'chest', 'chest', 'neck']
for i in range(6): b.cap(SB[i], [0, YS[i], ZS[i]], [0, YS[i + 1], ZS[i + 1]], RS[i], RS[i + 1], .16)
b.ell('spine', [0, Y0 - .16, .05], [.94, .80, 1.20], .25)
TP = V(0, Y0 - .03, -2.45); b.ell('tail2', TP, [.62, .105, .56], .12); b.ell('tail2', TP + V(.26, 0, -.10), [.36, .085, .40], .08)          # the round paddle
AR = [V(.62, Y0 - .42, .92), V(1.02, Y0 - .80, .84), V(1.20, Y0 - 1.12, .62)]; K.pair('fa', 'chest', AR[0]); K.pair('fb', 'fa', AR[1])
b.slab('faR', AR[0], AR[1], .23, .22, unit(V(.75, .55, .15)), .48, .10); b.slab('fbR', AR[1], AR[2], .22, .17, unit(V(.85, .40, .15)), .40, .05)
# ---- head: broad soft muzzle, small wise eyes
b.ell('head', hc, [.50, .46, .52], .12); b.ell('head', M(.17, -.14, .36), [.27, .25, .28], .14); b.ell('head', M(.145, -.20, .55), [.185, .235, .165], .05); b.ell('head', M(0, .015, .54), [.17, .12, .13], .08); b.ell('jaw', M(0, -.34, .30), [.24, .12, .28], .08); b.cap('jaw', M(0, -.24, .0), [0, Y0 - .35, 1.05], .34, .55, .2)
b.cap('head', M(.20, .23, .30), M(.40, .17, .10), .085, .075, .10); b.cut('head', M(.075, .10, .630), [.034, .026, .05], .015); K.nz = .55; K.mouth(-.345, .24, .50, .004, .10, 0.); K.nos = [M(.075, .10, .64)]
def eyepaint(x, y):
    S = x.shape; ix, iy, ir = -.02, .0, .94; dx, dy = x - ix, y - iy; r = np.hypot(dx, dy) / ir; an = np.arctan2(dy, dx); st = (noise3(np.stack([np.cos(an) * 5, np.sin(an) * 5, r * 1.2], 2).reshape(-1, 3), 3., 3) - .5).reshape(S)
    C = ramp(['#8a6a2a', '#5a4a22', '#24382a', '#0e2622', '#061412'], np.clip((r.ravel() - .40) / .58 + .14 * st.ravel(), 0, 1)).reshape(*S, 3); C = mix(C, hexc('#081412'), smooth(.64, .58, r)); E = C * (.22 * smooth(.48, .58, r) * smooth(1., .8, r) * smooth(.4, -.6, y))[..., None]
    return alive(C, E, x, y, iris=(ix, iy, ir), pupil=(.62, .62), calm=.35, glow=.6, top=.5, light=(-.28, .30))
K.eyeball((.33, .085, .20), (.84, .10, .52), 6, .070, 1.40, [(-1.0, .0), (-.72, .52), (-.12, .74), (.50, .64), (.98, .14), (.86, -.42), (.38, -.76), (-.26, -.78), (-.80, -.46)], sink=-.002, hollow=(1.6, 1.5, .8), lift=.38, rim=(.0090, .0140), paint=eyepaint)
K.freeze()
top = lambda x, z: K.hit(V(x * .3, Y0, z), V(x * .9, 1, 0), 1.6)
# ---- lily pads: real discs with a notch, a turned-up rim and a red underside
def pad(o, n, R, spin, bone, mirror=False, rim=.10, dish=.05, notch=.34):
    n = unit(V(*n)); u = unit(np.cross(n, V(np.sin(spin), 0, np.cos(spin)))); w = np.cross(n, u); m, k = 9, 36; T = np.array([.03, .16, .34, .52, .70, .84, .93, .98, 1.]); A = np.linspace(notch, 2 * PI - notch, k); G = []
    for t in T:
        for a in A: wob = 1 + .025 * np.sin(a * 7 + spin); G.append(V(*o) + (u * np.cos(a) + w * np.sin(a)) * R * t * wob + n * R * (dish * t * t + rim * smooth(.80, 1., t) + .022 * np.sin(a * 5 + spin) * t * t))
    G = np.array(G); F = np.array([q for i in range(m - 1) for j in range(k - 1) for q in ([i * k + j, (i + 1) * k + j, i * k + j + 1], [i * k + j + 1, (i + 1) * k + j, (i + 1) * k + j + 1])]); q = np.cross(G[F[:, 1]] - G[F[:, 0]], G[F[:, 2]] - G[F[:, 0]]).sum(0); F = F if q @ n > 0 else F[:, ::-1]; x_ = np.tile(np.abs((A / (2 * PI) * 11) % 1 - .5) * 2, m)
    K.mesh(G, F, np.repeat(T, k), x_ * np.repeat(smooth(0, .3, T), k), 'pad', bone, mirror); K.mesh(G - n * R * .022, F[:, ::-1], np.repeat(T, k), x_ * 0, 'padu', bone, mirror)
bz = lambda z: 'neck' if z > 1.1 else 'chest' if z > .3 else 'spine' if z > -.4 else 'hips' if z > -1.2 else 'tail0' if z > -1.7 else 'tail1'
PADS = [(0, .98, .40, .3), (0, .22, .52, 2.2), (0, -.62, .50, 4.), (0, -1.30, .30, 1.), (.52, .66, .42, 1.2), (.60, -.14, .46, 3.4), (.46, -.92, .36, 5.), (.92, .30, .30, .4), (.88, -.52, .26, 2.6), (.30, 1.28, .22, 5.2)]
for i, (x, z, R, sp) in enumerate(PADS): p, n = top(x, z); p[0] *= x > 0; n = unit(n * V(x > 0, 1, 1) + V(0, .55, 0)); pad(p + n * (.035 + .018 * (i % 3)), n, R, sp, bz(z), x > 0)
# ---- three great lilies: open, half open, and one that closes round a hat
def lily(o, n, R, pal, bone, open_, layers=4, mirror=False, seed=0):
    n = unit(V(*n)); u = unit(np.cross(n, V(.2, .1, 1))); w = np.cross(n, u)
    for l in range(layers):
        q = l / max(1, layers - 1); lean = lerp(open_[0], open_[1], q); L = R * lerp(1., .62, q); k = 9 if l < 2 else 7; K.blades([(V(*o) + (u * np.cos(a) + w * np.sin(a)) * R * .10 * (1 - .5 * q) + n * R * (.02 + .05 * l), (u * np.cos(a) + w * np.sin(a)) * np.cos(lean) + n * np.sin(lean), n * np.cos(lean) - (u * np.cos(a) + w * np.sin(a)) * np.sin(lean), L * (1 + .05 * np.sin(a * 5 + l)), L * .235, .24) for a in np.arange(k) / k * 2 * PI + l * .37 + seed], pal, bone, 'petal', 9, 5, fold=.10, cup=.30, thick=.05, mirror=mirror)
def heart(o, n, R, bone):
    n = unit(V(*n)); u = unit(np.cross(n, V(.2, .1, 1))); w = np.cross(n, u); K.orb(V(*o) + n * R * .16, (R * .13, R * .10, R * .13), 'gold', bone, n, 7, 12)
    K.blades([(V(*o) + n * R * .12 + (u * np.cos(a) + w * np.sin(a)) * R * .10, n + (u * np.cos(a) + w * np.sin(a)) * .65, -(u * np.cos(a) + w * np.sin(a)), R * .30, R * .028, .5) for a in np.arange(16) / 16 * 2 * PI], 'gold', bone, 'lance', 6, 3)
LB_ = []
for i, (z, R, pal, op, hat) in enumerate(((.62, .74, 'lily', (.30, 1.05), False), (-.36, .60, 'lilyw', (.75, 1.10), True), (-1.12, .40, 'lily', (.60, 1.25), False))):
    p, n = top(0, z); p[0] = 0; n = unit(V(0, n[1], n[2]) + V(0, .6, 0)); o = p + n * .10; bn = B(f'lily{i}', bz(z), p); lily(o, n, R, pal, bn, op, 4 if not hat else 2, seed=i)
    if not hat: heart(o, n, R, bn)
    else:          # the lost hat: brim, crown and a red band
        ho = o + n * R * .50; K.orb(ho, (R * .46, R * .035, R * .46), 'straw', bn, n + V(.25, 0, .15), 7, 24); a_ = unit(n + V(.25, 0, .15)); K.orb(ho + a_ * R * .10, (R * .23, R * .19, R * .23), 'straw', bn, a_, 9, 20); K.orb(ho + a_ * R * .065, (R * .245, R * .055, R * .245), 'band', bn, a_, 6, 20); heart(o, n, R * .8, bn)
for x, z, L in ((.70, .98, .36), (.98, -.05, .30), (.66, -1.02, .30)):          # buds on bent stalks
    p, n = top(x, z); t_ = p + n * L + V(.10, .10, -.05); C = K.tube([p - n * .03, p + n * L * .6, t_], [.022, .018, .015], 'stem', bz(z), 9, 7, True); K.blades([(C[-1], n + V(np.cos(a), .1, np.sin(a)) * .18, V(np.cos(a), 0, np.sin(a)), .20, .050, -.25) for a in np.arange(5) * 1.257], 'lily', bz(z), 'petal', 8, 5, fold=.1, cup=.3, mirror=True)
# ---- stems run down through the water along its flanks and hang out below as roots
for i, (z, dz, dr) in enumerate(((1.02, -.30, .55), (.62, -.42, .85), (.22, -.38, 1.05), (-.16, -.40, .80), (-.52, -.36, .95), (-.90, -.30, .60), (-1.25, -.24, .42))):
    Q_ = []
    for q in np.linspace(0, 1, 4): a = lerp(2.45, 2.85, q); p, n = K.hit(V(0, Y0, z + dz * q ** 1.4 + .05 * np.sin(q * 8 + i)), V(np.sin(a), np.cos(a), 0), 1.6); Q_.append(p + n * .006)
    E_ = Q_[-1]; Q_ += [E_ + V(.02, -dr * .35, -.10), E_ + V(-.02, -dr * .7, -.26), E_ + V(.03, -dr, -.46)]; K.tube(Q_, [.010, .022, .020, .018, .016, .013, .010, .006, .002], 'root', bz(z), 34, 6, True)
    for s_, L in ((-1, .34), (1, .26)): K.tube([E_, E_ + V(.10 * s_, -dr * .25, -.05), E_ + V(.15 * s_, -dr * .5, -.20)], [.012, .008, .001], 'root', bz(z), 10, 5, True)
for x, y, z, r_ in ((.35, .60, .75, .050), (.10, .46, -.30, .040), (.55, .72, -.85, .045), (1.18, .44, .50, .036), (.22, .30, .30, .028)): K.orb(V(x, y, z), (r_, r_ * 1.45, r_), 'drop', B(f'drop{len(K.parts)}', 'spine', V(x, y, z)), (0, 1, 0), 9, 12, True, prof=[.55, .95, 1., .62, .16])
# ---- whiskers of reed
g8 = np.random.default_rng(8)
for i in range(24):          # short stiff bristles, each out of its own dot in the muzzle pads
    u, v = g8.uniform(-.9, 1.), g8.uniform(-.9, .75); p, n = K.hit(M(.145, -.20, .48), V(u, v, 1.05), .6); L = g8.uniform(.05, .11); K.tube([p - n * .01, p + n * L * .6 + V(0, -.01, 0), p + n * L + V(0, -.035, 0)], [.0040, .003, .0008], 'reed', 'head', 4, 4, True)
# ---- skin: water. Light net near the top, deep below; the flank is a window into the pond
def deep(A, N, q, P):
    """The pond seen from the side: light at the top, stems, two great carp as shadows, sand and pebbles at the bottom."""
    y = (A[:, 1] - (Y0 - .92)) / 1.80; z = P[:, 2]; n = noise3(P, 1.5, 3) - .5; c = ramp(['#0b4a48', '#0c5c50', '#1a8064', '#4fb884', '#a8e8a8', '#e8f8b8'], np.clip(y + .16 * n, 0, 1)); g = np.full(len(P), .05)
    ray = smooth(.56, .74, noise3(np.c_[z * 1.5 + y * .9, 0 * z, 0 * z + 3], 1.6, 2)) * smooth(.12, .85, y); c = mix(c, hexc('#e8f8b0'), .42 * ray); g = g + .10 * ray
    for z0, y0, L, sg in ((-.45, .50, .52, 1), (.30, .27, .40, -1)):          # carp: a long drop, a forked tail
        u, v = (z - z0) / L * sg, ((y - y0) * 1.8 - .06 * np.sin((z - z0) * 5)) / L; bd = smooth(.02, -.02, np.abs(v) - .17 * np.sqrt(np.clip(1 - ((u - .10) / .62) ** 2, 0, 1)) + .03 * (np.abs((u - .10) / .62) > 1) * 9); tl = (u < -.40) * (u > -.86) * smooth(.02, -.02, np.abs(np.abs(v) - .30 * (-u - .40)) - .05 - .12 * (-u - .40)); m = np.maximum(bd, tl) * smooth(.25, .5, A[:, 0]); c = m = m * smooth(-.1, .3, .75 - .5 * np.abs(v)); c = mix(c, mix(c, hexc('#f07a3a'), .78), m); c = mix(c, hexc('#ffe8c0'), .45 * m * smooth(.52, .60, noise3(P, 5., 2)))
    _, i_, e_ = cracks(P, .13, 7, .3); bed = smooth(.17, .10, y + .10 * n) * smooth(1.2, .9, np.abs(A[:, 2])) * smooth(.62, .50, A[:, 0] - .25 * (np.abs(A[:, 2] - .8) > .55)); c = mix(c, ramp(['#8a7a4a', '#c8b070', '#e8d8a0'], (np.asarray(i_, float) * .618) % 1) * (.55 + .5 * smooth(1., .5, np.clip(e_, 0, 1)))[:, None], bed * .8); return np.ones(len(P)), c, g
def net(A, N, q, P): w = V(1, 1.3, 1) * (P + .10 * np.stack([noise3(P + k, 2.4, 2) for k in (0, 7, 13)], 1)); g = cracks(w, .27, 3, .45)[2]; return smooth(.070, .012, g) * smooth(Y0 - .1, Y0 + .6, A[:, 1]) * .60, '#eaffc8', .30
def pads(A, N, q, P): D = (A - M(.145, -.20, .55)) / V(.20, .25, .20); m = smooth(1.15, .8, np.linalg.norm(D, axis=1)); f = smooth(.030, .018, np.linalg.norm((P / .055) - np.round(P / .055), axis=1) * .055); return m * f * .55, '#1f6a58', 0.
def pale(A, N, q, P): D = (A - M(.12, -.17, .46)) / V(.34, .26, .30); return smooth(1.2, .6, np.linalg.norm(D, axis=1)) * .7, '#c8f0c0', .05
def edge(A, N, q, P): return smooth(.40, .70, np.abs(np.hypot(A[:, 0], A[:, 2] + 2.45) / .60)) * smooth(-2.15, -2.3, A[:, 2]) * .7, '#a8f0c0', .12
K.coat('#2f9a70', '#1f7a60', '#0f5a4e', 'hide', .10, marks=[deep, net, pale, pads, edge, K.m_lid('#0a2a26', .003, .009, .7)], nose='#0a3a36', mouthc='#2a7a62', tone=.10, gap=.10); K.shade = (.45, .72, .66)
K.pose = dict(spine=[-.03, .03, 0], chest=[-.03, .05, 0], neck=[.04, .10, 0], head=[.06, .14, .05], tail0=[.05, -.05, 0], tail1=[.10, -.08, 0], tail2=[.20, -.08, .10], faR=[.10, 0, -.05], faL=[-.15, 0, .05], root=[-.03, -.56, .03])
from wonder import wonder
wonder(K, flow=['root', ('lily', .5), ('lilyw', .5)], trace='ripples', power=(0, Y0, .30), reach=1.2, colors=['#0a3f3a', '#2f9a6a', '#fff0a8'])
K.save(res=.024, tris=40000)
