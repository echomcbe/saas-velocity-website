"""EARTH 9. CAPRICANYON, the King of the Ledge: a canyon at evening that got up and climbed on when there was no wall left.
ONE IDEA: it climbs the empty air. A ledge of rose salt grows under every hoof just in time and crumbles behind it.
Impossible body: the coat is canyon wall, layer on layer; from the knees down the wall has turned to clear salt. The horns are two whole rings of cut rose salt, and an evening sun was shut in them.
What cannot be: the stair of ledges with nothing under it. Outline: a steep diagonal climber, small proud head between two enormous rings.
Power: the horns, the shut-in evening shines out through every layer; salt ledges and red towers grow where it looks (Horn Echo, Top of the World).
Ring: each horn closes on itself. Motif: the layer (horn, coat, legs, ledges). 45 canyon red and violet / 35 salt rose / 20 apricot light. Differs from all others of the class: the only one off the ground, the only clear stone, slender."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
GLOW = '#ffb27a'
H = .60; S, L = 1.10, .47
K = Rock('earth_09'); K.shade = (.60, .40, .52)
eyes_with(iris=(.02, -.10, .74), pupil=(.62, .20), edge=.06)
# ================================================================ salt
def salt(P, N, x):      # opaque salt: legs, hooves, ledges, back
    A = P; i = np.floor(x / 2 + 1e-4); u = np.clip(x - 2 * i, 0, 1); w = noise3(A, 6., 3) - .5; g = noise3(A, 38., 3) - .5; k = np.clip(.52 + .5 * (h01(i, 2) - .5) + .75 * w + .30 * g + .22 * N[:, 1], 0, 1); c = ramp(['#8a2f6a', '#d6507e', '#ff8f94', '#ffc3b0', '#fff0e4'], k); y = A[:, 1] / .030 + 1.2 * w; b = np.abs((y % 1) - .5) * 2; c = c * (1 - .16 * smooth(.75, 1., b))[:, None]
    ed = smooth(.24, .02, u + .22 * g); c = mix(c, X('#fff4ea'), ed * .75); s = smooth(.2, .95, u) * .22 + .20 * smooth(.2, -.8, N[:, 1]); return c, .002 * g - .0015 * smooth(.75, 1., b), np.full(len(P), .42), X('#ff8a70') * s[:, None]
def clear0(P, N, x):
    A = absx(P); i = np.floor(x / 2 + 1e-4); u = np.clip(x - 2 * i, 0, 1); g = noise3(A, 30., 3) - .5; k = h01(i, 4); c = mix(X('#f0507e'), X('#ff9a8a'), smooth(.3, .8, k + .8 * g)); ed = smooth(.30, .03, u + .15 * g); c = mix(c, X('#ffe0d2'), ed * .8); al = np.clip(.30 + .20 * k + .38 * ed + .5 * g, .12, .9); return c, .002 * g, al, c * (.10 + .12 * ed)[:, None]
# ================================================================ body: lean, high in the shoulder, long neck
class _: pass
HOOF = []
def hoof(bone, j, k=1., g=1.): HOOF.append((bone, V(*j)))
K.hoof = hoof
NK = [(0, S * .95, L + .02), (0, S * 1.13, L + .17), (0, S * 1.30, L + .28)]
K.quad(S=S, L=L, H=H, neck=NK, head=(0, S * 1.30 + .09, L + .39), nr=(.205, .155, .128), limb=1.50, wide=1.02, deep=1.08, waist=.90, hoof=True, stance=.95, tail=[(0, S * .97, -L - .16), (0, S * 1.04, -L - .24), (0, S * 1.12, -L - .27), (0, S * 1.18, -L - .26), (0, S * 1.22, -L - .23), (0, S * 1.25, -L - .19)], tr=(.045, .040, .034, .026, .018, .008))
K.b.ell('chest', [0, S * .96, L * .35], [.085, .085, .20], .09)      # the high withers
m0 = K.mouth; K.mouth = lambda y, z0, z1, o, half, ang: m0(y - .004, z0 + .05, z1, .0008, .11, -3., bow=.065)      # an animal's mouth: a thin split that falls towards the corners
K.long(ml=.72, mw=.86, deep=.92, brow=1.25, nose=.95, cheek=1.05); h = K.h; b = K.b
K._c('head', (0, .115, .10), (0, .045, .40), .050, .040, .05); K._e('head', (.085, .115, .02), (.075, .070, .085), .05)      # bridge of the nose, sockets for the horns
K.nos = []; K.freeze(); ED = unit(V(.84, .10, .50)); p, n = K.hit(h(0, .036, .125), ED, .5); EO = (p - K.hc) / H
b.cut('head', h(*(EO + ED * .012)), V(.095, .030, .075) * H, .030 * H, align(ED)); b.ell('head', h(*(EO - ED * .040)), V(.090, .046, .074) * H, .012 * H, align(ED))
EYES['king'] = [(-1.06, -.16), (-.60, .18), (.0, .26), (.60, .22), (1.08, -.02), (.80, -.30), (.30, -.50), (-.25, -.54), (-.76, -.38)]
K.look('king', at=tuple(EO - ED * .004), look=tuple(ED), size=.104, top='#6a2a90', low='#ffb45a', tilt=-2, lid=.034, glow=.3, lash='#3a1a30', pupil='#12040f')
K.ear((.135, .030, -.085), (.335, -.085, -.175), .088, face=(.25, -.25, 1), mid=.05)
K.freeze()
# ================================================================ the coat hangs in ledges, each tier a layer of the canyon
BANDS = [('t1', ['#a8382c', '#e8734a', '#ffb88a']), ('t2', ['#c88a5a', '#f6c890', '#fff0d2']), ('t3', ['#6a2030', '#b03a3a', '#e8785a']), ('t4', ['#4a1c4a', '#8a2f5a', '#d0607a']), ('t5', ['#b06038', '#f0a060', '#ffd8a0']), ('t6', ['#341a4a', '#6a2f7a', '#a860a0'])]
for n_, c_ in BANDS: K.pal(n_, c_, rough=.85)
K.pal('crest', ['#b04038', '#f0a070', '#fff0d6'], rough=.8); bl = K.bline; nm = lambda t: 'chest' if t < .42 else 'spine' if t < .70 else 'hips'
def band(P, N):      # layers of the canyon run through the coat from throat to haunch
    y = (P[:, 1] + .10 * (noise3(P, 2.6, 2) - .5) - .12 * np.clip(P[:, 2], -.6, .8)) / .085; i = np.floor(y).astype(int); return np.where(P[:, 1] < S * .70, np.where(i % 2 == 0, 't6', 't4'), np.array(['t1', 't2', 't3', 't5', 't4', 't1', 't5'])[i % 7])
K.pelt((0, S * .55, -L - .42), (.42, S * 1.42, L + .48), lambda P, N: (np.linalg.norm(P - K.hc, axis=1) > .25 * H) & ~((P[:, 1] > K.hc[1] - .16) & (P[:, 2] > K.hc[2] - .24)) & (P[:, 1] > S * .67 - .06 * (P[:, 2] < 0)) & ~((P[:, 1] < S * .72) & (P[:, 2] > L + .12)), lambda P, N: np.c_[0 * P[:, 0], -.42 - .75 * smooth(.95, -.1, N[:, 1]), np.full(len(P), -.85)], lambda P, N: (.11 + .06 * smooth(.5, -.4, N[:, 1]) + .035 * noise3(P, 5., 2)) * np.where(P[:, 1] < S * .78, .75, 1.), .031, band, lift=.12, width=.135, sag=.22, m=5, sway=.22)
def onleg(P):      # close to a shin
    d = np.full(len(P), 9.)
    for c_ in (K.fr, K.bk):
        for a_, b_ in zip(c_[1:-1], c_[2:]): a_, b_ = V(*a_), V(*b_); u = b_ - a_; A_ = np.c_[np.abs(P[:, 0]), P[:, 1:]]; t = np.clip((A_ - a_) @ u / (u @ u), 0, 1); d = np.minimum(d, np.linalg.norm(A_ - a_ - u * t[:, None], axis=1))
    return d
K.pelt((0, .09, -L - .45), (.45, .50, L + .50), lambda P, N: (P[:, 1] > .095) & (P[:, 1] < .42) & (onleg(P) < .10), lambda P, N: np.c_[N[:, 0] * .12, np.full(len(P), -1.), N[:, 2] * .12], lambda P, N: np.interp(P[:, 1], [.10, .25, .42], [.085, .095, .055]), .026, lambda P, N: np.where(P[:, 1] < .24, 't2', np.where(noise3(P, 9., 2) > .5, 't1', 't3')), lift=.14, width=.14, sag=.1, m=4, sway=.1)      # fur boots down to the fetlock
K.around([V(*q) for q in K.tail], [.3, .55, .8], [0, 1.2, 2.4], .12, .016, 'tail2', 't2', out=(0, .3, -.4))
# ================================================================ painting: canyon wall, evening above and violet dusk below
LC = np.array([X(q) for q in ('#e8734a', '#ffd2a0', '#c2402f', '#f29a62', '#a83248', '#ffe6c4', '#d85a40', '#8a2c5a', '#f0b080', '#c84a4a')])
def wall(A, N, q, P):
    w = noise3(A, 3.2, 3) - .5; y = (A[:, 1] + .16 * w + .10 * A[:, 2] + .03 * np.sin(A[:, 2] * 9)) / .062; i = np.floor(y); u = y - i; wd = .55 + .4 * h01(i, 6); m = len(LC); c = LC[(h01(i, 1) * 997).astype(int) % m]; c2 = LC[(h01(i, 9) * 997).astype(int) % m]; c = mix(c, c2, smooth(wd, wd + .06, u)); low = smooth(1.00, .62, A[:, 1] + .08 * w); c = mix(c, ramp(['#4a1c34', '#7a3040', '#a85a4a', '#d89a78'], np.clip(.45 + .3 * N[:, 1] + 1.1 * w + .8 * smooth(.45, .10, A[:, 1]), 0, 1)), low); up = smooth(.2, .9, N[:, 1]); c = mix(c, X('#ffd9ae'), up * .35)
    return np.ones(len(A)), c * (1 + .3 * (noise3(A, 40., 2) - .5))[:, None], 0
def face(A, N, q, P):
    x = np.abs(q[:, 0]); m = smooth(-.30, -.12, q[:, 2]) * smooth(-.36, -.24, q[:, 1]); z = q[:, 2]; t = np.clip(.15 + z * 1.25 + .3 * (noise3(A, 9., 3) - .5), 0, 1); c = ramp(['#a83a34', '#c85a42', '#dc8458', '#e8ac7a', '#d8a080'], t); ch = smooth(.02, -.12, q[:, 1]); c = mix(c, X('#8a3260'), ch * smooth(.45, .1, z) * .55); return m, c * (1 + .22 * (noise3(A, 60., 2) - .5))[:, None], 0
eo = V(*EO); 
marks = [wall, face, K.m_head('#5a2030', eo, (.105, .058, .098), .45), K.m_head('#5a2038', (0, -.070, .50), (.070, .036, .07), .5), K.m_line('#3a1030', [(.018, -.095, .535), (.024, -.066, .53), (.044, -.050, .51)], .009, head=True)]
K.coat('#e8734a', '#c2503a', '#8a2f62', tex='fur', size=.045, relief=.55, marks=marks, tone=.16, gap=.35, mouthc='#5a2a30', nose='#6a2448', rough=.85)
# ================================================================ clear horns: a stack of cut layers, the evening inside
E_ = unit(V(.74, 0, -.67)); U_ = unit(V(.34, 1, -.10)); P0 = V(.115, .085, -.085)
def arc(t):
    t = np.maximum(t, 0.); a = np.radians(-14 + 318 * t); R = .80 * (1 - .24 * t); c = P0 + E_ * .74 + U_ * .20; return c + (-E_) * (np.cos(a) * R)[..., None] + U_ * (np.sin(a) * R)[..., None]
hr = lambda t: .178 * (1 - .66 * np.maximum(t, 0) ** 1.25) + .004
def frame(t): e = 1e-3; T = unit(arc(t + e) - arc(t - e)); out = unit(V(1, 0, 0) - T * T[0]); return T, out, np.cross(T, out)
C = np.array([h(*arc(t)) for t in np.linspace(0, 1, 120)]); rg = np.random.default_rng(4); TS = .215; SC_ = h(*arc(TS)); SR = hr(TS) * H * .74      # TS: where the low sun stands
def where(P): A = absx(P); return A, cKDTree(C).query(A)[1] / 119.
def bands(t, w, bright):      # three bold bands: violet at the foot, apricot round the sun, rose to the tip; each breaks into a lighter and a darker layer
    V3 = [('#5a2a9a', '#8a4ac8'), ('#ff9a4a', '#ffc67a'), ('#e83a6e', '#ff7a98')]; q = t + .008 * w; i = (q > .135).astype(int) + (q > .44); ly = h01(np.floor(q * 15.5), 5) > .5; c = np.array([[X(a), X(b)] for a, b in V3])[i, ly.astype(int)]; return mix(c, X('#b02a80'), smooth(.86, 1., t) * .7) * bright
def clear(P, N, x):      # thick clear layers, a milky step where the next one begins; round the sun the salt is as clear as air
    A, t = where(P); w = noise3(A, 9., 3) - .5; f_ = noise3(A * V(1, 3, 1), 30., 2) - .5; ed = smooth(.45, 1., x); c = mix(bands(t, w, 1.), X('#fff0e4'), ed * .72); sd = np.linalg.norm(A - SC_, axis=1) / SR; near = smooth(2.1, 1.0, sd); al = np.clip(.40 + .16 * w + .45 * ed + .12 * f_, .2, .9) * (1 - .86 * near); return c, .003 * w, al, c * (.10 + .10 * ed)[:, None] + X('#ffb040') * (smooth(3.6, .9, sd) * .35)[:, None]
n_, m_, nl = 240, 21, 13; tt = np.linspace(0, 1, n_); st0 = np.cumsum(np.r_[0, rg.uniform(.7, 1.5, nl)]); st0 = st0 / st0[-1]; k_ = np.clip(np.searchsorted(st0, tt, side='right') - 1, 0, nl - 1); fr0 = (tt - st0[k_]) / (st0[k_ + 1] - st0[k_]); prof = 1.17 - .30 * fr0 ** .75; prof = np.convolve(np.pad(prof, 1, 'edge'), np.ones(3) / 3, 'valid'); prof *= np.clip((1 - tt) / .05, .03, 1) ** .55 * np.interp(tt, [0, .05], [.70, 1.]); an_ = np.arange(m_) / m_ * 6.283; v = []
for t, k, i in zip(tt, prof, k_): T, o, w = frame(t); q7 = (an_ + .5 * (i % 2)) % (6.283 / 7) - 6.283 / 14; v.append([h(*(arc(t) + (o * np.cos(a) * .88 + w * np.sin(a)) * hr(t) * k * z)) for a, z in zip(an_, .93 / np.cos(q7))])      # seven flat sides, turned a little from layer to layer
def evening(P, N, x):      # the horn is a canyon wall: bands of red, apricot and violet rock, and in every groove between them the low sun
    A, t = where(P); w = noise3(A, 8., 3) - .5; g = noise3(A, 45., 3) - .5; lay = t * 15.5 + .25 * w; u = lay % 1; i_ = np.floor(lay); HC = np.array([X(z_) for z_ in ('#7a2a34', '#a84432', '#c2603a', '#933048', '#b85040')]); c = HC[(h01(i_, 1) * 997).astype(int) % 5]; c = mix(c, X('#e8a070'), smooth(.45, .9, t) * .55); u2 = (lay * 3.0 + .6 * w) % 1; c = c * (1 - .28 * smooth(.75, 1., u2) + .35 * g)[:, None]; c = mix(c, X('#3a1830'), smooth(.35, .0, t) * .55); c = mix(c, X('#f4c8a4'), smooth(.84, 1., t)); gr = smooth(.90, .99, u) + smooth(.06, .0, u); c = mix(c, ramp(['#ff5a1a', '#ff8a28', '#ffc050'], np.clip(.5 + 1.6 * w, 0, 1)), np.clip(gr, 0, 1) * smooth(.95, .7, t)); gl = np.clip(gr, 0, 1) * smooth(.95, .7, t); return c, .010 * smooth(0, .8, u) - .006 * gr + .005 * g + .003 * smooth(.75, 1., u2), np.full(len(P), .62), c * (gl * .85 + .03)[:, None]
CT = np.linspace(.0, .985, 120); q = sweep([h(*arc(t)) for t in CT], [hr(t) * H * .72 * (1 + .13 * (1 - ((t * 15.5) % 1)) ** 2 - .05) * min(1., (1 - t) / .08 + .08) for t in CT], n=120, seg=14, up=(1, 0, 0)); K.put(q[0], q[1], .5, evening, 'head', True, hard=False)
def sun(P, N, x): return np.tile(X('#fff4c0'), (len(P), 1)), np.zeros(len(P)), np.full(len(P), .6), np.tile(X('#ffe28a') * 2.2, (len(P), 1))

for i in range(0):      # a crust of small salt crystals where the horn comes out of the brow
    a = i * 2.4; T, o, w = frame(.02); e = o * np.cos(a) + w * np.sin(a); k = rg.uniform(.035, .075); K.shard(h(*(arc(k) + e * hr(.03) * rg.uniform(.78, 1.0))), unit(e * rg.uniform(.5, 1.1) + T * .9), rg.uniform(.05, .125) * H, rg.uniform(.018, .034) * H, salt, 'head', True, sides=5, seed=i)
# ================================================================ legs of salt, split hooves
def shin(bone, a, c, r0, r1, seed, back):
    T = unit(c - a); fr = align(T, (0, 0, 1)); n = 7; an = (np.arange(n) + .3) / n * 6.283; rg = np.random.default_rng(seed); j = rg.uniform(.92, 1.1, n); lv = np.array([0, .10, .34, .42, .70, .78, 1.0]); rr = np.array([.70, 1.12, 1.0, 1.10, .96, 1.10, 1.02]) * np.interp(lv, [0, 1], [r0, r1]); l = np.linalg.norm(c - a); V_ = np.vstack([a + T * l * t + (np.outer(np.cos(an), fr[:, 0]) + np.outer(np.sin(an), fr[:, 2])) * (r * j)[:, None] for t, r in zip(lv, rr)]); f = [t for q_ in range(len(lv) - 1) for q in range(n) for t in ([q_ * n + q, q_ * n + (q + 1) % n, (q_ + 1) * n + q], [q_ * n + (q + 1) % n, (q_ + 1) * n + (q + 1) % n, (q_ + 1) * n + q])]; f = np.array(f); nn = np.cross(V_[f[:, 1]] - V_[f[:, 0]], V_[f[:, 2]] - V_[f[:, 0]]); mc = V_[f].mean(1); ax = a + np.outer((mc - a) @ T, T); f[((nn * (mc - ax)).sum(1) < 0)] = f[((nn * (mc - ax)).sum(1) < 0)][:, ::-1]
    m = V_[f].mean(1); n0 = len(V_); f2 = np.concatenate([np.c_[f[:, [0, 1]], np.arange(len(f)) + n0], np.c_[f[:, [1, 2]], np.arange(len(f)) + n0], np.c_[f[:, [2, 0]], np.arange(len(f)) + n0]]); K.put(np.vstack([V_, m]), f2, np.r_[np.full(n0, .08), np.full(len(m), .8)], salt, bone, True)
    for i, (t, L_) in enumerate(((.02, .13), (.10, .095), (.02, .10))): K.shard(a + T * l * t + fr[:, 0] * (i - 1) * r0 * .5 + V(0, 0, back * r0 * .6), V((i - 1) * .22, 1, back * .42), L_, .020, salt, bone, True, seed=seed + i)
fr_, bk_ = K.fr, K.bk
for bn_, a_, c_ in (('fcR', fr_[2], fr_[3]), ('bcR', bk_[2], bk_[3])): K.tuft(V(c_[0], .16, c_[2]), (0, -1, .1), V(0, 0, 1), .10, .055, bn_, 't2', .2, .05)
def hstone(P, N, x):
    A = absx(P); g = noise3(P, 50., 3) - .5; d = np.full(len(P), 9.)
    for bone_, j_ in HOOF: d = np.minimum(d, np.where(np.abs(A[:, 2] - j_[2] - .012) < .10, np.abs(A[:, 0] - abs(j_[0])), 9.))
    gl = smooth(.016, .006, d); c = ramp(['#140a14', '#32182a', '#6a3a44'], np.clip(.4 + .4 * N[:, 1] + g, 0, 1)); c = mix(c, X('#ffb04a'), gl); return c, .002 * g, np.full(len(P), .45), c * (gl * 1.1)[:, None]
for bone, j in HOOF:
    for sx in (-1, 1): K.poly_slab([(-.030, -.048), (.024, -.052), (.032, .0), (.026, .048), (.004, .074), (-.022, .048)] * V(sx, 1), .0, .078, hstone, bone, True, o=(j[0] + sx * .034, .0, j[2] + .012), bevel=.35, tilt=(0, -.22), taper=-.12, frame=rot(0, sx * 9))
for t_ in np.linspace(.04, .98, 13):      # the ridge
    p, T, n = K.aim(bl, t_, 0.); s_ = np.sin(np.pi * (.15 + .75 * t_)) * (1 if int(t_ * 12 + .5) % 2 else .66); K.shard(p - n * .015, n * 1. - T * -.0 + unit(T) * .8, .165 * s_, .030 * (.6 + .5 * s_), salt, nm(t_), False, seed=int(t_ * 100), flat=.7)
K.pal('root', ['#5a2450', '#a8485e', '#f0b48a', '#fff0dc'], rough=.8); rg = np.random.default_rng(6)
for i in range(13):      # the beard of roots
    a = rg.uniform(-1, 1); z = rg.uniform(.02, .40); L_ = .30 * rg.uniform(.6, 1.1) * (1.15 - abs(z - .22) * 1.6); p, n = K.hit(h(a * .03, -.06, z), V(a * .25, -1, 0), .4); d = V(a * .05, -1, -.18); K.hard2([p + V(0, .015, 0), p + d * L_ * .3 + V(rg.normal() * .012, 0, .012), p + d * L_ * .65 + V(rg.normal() * .02, 0, -.022), p + d * L_ + V(rg.normal() * .03, 0, .015)], [.0125, .0100, .0065, .0008], 'root', 'jaw', False, n=16, seg=6)
# ================================================================ pose: climbing, one hoof already reaching for a ledge that is only just growing
D = np.radians
K.pose = {'hips': [D(-27), 0, 0], 'chest': [D(-3), D(4), 0], 'neck': [D(27), D(14), D(-2)], 'head': [D(3), D(24), D(-8)], 'tail0': [D(14), 0, 0]}
X_ = fr_[3][0]; tipf, tipb = V(fr_[3][0], .0, fr_[3][2] + .02), V(bk_[3][0], .0, bk_[3][2] + .02)
F = dict(fL=(-X_ * .9, .44, .50), fR=(X_ * 1.15, .86, .80), bR=(X_ * 1.05, .06, -.66), bL=(-X_, .21, -.26))
for q, T in F.items(): s_ = V(-1 if q[1] == 'L' else 1, 1, 1); K.reach([q[0] + z + q[1] for z in 'abc'], (tipf if q[0] == 'f' else tipb) * s_, T, (0, 0, 0), start=[(-.5, 0, 0), (.6, 0, 0)] if q[0] == 'f' else [(.2, 0, 0), (0, 0, 0)])
# ================================================================ the ledges: one under every hoof, on a bone of its own that hangs on that foot; two older ones crumble behind
ledge_ = stone(['#3a1830', '#8a3448', '#d0705a', '#f4b890'], 6., .5, .5, .5, rim='#ffd0a0', strata=((0, 1, 0), .008, ['#a8382c', '#ffb88a', '#6a2a6a'], .7), seed=9)
def ledge(c, r, seed, bone, grow=1., deep=1.):
    c = V(*c); rg = np.random.default_rng(seed)
    q = irregular(8, r * .84, seed, .28, (.80, 1.15)); K.poly_slab(q, -.022, -.001, ledge_, bone, o=c, bevel=.10, taper=.15, tilt=(0, 0), jag=.012, seed=seed)      # salt grown on the hoof: one broken plate under it,
    for i in range(0):      # and a few large ones that lean against its sides
        a = i * 1.57 + rg.uniform(.2, 1.1); e = V(np.cos(a), 0, np.sin(a)); K.poly_slab(irregular(6, r * rg.uniform(.34, .52), seed * 7 + i, .30), -.012, .014, salt, bone, frame=align(unit(e * rg.uniform(.7, 1.3) + V(0, 1, 0))), o=c + e * V(.72, 1, 1.0) * r * .62 + V(0, .022, 0), bevel=.12, tilt=(0, 0), jag=.006, seed=seed * 3 + i)
K.up = .10
for i, q in enumerate(('fL', 'fR', 'bL', 'bR')): c = (tipf if q[0] == 'f' else tipb) * V(-1 if q[1] == 'L' else 1, 1, 1); K.b.bone(f'orb{i}', q[0] + 'c' + q[1], c - V(0, .04, 0)); ledge(c, .095 if q != 'fR' else .085, 11 + i, f'orb{i}', 1.6 if q == 'fR' else .8)
K.lift = .24
from wonder import wonder
wonder(K, trace='dust', power='head', reach=.45)
from solid import solid; solid(K)
K.save(res=.0062, tris=60000)
