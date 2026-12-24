"""ELECTRIC 2. RIBBOLT, the lamp in the brown water.
Power: he is a coil. Lightning is born between his loops, climbs their axis from turn to turn and he drinks it with his open mouth; the lamps along his sides light up one after another towards the head.
One idea: a piece of the night river stood up, nine metres high, and the lights of the village are still mirrored in it.
Impossible body: his skin is dark water, not skin. Along his sides stand the lamps of the houses on the bank, and under every lamp its own trembling reflection.
Invented outline: two loose loops with a hem of silk, a neck like an S above them, and two long ribbons that stream from his brows.
The end of his tail holds a ball of light between its last two fin rays, the lamp he keeps burning for the village.
Real animal behind it: Electrophorus, the electric eel of the brown Amazon floodplain, the strongest living battery. It has one long fin under the belly, and it rises out of the water to strike.
Face: long and flat, small calm eyes under a ridge of scales, needle teeth of light, gill slits that glow.
His story: he dims the lights near his face so that nobody is frightened. The lamp at his tail he never lets go out.
Motif: light on moving water, big (coil and lamp), medium (hem, ribbons), small (reflections). 60 night teal, 30 magenta silk, 10 lamp gold, the only thing that glows."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from forge import _field; from numba import njit
@njit(fastmath=True)
def _ray(A, o, d, far):
    t = far
    for i in range(240):
        q = far * i / 239.
        if _field(A, o[0] + d[0] * q, o[1] + d[1] * q, o[2] + d[2] * q) > 0: t = q; break
    p = o + d * t; e = .0015; n = np.array([_field(A, p[0] + e, p[1], p[2]) - _field(A, p[0] - e, p[1], p[2]), _field(A, p[0], p[1] + e, p[2]) - _field(A, p[0], p[1] - e, p[2]), _field(A, p[0], p[1], p[2] + e) - _field(A, p[0], p[1], p[2] - e)]); return p, n / (math.sqrt((n * n).sum()) + 1e-12)
@njit(fastmath=True)
def _rin(A, o, d, far):
    t = far; hit = False
    for i in range(400):
        q = far * i / 399.
        if _field(A, o[0] + d[0] * q, o[1] + d[1] * q, o[2] + d[2] * q) < 0: t = q; hit = True; break
    return o + d * t, hit
K = Beast('electric_02'); GLOW = '#2f8f96'; b = K.b; rnd = np.random.default_rng(5); K.lift = .16
K.pal('fin', ['#123a5e', '#7a2a9a', '#ff5fb4'], glow=0., rough=.72); K.pal('silk', ['#123a5e', '#7a2a9a', '#ff5fb4'], rough=.72); K.pal('fan', ['#123a5e', '#7a2a9a', '#ff5fb4'], rough=.72); K.pal('lamp', ['#ffffff']); K.pal('globe', ['#ff9a3c', '#ffd35a', '#fff4c0'], glow=.85, rough=.3); K.pal('loop', ['#ffffff']); K.pal('ray', ['#0f4f55', '#8f1f66', '#e23a9b', '#ffd83a', '#fff3b0'], glow=(.0, .80), rough=.4); K.pal('ripple', ['#fff1a8', '#3fe0d0', '#1a7f96'], glow=.75); K.pal('tooth', ['#5a3cc0', '#c9b8ff', '#ffffff'], glow=(.10, .75), rough=.4); K.pal('fishy', ['#fff6c0', '#ffd35a', '#3fe0d0', '#1a7f96'], glow=.85); K.pal('spark', ['#ffd83a', '#fff6c0', '#ffd83a'], glow=.95)
# ------------------------------------------------------------ the line it swims, drawn as the camera sees it: (right, up, towards us), from the tail tip to the head
CR, CF, UP = V(.866, 0, -.5), V(.5, 0, .866), V(0, 1, 0); W_ = lambda q: CR * q[0] + UP * q[1] + CF * q[2]
lo = []
for a in np.radians(np.arange(78, 596, 11)):  # two loose loops, no two alike: the lower one wide and leaning to the left, the upper one small and leaning to the right
    t = float(smooth(np.radians(300), np.radians(520), a)); R_ = .88 - .34 * t + .05 * np.sin(2 * a + .4); lean = lerp(.20, -.15, t); lo.append((-.10 + .04 * t + R_ * np.cos(a) * 1.06, .50 + .60 * t + lean * np.cos(a) + .19 * np.sin(a + .3), -R_ * .92 * np.sin(a)))
PTS = [(1.62, 1.62, -1.42), (1.66, 1.84, -1.44), (1.52, 2.02, -1.44), (1.28, 1.98, -1.40), (1.12, 1.74, -1.34), (1.08, 1.42, -1.28), (.98, 1.10, -1.18), (.68, .86, -1.02)] + lo + [(.22, 1.10, .62), (.56, 1.33, .50), (.78, 1.70, .20), (.76, 2.12, -.10), (.50, 2.46, -.30), (.14, 2.58, -.24), (-.14, 2.48, -.02)]
C = catmull([W_(q) for q in PTS], 4000); sl = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; L = sl[-1]; N_ = 50
S = np.linspace(0, L, 2401); C = np.stack([np.interp(L - S, sl, C[:, i]) for i in range(3)], 1)
for _ in range(1600): C[1:-1] = (C[:-2] + 2 * C[1:-1] + C[2:]) / 4
MID = W_((.05, 0, -.1)); C = C - MID; F_ = -unit3(np.gradient(C, axis=0))  # s: 0 head .. L tail tip, F_: the way it swims
HF = unit(W_((-.56, -.36, .74)))  # where the head looks: past us to the left and down
LP0, LP1 = 2.55, L - 2.6; ax_ = np.stack([np.interp(C[:, 1], [.4, 1.1], [-.10, -.06]), C[:, 1] * 0, C[:, 1] * 0], 1); out = np.array([W_(q) for q in ax_]) - MID; out = C - out; out[:, 1] = 0; out = unit3(out); neck = smooth(LP0 + .9, LP0 - .9, S)[:, None]; tl = smooth(L - 3.2, L - 2.0, S)[:, None]; top = smooth(1.5, .1, S)[:, None]
G = (out * .84 - UP * .54) * (1 - neck) * (1 - tl) + (unit(CF * .80 - CR * .50) * (1 - top) - UP * top) * neck + unit3(np.tile(-UP * .5 - CR * .8, (len(S), 1))) * tl
for _ in range(6000): G[1:-1] = (G[:-2] + G[1:-1] * 2 + G[2:]) / 4
BN = unit3(G - (G * F_).sum(1)[:, None] * F_)
for i in range(int(np.searchsorted(S, L - 2.0)), len(S)): BN[i] = unit(BN[i - 1] - F_[i] * (BN[i - 1] @ F_[i]))  # the tail follows without any twist
RR = PchipInterpolator([0, .30, .8, 1.7, 3.0, 4.8, 6.6, L - 1.8, L - .8, L - .25, L], [.215, .214, .208, .200, .192, .172, .146, .104, .066, .035, .010])
HB = PchipInterpolator([0, .80, 1.15, 1.8, 3.0, 5.2, L - 2.9, L - 1.9, L - .5, L - .1, L], [0, .0, .100, .200, .290, .310, .260, .150, .080, .030, .0])  # how far the ribbon fin hangs below the belly
X3 = unit3(np.cross(-BN, F_)); FR = np.stack([X3, -BN, F_], 2)
TT = C[-1]; YAW = float(np.arctan2(-TT[0], -TT[2])); ZT = float(np.hypot(TT[0], TT[2])); Y0 = 1.; zr = lambda s: (L - s) - ZT; SB = np.r_[np.linspace(L, L - 2.1, 13)[:-1], np.linspace(L - 2.1, 0, N_ - 11)]; SM = (SB[1:] + SB[:-1]) / 2; js = np.interp(np.arange(N_ * 3) / 3., np.arange(N_ + 1), SB); H = 1.85; K.serpent([(0, Y0, zr(q)) for q in js], RR(js), H=H, head=(0, Y0 + .020, zr(0) + .290), bones=N_, k=.03); H = K.H; h = K.h; bone_i = lambda s: int(np.clip(np.searchsorted(-SB, -s, side='right') - 1, 0, N_ - 1))
at = lambda s, A: np.stack([np.interp(s, S, A[:, i]) for i in range(3)], -1)
def fr(s): M = np.stack([np.interp(s, S, FR[:, i, j]) for i in range(3) for j in range(3)]).reshape(3, 3); U_, _, Vt = np.linalg.svd(M); return U_ @ Vt
def eul(R): return [float(np.arctan2(R[2, 1], R[2, 2])), float(-np.arcsin(np.clip(R[2, 0], -1, 1))), float(np.arctan2(R[1, 0], R[0, 0]))]
# ------------------------------------------------------------ head: long and flat like an eel's, the mouth open to drink the lightning, one brow line that runs from the nose over the small eye and on into the silk
c, e = K._c, K._e; K.nz = .36; K.nos = []; GA = 23.; HG = V(0, -.045, -.045); JR = rot(GA); GM, GN = rot(GA / 2) @ V(0, 0, 1), rot(GA / 2) @ V(0, 1, 0); TG = float(np.tan(np.radians(GA / 2))); jq = lambda q: tuple(HG + JR @ (V(*q) - HG))
e('head', (0, .018, -.070), (.150, .098, .250), .06); e('head', (0, .012, .150), (.112, .066, .260), .07); e('head', (0, .000, .390), (.078, .043, .205), .06); e('head', (0, .012, .535), (.047, .027, .075), .035); e('head', (.092, -.012, -.060), (.070, .080, .160), .06); e('head', (0, -.080, -.120), (.104, .062, .180), .08)
e('jaw', jq((0, -.084, .070)), (.120, .048, .200), .06, JR); e('jaw', jq((0, -.080, .285)), (.076, .030, .185), .05, JR); e('jaw', jq((0, -.078, .415)), (.046, .030, .070), .035, JR); e('head', (0, -.018, .575), (.026, .024, .026), .020)
BROW = catmull([V(.028, .041, .490), V(.048, .061, .365), V(.082, .086, .245), V(.108, .103, .130), V(.125, .112, .000), V(.136, .121, -.130)], 41)
br_ = lambda t: .0046 + .0088 * np.sin(np.pi * min(1, .06 + t * 1.05)) ** .8
for i in range(0, 40, 2): c('head', BROW[i] - UP * .004, BROW[i + 2] - UP * .004, br_(i / 40) * .56, br_((i + 2) / 40) * .56, .024)  # only the soft bed, the scaled ridge is one stroke on top
q_, _ = _ray(b.arrays(), h(0, .010, .440), V(.30, .24, 1.) / 1.09, .5); b.cut('head', q_, V(.0062, .0046, .015) * H, .006 * H)
b.cut('jaw', h(*(HG + GM * .235)), V(.230, .030, .200) * H, .012 * H, rot(GA / 2)); b.cut('head', h(*(HG + GM * .330 + GN * .052)), V(.056, .034, .235) * H, .016 * H, rot(GA / 2 - 7)); b.cut('jaw', h(*(HG + GM * .285 - GN * .056)), V(.048, .028, .190) * H, .018 * H, rot(GA / 2 + 8))  # the open mouth, vaulted above and below
EY, ER = V(.0720, .0480, .1650), .0420; LK = ER / .043; LS = ER / .064; D0 = unit(V(.80, .16, .58)); U0 = unit(np.cross(UP, D0)); V0 = np.cross(D0, U0)
b.cut('head', h(*(EY + D0 * .034)), V(.040, .021, .022) * H, .012 * H, np.stack([U0, V0, D0], 1)); b.ell('head', h(*EY), V(1, 1, 1) * ER * H, .003 * H)
def onball(x, y, k=1.): x, y = x / ER, y / ER; return EY + (U0 * x + V0 * y + D0 * np.sqrt(max(0., 1 - x * x - y * y))) * ER * k
def lid(pts, rad, k, sm):
    Q = catmull([onball(x * LK, y * LK, k) for x, y in pts], 17)
    for i in range(16): t = np.sin(np.pi * (i + .5) / 16) ** .5; c('head', Q[i], Q[i + 1], rad * LS * (.60 + .40 * t), rad * LS * (.60 + .40 * t), sm * LS)
UPL, LOL = [(-.0400, -.0070), (-.024, .0055), (.000, .0125), (.024, .0130), (.0395, .0085)], [(-.0400, -.0090), (-.022, -.0190), (.003, -.0215), (.025, -.0130), (.0395, .0050)]
lid([(x * .96, y + .0225) for x, y in UPL], .0120, 1.02, .012); lid([(x * .98, y + .0110) for x, y in UPL], .0100, 1.03, .010); lid(UPL, .0068, 1.055, .006)
lid([(x * .96, y - .0205) for x, y in LOL], .0110, 1.01, .012); lid([(x * .98, y - .0100) for x, y in LOL], .0085, 1.02, .010); lid(LOL, .0056, 1.045, .006)
MIDY = lambda z: HG[1] - TG * (z - HG[2]); LY = lambda q: MIDY(q[:, 2])
A1 = b.arrays()
for z_ in np.linspace(-.12, .45, 15): q_, _ = _ray(A1, h(0, 0, z_), UP, .5); b.cut('head', q_ + UP * .0042 * H, V(.0090, .0095, .032) * H * (1 - .45 * float(smooth(.25, .45, z_))), .010 * H)  # a shallow groove down the middle
A2 = b.arrays()
def lipat(a, sg, off):  # the edge of the mouth at this angle, seen from its middle: sg +1 upper lip, -1 lower lip
    r_ = np.radians(a); v = V(np.sin(r_), 0, 0) + GM * np.cos(r_); up_ = GN * sg; z0 = HG + GM * .20
    got = []
    for hgt in np.linspace(.0, .24, 97):  # how far out the jaw reaches at every height above or below the middle of the open mouth
        q, hit = _rin(A2, h(*(z0 + v * .66 + up_ * hgt)), -v, .64 * H); z = (q - K.hc) / H; got.append(((z - z0) @ v if hit else -1., z))
    far_ = max(g[0] for g in got[:97]); i = next(i for i, g in enumerate(got) if g[0] > far_ - .010 - .02 * abs(np.sin(r_))); return got[min(96, i + int(round(off / .0025)))][1], v  # its rim is the first height at which it reaches (almost) furthest
K.pal('lipt', ['#ffffff']); K.pal('feeler', ['#14606c', '#5b2c9c', '#e23a9b', '#ffd98a', '#fff6d8'], glow=(.0, .85), rough=.7); K.pal('browt', ['#ffffff']); AE = 118.
for sg, bn_ in ((1, 'head'), (-1, 'jaw')):
    Q = np.array([(lambda z, v: z - v * .0045)(*lipat(a, sg, .0040)) for a in np.linspace(0, AE, 40)])
    for _ in range(8): Q[1:-1] = (Q[:-2] + 2 * Q[1:-1] + Q[2:]) / 4
    Q, RL = (Q[2:], np.interp(np.arange(2, 40), [2, 6, 10, 28, 39], [.0020, .0080, .0092, .0074, .0020])) if sg < 0 else (Q, np.interp(np.arange(40), [0, 8, 28, 39], [.0098, .0092, .0074, .0020])); K.hard2([h(*q) for q in Q], RL * H, 'lipt', bn_, True, n=56, seg=8)  # the lower lip starts beside the chin, not in it
K.hard2([h(*q) for q in BROW[::2]], np.array([max(.0010, br_(t) * 1.22 * float(smooth(0, .16, t + .008)) * float(smooth(.86, .48, t))) for t in np.linspace(0, 1, 21)]) * H, 'browt', 'head', True, n=60, seg=12)
K.my = lambda P: K.hc[1] + MIDY((P[:, 2] - K.hc[2]) / H) * H; K.mz = (9., 9.1)
K.dec.append(dict(o=h(*(EY + D0 * ER)), d=D0, z=.023 * H))
from eyes import alive
HF_ = HF; HU = unit(UP * 1. + CR * .10 - HF_ * ((UP + CR * .10) @ HF_)); HX = np.cross(HU, HF_); HFR = np.stack([HX, HU, HF_], 1); EYEC = HFR.T @ unit(CF + UP * .10)
def eyeballs(iris, one, S=384):
    """Real round eyes behind sculpted lids. Dark water: the lamp hangs in them, and its reflection trembles below."""
    from PIL import Image; VV, NN, UU, FF, cols, ems, n = [], [], [], [], [], [], 0; na, nr, TM = 48, 14, np.radians(80)
    for k, m in enumerate((1, -1)):
        g = unit(lerp(V(.80 * m, .10, .80), EYEC, .80 if m * EYEC[0] > 0 else .10)); u = unit(np.cross(UP, g)); v = np.cross(g, u); th = np.linspace(0, 1, nr) ** .9 * TM; P, T_ = [], []
        for t in th:
            for a in np.arange(na) / na * 2 * np.pi: P.append(g * np.cos(t) + (u * np.cos(a) + v * np.sin(a)) * np.sin(t)); T_.append((.5 + .49 * t / TM * np.cos(a), .5 - .49 * t / TM * np.sin(a)))
        P = np.array(P); o = h(*(EY * V(m, 1, 1))); f = np.array([t for i in range(nr - 1) for j in range(na) for t in ([i * na + j, (i + 1) * na + j, i * na + (j + 1) % na], [i * na + (j + 1) % na, (i + 1) * na + j, (i + 1) * na + (j + 1) % na])])
        w = f[na * 4]; f = f if np.cross(P[w[1]] - P[w[0]], P[w[2]] - P[w[0]]) @ P[w[0]] > 0 else f[:, ::-1]; VV.append(o + P * (ER * H + .0016)); NN.append(P); UU.append(np.array(T_) * V(1, .5) + V(0, .5 * k)); FF.append(f + n); n += len(P)
        y, x = np.mgrid[0:S, 0:S] / (S - 1); x, y = (x - .5) / .49, (.5 - y) / .49; ro = np.hypot(x, y) * 80.; an = np.arctan2(y, x); fib = noise3(np.c_[(np.cos(an) * 8).ravel(), (np.sin(an) * 8).ravel(), (ro * .05).ravel()], 1., 3).reshape(S, S)
        RI, PU = 40., 6.5; ir = smooth(RI + 1.5, RI - 1.5, ro); u_ = np.clip(ro / RI, 0, 1); zg = .10 * np.abs(((an * 9 / 6.2832 + .06 * np.sin(an * 4)) % 1) - .5) * 2 + .05 * (fib - .5); el = smooth(.055, .012, np.abs(u_ - .60 - zg))
        I = mix(mix(hexc('#ffd24a'), hexc('#f0642f'), smooth(.18, .62, u_)), hexc('#8d2496'), smooth(.55, .95, u_)); I = mix(I, hexc('#ffe9a8'), el * .55); c_ = mix(np.broadcast_to(hexc('#0b1a34'), I.shape), I, ir); up = smooth(-.1, .45, y); pu = smooth(1.2, .8, np.hypot(x * 80. / PU, y * 80. / (RI * .78))); c_ = mix(c_, np.broadcast_to(hexc('#0a0714'), c_.shape), pu); em = I * (ir * (1 - pu) * (.95 + .2 * el - .30 * up))[..., None]
        c_, em = alive(c_, em, x * 1.078, y * 1.078, iris=(0, 0, RI / 80 * 1.078), pupil=(PU / RI, .80), calm=.25, fibre=1.1, glow=1., top=.27)
        cols.append(c_); ems.append(em)
    im = lambda q: Image.fromarray((srgb(np.concatenate(q)).clip(0, 1) * 255 + .5).astype(np.uint8)); return dict(name='eye', v=np.vstack(VV), n=np.vstack(NN), uv=np.vstack(UU), f=np.vstack(FF), w=one(n, 'head'), color=im(cols).convert('RGBA'), emit=im(ems), rough=.5)
K._eyes = eyeballs; K.freeze(); LT = b.arrays()
g_ = np.random.default_rng(12)
for sg, As, bn_ in ((1, np.linspace(5, 92, 11), 'head'), (-1, np.linspace(9, 84, 8), 'jaw')):  # a fine row of needles of light in both jaws, two longer ones in front
    for j, a in enumerate(As):
        z, v = lipat(float(a), sg, .0030); l_ = (.072 if j == 1 else .046 - .0024 * j) * g_.uniform(.75, 1.15) * (1 if sg > 0 else .85); o = z - v * .0125; t = unit(GN * -sg + GM * .20 - v * .12 + g_.normal(size=3) * .07); K.hard2([h(*(o - t * .008)), h(*(o + t * l_ * .4 + v * .0030)), h(*(o + t * l_))], [(.0020 + .050 * l_) * H, (.0014 + .034 * l_) * H, .0006], 'tooth', bn_, True, n=5, seg=6)
K.pal('tongue', ['#a67cff', '#f3e8ff', '#fff6c8', '#ffd35a'], glow=(.55, .95), rough=.5); TQ = [HG + JR @ (V(0, y, z) - HG) for y, z in ((-.060, .060), (-.050, .140), (-.036, .220), (-.022, .290), (-.018, .350), (-.034, .405))]; K.hard2([h(*q) for q in TQ[:5]], np.array([.030, .028, .022, .015, .009]) * H, 'tongue', 'jaw', False, flat=.42, n=26, seg=10)
for k in (1, -1): K.hard2([h(*(TQ[4] - GM * .012 + V(.003 * k, 0, 0))), h(*(TQ[4] + GM * .030 + V(.012 * k, .004, 0))), h(*(TQ[5] + V(.026 * k, .008, 0)))], np.array([.0075, .0050, .0006]) * H, 'tongue', 'jaw', False, flat=.6, n=10, seg=7)  # its tongue is a small flame of light with two tips
K.hit = lambda o, d, far=.7: _ray(K.base, np.asarray(o, float), np.asarray(unit(d), float), float(far))
# ------------------------------------------------------------ the ribbon: one fin under the whole belly, in ripples that travel
def ribbon(s0, s1, n, hf, amp, wl, pal, up=False):
    ss = np.linspace(s0, s1, n); cv, bn = [], []
    for i, s in enumerate(ss):
        r = float(RR(s)); ht = float(hf(s)); ph = 2 * np.pi * s / wl; a = amp * min(1., ht / .10); y_ = 1 if up else -1; e_ = 1 + .16 * np.sin(ph * 1. + 1.) + .07 * np.sin(ph * 2.7)
        cv.append([V(0, Y0 + y_ * (r - .022), zr(s)), V(a * .35 * np.sin(ph), Y0 + y_ * (r + ht * .45 * e_), zr(s) - .02), V(a * np.sin(ph - .5), Y0 + y_ * (r + ht * e_), zr(s) - .05)]); bn.append(f's{bone_i(s)}')
    K.sheet(cv, bn, 0., 0., K.R(pal), 9, 1, (1, 0, 0), 1.); return len(K.sheets) - 1
ONE = [ribbon(.95, L - .02, 380, HB, .088, .96, 'fin')]
# two long ribbons: the brow line itself leaves the head and streams on, up and out, like silk in slow water
VB = 6; vp = catmull([V(*q) for q in ((.068, .080, .285), (.100, .102, .160), (.126, .116, -.010), (.185, .170, -.190), (.330, .300, -.340), (.520, .400, -.500), (.700, .390, -.720), (.860, .520, -.930), (1.090, .690, -1.020), (1.330, .650, -1.200), (1.500, .800, -1.420), (1.760, .960, -1.500))], 61); vp = K.hc + vp * np.interp(np.arange(61) / 60, [0, .10, .35, 1], [H, H, 1.30, 1.10])[:, None]  # the root grows with the head, the silk keeps its length
for i in range(VB): K.pair(f'veil{i}', 'head' if i == 0 else f'veil{i-1}', vp[i * 10])
cv, bn = [], []
for i in range(61):
    t = i / 60; T = unit(vp[min(60, i + 1)] - vp[max(0, i - 1)]); rf_ = unit(lerp(V(.30, 1, 0), V(-.25, .30, 1), float(smooth(.18, .55, t)))); n1 = unit(rf_ - T * (rf_ @ T)); n2 = np.cross(T, n1); a = np.radians(110 * float(smooth(.20, 1, t)) + 48 * np.sin(t * 15.) * float(smooth(.12, .35, t))); w = np.interp(t, [0, .10, .24, .40, .62, .86, 1.], [.026, .070, .120, .180, .205, .130, .004]) * 1.15 * (1 + .08 * np.sin(t * 21)); d = n1 * np.cos(a) + n2 * np.sin(a); d2 = -n1 * np.sin(a) + n2 * np.cos(a); lo_ = float(np.interp(t, [0, .15, .40], [.12, .20, .5]))
    cv.append([vp[i] - d * w * lo_, vp[i] + d * w * (.5 - lo_) + d2 * w * .14, vp[i] + d * w * (1 - lo_)]); bn.append('head' if i < 15 else f'veil{min(VB - 1, i // 10)}R')
cv = np.array(cv)
for _ in range(14): cv[1:-1] = (cv[:-2] + 2 * cv[1:-1] + cv[2:]) / 4  # no notch where the brow becomes silk
K.sheet([list(q) for q in cv], bn, 0., 0., K.R('silk'), 9, 1, (1, 0, 0), 1.); VEIL = len(K.sheets) - 1
NS = len(K.sheets)
_sh = K._sheets
def sheets(*a):  # the middle fins exist once, only the pectorals are mirrored
    d = _sh(*a); n = len(d['v']) // 2; r = np.minimum((d['uv'][:, 1] * NS).astype(int), NS - 1); keep = ~((np.arange(2 * n) >= n) & np.isin(r, ONE)); f = d['f'][keep[d['f']].all(1)]; use = np.unique(f); m = np.zeros(2 * n, int); m[use] = np.arange(len(use)); rb = r == ONE[0]; d['w'] = np.array(d['w'], np.float32); d['w'][rb] = skinw(d['v'][rb], d['w'][rb], [q[0] for q in K.b.bones]); d.update(v=d['v'][use], n=d['n'][use], uv=d['uv'][use], w=d['w'][use], f=m[f])
    f = d['f']; z = np.minimum((d['uv'][:, 1] * NS).astype(int), NS - 1) == VEIL; g = f[z[f].all(1)]; use = np.unique(g); m = np.zeros(len(z), int); m[use] = np.arange(len(use)) + len(z); nn = np.cross(d['v'][f[:, 1]] - d['v'][f[:, 0]], d['v'][f[:, 2]] - d['v'][f[:, 0]]); sg_ = np.sign((nn * d['n'][f].sum(1)).sum(1).mean()); o = d['n'][use] * .0022 * sg_; v2 = d['v'][use] - o; d['v'] = np.array(d['v']); d['v'][use] += o  # a ribbon has two sides, or its thin end turns grey from behind
    d.update(v=np.concatenate([d['v'], v2]), n=np.concatenate([d['n'], -d['n'][use]]), uv=np.concatenate([d['uv'], d['uv'][use]]), w=np.concatenate([d['w'], d['w'][use]]), f=np.concatenate([f, m[g][:, ::-1]])); return d
K._sheets = sheets; K.ONE = ONE
def skinw(P, W, bn):  # long smooth bends: every point follows three neighbouring bones, body and fin alike
    s = (L - ZT) - P[:, 2]; u = np.interp(-s, -SB, np.arange(N_ + 1.)).clip(1e-6, N_ - 1e-6); i = u.astype(int); t = u - i; B = np.zeros_like(W); o = np.arange(len(P)); ix = np.array([bn.index(f's{j}') for j in range(N_)])
    for d, w in ((-1, .5 * (1 - t) ** 2), (0, .5 + t * (1 - t)), (1, .5 * t * t)): np.add.at(B, (o, ix[np.clip(i + d, 0, N_ - 1)]), w)
    k = smooth(.12, .42, s)[:, None] * (W[:, [i_ for i_, q in enumerate(bn) if q[:3] in ('pfa', 'vei')]].sum(1) < .5)[:, None]; return (W * (1 - k) + B * k).astype(np.float32)
import kit as _kit; _sk = _kit.skin; _kit.skin = lambda A, P, nb, side: skinw(P, _sk(A, P, nb, side), [q[0] for q in K.b.bones]); K.skinw = skinw
def finpaint(P, u, t, c_, e_, vl=False):
    """Silk under water: violet at the root, magenta, a hem of gold light. The ribbons are coloured along their length, so they end in light."""
    vl = np.full(len(P), vl); m1 = noise3(P * V(1, 1, 1), 5., 3) - .5; k = np.where(vl, np.clip(.46 + u * .62, 0, 1), np.clip(t, 0, 1)); c_ = ramp(['#17406a', '#5b2c9c', '#c22f97', '#ff6fb8', '#ffc37a'], np.clip(k * .92 + .20 * m1, 0, 1)); ed = np.where(vl, np.maximum(smooth(.90, .99, t), smooth(.10, .01, t)), smooth(.90, .985, t))
    ln = np.abs(((np.where(vl, u * 26, P[:, 2] * 15) + 1.1 * t + .5 * m1) % 1) - .5) * 2; ry = smooth(.80, .98, ln) * smooth(1.05, .3, t); c_ = mix(c_, hexc('#2a2470'), ry * np.where(vl, .0, .45)); sh = smooth(.35, .75, noise3(P * V(1, .6, 1.4), 9., 3)); c_ = mix(c_, hexc('#ff9fd2'), sh * .25 * k); c_ = mix(c_, hexc('#ffe39a'), ed * .9)
    e_ = e_ + hexc('#ff4fae') * (.05 + .09 * k)[:, None] + hexc('#ffc93a') * (ed * .34)[:, None]; en = smooth(.50, .80, u) * vl; ec = ramp(['#f774c4', '#d45fd0', '#7d48cc', '#5a3ab0'], (u - .5) / .5); return mix(c_, ec, en), mix(e_, ec * (.10 * (1 - .7 * smooth(.7, 1., u)))[:, None], en)  # pink, violet, nothing; the bright hem goes with it
K.sheetfn = {'fin': finpaint, 'fan': finpaint, 'silk': lambda *a: finpaint(*a, vl=True)}
# ------------------------------------------------------------ the skin is the river at night: long slow ripples, and the lamps of the village with their reflections
def around(P): s = np.clip((L - ZT) - P[:, 2], 0, L); r = RR(s); return s, r, np.arctan2(np.abs(P[:, 0]), P[:, 1] - Y0)
PER = .50; DSH = [(.050, .040, .0080, .003), (.074, .060, .0080, -.005), (.098, .042, .0072, .006), (.121, .052, .0066, -.004), (.143, .030, .0058, .004), (.164, .038, .0050, -.003), (.184, .018, .0045, .002), (.203, .010, .0040, .000)]
def lamps(P):
    """Lamp, reflections, soft halo, how far down the reflection we are, and how bright this lamp burns."""
    s, r, th = around(P); u = (s - 1.02) / PER; g = np.floor(u); z = (u - g - .5) * PER; on = (s > 1.02) * (s < L - 1.05); k = r / .160; a = (th - .66 - .10 * np.sin(g * 2.3)) * r / k; z = z / k + .010 * np.sin(g * 5.1); wv = .0016 * np.sin(z * 58 + g)
    lamp = smooth(1.45, .55, np.hypot(z, a) / (.026 + .003 * np.sin(g * 3.7))); da = np.zeros(len(P)); dn = np.zeros(len(P))
    for a0, w, t, dx in DSH: w = w * (1 + .18 * np.sin(g * 1.9 + a0 * 40)); q = smooth(1.9, .30, np.abs(a - a0 - wv) / (t * np.sqrt(np.clip(1 - ((z - dx) / w) ** 2, .01, 1)))) * (np.abs(z - dx) < w); dn = np.where(q > da, a0 / .21, dn); da = np.maximum(da, q)
    hal = np.exp(-(np.hypot(z / .095, (a - .085) / .135)) ** 2); pul = .22 + .78 * np.exp(-((g - 1.) % 7) / 1.8); return lamp * on, da * on, hal * on, dn, pul
BT = cKDTree(BROW); MARK = []  # three lines of light run from the eye back along the cheek
for pt_, w0 in ((((.115, .034), (.040, .024), (-.060, .036), (-.170, .062)), .0052), (((.122, .016), (.050, .000), (-.050, .002), (-.150, .020)), .0045), (((.135, -.002), (.070, -.022), (-.020, -.028), (-.110, -.018)), .0036)): q_ = catmull([V(*a, 0) for a in pt_], 90); MARK.append((cKDTree(q_[:, :2]), w0 * np.interp(np.linspace(0, 1, len(q_)), [0, .12, .5, 1], [.35, 1, .75, .15])))
skin0 = K._skin; YEL, HOT, MAG, AMB = hexc('#ffcf2e'), hexc('#fff6cc'), hexc('#ff4fae'), hexc('#ff9a34')
def skin(P, N):
    c_, hm, ro, em = skin0(P, N); s, r, th = around(P); q = K.hp(P); hd = smooth(-.36, -.16, q[:, 2]); x = np.abs(q[:, 0]); m1, m2 = noise3(P, 6., 4) - .5, noise3(P, 30., 3) - .5
    Q = np.c_[np.sign(P[:, 0]) * th * r * 1., s * .22, np.zeros(len(P))]; f1 = noise3(Q + (m1 * .03)[:, None], 13., 3) - .5; f2 = noise3(Q * V(1, 1.4, 1) + 7., 26., 3) - .5; k = np.clip(th / 3.0, 0, 1); dp = smooth(1.5, L - 1., s)
    bd = ramp(['#06283a', '#0b5160', '#158a92', '#3cc4b6', '#a45cc4'], np.clip(.18 + .56 * k + .55 * m1, 0, 1)); bd = mix(bd, ramp(['#121a4c', '#26348a', '#4a4cc0', '#8260d8', '#cc5cc4'], np.clip(.20 + .56 * k + .55 * m1, 0, 1)), dp * .85)
    rp = smooth(.055, .008, np.abs(f1)) * smooth(-.25, .10, m1); rp2 = smooth(.05, .01, np.abs(f2)) * .5; wa = np.clip(np.maximum(rp, rp2), 0, 1); bd = mix(bd, mix(hexc('#3fb7b4'), hexc('#8f7be0'), dp), wa * (.36 - .16 * k)); hb = .0042 * f1 + .0018 * f2 + .0014 * rp
    c_ = mix(bd, c_, hd * 0.); lm, da, ha, dn, pu = lamps(P); o = 1 - hd; lm, da, ha = lm * o, da * o, ha * o; col = mix(HOT, YEL, smooth(.0, .35, dn)); col = mix(col, AMB, smooth(.35, .75, dn)); col = mix(col, MAG, smooth(.75, 1.05, dn) * .7); c_ = mix(c_, mix(AMB, MAG, .45), ha * (.14 + .46 * pu)); em = mix(AMB, MAG, .3) * (ha * .20 * pu)[:, None]; gl = np.exp(-((th - 1.75) / .62) ** 2) * (.55 + .45 * np.sin(s * 2.1 - .6)) * np.clip(1 + 1.6 * m1, .3, 1.8) * o; ic = mix(hexc('#28e0c8'), hexc('#8a6cff'), dp); c_ = mix(c_, ic, np.clip(gl * .34 + wa * .16 * o, 0, .7)); em = em + ic * (gl * .15 + wa * .10 * o)[:, None]; di = da * (.35 + .65 * pu); c_ = mix(c_, col, di); em = mix(em, col * (.16 + .62 * pu)[:, None], da); c_ = mix(c_, HOT, lm * (.55 + .45 * pu)); em = mix(em, mix(YEL, HOT, .6) * (.28 + .70 * pu)[:, None], lm); hm = hb * (1 - .8 * np.maximum(da, lm)) + .0016 * da
    # fine scales, small on the back, folds towards the belly. They lie over the lamps, so the light comes from below them
    su, sv = th * r / .0175, s / .0245; r0 = np.floor(sv); dom = np.zeros(len(P))
    for o_ in (0, 1): rw = r0 + o_; uo = su + .5 * (rw % 2); du = uo - np.round(uo); dv = sv - rw; dom = np.maximum(dom, np.clip(1 - np.hypot(du * 1.55, dv * .92 - .12), 0, 1))
    sc = smooth(2.35, 1.5, th) * (1 - hd) * smooth(L - .3, L - 1., s); gap = smooth(.42, .22, dom) * sc; fo = np.abs(((s + .020 * f1 + .010 * m2) / .046) % 1 - .5) * 2; fg = smooth(.22, .0, fo) * smooth(1.6, 2.5, th) * (1 - hd); c_ = c_ * (1 - .34 * gap - .30 * fg)[:, None]; c_ = mix(c_, c_ * 1.22 + .012, smooth(.45, .9, dom) * sc * .55); em = em * (1 - .55 * gap)[:, None]; hm = hm + .0020 * dom * sc - .0020 * fg; wet = np.clip(wa * (1 - hd), 0, 1)
    tip = smooth(L - .30, L - .04, s); c_ = mix(c_, YEL, tip); em = mix(em, YEL * .75, tip)
    # face: calm water, dark above, pale below, the lids a touch of magenta
    lv = np.clip(.66 - 3.1 * q[:, 1] - .25 * N[:, 1] + .55 * m1, 0, 1); fc = ramp(['#0b4a5c', '#0f6f7c', '#22a8a8', '#6ad8c6', '#c8f4e0'], lv); f3 = noise3(np.c_[q[:, 0], q[:, 1] * 2.2, q[:, 2] * .55] * H + (m1 * .03)[:, None], 11., 3) - .5; rf = smooth(.030, .006, np.abs(f3)) * smooth(-.02, .06, q[:, 1]); fc = mix(fc, hexc('#59d0c6'), rf * .15); hu, hv = (x + .8 * np.clip(.06 - q[:, 1], 0, None)) / .0088, q[:, 2] / .0120; h0 = np.floor(hv); hdm = np.zeros(len(P))
    for o_ in (0, 1): rw = h0 + o_; uo = hu + .5 * (rw % 2); du = uo - np.round(uo); hdm = np.maximum(hdm, np.clip(1 - np.hypot(du * 1.55, (hv - rw) * .92 + .12), 0, 1))
    hs = smooth(-.060, -.030, q[:, 1] + .03 * m1) * smooth(.56, .44, q[:, 2]) * smooth(.80, .50, N[:, 2]) * (np.linalg.norm(np.c_[x, q[:, 1:]] - EY, axis=1) > ER * 1.12); hg = smooth(.44, .20, hdm) * hs; nf = smooth(.24, .0, np.abs(((q[:, 2] + .35 * np.abs(q[:, 0]) + .012 * m1) / .050) % 1 - .5) * 2) * smooth(.24, .34, q[:, 2]) * smooth(-.03, .0, q[:, 1]) + .8 * smooth(.24, .0, np.abs(((q[:, 2] - .8 * q[:, 1] + .015 * m1) / .046) % 1 - .5) * 2) * smooth(-.02, -.10, q[:, 2]) * smooth(.05, .09, x); fc = fc * (1 - .34 * hg - .22 * nf)[:, None]; fc = mix(fc, fc * 1.25 + .014, smooth(.45, .9, hdm) * hs * .6); gv = np.exp(-(q[:, 0] / .0085) ** 2) * smooth(.0, .5, N[:, 1]) * smooth(.47, .40, q[:, 2]); fc = fc * (1 - .42 * gv)[:, None]; bd_ = BT.query(np.c_[x, q[:, 1:]], workers=-1)[0]; bl = smooth(.021, .009, bd_); bz = q[:, 2]; fc = mix(fc, ramp(['#0a4152', '#214a80', '#7a2f9c', '#c9359a', '#e2489f'], smooth(.38, .0, bz)), bl * .95); gc_ = smooth(.0095, .0045, bd_) * smooth(.33, .10, bz) * smooth(-.2, .5, N[:, 1]); fc = mix(fc, hexc('#ffdc92'), gc_ * .80); bl = bl * smooth(.30, .05, bz);  # one line: dark teal at the nose, violet over the eye, magenta where it leaves the head as silk
    fc = mix(fc, hexc('#0b3a4e'), .45 * np.exp(-((bd_ - .030) / .012) ** 2) * (q[:, 1] < .13)); ge = np.exp(-(np.linalg.norm(np.c_[x, q[:, 1:]] - (EY + D0 * ER), axis=1) / .040) ** 6); fc = mix(fc, hexc('#0a1f3e'), ge * .55); fc = fc
    fh = .0012 * m2 + .0021 * hdm * hs - .0022 * nf; zy = np.c_[q[:, 2], q[:, 1]]; w_ = q - HG; md, me = w_ @ GM, w_ @ GN; ins = smooth(.10, .45, -np.sign(me) * (N @ GN)) * (np.abs(me) < np.clip(md, 0, None) * TG + .050) * smooth(-.02, .03, md) * (md < .68)  # inside the mouth: night violet, and the throat already lit
    mk, mg = np.zeros(len(P)), np.zeros(len(P))
    for T_, w_ in MARK: d_, j_ = T_.query(zy, workers=-1); on_ = (x > .05); mk = np.maximum(mk, on_ * smooth(1.2, .6, d_ / w_[j_])); mg = np.maximum(mg, on_ * np.exp(-(d_ / .016) ** 2))
    fc = mix(fc, hexc('#ffb04a'), mg * .40 * (1 - mk)); fc = mix(fc, hexc('#fff0b0'), mk); mc = ramp(['#fff4e0', '#cba6ff', '#7a43d0', '#3a1c7c', '#22124e'], np.clip((md + .10 * m1) / .52, 0, 1)); fc = mix(fc, mc * (1 + 1.2 * m2)[:, None], ins); mk, mg, bl, gc_ = (k_ * (1 - ins) for k_ in (mk, mg, bl, gc_)); c_ = mix(c_, fc, hd); hm = hm * (1 - hd) + fh * hd; em = em * (1 - hd)[:, None] + (hexc('#a67cff') * (ins * np.exp(-(np.clip(md, 0, None) / .27) ** 2) * 1.0)[:, None] + hexc('#ffc23a') * (mk * .85 + mg * .16)[:, None] + hexc('#ff4fae') * (bl * .14)[:, None] + hexc('#ffc93a') * (gc_ * .22)[:, None]) * hd[:, None]
    sd = np.linalg.norm(np.c_[x, q[:, 1:]] - EY, axis=1) - ER; so = hd * np.exp(-np.clip(sd, 0, None) / .008); c_ = c_ * (1 - .60 * so)[:, None]
    for j_ in range(4):  # gill slits, the charge shines out of them
        g0 = 1.46 - .05 * j_; gs = .30 + .085 * j_ - .10 * (th - 1.4) ** 2 - .05 * (th - 1.4); gw = .0105 * np.sqrt(np.clip(1 - ((th - g0) / (.62 - .05 * j_)) ** 2, 0, 1)); gd = np.abs(s - gs); gi = smooth(1.25, .55, gd / np.maximum(gw, 1e-4)) * (gw > .001); gh = np.exp(-np.clip(gd - gw, 0, None) / .022) * smooth(.75, .50, np.abs(th - g0)); c_ = c_ * (1 - .35 * gh)[:, None]; c_ = mix(c_, hexc('#efe4ff'), gi); em = mix(em + hexc('#7a5cff') * (gh * .26)[:, None], mix(hexc('#a97cff'), hexc('#ffffff'), smooth(.3, 1., gi)) * .9, gi); hm = hm - .006 * gi + .0030 * gh * (1 - gi)
    dl = LTR.query(P, workers=-1)[0]; lt = np.exp(-(dl / .12) ** 1.4) * (1 - .75 * hd); c_ = mix(c_, hexc('#b9a4ff'), lt * .34); em = em + hexc('#7a5cff') * (lt * .28)[:, None]
    return c_, hm, np.clip(.86 + .10 * m2 - .50 * wet - .30 * hd * rf, .28, 1.), em  # matt, wet only in thin lines
K._skin = skin
belly = lambda A, N: smooth(1.75, 2.55, np.arctan2(A[:, 0], A[:, 1] - Y0)) * .9 * (lambda q: np.maximum(smooth(-.10, -.25, q[:, 2]), smooth(.0, .03, LY(q) - q[:, 1])))(K.hp(A))
K.coat('#0b3339', '#13616a', '#4fa39a', 'slick', .05, relief=.6, rough=.86, under=belly, nose=None, mouthc='#241a30')
# ------------------------------------------------------------ pose: every bone takes the frame of the swimming line
prev = rot(0, np.degrees(YAW), 0); K.pose['root'] = [0, YAW, 0]
for i in range(N_): r = fr(SM[i]) @ prev.T; K.pose[f's{i}'] = eul(r); prev = fr(SM[i])
hd = HFR; K.pose['head'] = eul(hd @ rot(0, 0, 0) @ prev.T); K.pose['jaw'] = [.0, 0, 0]; 
def rm(v): return rot(0, 0, np.degrees(v[2])) @ rot(0, np.degrees(v[1]), 0) @ rot(np.degrees(v[0]), 0, 0)
AT = {n: (q, a) for n, q, a in b.bones}
def glob(n):
    if n is None: return np.eye(3), V(0, 0, 0)
    q, a = AT[n]; R, t = glob(q); j = R @ a + t; r_ = rm(K.pose.get(n, [0, 0, 0])); return r_ @ R, r_ @ (t - j) + j
R0, T0 = glob('s0'); TIP = R0 @ V(0, Y0, zr(L)) + T0; back = lambda v: (np.asarray(v) - T0) @ R0  # from the picture to the rest pose
LC = TIP + UP * -.46 + CR * .02; AX = unit(UP * 1. + CR * .22 + CF * .10); AR = align(AX); NL = 34
def lathe(pf, seg=28): return np.array([V(r_ * np.cos(t), y, r_ * np.sin(t)) for r_, y in pf for t in np.arange(seg) / seg * 6.2832]), np.array([t for i in range(len(pf) - 1) for j in range(seg) for t in ([i * seg + j, (i + 1) * seg + j, i * seg + (j + 1) % seg], [i * seg + (j + 1) % seg, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg])])
def part(v, f, t, pal, bone, side=None):
    q = v[f]; nn = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]); f = f if (nn * (q.mean(1) - v.mean(0))).sum() > 0 or side is not None else f[:, ::-1]; K.parts.append(((back(v), f, np.c_[2 * K.T(pal) + np.clip(t, .01, .99), np.zeros(len(v))]), 8, bone, False))
b.bone('orb0', 's0', back(LC)); a_ = np.linspace(-np.pi / 2, np.pi / 2, 19)
for R_, pal, sg in ((.178, 'lamp', 28), (.088, 'globe', 20)): v, f = lathe([(R_ * np.cos(t), R_ * np.sin(t)) for t in a_], sg); part(LC + v @ AR.T, f, np.full(len(v), .5), pal, 'orb0')  # a ball of plasma: a small sun, and round it torn light that never stands still
SW = unit(CR - AX * (CR @ AX) + CF * .25); SW = unit(SW - AX * (SW @ AX))
for k in (1, -1):  # the last two rays of his fin have grown long and hold it, like a stone in a ring
    P_ = [TIP + AX * .05 - SW * .004 * k, TIP - AX * .055 + SW * .085 * k, LC + AX * .215 + SW * .225 * k, LC + AX * .03 + SW * .292 * k, LC - AX * .150 + SW * .235 * k, LC - AX * .275 + SW * .105 * k, LC - AX * .300 + SW * .030 * k]; K.hard2([back(q) for q in P_], [.022, .024, .022, .019, .015, .009, .0012], 'ray', 's0', False, flat=.62, n=34, seg=10)
# ------------------------------------------------------------ real lightning: a bright core inside a violet skin of light, jagged, branching, tapering
K.pal('core', ['#fffbe8', '#ffffff', '#ffffff'], glow=1.); K.pal('halo', ['#f0e4ff', '#a97cff', '#6a3cf0'], glow=.95)
def strike(a, c_, bow, amp, r_, seed, br=4, dep=1, tip=(.55, .55)):
    """One stroke from a to c_: [(points, radii)], the first is the stem, then its branches."""
    g = np.random.default_rng(seed); a, c_ = np.asarray(a, float), np.asarray(c_, float); l = np.linalg.norm(c_ - a); n = max(6, int(l / .052)); u = np.linspace(0, 1, n + 1); P = a + (c_ - a) * u[:, None] + np.asarray(bow, float) * (4 * u * (1 - u))[:, None]; D = np.zeros((n + 1, 3))
    for m, k in ((3, 1.), (7, .60), (15, .38), (n, .16)):
        q = np.sort(np.r_[0, np.linspace(0, 1, m + 1)[1:-1] + g.uniform(-.3, .3, max(m - 1, 0)) / m, 1]); d = g.normal(size=(len(q), 3)); d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9; d[0] = d[-1] = 0; D += k * np.stack([np.interp(u, q, d[:, i]) for i in range(3)], 1)
    P = P + D * amp * l; out = [(P, r_ * np.interp(u, [0, .12, .85, 1], [tip[0], 1, .85, tip[1]]))]
    for j in range(br):
        i = int(n * np.clip((j + .7) / (br + .4) + g.uniform(-.05, .05), .08, .92)); t = unit(P[min(n, i + 2)] - P[max(0, i - 2)]); w = g.normal(size=3); w = unit(w - t * (w @ t)); an = np.radians(g.uniform(28, 55)); e_ = P[i] + (t * np.cos(an) + w * np.sin(an)) * l * g.uniform(.15, .36) * (1.1 - .5 * j / br); out += strike(P[i], e_, (0, 0, 0), amp * 1.15, r_ * .55, seed * 31 + j, 2 if dep and np.linalg.norm(e_ - P[i]) > .16 else 0, 0, (1., .08))
    return out
def lightning(S_, bn, back=None, flat=False, hw=8.5):
    """Core: a thin tube. Light: four thin blades round it, so that from every side the core has a violet edge."""
    for P, R_ in S_:
        T = unit3(np.gradient(P, axis=0)); n1 = unit3(np.cross(T, V(0, 1, 0) if flat else V(.43, .15, .89))); n2 = np.cross(T, n1); n1, n2 = (n1, n2) if flat else ((n1 + n2) * .7071, (n2 - n1) * .7071); m = len(P); v, f, t = [], [], []; a = np.arange(5) / 5 * 6.2832; v0 = (P[:, None] + R_[:, None, None] * (np.cos(a)[None, :, None] * n1[:, None] + np.sin(a)[None, :, None] * n2[:, None])).reshape(-1, 3)
        f0 = np.array([q for i in range(m - 1) for k in range(5) for q in ([i * 5 + k, i * 5 + (k + 1) % 5, (i + 1) * 5 + k], [i * 5 + (k + 1) % 5, (i + 1) * 5 + (k + 1) % 5, (i + 1) * 5 + k])]); w = v0[f0[:10]]; f0 = f0 if (np.cross(w[:, 1] - w[:, 0], w[:, 2] - w[:, 0]) * (w.mean(1) - P[:2].mean(0))).sum() > 0 else f0[:, ::-1]
        put = lambda v, f, pal, t: K.parts.append(((v if back is None else back(v), f, np.c_[2 * K.T(pal) + np.clip(t, .02, .98), np.zeros(len(v))]), 8, bn, False)); put(v0, f0, 'core', np.full(len(v0), .7))
        for d in ((n1, -n1) if flat else (n1, n2, -n1, -n2)):
            v = np.concatenate([P + d * R_[:, None] * .5, P + d * (R_ * hw * .36)[:, None], P + d * (R_ * hw)[:, None]]); f = np.array([q for o_ in (0, m) for i in range(o_, o_ + m - 1) for q in ([i, i + 1, m + i], [i + 1, m + i + 1, m + i])]); k = np.r_[np.full(m, .25), np.full(m, .72), np.full(m, .97)]; put(v, f, 'halo', k); put(v + np.cross(d, T)[np.tile(np.arange(m), 3)] * 1e-4, f[:, ::-1], 'halo', k)
PO = np.array([(lambda R, t: R @ V(0, Y0, zr(q)) + t)(*glob(f's{bone_i(q)}')) for q in S[::12]]); SS = S[::12]; LIT = []
near = lambda c0, s0, s1, d: (lambda m, q: (lambda i: (q[i] - unit(q[i] - c0) * float(RR(SS[m][i])) * 1.01, f's{bone_i(SS[m][i])}'))(int(((q - c0) @ unit(d)).argmax())))((SS > s0) & (SS < s1), PO[(SS > s0) & (SS < s1)])  # the inner skin of a loop, on the side d
def arc(a, c_, bow, amp, rad, seed, br, bn, tip=(.14, .10)):
    q = strike(a, c_, bow, amp, rad, seed, br, 1, tip); q = q[:1] + [w for w in q[1:] if br < 3 or np.linalg.norm(w[0] - FC_, axis=1).min() > .34 * H];  # no branch may cross the face
    Rn, Tn = glob(bn); lightning(q, bn, lambda v: (np.asarray(v) - Tn) @ Rn); LIT.append(back(np.vstack([w for w, _ in q])))
AT.update({n: (q, a) for n, q, a in b.bones}); HR, HT = glob('head'); MU = HR @ h(*(HG + GM * .16)) + HT; FC_ = HR @ h(0, .06, .12) + HT; C2, C1 = PO[(SS > 3.2) & (SS < 6.)].mean(0), PO[(SS > 6.2) & (SS < 10.4)].mean(0)
arc(C1 - UP * .42 - CR * .10, C1 + UP * .06, V(0, 0, 0), .060, .0075, 3, 4, f's{bone_i(8.)}', (.06, 1.)); arc(C1 + UP * .06, C2, V(0, 0, 0), .070, .0080, 9, 3, f's{bone_i(5.)}', (1., 1.)); arc(C2, MU, (CF * .30 + CR * -.10), .045, .0085, 14, 3, 'head', (1., .5))  # up the axis, from loop to loop, into the mouth
for c0, s0, s1, d, up_, sd in ((C1, 6.2, 10.4, CF - CR * .5, -.10, 21), (C1, 6.2, 10.4, CR, .02, 22), (C1, 6.2, 10.4, -CR - CF * .3, -.16, 23), (C2, 3.2, 6., -CR + CF * .2, .10, 24), (C2, 3.2, 6., CR * .4 + CF, .22, 25), (C2, 3.2, 6., -CF, .16, 26)): a, bn = near(c0, s0, s1, d); arc(a, c0 + UP * up_, UP * .06, .080, .0042, sd, 2, bn, (.2, .5))  # every loop feeds it
arc(TIP + UP * -.01, LC + AX * .205, V(0, 0, 0), .10, .0055, 8, 0, 'orb0')
g_ = np.random.default_rng(3); hw_ = lambda *q: HR @ h(*q) + HT
for m in (1, -1):  # two feelers on each side, smooth and short: they sweep back past the cheek along the neck and end in light
    for q0, q1, q2, q3, w in (((.071, -.012, .425), (.150, -.030, .380), (.205, -.075, .180), (.215, -.060, -.120), .0062), ((.077, -.010, .370), (.135, -.055, .310), (.170, -.130, .130), (.180, -.170, -.080), .0048)): K.hard2([h(*(V(*q) * V(m, 1, 1))) for q in (q0, lerp(V(*q0), V(*q1), .55), q1, q2, q3)], np.array([w * .8, w, w * .92, w * .55, .0004]) * H, 'feeler', 'head', False, n=30, seg=7)
for j in range(3): z, v = lipat((16, 40, 52)[j], 1 if j < 2 else -1, .0); z = z * V(1 if j % 2 else -1, 1, 1); arc(MU, HR @ h(*z) + HT, V(0, 0, 0), .10, .0026, 60 + j, 0, 'head', (1., .1))  # it plays between his teeth
b.bone('perch', 'root', V(0, 0, 0)); RT, TT_ = glob('root') if 'root' in AT else (np.eye(3), V(0, 0, 0)); K.lift = .10; gb = lambda v: (np.asarray(v) - TT_) @ RT
for j in range(5): a = np.random.default_rng(90 + j).normal(size=3); arc(LC + unit(a) * .07, LC + unit(a) * .176, V(0, 0, 0), .11, .0036, 91 + j, 0, 'orb0', (1., .3))  # threads inside the ball
LTR = cKDTree(np.vstack(LIT))
_pal = K._pal
def palpaint(p, t, x, P, N, wob=0.):
    if p is K.pals['lipt']: m = noise3(P, 24., 3) - .5; g = smooth(.1, .8, N[:, 1] + .6 * m); return mix(hexc('#1c4f74'), hexc('#6a3aa8'), smooth(.1, .75, t)) * (.75 + .55 * g)[:, None], .001 * m, np.full(len(P), .72), hexc('#a97cff') * (.05 + .06 * g)[:, None]
    if p is K.pals['browt']:  # ring scales along the brow, one behind the other
        q = K.hp(P); bz = q[:, 2]; m, m9 = noise3(P * V(1, 1, .35), 16., 3) - .5, noise3(P * V(1, 1, .25), 60., 2) - .5; c_ = ramp(['#0a4152', '#1b4f7c', '#6a35a4', '#c9359a', '#ff6fb8'], np.clip(smooth(.42, .02, bz) + .10 * m, 0, 1)) * (.86 + .5 * m9)[:, None]; g = smooth(.55, .98, N[:, 1] + .2 * m) * smooth(.38, .10, bz); c_ = mix(c_, hexc('#ffdc92'), g * .75); return c_, .0016 * m9, np.full(len(P), .8), hexc('#ff4fae') * (.14 * smooth(.30, .05, bz))[:, None] + hexc('#ffc93a') * (g * .22)[:, None]  # one smooth ridge, teal at the nose, magenta where it becomes silk
    if p is K.pals['lamp']:
        Q = P @ R0.T + T0 - LC; n1, n2 = noise3(Q + 3., 9., 3) - .5, noise3(Q + 8., 20., 3) - .5; fil = smooth(.075, .0, np.abs(n1 + .35 * n2)); c_ = ramp(['#5a1ea8', '#b03ac8', '#ff7a5a', '#ffd06a', '#fff6d8'], np.clip(.26 + .9 * n1 + .62 * fil, 0, 1)); return c_, .002 * fil, np.full(len(P), .9), c_ * (.62 + .38 * fil)[:, None]
    if False:
        Q = (P @ R0.T + T0 - LC) @ AR; an = np.arctan2(Q[:, 2], Q[:, 0]); y = Q[:, 1] / .195; hl = (an / 6.2832 - y * 1.6) % 1; w = smooth(.075, .030, np.abs(hl - .5)) * smooth(.86, .70, np.abs(y)); g = 1 - np.abs(y); c_ = mix(hexc('#ff9a2a'), hexc('#ffe27a'), smooth(.0, .8, g)); c_ = mix(c_, hexc('#fffbe6'), w); return c_, .002 * w, np.full(len(P), .3), c_ * (.62 + .36 * w)[:, None]
    if p is K.pals['loop']:
        m = noise3(P, 9., 3) - .5; c_ = mix(hexc('#ffb03a'), ramp(['#0f5b66', '#07303c', '#2b2a78', '#7a3f9a'], np.clip(t + .5 * m, 0, 1)), smooth(.04, .30, t)); li = smooth(.22, .04, t); return c_, .002 * m, np.full(len(P), .32), hexc('#ffb52e') * (li * .55)[:, None]
    return _pal(p, t, x, P, N, wob)
K._pal = palpaint
from wonder import wonder
VT_ = cKDTree(vp)
def silkend(A, N, q, P): d_, i_ = VT_.query(A); return smooth(.64, 1., i_ / 60.) * .98 * (d_ < .30), 0, 0.
wonder(K, flow=['fin', 'silk'], colors=['#12143f', '#7a3fb8', '#ff9ad2'], ends=[silkend, ('halo', -.10, 1.), ('lamp', -.5, 1.4)], into='light', trace='ripples', heart=tuple(back(LC)), power=tuple(float(q_) for q_ in h(*(HG + GM * .25))), reach=.55)
from zapkit import firm; firm(K)
K.save(tris=84000)
from dab import dab  # the shadow pass leaves two dark flecks on the cheek and three pale splinters under the jaw: filled from the skin around them
dab(sys.argv[1], spots=[(m * x, y, z, r) for x, y, z, r in ((.316, 1.010, 11.345, .042), (.172, .711, 11.640, .034), (.129, .711, 11.602, .032), (.131, .757, 11.235, .046), (.2255, .796, 11.650, .036)) for m in (1, -1)], auto=True)
