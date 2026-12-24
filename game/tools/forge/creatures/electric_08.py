"""ELECTRIC 8. GAUSSMAW, the compass of the trench (DRAFT of the redesign).
Power: the gap between the two ends of his head. The wonder: one whole, deep-bodied hammerhead whose broad curved head IS the compass (one end glows red, one white-blue,
both fading softly into him), thin arcs of field light bow from end to end, and the black iron of the trench stands up on him as a long mane and in field lines along his back.
Face: two golden eyes at the ends of the bow, heavy kind lids, a small closed mouth far under it."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from electric_09_kit import *
K = Beast('electric_08'); GLOW = '#8f7bff'; F = Volt(K); g = np.random.default_rng(8); K.lift = .62
H = .90; Y = .80
K.swimmer([(1.00, Y, .16, .11), (.78, Y + .03, .25, .22), (.42, Y + .06, .31, .36), (.02, Y + .06, .31, .39), (-.45, Y + .05, .23, .29), (-.95, Y + .06, .12, .16), (-1.40, Y + .09, .058, .085), (-1.70, Y + .13, .040, .060)], H=H, head=(0, Y, 1.05), bones=6)
b = K.b
# ---- the head: one broad bow, arched in front, the ends a little swept back and rounded
ARC = even(catmull([V(0, Y + .02, 1.13), V(.28, Y + .022, 1.17), V(.56, Y + .03, 1.13), V(.82, Y + .04, 1.02), V(.98, Y + .045, .93)], 100), 30); AW = np.interp(np.linspace(0, 1, 30), [0, .35, .75, 1], [.275, .225, .185, .140])
for i in range(0, 28, 2): b.slab('head', ARC[i], ARC[i + 2], AW[i], AW[i + 2], V(0, 1, 0), .52, .06)
for s_ in (1, -1): b.cap('head', V(0, Y + .10, 1.00), V(.62 * s_, Y + .08, .99), .055, .030, .09); b.cap('head', V(.62 * s_, Y + .085, 1.02), V(.93 * s_, Y + .085, .97), .032, .050, .05)
b.cut('head', V(0, Y + .02, 1.43), V(.035, .12, .055), .05)
b.ell('head', V(0, Y + .03, .96), V(.24, .15, .28), .14); b.ell('jaw', V(0, Y - .10, .86), V(.18, .09, .24), .08); b.cut('jaw', V(0, Y - .105, 1.10), V(.14, .012, .19), .008)
# ---- fins: sickles that grow out of the body
def fin(bone, pts, chord, nrm, flat=.24):
    C = even(catmull([V(*q) for q in pts], 60), 12); R = np.interp(np.linspace(0, 1, 12), np.linspace(0, 1, len(chord)), chord)
    for i in range(11): T = unit(C[i + 1] - C[i]); n = V(*nrm); b.slab(bone, C[i], C[i + 1], R[i], R[i + 1], unit(n - T * (n @ T)), flat, .05 if i < 2 else .004)
    return C, R
K.pair('pf', 'body1', V(.25, Y - .18, .45))
d_, dr_ = fin('body2', [(0, Y + .30, .20), (0, Y + .68, .04), (0, Y + .98, -.24), (0, Y + 1.10, -.52)], [.22, .16, .085, .015], (1, 0, 0))
tu_, tur_ = fin('body5', [(0, Y + .12, -1.62), (0, Y + .42, -1.96), (0, Y + .76, -2.20), (0, Y + 1.00, -2.48)], [.13, .11, .070, .012], (1, 0, 0))
fin('body5', [(0, Y + .12, -1.64), (0, Y - .12, -1.86), (0, Y - .36, -1.98)], [.11, .07, .010], (1, 0, 0)); fin('body4', [(0, Y + .16, -.98), (0, Y + .34, -1.14), (0, Y + .38, -1.30)], [.09, .05, .008], (1, 0, 0))
pc_, pr_ = fin('pfR', [(.22, Y - .20, .46), (.56, Y - .38, .28), (.86, Y - .50, -.02), (1.06, Y - .52, -.34)], [.19, .15, .085, .012], (-.25, 1, 0))
b.cap('head', V(.70, Y + .13, 1.05), V(.99, Y + .14, .99), .030, .045, .03); b.cap('head', V(-.70, Y + .13, 1.05), V(-.99, Y + .14, .99), .030, .045, .03)
K.freeze()
EG = unit(V(.50, .20, .84)); ER = .092
EC, _ = kind_eye(K, F, V(.90, Y + .05, .98), EG, ER, ('#5a2c04', '#ffa81e', '#ffefaa'), lid=('#0c1c48', '#1c3c80', '#3466ac'), hi=46, lo=40, tilt=4, sink=.60, pupil=.50, look=(.38, .10, .92), iris_=.95, glow=.45)
# ---- iron sand: long soft blades that lie back along him like a mane, black at the root, violet at the point
F.fn('sand', lambda p, t, x, P, N: (lambda c: (c, .0008 * np.cos(x * 9), 0 * t + .55, hexc('#8f7bff')[None] * (smooth(.55, 1., t) * .55)[:, None]))(ramp(['#08071a', '#0f0d2c', '#1d174c', '#463590', '#b9a8ff'], np.clip(t * 1.05 + .08 * (1 - np.abs(x)), 0, 1))))
def card(p, d, n, L, w, bone, bend=0.):
    d = unit(d); n = unit(n - d * (n @ d)); q = np.cross(d, n); t = np.array([0, .34, .68]); sh = np.array([.80, 1., .55]); C = p + d * (t * L)[:, None] + n * (bend * L * t ** 2)[:, None] - V(0, .16, 0) * (L * t ** 2)[:, None]; x = np.array([-1., 0, 1]); v = (C[:, None] + q[None, None] * (sh[:, None] * x[None] * w)[..., None] - n[None, None] * (.3 * w * np.abs(x)[None] * sh[:, None])[..., None]).reshape(-1, 3); v = np.vstack([v, p + d * L + n * bend * L - V(0, .16, 0) * L])
    f = np.vstack([gridf(3, 3), [[6, 7, 9], [7, 8, 9]]]); m = f[0]
    if np.cross(v[m[1]] - v[m[0]], v[m[2]] - v[m[0]]) @ n < 0: f = f[:, ::-1]
    for k_, f_ in enumerate((f, f[:, ::-1])): F.mesh(v + n * (.0015 if k_ == 0 else 0), f_, 'sand', np.r_[np.repeat(t, 3), 1.], np.r_[x, x, x, 0.], bone, False)
bz = lambda z: 'body0' if z > .62 else 'body1' if z > .18 else 'body2' if z > -.28 else 'body3' if z > -.85 else 'body4' if z > -1.35 else 'body5'
for k, off in enumerate((0., -.7, .7, -1.5, 1.5)):      # the mane along the ridge
    zs = np.linspace(.86 - .08 * abs(off), -1.45 + .3 * abs(off), 46 if k == 0 else 30)
    for i, z in enumerate(zs):
        t = i / (len(zs) - 1); p, n = K.hit(V(0, Y + .05, z), unit(V(off * .30, 1, 0)), 1.2); L = np.interp(t, [0, .12, .32, .62, 1], [.26, .56, .74, .56, .34]) * (1 - .30 * abs(off)) * g.uniform(.82, 1.15)
        card(p - n * .012, V(off * .16 + g.normal(0, .03), .50 - .20 * abs(off) + g.normal(0, .04) + .14 * np.sin(i * .45), -1), V(1, off * -.3, 0), L * g.uniform(.85, 1.15), .022, bz(z), .08 * np.sin(i * .45))
for sg in (1, -1):      # field lines of filings standing along the back, bowing down and in again
    for a0, a1, z0, z1 in ((24, 58, .84, -.95), (20, 88, .90, -.70)):
        n_ = 36
        for i in range(n_):
            t = i / (n_ - 1); z = lerp(z0, z1, t); a = np.radians(lerp(a0, a1, np.sin(np.pi * t) ** .8)); p, n = K.hit(V(0, Y + .05, z), V(sg * np.sin(a), np.cos(a), 0), 1.2)
            card(p - n * .008, unit(n * .55 + V(0, .1, -1)), unit(np.cross(n, V(0, 0, 1))), .070 + .085 * np.sin(np.pi * t), .011, bz(z), .05)
def fringe(C, R, back, n_, L0, bone, up, mirror=False):      # the trailing edge of a fin dissolves into blades of sand
    at = lambda Q, u: np.array([np.interp(u, np.arange(12), Q[:, q]) for q in range(3)])
    for i in range(n_):
        t = .12 + .86 * i / (n_ - 1); p = at(C, t * 11); r = np.interp(t * 11, np.arange(12), R); T = unit(at(C, min(11, t * 11 + 1)) - at(C, max(0, t * 11 - 1))); bk = unit(V(*back) - T * (V(*back) @ T))
        for j in range(2):
            d = unit(bk * g.uniform(.55, .9) + T * g.uniform(.6, 1.0)); p_ = p + bk * r * g.uniform(.25, .7) + T * g.uniform(-.03, .03); L = L0 * (.45 + .7 * np.sin(np.pi * t * .9)) * g.uniform(.65, 1.25)
            for sg in (1, -1)[:2 if mirror else 1]: card(p_ * V(sg, 1, 1), d * V(sg, 1, 1), V(*up) * V(sg, 1, 1), L, .017, (bone[:-1] + ('R' if sg > 0 else 'L')) if mirror else bone, .05)
fringe(d_, dr_, (0, -.15, -1), 16, .36, 'body2', (1, 0, 0)); fringe(tu_, tur_, (0, -.25, -1), 14, .34, 'body5', (1, 0, 0)); fringe(pc_, pr_, (0, 0, -1), 12, .24, 'pfR', (0, 1, 0), True)
# ---- the field between the two ends: a few thin arcs of light, nothing more
def arcp(u, v):
    x = np.abs(u * 2 - 1); c = ramp(['#ff6a5a', '#c78cff', '#e8e4ff', '#a8c8ff', '#f4fbff'], v); a = (np.exp(-(x / .16) ** 2) + .30 * np.exp(-(x / .6) ** 2)) * smooth(0, .10, v) * smooth(1, .90, v) * (.75 + .25 * np.sin(v * 37) ** 2); return c, c * .9, np.clip(a, 0, 1)
F.glass('arcs', arcp, 512)
for rise, fwd, w_ in ((.42, .10, .020), (.56, -.10, .014)):
    a, c = ARC[-1] + V(0, .06, 0), ARC[-1] * V(-1, 1, 1) + V(0, .06, 0)
    C = even(catmull([c, V(-.80, Y + rise * .80, 1.05 + fwd * .65), V(-.40, Y + rise, 1.10 + fwd), V(0, Y + rise * 1.08, 1.14 + fwd), V(.40, Y + rise, 1.10 + fwd), V(.80, Y + rise * .80, 1.05 + fwd * .65), a], 90), 40)
    F.ribbon('arcs', C, w_, 'head', cross=2)
# ---- skin: deep blue back, pale belly with a clean border, gills, the two ends of the compass, the field as lines of light
yb = lambda P: (P[:, 1] - Y - .05) / np.interp(P[:, 2], [-1.7, -1.4, -.95, -.45, .02, .42, .78, 1.0], [.06, .085, .16, .29, .39, .36, .22, .11])
def belly(A, N, q, P): v = yb(P) + .08 * np.sin(P[:, 2] * 4.2) + .07 * (noise3(P, 6., 3) - .5); on = smooth(-.14, -.34, v); head = P[:, 2] > .88; on = np.where(head, smooth(.0, -.45, N[:, 1]), on) * smooth(.62, .45, A[:, 0]); return on, ramp(['#f0cbb8', '#fff1e2'], np.clip(.5 - v, 0, 1)), 0.
def deep(A, N, q, P): return smooth(.25, .85, yb(P) + .25 * (noise3(P, 5., 3) - .5)) * smooth(.55, .40, A[:, 0]), hexc('#112a63'), 0.
def spots(A, N, q, P): return smooth(.68, .76, noise3(P, 30., 2)) * smooth(-.1, .3, yb(P)) * .30 * (P[:, 2] < .8), hexc('#5f9cd8'), .08
def gills(A, N, q, P):
    z = P[:, 2] + .12 * ((P[:, 1] - Y) / .25) ** 2; y = P[:, 1] - Y; d = np.min([np.abs(z - z0) for z0 in (.80, .73, .66, .59, .52)], 0); return smooth(.016, .005, d) * smooth(.19, .09, np.abs(y + .03)) * (A[:, 0] > .12) * (A[:, 0] < .36), hexc('#0a1636'), 0.
def field(A, N, q, P):
    z, y = P[:, 2], P[:, 1] - Y; flank = smooth(.10, .17, A[:, 0]) * (A[:, 0] < .40) * smooth(.62, .40, z) * smooth(-1.45, -1.0, z); d = np.min([np.abs(y - (y0 + a * np.sin(np.clip((z - .5) * -1.9, 0, np.pi)))) for y0, a in ((-.02, .085), (-.06, -.030))], 0)
    return smooth(.018, .006, d) * flank, ramp(['#8f7bff', '#e4e0ff'], np.clip(1 - d / .012, 0, 1)), .85
def ends(A, N, q, P):      # the two poles: colour that fades softly into the blue, no edge anywhere
    w = noise3(P, 7., 3) - .5; x = A[:, 0] + .10 * w; on = smooth(.22, .92, x) * smooth(.50, .80, P[:, 2]); return on, np.where(P[:, :1] > 0, ramp(['#3f7cd0', '#6fb0f4', '#b4dcff', '#e4f4ff'], smooth(.30, .98, x)), ramp(['#53267a', '#b02a5a', '#f0403a', '#ff8a58'], smooth(.30, .98, x))), .45 * smooth(.45, .95, x)
def crown(A, N, q, P): return smooth(.35, .80, N[:, 1] + .2 * (noise3(P, 6., 3) - .5)) * smooth(.75, .95, P[:, 2]) * smooth(.75, .30, A[:, 0]), hexc('#122b66'), 0.
def needle(A, N, q, P):    # a needle of light lying IN the skin of the brow, warm to one side and cool to the other, and the little marks of a dial along the top edge
    y = P[:, 1] - Y; x = A[:, 0]; front = smooth(.30, .65, N[:, 2]) * smooth(.95, 1.05, P[:, 2])
    nd = smooth(1.15, .55, np.abs(y - .100 + .022 * (x / .5) ** 2) / np.maximum(.002, .019 * (1 - x / .56))) * (x < .55)
    k = np.abs((x / .095 + .5) % 1 - .5) * .095; tk = smooth(.010, .004, np.hypot(k, (y - .135 + .05 * (x / .6) ** 2) * 1.3)) * .55 * (x < .64) * (x > .05)
    on = np.maximum(nd, tk) * front; c = np.where(P[:, :1] > 0, mix(hexc('#ffffff'), hexc('#8fd0ff'), smooth(.0, .5, x)), mix(hexc('#fff2c0'), hexc('#ff6a2a'), smooth(.0, .4, x))); return on * .65, c, .35
def line(A, N, q, P):      # a wide soft smile across the front of the bow, and warm cheeks at its corners
    y = P[:, 1] - Y; x = A[:, 0]; front = smooth(.25, .6, N[:, 2]) * smooth(.95, 1.05, P[:, 2]); c0 = -.012 + .055 * (x / .34) ** 2; end = smooth(.36, .31, x); sm = smooth(.024, .011, np.abs(y - c0)) * end; lip = smooth(.030, .012, np.abs(y - c0 + .042)) * smooth(.30, .18, x); on = np.maximum(sm, lip * .85) * front; return on, np.where((sm > .4)[:, None], hexc('#1c0f30'), hexc('#ffb4a8')), 0.
def cheek(A, N, q, P): y = P[:, 1] - Y; return smooth(1.3, .3, np.linalg.norm(np.c_[(A[:, 0] - .43) / .10, (y + .012) / .045], axis=1)) * smooth(.95, 1.05, P[:, 2]) * .65, hexc('#ff8aa8'), .12
K.coat('#1d4488', '#2b68ac', '#f6ddcc', 'scales', .030, .9, marks=[deep, spots, belly, gills, field, crown, ends, cheek, needle, line], tone=.14, gap=.25, mouthc='#2a1424')
K.pose = {'body1': [.12, .08, -.24], 'head': [.12, .08, -.08], 'jaw': [.03, 0, 0], 'body2': [0, -.08, 0], 'body3': [.0, -.16, 0], 'body4': [.02, -.20, 0], 'body5': [.02, -.18, 0], 'pfR': [0, 0, .10], 'pfL': [0, 0, -.04]}
wonder(K, trace='sparks', power=(0, Y + .1, 1.25), reach=.6)
from solid import solid; solid(K)
print('tris parts', sum(len(q_[0][1]) * (2 if q_[3] else 1) for q_ in K.parts))
F.save(res=.0125, tris=15000)
import json; J_ = json.load(open(sys.argv[1] + '.json')); J_['H'] = 1.9; J_['hc'] = [0., Y, 1.15]; json.dump(J_, open(sys.argv[1] + '.json', 'w'))
