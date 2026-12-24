"""ELECTRIC 8. GAUSSMAW, the compass of the trench (DRAFT of the redesign).
Power: the gap between the two ends of his head. The wonder: one whole, deep-bodied hammerhead whose broad curved head IS the compass (one end glows red, one white-blue,
both fading softly into him), thin arcs of field light bow from end to end, and the black iron of the trench stands up on him as a long mane and in field lines along his back.
Face: two calm golden eyes set into the ends, heavy noble lids, the closed shark mouth under the head."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from electric_09_kit import *
K = Beast('electric_08'); GLOW = '#8f7bff'; F = Volt(K); g = np.random.default_rng(8); K.lift = .62
H = .90; Y = .80
K.swimmer([(1.00, Y, .23, .17), (.78, Y + .03, .31, .29), (.42, Y + .07, .38, .45), (.02, Y + .08, .37, .49), (-.45, Y + .06, .27, .35), (-.95, Y + .06, .14, .19), (-1.40, Y + .09, .066, .095), (-1.70, Y + .13, .044, .065)], H=H, head=(0, Y, 1.05), bones=6)
b = K.b
# ---- the head: a thick bow, gently curved, thickest in the middle, one strong neck into the body
ARC = even(catmull([V(0, Y, 1.20), V(.22, Y + .004, 1.19), V(.43, Y + .012, 1.12), V(.60, Y + .022, 1.01), V(.69, Y + .03, .90)], 100), 30); AW = np.interp(np.linspace(0, 1, 30), [0, .35, .75, 1], [.265, .215, .150, .105])
for i in range(0, 28, 2): b.slab('head', ARC[i], ARC[i + 2], AW[i], AW[i + 2], V(0, 1, 0), .56, .07)
b.ell('head', V(0, Y + .04, .98), V(.33, .205, .32), .16); b.ell('head', V(0, Y + .06, .72), V(.33, .30, .36), .16); b.ell('jaw', V(0, Y - .075, .90), V(.22, .10, .27), .10)
for s_ in (1, -1): b.cap('head', V(.30 * s_, Y + .135, 1.10), V(.66 * s_, Y + .095, .98), .055, .042, .07)      # one calm brow running out into each end
# ---- fins: sickles that grow out of the body
def fin(bone, pts, chord, nrm, flat=.24):
    C = even(catmull([V(*q) for q in pts], 60), 12); R = np.interp(np.linspace(0, 1, 12), np.linspace(0, 1, len(chord)), chord)
    for i in range(11): T = unit(C[i + 1] - C[i]); n = V(*nrm); b.slab(bone, C[i], C[i + 1], R[i], R[i + 1], unit(n - T * (n @ T)), flat, .05 if i < 2 else .004)
    return C, R
K.pair('pf', 'body1', V(.25, Y - .18, .45))
d_, dr_ = fin('body2', [(0, Y + .34, .26), (0, Y + .86, .10), (0, Y + 1.22, -.20), (0, Y + 1.36, -.56)], [.28, .20, .105, .015], (1, 0, 0))
tu_, tur_ = fin('body5', [(0, Y + .12, -1.62), (0, Y + .42, -1.96), (0, Y + .76, -2.20), (0, Y + 1.00, -2.48)], [.13, .11, .070, .012], (1, 0, 0))
fin('body5', [(0, Y + .12, -1.64), (0, Y - .12, -1.86), (0, Y - .36, -1.98)], [.11, .07, .010], (1, 0, 0)); fin('body4', [(0, Y + .16, -.98), (0, Y + .34, -1.14), (0, Y + .38, -1.30)], [.09, .05, .008], (1, 0, 0))
pc_, pr_ = fin('pfR', [(.26, Y - .24, .50), (.62, Y - .50, .38), (.92, Y - .72, .08), (1.06, Y - .80, -.36)], [.27, .22, .125, .014], (-.25, 1, 0))
K.freeze()
EG = unit(V(.62, .04, .78)); ER = .108
EC, _ = kind_eye(K, F, V(.54, Y + .035, .95), EG, ER, ('#5a2c04', '#ffa81e', '#ffefaa'), lid=('#0c1c48', '#1c3c80', '#3466ac'), hi=18, lo=32, tilt=6, sink=.72, pupil=.44, look=(.44, .06, .90), iris_=1.08, glow=.6)
# ---- iron sand: long soft blades that lie back along him like a mane, black at the root, violet at the point
F.fn('sand', lambda p, t, x, P, N: (lambda c: (c, .0008 * np.cos(x * 9), 0 * t + .55, hexc('#8f7bff')[None] * (smooth(.55, 1., t) * .55)[:, None]))(ramp(['#08071a', '#0f0d2c', '#1d174c', '#463590', '#b9a8ff'], np.clip(t * 1.05 + .08 * (1 - np.abs(x)), 0, 1))))
def card(p, d, n, L, w, bone, bend=0.):
    d = unit(d); n = unit(n - d * (n @ d)); q = np.cross(d, n); t = np.array([0, .34, .68]); sh = np.array([.80, 1., .55]); C = p + d * (t * L)[:, None] + n * (bend * L * t ** 2)[:, None] - V(0, .16, 0) * (L * t ** 2)[:, None]; x = np.array([-1., 0, 1]); v = (C[:, None] + q[None, None] * (sh[:, None] * x[None] * w)[..., None] - n[None, None] * (.3 * w * np.abs(x)[None] * sh[:, None])[..., None]).reshape(-1, 3); v = np.vstack([v, p + d * L + n * bend * L - V(0, .16, 0) * L])
    f = np.vstack([gridf(3, 3), [[6, 7, 9], [7, 8, 9]]]); m = f[0]
    if np.cross(v[m[1]] - v[m[0]], v[m[2]] - v[m[0]]) @ n < 0: f = f[:, ::-1]
    for k_, f_ in enumerate((f, f[:, ::-1])): F.mesh(v + n * (.0015 if k_ == 0 else 0), f_, 'sand', np.r_[np.repeat(t, 3), 1.], np.r_[x, x, x, 0.], bone, False)
bz = lambda z: 'body0' if z > .62 else 'body1' if z > .18 else 'body2' if z > -.28 else 'body3' if z > -.85 else 'body4' if z > -1.35 else 'body5'
for k, off in enumerate((0., -.45, .45, -.9, .9)):      # one soft crest from the brow to the back fin, every blade lying the same way as its neighbour
    n_ = 62 if k == 0 else 48; zs = np.linspace(1.12 - .10 * abs(off), -.42 + .1 * abs(off), n_)
    for i, z in enumerate(zs):
        t = i / (n_ - 1); p, n = K.hit(V(0, Y + .03, z), unit(V(off * .34, 1, 0)), 1.2); L = np.interp(t, [0, .2, .55, 1], [.16, .34, .46, .28]) * (1 - .34 * abs(off)) * (1 + .08 * np.sin(i * .5 + k))
        card(p - n * .012, V(off * .22, .98 - .30 * abs(off) + .12 * np.sin(i * .22), -1), V(1, off * -.3, 0), L, .024, bz(z), .14)
for sg in (1, -1):      # field lines of filings standing along the back, bowing down and in again
    for a0, a1, z0, z1 in ((20, 52, .86, -.62),):
        n_ = 44
        for i in range(n_):
            t = i / (n_ - 1); z = lerp(z0, z1, t); a = np.radians(lerp(a0, a1, np.sin(np.pi * t) ** .8)); p, n = K.hit(V(0, Y + .05, z), V(sg * np.sin(a), np.cos(a), 0), 1.2)
            card(p - n * .008, unit(n * .55 + V(0, .1, -1)), unit(np.cross(n, V(0, 0, 1))), .055 + .075 * np.sin(np.pi * t), .010, bz(z), .05)
def fringe(C, R, back, n_, L0, bone, up, mirror=False):      # the trailing edge of a fin dissolves into blades of sand
    at = lambda Q, u: np.array([np.interp(u, np.arange(12), Q[:, q]) for q in range(3)])
    for i in range(n_):
        t = .12 + .86 * i / (n_ - 1); p = at(C, t * 11); r = np.interp(t * 11, np.arange(12), R); T = unit(at(C, min(11, t * 11 + 1)) - at(C, max(0, t * 11 - 1))); bk = unit(V(*back) - T * (V(*back) @ T))
        for j in range(2):
            d = unit(bk * g.uniform(.55, .9) + T * g.uniform(.6, 1.0)); p_ = p + bk * r * g.uniform(.25, .7) + T * g.uniform(-.03, .03); L = L0 * (.45 + .7 * np.sin(np.pi * t * .9)) * g.uniform(.65, 1.25)
            for sg in (1, -1)[:2 if mirror else 1]: card(p_ * V(sg, 1, 1), d * V(sg, 1, 1), V(*up) * V(sg, 1, 1), L, .017, (bone[:-1] + ('R' if sg > 0 else 'L')) if mirror else bone, .05)
fringe(d_, dr_, (0, -.15, -1), 18, .22, 'body2', (1, 0, 0))
# ---- skin: deep blue back, pale belly with a clean border, gills, the two ends of the compass, the field as lines of light
yb = lambda P: (P[:, 1] - Y - .05) / np.interp(P[:, 2], [-1.7, -1.4, -.95, -.45, .02, .42, .78, 1.0], [.065, .095, .19, .35, .49, .45, .29, .17])
def belly(A, N, q, P): v = yb(P) + .08 * np.sin(P[:, 2] * 4.2) + .07 * (noise3(P, 6., 3) - .5); on = smooth(-.14, -.34, v); head = P[:, 2] > .88; on = np.where(head, smooth(-.35, -.75, N[:, 1]), on) * smooth(.62, .45, A[:, 0]); return on, ramp(['#f0cbb8', '#fff1e2'], np.clip(.5 - v, 0, 1)), 0.
def deep(A, N, q, P): return smooth(.25, .85, yb(P) + .25 * (noise3(P, 5., 3) - .5)) * smooth(.55, .40, A[:, 0]), hexc('#112a63'), 0.
def spots(A, N, q, P): return smooth(.68, .76, noise3(P, 30., 2)) * smooth(-.1, .3, yb(P)) * .30 * (P[:, 2] < .8), hexc('#5f9cd8'), .08
def gills(A, N, q, P):
    z = P[:, 2] + .12 * ((P[:, 1] - Y) / .25) ** 2; y = P[:, 1] - Y; d = np.min([np.abs(z - z0) for z0 in (.66, .59, .52, .45, .38)], 0); return smooth(.016, .005, d) * smooth(.19, .09, np.abs(y + .03)) * (A[:, 0] > .14) * (A[:, 0] < .44), hexc('#0a1636'), 0.
def field(A, N, q, P):      # the compass: field lines of light spots from the two ends back along the flanks, meeting at the tail
    z, y = P[:, 2], P[:, 1] - Y; on = 0 * z; R_ = np.interp(z, [-1.7, -1.4, -.95, -.45, .02, .42, .78, 1.0], [.065, .095, .19, .35, .49, .45, .29, .17])
    for h0, step, r_, ph in ((.06, .135, .042, 0.), (-.22, .115, .030, .5), (.36, .10, .024, .25)):
        yy = .05 + h0 * R_; dz = ((z / step + ph) % 1 - .5) * step; on = np.maximum(on, smooth(1.0, .55, np.hypot(dz, y - yy) / (r_ * np.clip(.45 + R_ * 1.4, 0, 1))))
    on *= smooth(1.04, .90, z) * smooth(-1.62, -1.40, z) * smooth(.04, .10, A[:, 0]); k = smooth(-.55, -1.45, z)[:, None]
    c = np.where(P[:, :1] > 0, hexc('#bfe4ff'), hexc('#ff6a50')); return on, mix(c, hexc('#e6c4ff'), k[:, 0]), .95
def ends(A, N, q, P):      # the two poles glow from inside, no edge anywhere
    w = noise3(P, 7., 3) - .5; x = A[:, 0] + .10 * w; on = smooth(.04, .60, x) * smooth(.40, .76, P[:, 2]); return on, np.where(P[:, :1] > 0, ramp(['#3f7cd0', '#6fb0f4', '#b4dcff', '#e4f4ff'], smooth(.14, .72, x)), ramp(['#53267a', '#b02a5a', '#f0403a', '#ff8a58'], smooth(.14, .72, x))), .70 * smooth(.18, .68, x)
def mouth(A, N, q, P):     # under the head, a natural shark's curve, closed
    zc = 1.20 - 1.35 * A[:, 0] ** 2; on = smooth(.030, .014, np.abs(P[:, 2] - zc)) * smooth(.33, .27, A[:, 0]) * smooth(-.15, -.45, N[:, 1]) * (P[:, 1] < Y - .05); return on, hexc('#3a1830'), 0.
def crown(A, N, q, P): return smooth(.25, .75, N[:, 1] + .2 * (noise3(P, 6., 3) - .5)) * smooth(.55, .80, P[:, 2]) * smooth(.62, .15, A[:, 0]), hexc('#122b66'), 0.
F.fn('tooth', lambda p, t, x, P, N: (mix(np.tile(hexc('#e8dccc'), (len(t), 1)), hexc('#ffffff'), t), 0 * t, 0 * t + .35, np.zeros((len(t), 3))))
for x in (.045, .115, .180):      # three small teeth a side, just showing under the upper lip
    z = 1.20 - 1.35 * x * x - .008; p_ = K.hit(V(x, Y - .02, z), V(0, -1, 0), .8)[0]; F.tube([p_ + V(0, .012, 0), p_ + V(0, -.008, .002), p_ + V(0, -.024, .003)], [.014, .009, .001], 'tooth', 'head', seg=5, m=3, mirror=True)
K.coat('#1d4488', '#2b68ac', '#f2e2da', 'scales', .030, .9, marks=[deep, spots, belly, gills, crown, ends, field, mouth], tone=.14, gap=.25, mouthc='#2a1424')
K.pose = {'root': [-.07, 0, 0], 'body1': [.02, .02, -.06], 'head': [-.04, .20, -.03], 'jaw': [.04, 0, 0], 'body2': [0, -.14, 0], 'body3': [.02, -.24, 0], 'body4': [.02, -.26, 0], 'body5': [.02, -.22, 0], 'pfR': [0, 0, .16], 'pfL': [0, 0, -.12]}
wonder(K, trace='sparks', power=(0, Y + .1, 1.25), reach=.6)
from solid import solid; solid(K)
print('tris parts', sum(len(q_[0][1]) * (2 if q_[3] else 1) for q_ in K.parts))
F.save(res=.0125, tris=15000)
import json; J_ = json.load(open(sys.argv[1] + '.json')); J_['H'] = 1.9; J_['hc'] = [0., Y, 1.15]; json.dump(J_, open(sys.argv[1] + '.json', 'w'))
