"""ELECTRIC 2. RIBBOLT, the lamp in the brown water.
Power: the chin. The charge runs round the coil, leaps across it from turn to turn and gathers under the chin, and Straight Up presses it to the foe.
One idea: a piece of the night river got up and swam away through the air, and the lights of the village are still mirrored in it.
Impossible body: his skin is dark water, not skin. Along his sides stand the lamps of the houses on the bank, and under every lamp its own trembling reflection. He shines with lights that are not there.
Something that cannot be: the end of his tail is not joined to him any more. It came loose in three turns that hang in the air round a ball of light, the lamp he keeps burning for the village. A spark crosses the gap.
Invented outline: a coil that floats, a hem of silk that never stops rippling, and two long ribbons that stream from his cheeks.
Real animal behind it: Electrophorus, the electric eel of the brown Amazon floodplain, the strongest living battery. It has one long fin under the belly, and to hit hard it curls until the circuit closes.
Face: shy. Broad and soft, huge eyes in which the lamp is mirrored too, heavy lids, scales from brow to nose, and the long mouth of an eel with a few needle teeth.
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
K = Beast('electric_02'); GLOW = '#2f8f96'; b = K.b; rnd = np.random.default_rng(5); K.lift = .16
K.pal('fin', ['#123a5e', '#7a2a9a', '#ff5fb4'], glow=0., rough=.72); K.pal('silk', ['#123a5e', '#7a2a9a', '#ff5fb4'], rough=.72); K.pal('fan', ['#123a5e', '#7a2a9a', '#ff5fb4'], rough=.72); K.pal('lamp', ['#ffffff']); K.pal('globe', ['#ff9a3c', '#ffd35a', '#fff4c0'], glow=.85, rough=.3); K.pal('loop', ['#ffffff']); K.pal('ray', ['#0f4f55', '#8f1f66', '#e23a9b', '#ffd83a', '#fff3b0'], glow=(.0, .80), rough=.4); K.pal('ripple', ['#fff1a8', '#3fe0d0', '#1a7f96'], glow=.75); K.pal('tooth', ['#2f9a9c', '#8fe6dc', '#e6fff8'], glow=.16, rough=.08); K.pal('spark', ['#ffd83a', '#fff6c0', '#ffd83a'], glow=.95)
# ------------------------------------------------------------ the line it swims, drawn as the camera sees it: (right, up, towards us), from the tail tip to the head
CR, CF, UP = V(.866, 0, -.5), V(.5, 0, .866), V(0, 1, 0); W_ = lambda q: CR * q[0] + UP * q[1] + CF * q[2]
lo = []
for a in np.radians(np.arange(-8, -806, -14)): t = (-8 - np.degrees(a)) / 798; R_ = .43 + .035 * np.sin(a + .6) + .115 * t; lo.append((.66 - .62 * t + R_ * np.cos(a), 1.10 - .13 * t + R_ * .98 * np.sin(a), -.95 + .92 * t))
PTS = [(1.80, 1.98, -1.38), (1.72, 2.14, -1.36), (1.53, 2.22, -1.31), (1.31, 2.12, -1.24), (1.155, 1.88, -1.16), (1.095, 1.60, -1.08), (1.085, 1.32, -1.00)] + lo + [(-.26, .47, .03), (-.54, .56, .14), (-.78, .75, .34), (-.91, 1.00, .60), (-.92, 1.24, .90), (-.84, 1.38, 1.20)]
C = catmull([W_(q) for q in PTS], 4000); sl = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; L = sl[-1]; N_ = 50
S = np.linspace(0, L, 2401); C = np.stack([np.interp(L - S, sl, C[:, i]) for i in range(3)], 1); MID = (C.min(0) + C.max(0)) / 2 * V(1, 0, 1); C = C - MID; F_ = -unit3(np.gradient(C, axis=0))  # s: 0 head .. L tail tip, F_: the way it swims
tt_ = np.clip((S - 1.6) / (L - 4.0), 0, 1)[:, None]; ctr = W_((.04, .97, 0)) + (CR * .62 + UP * .13) * tt_ - MID; out = C - ctr; out = out - np.outer(out @ CF, CF); out = unit3(out); neck = smooth(2.0, 1.1, S)[:, None]; tl = smooth(L - 1.7, L - .9, S)[:, None]; G = out * (1 - neck) * (1 - tl) + -UP * neck + unit3(np.tile(-UP * .8 + CR * .6, (len(S), 1))) * tl
G[S > L - .9] = G[np.searchsorted(S, L - .9)]
for _ in range(400): G[1:-1] = (G[:-2] + G[1:-1] * 2 + G[2:]) / 4
BN = unit3(G - (G * F_).sum(1)[:, None] * F_);
for i in range(int(np.searchsorted(S, L - 2.3)), len(S)): BN[i] = unit(BN[i - 1] - F_[i] * (BN[i - 1] @ F_[i]))  # the tail follows without any twist
X3 = unit3(np.cross(-BN, F_)); FR = np.stack([X3, -BN, F_], 2)
RR = PchipInterpolator([0, .25, .7, 1.5, 2.8, 4.6, 6.0, L - 1.5, L - .7, L - .25, L], [.170, .166, .165, .166, .160, .142, .118, .088, .060, .034, .010])
HB = PchipInterpolator([0, .72, 1.0, 1.6, 2.8, 5.0, L - 2.9, L - 1.9, L - .5, L - .1, L], [0, .0, .090, .200, .285, .285, .235, .130, .075, .030, .0])  # how far the ribbon fin hangs below the belly
TT = C[-1]; YAW = float(np.arctan2(-TT[0], -TT[2])); ZT = float(np.hypot(TT[0], TT[2])); Y0 = 1.; zr = lambda s: (L - s) - ZT; SB = np.r_[np.linspace(L, L - 2.1, 13)[:-1], np.linspace(L - 2.1, 0, N_ - 11)]; SM = (SB[1:] + SB[:-1]) / 2; js = np.interp(np.arange(N_ * 3) / 3., np.arange(N_ + 1), SB); H = 1.36; K.serpent([(0, Y0, zr(q)) for q in js], RR(js), H=H, head=(0, Y0 + .020, zr(0) + .215), bones=N_, k=.03); H = K.H; h = K.h; bone_i = lambda s: int(np.clip(np.searchsorted(-SB, -s, side='right') - 1, 0, N_ - 1))
at = lambda s, A: np.stack([np.interp(s, S, A[:, i]) for i in range(3)], -1)
def fr(s): M = np.stack([np.interp(s, S, FR[:, i, j]) for i in range(3) for j in range(3)]).reshape(3, 3); U_, _, Vt = np.linalg.svd(M); return U_ @ Vt
def eul(R): return [float(np.arctan2(R[2, 1], R[2, 2])), float(-np.arcsin(np.clip(R[2, 0], -1, 1))), float(np.arctan2(R[1, 0], R[0, 0]))]
# ------------------------------------------------------------ head: long and narrow, one clean brow line that runs from the nose over the eye and on into the ribbon
c, e = K._c, K._e; K.nz = .36; K.nos = []
e('head', (0, .030, -.050), (.158, .118, .240), .06); e('head', (0, .006, .140), (.116, .080, .250), .07); e('head', (0, -.014, .370), (.082, .047, .195), .06); e('head', (.098, -.030, -.010), (.078, .086, .150), .06); e('head', (0, .016, .450), (.046, .021, .080), .035)
BROW = catmull([V(.041, .036, .415), V(.056, .058, .315), V(.086, .096, .205), V(.120, .126, .090), V(.143, .146, -.030), V(.152, .160, -.130)], 41)
br_ = lambda t: .0050 + .0095 * np.sin(np.pi * min(1, .06 + t * 1.05)) ** .8
for i in range(0, 40, 4): c('head', BROW[i], BROW[i + 4], br_(i / 40) * .74, br_((i + 4) / 40) * .74, .024)  # only the soft bed, the scaled ridge is one stroke on top
q_, _ = _ray(b.arrays(), h(0, -.004, .400), V(.27, .20, 1.) / 1.055, .5); b.cut('head', q_, V(.0062, .0048, .015) * H, .006 * H)
EY, ER = V(.0830, .046, .150), .0640; LK = ER / .043; D0 = unit(V(.74, .10, .66)); U0 = unit(np.cross(UP, D0)); V0 = np.cross(D0, U0)
b.cut('head', h(*(EY + D0 * .052)), V(.060, .032, .034) * H, .018 * H, np.stack([U0, V0, D0], 1)); b.ell('head', h(*EY), V(1, 1, 1) * ER * H, .004 * H)
def onball(x, y, k=1.): x, y = x / ER, y / ER; return EY + (U0 * x + V0 * y + D0 * np.sqrt(max(0., 1 - x * x - y * y))) * ER * k
def lid(pts, rad, k, sm):
    Q = catmull([onball(x * LK, y * LK, k) for x, y in pts], 11)
    for i in range(10): t = np.sin(np.pi * (i + .5) / 10) ** .5; c('head', Q[i], Q[i + 1], rad * (.60 + .40 * t), rad * (.60 + .40 * t), sm)
# U0 points outward and back: the eye is long, low at the nose and rising to the back, and the upper lid rests on the iris
UPL, LOL = [(-.0400, -.0070), (-.024, .0035), (.000, .0090), (.024, .0105), (.0395, .0085)], [(-.0400, -.0090), (-.022, -.0190), (.003, -.0215), (.025, -.0130), (.0395, .0050)]
lid([(x * .96, y + .0225) for x, y in UPL], .0120, 1.02, .012); lid([(x * .98, y + .0110) for x, y in UPL], .0100, 1.03, .010); lid(UPL, .0068, 1.055, .006)
lid([(x * .96, y - .0205) for x, y in LOL], .0110, 1.01, .012); lid([(x * .98, y - .0100) for x, y in LOL], .0085, 1.02, .010); lid(LOL, .0056, 1.045, .006)
e('jaw', (0, -.082, .050), (.138, .054, .215), .06); e('jaw', (0, -.070, .325), (.084, .028, .200), .05); e('jaw', (0, -.098, .000), (.108, .054, .170), .06); e('jaw', (0, -.094, .390), (.046, .028, .085), .030)  # a slim jaw, and the chin where the charge gathers
MY = PchipInterpolator([0, 14, 34, 66, 98, 130], [-.0455, -.0500, -.0570, -.0610, -.0590, -.0440]); AE = 130.  # the mouth by angle round the snout: a small hook in front, then one long line back under the eye
A0 = b.arrays(); UL, LL, MP = [], [], []; O_ = h(0, -.052, .200)
for a in np.linspace(0, AE, 53):
    r_ = np.radians(a); q, n = _ray(A0, O_, V(np.sin(r_), 0, np.cos(r_)), .6); z = (q - K.hc) / H; n = unit(V(n[0], 0, n[2])); k = float(smooth(AE, 90, a)); y = float(MY(a)); MP.append((z[0], y, z[2]))
    UL.append((V(z[0], y + .0070, z[2]) - n * (.0070 - .002 * k), .0070 * (.45 + .55 * k))); LL.append((V(z[0], y - .0070, z[2]) - n * (.0076 - .003 * k), .0070 * (.45 + .55 * k)))
MP = catmull(MP, 200); mt = cKDTree(MP[:, [0, 2]]); LY = lambda q: MP[mt.query(np.c_[np.abs(q[:, 0]), q[:, 2]], workers=-1)[1], 1]
A1 = b.arrays()
for z_ in np.linspace(-.12, .43, 15): q_, _ = _ray(A1, h(0, 0, z_), UP, .5); b.cut('head', q_ + UP * .0035 * H, V(.0100, .0105, .032) * H * (1 - .45 * float(smooth(.25, .43, z_))), .010 * H)  # a shallow groove down the middle
A2 = b.arrays(); ML = []
for a in np.linspace(0, AE - 1, 44): r_ = np.radians(a); q, n = _ray(A2, V(O_[0], K.hc[1] + float(MY(a)) * H, O_[2]), V(np.sin(r_), 0, np.cos(r_)), .7); ML.append(q - unit(n) * .0010 * H)
K.pal('mline', ['#08202e', '#10384a'], rough=.7); K.pal('browt', ['#ffffff']); ML = np.array(ML)
for _ in range(2): ML[1:-1] = (ML[:-2] + 2 * ML[1:-1] + ML[2:]) / 4
K.hard2(list(ML), np.interp(np.arange(44), [0, 6, 30, 43], [.0020, .0028, .0024, .0003]) * H, 'mline', 'head', True, n=44, seg=6)  # mouth and brow are drawn, not painted: a painted line breaks where the skin is cut for the texture
K.hard2([h(*q) for q in BROW[::2]], np.array([max(.0012, br_(t) * 1.04 * float(smooth(0, .10, t + .012))) for t in np.linspace(0, 1, 21)]) * H, 'browt', 'head', True, n=40, seg=10)
K.my = lambda P: K.hc[1] + LY(K.hp(P)) * H; K.mz = (-.02, .54)
K.dec.append(dict(o=h(*(EY + D0 * ER)), d=D0, z=.034 * H))
from eyes import alive
def eyeballs(iris, one, S=384):
    """Real round eyes behind sculpted lids. Dark water: the lamp hangs in them, and its reflection trembles below."""
    from PIL import Image; VV, NN, UU, FF, cols, ems, n = [], [], [], [], [], [], 0; na, nr, TM = 48, 14, np.radians(80)
    for k, m in enumerate((1, -1)):
        g = unit(V(.70 * m + .03, .02, 1.)); u = unit(np.cross(UP, g)); v = np.cross(g, u); th = np.linspace(0, 1, nr) ** .9 * TM; P, T_ = [], []
        for t in th:
            for a in np.arange(na) / na * 2 * np.pi: P.append(g * np.cos(t) + (u * np.cos(a) + v * np.sin(a)) * np.sin(t)); T_.append((.5 + .49 * t / TM * np.cos(a), .5 - .49 * t / TM * np.sin(a)))
        P = np.array(P); o = h(*(EY * V(m, 1, 1))); f = np.array([t for i in range(nr - 1) for j in range(na) for t in ([i * na + j, (i + 1) * na + j, i * na + (j + 1) % na], [i * na + (j + 1) % na, (i + 1) * na + j, (i + 1) * na + (j + 1) % na])])
        w = f[na * 4]; f = f if np.cross(P[w[1]] - P[w[0]], P[w[2]] - P[w[0]]) @ P[w[0]] > 0 else f[:, ::-1]; VV.append(o + P * (ER * H + .0022)); NN.append(P); UU.append(np.array(T_) * V(1, .5) + V(0, .5 * k)); FF.append(f + n); n += len(P)
        y, x = np.mgrid[0:S, 0:S] / (S - 1); x, y = (x - .5) / .49, (.5 - y) / .49; ro = np.hypot(x, y) * 80.; an = np.arctan2(y, x); fib = noise3(np.c_[(np.cos(an) * 8).ravel(), (np.sin(an) * 8).ravel(), (ro * .05).ravel()], 1., 3).reshape(S, S)
        RI, PU = 40., 6.5; ir = smooth(RI + 1.5, RI - 1.5, ro); u_ = np.clip(ro / RI, 0, 1); zg = .10 * np.abs(((an * 9 / 6.2832 + .06 * np.sin(an * 4)) % 1) - .5) * 2 + .05 * (fib - .5); el = smooth(.055, .012, np.abs(u_ - .60 - zg))
        I = mix(mix(hexc('#ffd24a'), hexc('#f0642f'), smooth(.18, .62, u_)), hexc('#8d2496'), smooth(.55, .95, u_)); I = mix(I, hexc('#ffe9a8'), el * .55); c_ = mix(np.broadcast_to(hexc('#0b1a34'), I.shape), I, ir); up = smooth(-.1, .45, y); pu = smooth(1.2, .8, np.hypot(x * 80. / PU, y * 80. / (RI * .78))); c_ = mix(c_, np.broadcast_to(hexc('#0a0714'), c_.shape), pu); em = I * (ir * (1 - pu) * (.95 + .2 * el - .30 * up))[..., None]
        c_, em = alive(c_, em, x * 1.078, y * 1.078, iris=(0, 0, RI / 80 * 1.078), pupil=(PU / RI, .80), calm=.25, fibre=1.1, glow=1., top=.27)
        cols.append(c_); ems.append(em)
    im = lambda q: Image.fromarray((srgb(np.concatenate(q)).clip(0, 1) * 255 + .5).astype(np.uint8)); return dict(name='eye', v=np.vstack(VV), n=np.vstack(NN), uv=np.vstack(UU), f=np.vstack(FF), w=one(n, 'head'), color=im(cols).convert('RGBA'), emit=im(ems), rough=.18)
K._eyes = eyeballs; K.freeze(); LT = b.arrays()
for a, l_, up_ in ((14, .034, -1), (30, .020, -1), (47, .015, -1)):  # three thin needles on each side show below the long line
    r_ = np.radians(a); q, n = _ray(LT, O_, V(np.sin(r_), 0, np.cos(r_)), .6); z = (q - K.hc) / H; n = unit(V(n[0], 0, n[2])); y = float(MY(a)); o = V(z[0], y - .006 * up_, z[2]) + n * .001; K.hard2([h(*(o - UP * .010 * up_ - n * .004)), h(*(o + UP * l_ * .35 * up_ + n * .006)), h(*(o + UP * l_ * up_ + n * .001))], [(.0020 + .100 * l_) * H, (.0014 + .080 * l_) * H, .0005], 'tooth', 'jaw' if up_ > 0 else 'head', True, n=6, seg=7)
K.hit = lambda o, d, far=.7: _ray(K.base, np.asarray(o, float), np.asarray(unit(d), float), float(far))
# ------------------------------------------------------------ the ribbon: one fin under the whole belly, in ripples that travel
def ribbon(s0, s1, n, hf, amp, wl, pal, up=False):
    ss = np.linspace(s0, s1, n); cv, bn = [], []
    for i, s in enumerate(ss):
        r = float(RR(s)); ht = float(hf(s)); ph = 2 * np.pi * s / wl; a = amp * min(1., ht / .10); y_ = 1 if up else -1; e_ = 1 + .16 * np.sin(ph * 1. + 1.) + .07 * np.sin(ph * 2.7)
        cv.append([V(0, Y0 + y_ * (r - .022), zr(s)), V(a * .35 * np.sin(ph), Y0 + y_ * (r + ht * .45 * e_), zr(s) - .02), V(a * np.sin(ph - .5), Y0 + y_ * (r + ht * e_), zr(s) - .05)]); bn.append(f's{bone_i(s)}')
    K.sheet(cv, bn, 0., 0., K.R(pal), 9, 1, (1, 0, 0), 1.); return len(K.sheets) - 1
ONE = [ribbon(.74, L - .02, 330, HB, .110, .72, 'fin')]
# two long ribbons: the brow line itself leaves the head and streams on, up and out, like silk in slow water
VB = 6; vp = catmull([V(*q) for q in ((.072, .080, .255), (.114, .120, .110), (.145, .148, -.040), (.196, .200, -.215), (.330, .330, -.390), (.540, .500, -.460), (.780, .590, -.470), (.950, .730, -.500), (.990, .950, -.550), (.870, 1.130, -.600))], 61); vp = K.hc + vp * np.interp(np.arange(61) / 60, [0, .12, .45, 1], [H, H, 1.22, 1.12])[:, None]  # the root grows with the head, the silk keeps its length
for i in range(VB): K.pair(f'veil{i}', 'head' if i == 0 else f'veil{i-1}', vp[i * 10])
cv, bn = [], []
for i in range(61):
    t = i / 60; T = unit(vp[min(60, i + 1)] - vp[max(0, i - 1)]); rf_ = unit(lerp(V(.30, 1, 0), V(-.25, .30, 1), float(smooth(.18, .55, t)))); n1 = unit(rf_ - T * (rf_ @ T)); n2 = np.cross(T, n1); a = np.radians(120 * float(smooth(.20, 1, t)) + 30 * np.sin(t * 9.) * float(smooth(.15, .40, t))); w = np.interp(t, [0, .10, .24, .40, .62, .86, 1.], [.028, .080, .125, .185, .200, .115, .004]) * 1.15 * (1 + .08 * np.sin(t * 21)); d = n1 * np.cos(a) + n2 * np.sin(a); d2 = -n1 * np.sin(a) + n2 * np.cos(a); lo_ = float(np.interp(t, [0, .15, .40], [.12, .20, .5]))
    cv.append([vp[i] - d * w * lo_, vp[i] + d * w * (.5 - lo_) + d2 * w * .14, vp[i] + d * w * (1 - lo_)]); bn.append('head' if i < 15 else f'veil{min(VB - 1, i // 10)}R')
cv = np.array(cv)
for _ in range(14): cv[1:-1] = (cv[:-2] + 2 * cv[1:-1] + cv[2:]) / 4  # no notch where the brow becomes silk
K.sheet([list(q) for q in cv], bn, 0., 0., K.R('silk'), 9, 1, (1, 0, 0), 1.); VEIL = len(K.sheets) - 1
NS = len(K.sheets)
_sh = K._sheets
def sheets(*a):  # the middle fins exist once, only the pectorals are mirrored
    d = _sh(*a); n = len(d['v']) // 2; r = np.minimum((d['uv'][:, 1] * NS).astype(int), NS - 1); keep = ~((np.arange(2 * n) >= n) & np.isin(r, ONE)); f = d['f'][keep[d['f']].all(1)]; use = np.unique(f); m = np.zeros(2 * n, int); m[use] = np.arange(len(use)); rb = r == ONE[0]; d['w'] = np.array(d['w'], np.float32); d['w'][rb] = skinw(d['v'][rb], d['w'][rb], [q[0] for q in K.b.bones]); d.update(v=d['v'][use], n=d['n'][use], uv=d['uv'][use], w=d['w'][use], f=m[f]); return d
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
    return c_, e_ + hexc('#ff4fae') * (.05 + .09 * k)[:, None] + hexc('#ffc93a') * (ed * .34)[:, None]
K.sheetfn = {'fin': finpaint, 'fan': finpaint, 'silk': lambda *a: finpaint(*a, vl=True)}
# ------------------------------------------------------------ the skin is the river at night: long slow ripples, and the lamps of the village with their reflections
def around(P): s = np.clip((L - ZT) - P[:, 2], 0, L); r = RR(s); return s, r, np.arctan2(np.abs(P[:, 0]), P[:, 1] - Y0)
PER = .47; DSH = [(.050, .040, .0080, .003), (.074, .060, .0080, -.005), (.098, .042, .0072, .006), (.121, .052, .0066, -.004), (.143, .030, .0058, .004), (.164, .038, .0050, -.003), (.184, .018, .0045, .002), (.203, .010, .0040, .000)]
def lamps(P):
    """Lamp, reflections, soft halo, how far down the reflection we are, and how bright this lamp burns."""
    s, r, th = around(P); u = (s - .78) / PER; g = np.floor(u); z = (u - g - .5) * PER; on = (s > .78) * (s < L - 1.05); k = r / .160; a = (th - .66 - .10 * np.sin(g * 2.3)) * r / k; z = z / k + .010 * np.sin(g * 5.1); wv = .0016 * np.sin(z * 58 + g)
    lamp = smooth(1.45, .55, np.hypot(z, a) / (.026 + .003 * np.sin(g * 3.7))); da = np.zeros(len(P)); dn = np.zeros(len(P))
    for a0, w, t, dx in DSH: w = w * (1 + .18 * np.sin(g * 1.9 + a0 * 40)); q = smooth(1.9, .30, np.abs(a - a0 - wv) / (t * np.sqrt(np.clip(1 - ((z - dx) / w) ** 2, .01, 1)))) * (np.abs(z - dx) < w); dn = np.where(q > da, a0 / .21, dn); da = np.maximum(da, q)
    hal = np.exp(-(np.hypot(z / .095, (a - .085) / .135)) ** 2); pul = (.34 + .66 * np.exp(-((((g - 3.) % 8) - 2.) / 1.7) ** 2)) * smooth(.8, 2.6, s); return lamp * on, da * on, hal * on, dn, pul
BT = cKDTree(BROW); MARK = []  # three lines of light run from the eye back along the cheek
for pt_, w0 in ((((.090, .036), (.020, .034), (-.070, .056), (-.170, .096)), .0072), (((.100, .012), (.030, -.002), (-.060, .006), (-.150, .032)), .0062), (((.120, -.008), (.055, -.030), (-.025, -.036), (-.100, -.020)), .0050)): q_ = catmull([V(*a, 0) for a in pt_], 90); MARK.append((cKDTree(q_[:, :2]), w0 * np.interp(np.linspace(0, 1, len(q_)), [0, .12, .5, 1], [.35, 1, .75, .15])))
skin0 = K._skin; YEL, HOT, MAG, AMB = hexc('#ffcf2e'), hexc('#fff6cc'), hexc('#ff4fae'), hexc('#ff9a34')
def skin(P, N):
    c_, hm, ro, em = skin0(P, N); s, r, th = around(P); q = K.hp(P); hd = smooth(-.36, -.16, q[:, 2]); x = np.abs(q[:, 0]); m1, m2 = noise3(P, 6., 4) - .5, noise3(P, 30., 3) - .5
    Q = np.c_[np.sign(P[:, 0]) * th * r * 1., s * .22, np.zeros(len(P))]; f1 = noise3(Q + (m1 * .03)[:, None], 13., 3) - .5; f2 = noise3(Q * V(1, 1.4, 1) + 7., 26., 3) - .5; k = np.clip(th / 3.0, 0, 1); dp = smooth(1.5, L - 1., s)
    bd = ramp(['#06283a', '#0b5160', '#158a92', '#3cc4b6', '#a45cc4'], np.clip(.18 + .56 * k + .55 * m1, 0, 1)); bd = mix(bd, ramp(['#121a4c', '#26348a', '#4a4cc0', '#8260d8', '#cc5cc4'], np.clip(.20 + .56 * k + .55 * m1, 0, 1)), dp * .85)
    rp = smooth(.055, .008, np.abs(f1)) * smooth(-.25, .10, m1); rp2 = smooth(.05, .01, np.abs(f2)) * .5; wa = np.clip(np.maximum(rp, rp2), 0, 1); bd = mix(bd, mix(hexc('#3fb7b4'), hexc('#8f7be0'), dp), wa * (.36 - .16 * k)); hb = .0042 * f1 + .0018 * f2 + .0014 * rp
    c_ = mix(bd, c_, hd * 0.); lm, da, ha, dn, pu = lamps(P); o = 1 - hd; lm, da, ha = lm * o, da * o, ha * o; col = mix(HOT, YEL, smooth(.0, .35, dn)); col = mix(col, AMB, smooth(.35, .75, dn)); col = mix(col, MAG, smooth(.75, 1.05, dn) * .7); c_ = mix(c_, mix(AMB, MAG, .45), ha * (.14 + .46 * pu)); em = mix(AMB, MAG, .3) * (ha * .20 * pu)[:, None]; gl = np.exp(-((th - 1.75) / .62) ** 2) * (.55 + .45 * np.sin(s * 2.1 - .6)) * np.clip(1 + 1.6 * m1, .3, 1.8) * o; ic = mix(hexc('#28e0c8'), hexc('#8a6cff'), dp); c_ = mix(c_, ic, np.clip(gl * .34 + wa * .16 * o, 0, .7)); em = em + ic * (gl * .15 + wa * .10 * o)[:, None]; di = da * (.35 + .65 * pu); c_ = mix(c_, col, di); em = mix(em, col * (.16 + .62 * pu)[:, None], da); c_ = mix(c_, HOT, lm * (.55 + .45 * pu)); em = mix(em, mix(YEL, HOT, .6) * (.28 + .70 * pu)[:, None], lm); hm = hb * (1 - .8 * np.maximum(da, lm)) + .0016 * da
    # fine scales, small on the back, folds towards the belly. They lie over the lamps, so the light comes from below them
    su, sv = th * r / .024, s / .034; r0 = np.floor(sv); dom = np.zeros(len(P))
    for o_ in (0, 1): rw = r0 + o_; uo = su + .5 * (rw % 2); du = uo - np.round(uo); dv = sv - rw; dom = np.maximum(dom, np.clip(1 - np.hypot(du * 1.55, dv * .92 - .12), 0, 1))
    sc = smooth(2.35, 1.5, th) * (1 - hd) * smooth(L - .3, L - 1., s); gap = smooth(.42, .22, dom) * sc; fo = np.abs(((s + .020 * f1 + .010 * m2) / .062) % 1 - .5) * 2; fg = smooth(.22, .0, fo) * smooth(1.6, 2.5, th) * (1 - hd); c_ = c_ * (1 - .34 * gap - .30 * fg)[:, None]; c_ = mix(c_, c_ * 1.22 + .012, smooth(.45, .9, dom) * sc * .55); em = em * (1 - .55 * gap)[:, None]; hm = hm + .0026 * dom * sc - .0024 * fg; wet = np.clip(wa * (1 - hd), 0, 1)
    tip = smooth(L - .30, L - .04, s); c_ = mix(c_, YEL, tip); em = mix(em, YEL * .75, tip)
    # face: calm water, dark above, pale below, the lids a touch of magenta
    lv = np.clip(.66 - 3.1 * q[:, 1] - .25 * N[:, 1] + .55 * m1, 0, 1); fc = ramp(['#0b4a5c', '#0f6f7c', '#22a8a8', '#6ad8c6', '#c8f4e0'], lv); f3 = noise3(np.c_[q[:, 0], q[:, 1] * 2.2, q[:, 2] * .55] * H + (m1 * .03)[:, None], 11., 3) - .5; rf = smooth(.030, .006, np.abs(f3)) * smooth(-.02, .06, q[:, 1]); fc = mix(fc, hexc('#59d0c6'), rf * .15); hu, hv = np.arctan2(x, q[:, 1] + .06) * .13 / .0150, q[:, 2] / .0205; h0 = np.floor(hv); hdm = np.zeros(len(P))
    for o_ in (0, 1): rw = h0 + o_; uo = hu + .5 * (rw % 2); du = uo - np.round(uo); hdm = np.maximum(hdm, np.clip(1 - np.hypot(du * 1.55, (hv - rw) * .92 + .12), 0, 1))
    hs = smooth(-.060, -.030, q[:, 1] + .03 * m1) * smooth(.60, .52, q[:, 2]) * (np.linalg.norm(np.c_[x, q[:, 1:]] - EY, axis=1) > ER * 1.12); hg = smooth(.44, .20, hdm) * hs; nf = smooth(.24, .0, np.abs(((q[:, 2] + .35 * np.abs(q[:, 0]) + .012 * m1) / .050) % 1 - .5) * 2) * smooth(.24, .34, q[:, 2]) * smooth(-.03, .0, q[:, 1]) + .8 * smooth(.24, .0, np.abs(((q[:, 2] - .8 * q[:, 1] + .015 * m1) / .046) % 1 - .5) * 2) * smooth(-.02, -.10, q[:, 2]) * smooth(.05, .09, x); fc = fc * (1 - .34 * hg - .22 * nf)[:, None]; fc = mix(fc, fc * 1.25 + .014, smooth(.45, .9, hdm) * hs * .6); gv = np.exp(-(q[:, 0] / .0085) ** 2) * smooth(.0, .5, N[:, 1]) * smooth(.47, .40, q[:, 2]); fc = fc * (1 - .42 * gv)[:, None]; bd_ = BT.query(np.c_[x, q[:, 1:]], workers=-1)[0]; bl = smooth(.021, .009, bd_); bz = q[:, 2]; fc = mix(fc, ramp(['#0a4152', '#214a80', '#7a2f9c', '#c9359a', '#e2489f'], smooth(.38, .0, bz)), bl * .95); gc_ = smooth(.0095, .0045, bd_) * smooth(.33, .10, bz) * smooth(-.2, .5, N[:, 1]); fc = mix(fc, hexc('#ffdc92'), gc_ * .80); bl = bl * smooth(.30, .05, bz);  # one line: dark teal at the nose, violet over the eye, magenta where it leaves the head as silk
    fc = mix(fc, hexc('#0b3a4e'), .45 * np.exp(-((bd_ - .030) / .012) ** 2) * (q[:, 1] < .13)); ge = np.exp(-(np.linalg.norm(np.c_[x, q[:, 1:]] - (EY + D0 * ER), axis=1) / .062) ** 6); fc = mix(fc, hexc('#0a1f3e'), ge * .55); fc = fc
    yy = q[:, 1] - LY(q); fr_ = (np.abs(np.degrees(np.arctan2(x, q[:, 2] - .200))) < AE); fr_ = fr_ * smooth(AE, AE - 16, np.degrees(np.arctan2(x, q[:, 2] - .200))); li = np.exp(-(yy / .0060) ** 2) * fr_; lp = np.exp(-(yy / .012) ** 2) * fr_; fc = fc * (1 - .16 * lp)[:, None]; fc = fc * (1 - .28 * li)[:, None]; fh = .0012 * m2 - .0010 * li + .0030 * hdm * hs - .0030 * nf; zy = np.c_[q[:, 2], q[:, 1]]; jd = np.abs(yy + .050 + .012 * smooth(.30, .10, q[:, 2])); jl = np.exp(-(jd / .0055) ** 2) * smooth(-.14, .02, q[:, 2]) * smooth(-.6, -.2, -np.abs(N[:, 1]) + .3); fc = mix(fc, hexc('#d6fff0'), jl * .80)  # the light edge of the jaw
    mk, mg = np.zeros(len(P)), np.zeros(len(P))
    for T_, w_ in MARK: d_, j_ = T_.query(zy, workers=-1); on_ = (x > .05); mk = np.maximum(mk, on_ * smooth(1.2, .6, d_ / w_[j_])); mg = np.maximum(mg, on_ * np.exp(-(d_ / .016) ** 2))
    fc = mix(fc, hexc('#ffb04a'), mg * .40 * (1 - mk)); fc = mix(fc, hexc('#fff0b0'), mk); c_ = mix(c_, fc, hd); hm = hm * (1 - hd) + fh * hd; em = em * (1 - hd)[:, None] + (hexc('#8ff0dc') * (jl * .32)[:, None] + hexc('#ffc23a') * (mk * .85 + mg * .16)[:, None] + hexc('#ff4fae') * (bl * .14)[:, None] + hexc('#ffc93a') * (gc_ * .22)[:, None]) * hd[:, None]
    sd = np.linalg.norm(np.c_[x, q[:, 1:]] - EY, axis=1) - ER; so = hd * np.exp(-np.clip(sd, 0, None) / .008); c_ = c_ * (1 - .60 * so)[:, None]
    ch = hd * np.exp(-(np.linalg.norm((np.c_[x, q[:, 1:]] - V(0, -.140, .370)) / V(1.0, .8, 1.35), axis=1) / .050) ** 2); c_ = mix(c_, hexc('#cdbcff'), ch * .35); em = em + hexc('#7a5cff') * (ch * .22)[:, None]  # the chin: only the light of the sparks that gather there
    dl = LTR.query(P, workers=-1)[0]; lt = np.exp(-(dl / .085) ** 1.4) * (1 - .75 * hd); c_ = mix(c_, hexc('#b9a4ff'), lt * .34); em = em + hexc('#7a5cff') * (lt * .28)[:, None]
    return c_, hm, np.clip(.86 + .10 * m2 - .50 * wet - .30 * hd * rf, .28, 1.), em  # matt, wet only in thin lines
K._skin = skin
belly = lambda A, N: smooth(1.75, 2.55, np.arctan2(A[:, 0], A[:, 1] - Y0)) * .9 * (lambda q: np.maximum(smooth(-.10, -.25, q[:, 2]), smooth(-.005, .035, LY(q) - .010 - q[:, 1])))(K.hp(A))
K.coat('#0b3339', '#13616a', '#4fa39a', 'slick', .05, relief=.6, rough=.86, under=belly, nose=None, mouthc='#241a30')
# ------------------------------------------------------------ pose: every bone takes the frame of the swimming line
prev = rot(0, np.degrees(YAW), 0); K.pose['root'] = [0, YAW, 0]
for i in range(N_): r = fr(SM[i]) @ prev.T; K.pose[f's{i}'] = eul(r); prev = fr(SM[i])
hd = rot(26, 0, 0) @ rot(0, -10, 0) @ fr(0); K.pose['head'] = eul(hd @ rot(0, 0, 0) @ prev.T); K.pose['jaw'] = [.0, 0, 0]; 
def rm(v): return rot(0, 0, np.degrees(v[2])) @ rot(0, np.degrees(v[1]), 0) @ rot(np.degrees(v[0]), 0, 0)
AT = {n: (q, a) for n, q, a in b.bones}
def glob(n):
    if n is None: return np.eye(3), V(0, 0, 0)
    q, a = AT[n]; R, t = glob(q); j = R @ a + t; r_ = rm(K.pose.get(n, [0, 0, 0])); return r_ @ R, r_ @ (t - j) + j
R0, T0 = glob('s0'); TIP = R0 @ V(0, Y0, zr(L)) + T0; back = lambda v: (np.asarray(v) - T0) @ R0  # from the picture to the rest pose
LC = TIP + UP * -.52 + CR * .03; AX = unit(UP * 1. + CR * .22 + CF * .10); AR = align(AX); NL = 34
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
def lightning(S_, bn, back=None, flat=False, hw=5.2):
    """Core: a thin tube. Light: four thin blades round it, so that from every side the core has a violet edge."""
    for P, R_ in S_:
        T = unit3(np.gradient(P, axis=0)); n1 = unit3(np.cross(T, V(0, 1, 0) if flat else V(.43, .15, .89))); n2 = np.cross(T, n1); n1, n2 = (n1, n2) if flat else ((n1 + n2) * .7071, (n2 - n1) * .7071); m = len(P); v, f, t = [], [], []; a = np.arange(5) / 5 * 6.2832; v0 = (P[:, None] + R_[:, None, None] * (np.cos(a)[None, :, None] * n1[:, None] + np.sin(a)[None, :, None] * n2[:, None])).reshape(-1, 3)
        f0 = np.array([q for i in range(m - 1) for k in range(5) for q in ([i * 5 + k, i * 5 + (k + 1) % 5, (i + 1) * 5 + k], [i * 5 + (k + 1) % 5, (i + 1) * 5 + (k + 1) % 5, (i + 1) * 5 + k])]); w = v0[f0[:10]]; f0 = f0 if (np.cross(w[:, 1] - w[:, 0], w[:, 2] - w[:, 0]) * (w.mean(1) - P[:2].mean(0))).sum() > 0 else f0[:, ::-1]
        put = lambda v, f, pal, t: K.parts.append(((v if back is None else back(v), f, np.c_[2 * K.T(pal) + np.clip(t, .02, .98), np.zeros(len(v))]), 8, bn, False)); put(v0, f0, 'core', np.full(len(v0), .7))
        for d in ((n1, -n1) if flat else (n1, n2, -n1, -n2)):
            v = np.concatenate([P + d * R_[:, None] * .5, P + d * (R_ * hw)[:, None]]); f = np.array([q for i in range(m - 1) for q in ([i, i + 1, m + i], [i + 1, m + i + 1, m + i])]); k = np.r_[np.full(m, .05), np.full(m, .95)]; put(v, f, 'halo', k); put(v + np.cross(d, T)[np.r_[np.arange(m), np.arange(m)]] * 1e-4, f[:, ::-1], 'halo', k)
PO = np.array([(lambda R, t: R @ V(0, Y0, zr(q)) + t)(*glob(f's{bone_i(q)}')) for q in S[::12]]); SS = S[::12]; LIT = []
def coil(deg, s0, s1, k=-1.02):
    """The skin of the coil at this angle as the camera sees it, on the turn between s0 and s1. k -1: inner side of the ring, +1: outer side."""
    m = (SS > s0) & (SS < s1); q = PO[m]; c0 = (PO[(SS > 1.7) & (SS < 4.2)]).mean(0); a = np.degrees(np.arctan2((q - c0) @ UP, (q - c0) @ CR)); i = int(np.abs((a - deg + 180) % 360 - 180).argmin()); s_ = SS[m][i]; w = q[i] - c0; w = unit(w - CF * (w @ CF)); return q[i] + w * float(RR(s_)) * k + CF * .02, f's{bone_i(s_)}'
def arc(a, c_, bow, amp, rad, seed, br, bn, tip=(.14, .10)):
    q = strike(a, c_, bow, amp, rad, seed, br, 1, tip); q = q[:1] + [w for w in q[1:] if br < 3 or np.linalg.norm(w[0] - FC_, axis=1).min() > .34 * H];  # no branch may cross the face
    Rn, Tn = glob(bn); lightning(q, bn, lambda v: (np.asarray(v) - Tn) @ Rn); LIT.append(back(np.vstack([w for w, _ in q])))
AT.update({n: (q, a) for n, q, a in b.bones}); HR, HT = glob('head'); CHIN = HR @ h(0, -.150, .370) + HT; FC_ = HR @ h(0, .02, .24) + HT
for d0, d1, sd, rad, br in ((38, 205, 3, .0092, 3), (82, 292, 9, .0064, 2)): a, bn = coil(d0, 1.9, 5.0); c_, _ = coil(d1, 1.9, 5.0); arc(a, c_, CF * .16, .055, rad, sd, br, bn)  # across the coil, from turn to turn
a, bn = coil(128, 1.9, 5.0, 1.0); arc(a, CHIN, UP * -.16 + CF * .16, .050, .0072, 14, 2, bn, (.14, .5))  # to the chin
a, bn = coil(28, 1.9, 5.0, 1.0); arc(a, LC + (AX * .05 + CF * .10 - CR * .19), UP * .16 + CF * .12, .055, .0082, 5, 2, bn)  # to the caged lamp
arc(TIP + UP * -.01, LC + AX * .205, V(0, 0, 0), .10, .0055, 8, 0, 'orb0')
g_ = np.random.default_rng(3); hw_ = lambda *q: HR @ h(*q) + HT
for m in (1, -1):  # whiskers: from the lip on each side two long sparks trail back beside the neck
    arc(hw_(.060 * m, -.040, .430), hw_(.300 * m, -.230, .400), hw_(.06 * m, .07, .05) - hw_(0, 0, 0), .060, .0016, 71 + m, 1, 'head', (.6, .02)); arc(hw_(.066 * m, -.052, .370), hw_(.200 * m, -.330, .300), hw_(.07 * m, .02, .03) - hw_(0, 0, 0), .060, .0013, 81 + m, 1, 'head', (.6, .02))
for j in range(5): a = np.radians(-150 + 62 * j + g_.uniform(-12, 12)); d = HR @ unit(V(np.sin(a) * .9, -.50, .75 + .3 * np.cos(a))); arc(CHIN, CHIN + d * g_.uniform(.10, .20), V(0, 0, 0), .10, .0028, 60 + j, 0, 'head', (1., .04))
# the ground answers: a puddle of light under him, rings that run out, sparks that creep over it
b.bone('perch', 'root', V(0, 0, 0)); RT, TT_ = glob('root') if 'root' in AT else (np.eye(3), V(0, 0, 0)); YG = float((PO[:, 1] - RR(SS) - 1.18 * HB(SS)).min()) - .20; G0 = PO[(SS > 1.7) & (SS < 4.2)].mean(0) * V(1, 0, 1) + V(0, YG, 0); K.lift = 0.; gb = lambda v: (np.asarray(v) - TT_) @ RT
def groundring(R_, w, pal, seed):
    t = np.linspace(0, 2 * np.pi, 73); wv = 1 + .018 * np.sin(5 * t + seed) + .012 * np.sin(9 * t + 2 * seed); P_ = [G0 + np.stack([np.cos(t) * (R_ + o_) * wv * 1.18, np.full(73, .004), np.sin(t) * (R_ + o_) * wv], 1) for o_ in (-w, 0, w)]; v = np.vstack(P_); f = np.array([q for k in (0, 1) for i in range(72) for q in ([k * 73 + i, (k + 1) * 73 + i, k * 73 + i + 1], [k * 73 + i + 1, (k + 1) * 73 + i, (k + 1) * 73 + i + 1])]); w_ = v[f[0]]; f = f if np.cross(w_[1] - w_[0], w_[2] - w_[0])[1] > 0 else f[:, ::-1]; K.parts.append(((gb(v), f, np.c_[2 * K.T(pal) + np.repeat([.9, .1, .9], 73), np.zeros(len(v))]), 8, 'perch', False))
for R_, w, sd in ((.50, .015, 0), (.74, .009, 2)): groundring(R_, w, 'ripple', sd)
for j in range(7): an = np.radians(j * 51.4 + g_.uniform(-14, 14)); d = V(np.cos(an) * 1.15, 0, np.sin(an)); a = G0 + d * g_.uniform(.06, .48) + V(0, .012, 0); d = rot(0, g_.uniform(-70, 70)) @ d; q = strike(a, a + d * g_.uniform(.20, .46), (0, 0, 0), .085, .0050, 300 + j, 1, 0, (1., .1)); lightning([(np.c_[w[:, 0], np.full(len(w), YG + .012), w[:, 2]], r_) for w, r_ in q], 'perch', gb, True, 4.2)
for j in range(5): a = np.random.default_rng(90 + j).normal(size=3); arc(LC + unit(a) * .07, LC + unit(a) * .176, V(0, 0, 0), .11, .0036, 91 + j, 0, 'orb0', (1., .3))  # threads inside the ball
LTR = cKDTree(np.vstack(LIT))
_pal = K._pal
def palpaint(p, t, x, P, N, wob=0.):
    if p is K.pals['browt']:  # ring scales along the brow, one behind the other
        q = K.hp(P); bz = q[:, 2]; m = noise3(P, 9., 3) - .5; w = (t * 21 + .5 * m) % 1; dm = np.sin(np.pi * w ** .6) ; c_ = ramp(['#0a4152', '#214a80', '#7a2f9c', '#c9359a', '#e2489f'], np.clip(smooth(.38, .0, bz) + .10 * m, 0, 1)); c_ = c_ * (.52 + .60 * dm)[:, None]; g = smooth(.45, .92, N[:, 1] + .2 * m) * smooth(.36, .12, bz) * (.4 + .6 * dm); c_ = mix(c_, hexc('#ffdc92'), g * .85); return c_, .0042 * dm, np.full(len(P), .75), hexc('#ff4fae') * (.14 * smooth(.30, .05, bz) * dm)[:, None] + hexc('#ffc93a') * (g * .24)[:, None]
    if p is K.pals['lamp']:
        Q = P @ R0.T + T0 - LC; n1, n2 = noise3(Q + 3., 9., 3) - .5, noise3(Q + 8., 20., 3) - .5; fil = smooth(.075, .0, np.abs(n1 + .35 * n2)); c_ = ramp(['#5a1ea8', '#b03ac8', '#ff7a5a', '#ffd06a', '#fff6d8'], np.clip(.26 + .9 * n1 + .62 * fil, 0, 1)); return c_, .002 * fil, np.full(len(P), .9), c_ * (.62 + .38 * fil)[:, None]
    if False:
        Q = (P @ R0.T + T0 - LC) @ AR; an = np.arctan2(Q[:, 2], Q[:, 0]); y = Q[:, 1] / .195; hl = (an / 6.2832 - y * 1.6) % 1; w = smooth(.075, .030, np.abs(hl - .5)) * smooth(.86, .70, np.abs(y)); g = 1 - np.abs(y); c_ = mix(hexc('#ff9a2a'), hexc('#ffe27a'), smooth(.0, .8, g)); c_ = mix(c_, hexc('#fffbe6'), w); return c_, .002 * w, np.full(len(P), .3), c_ * (.62 + .36 * w)[:, None]
    if p is K.pals['loop']:
        m = noise3(P, 9., 3) - .5; c_ = mix(hexc('#ffb03a'), ramp(['#0f5b66', '#07303c', '#2b2a78', '#7a3f9a'], np.clip(t + .5 * m, 0, 1)), smooth(.04, .30, t)); li = smooth(.22, .04, t); return c_, .002 * m, np.full(len(P), .32), hexc('#ffb52e') * (li * .55)[:, None]
    return _pal(p, t, x, P, N, wob)
K._pal = palpaint
from wonder import wonder
wonder(K, flow=['fin', 'silk'], ends=[K.m_region(0, vp[-1], (.42, .42, .42), soft=.7), ('halo', -.10, 1.), ('lamp', -.5, 1.4)], into='light', trace='ripples', heart=tuple(back(LC)), power=tuple(float(q_) for q_ in h(0, -.150, .370)), reach=.40)
K.save(tris=88000)
