"""ELECTRIC 2. RIBBOLT, the lamp in the brown water.
One idea: a shy electric eel whose own body is the coil. It winds itself up like wire on a spool, and one slow light runs round the windings and never catches its tail.
Real animal: Electrophorus voltai of the Amazon floodplain, 860 volts, the strongest living battery. Long round scaleless body with no back fin and no belly fins, one single fin that ripples along the whole belly,
broad flat head, wide mouth with thick lips, two little nostril tubes, small eyes, sensory pits, red-orange throat. To hit hard it really does curl until tail and head close the circuit: that curl is its ring and its pose.
Exaggerated: the length and the belly fin, which becomes the ribbon. From its home: skin as dark as swamp water, a throat like a flooded sunset, lights that only make sense at night.
Shy: soft lids that droop at the outer corner, large pupils, mouth closed, the head comes round the corner of its own coil to have a look at you.
Motif: the ripple, big (coil), medium (ribbon fin, crest), small (windings of light, skin). 60 dark teal, 30 magenta, 10 yellow, the only thing that glows."""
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
K.pal('fin', ['#0d4148', '#8f1f66', '#ff5fb4'], glow=0., rough=.42); K.pal('ray', ['#0f4f55', '#8f1f66', '#e23a9b', '#ffd83a', '#fff3b0'], glow=(.0, .80), rough=.4); K.pal('spark', ['#ffd83a', '#fff6c0', '#ffd83a'], glow=.95)
# ------------------------------------------------------------ the line it swims, drawn as the camera sees it: (right, up, towards us), from the tail tip to the head
CR, CF, UP = V(.866, 0, -.5), V(.5, 0, .866), V(0, 1, 0); W_ = lambda q: CR * q[0] + UP * q[1] + CF * q[2]
lo = []
for a in np.radians(np.arange(-8, -806, -14)): t = (-8 - np.degrees(a)) / 798; R_ = .43 + .035 * np.sin(a + .6) + .115 * t; lo.append((.66 - .62 * t + R_ * np.cos(a), 1.10 - .13 * t + R_ * .98 * np.sin(a), -.95 + .92 * t))
PTS = [(1.70, 1.60, -1.40), (1.79, 1.82, -1.39), (1.73, 2.06, -1.36), (1.53, 2.18, -1.31), (1.31, 2.10, -1.24), (1.155, 1.88, -1.16), (1.095, 1.60, -1.08), (1.085, 1.32, -1.00)] + lo + [(-.26, .47, .03), (-.54, .56, .14), (-.78, .75, .34), (-.91, 1.00, .60), (-.91, 1.21, .90), (-.80, 1.30, 1.20)]
C = catmull([W_(q) for q in PTS], 4000); sl = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; L = sl[-1]; N_ = 50
S = np.linspace(0, L, 2401); C = np.stack([np.interp(L - S, sl, C[:, i]) for i in range(3)], 1); MID = (C.min(0) + C.max(0)) / 2 * V(1, 0, 1); C = C - MID; F_ = -unit3(np.gradient(C, axis=0))  # s: 0 head .. L tail tip, F_: the way it swims
tt_ = np.clip((S - 1.6) / (L - 4.0), 0, 1)[:, None]; ctr = W_((.04, .97, 0)) + (CR * .62 + UP * .13) * tt_ - MID; out = C - ctr; out = out - np.outer(out @ CF, CF); out = unit3(out); neck = smooth(2.0, 1.1, S)[:, None]; tl = smooth(L - 1.7, L - .9, S)[:, None]; G = out * (1 - neck) * (1 - tl) + -UP * neck + unit3(np.tile(-UP * .8 + CR * .6, (len(S), 1))) * tl
G[S > L - .9] = G[np.searchsorted(S, L - .9)]
for _ in range(400): G[1:-1] = (G[:-2] + G[1:-1] * 2 + G[2:]) / 4
BN = unit3(G - (G * F_).sum(1)[:, None] * F_);
for i in range(int(np.searchsorted(S, L - 2.3)), len(S)): BN[i] = unit(BN[i - 1] - F_[i] * (BN[i - 1] @ F_[i]))  # the tail follows without any twist
X3 = unit3(np.cross(-BN, F_)); FR = np.stack([X3, -BN, F_], 2)
RR = PchipInterpolator([0, .25, .7, 1.5, 2.8, 4.6, 6.0, L - 1.5, L - .7, L - .25, L], [.170, .166, .165, .166, .160, .142, .118, .088, .060, .034, .010])
HB = PchipInterpolator([0, .72, 1.0, 1.6, 2.8, 5.0, L - 2.9, L - 1.9, L - .5, L - .1, L], [0, .0, .070, .150, .205, .200, .165, .075, .040, .016, .0])  # how far the ribbon fin hangs below the belly
TT = C[-1]; YAW = float(np.arctan2(-TT[0], -TT[2])); ZT = float(np.hypot(TT[0], TT[2])); Y0 = 1.; zr = lambda s: (L - s) - ZT; SB = np.r_[np.linspace(L, L - 2.1, 13)[:-1], np.linspace(L - 2.1, 0, N_ - 11)]; SM = (SB[1:] + SB[:-1]) / 2; js = np.interp(np.arange(N_ * 3) / 3., np.arange(N_ + 1), SB); H = .90; K.serpent([(0, Y0, zr(q)) for q in js], RR(js), H=H, head=(0, Y0 + .012, zr(0) + .150), bones=N_, k=.03); H = K.H; h = K.h; bone_i = lambda s: int(np.clip(np.searchsorted(-SB, -s, side='right') - 1, 0, N_ - 1))
at = lambda s, A: np.stack([np.interp(s, S, A[:, i]) for i in range(3)], -1)
def fr(s): M = np.stack([np.interp(s, S, FR[:, i, j]) for i in range(3) for j in range(3)]).reshape(3, 3); U_, _, Vt = np.linalg.svd(M); return U_ @ Vt
def eul(R): return [float(np.arctan2(R[2, 1], R[2, 2])), float(-np.arcsin(np.clip(R[2, 0], -1, 1))), float(np.arctan2(R[1, 0], R[0, 0]))]
# ------------------------------------------------------------ head: broad and flat, jaw muscles, a shelf of a brow, thick lips, nostril tubes
c, e = K._c, K._e; K.nz = .36; K.nos = []
e('head', (0, .008, -.06), (.176, .130, .225), .06); e('head', (0, .010, .125), (.152, .096, .185), .07); e('head', (0, -.010, .285), (.110, .060, .105), .06); e('head', (.098, -.030, -.060), (.090, .098, .165), .07)
e('head', (0, .072, .040), (.110, .058, .190), .06); c('head', (.050, .058, .262), (.104, .080, .172), .020, .024, .035); c('head', (.104, .080, .172), (.150, .058, .050), .024, .020, .045)
c('head', (.034, .014, .352), (.041, .022, .378), .0115, .0095, .014); b.cut('head', h(.0425, .0240, .3845), V(.0050, .0050, .012) * H, .003 * H)
EY, ER = V(.112, .044, .176), .0430; D0 = unit(V(.60, .10, .80)); U0 = unit(np.cross(UP, D0)); V0 = np.cross(D0, U0)
b.cut('head', h(*(EY + D0 * .040)), V(.050, .038, .030) * H, .018 * H, np.stack([U0, V0, D0], 1)); b.ell('head', h(*EY), V(1, 1, 1) * ER * H, .004 * H)
def onball(x, y, k=1.): x, y = x / ER, y / ER; return EY + (U0 * x + V0 * y + D0 * np.sqrt(max(0., 1 - x * x - y * y))) * ER * k
def lid(pts, rad, k, sm):
    Q = catmull([onball(x, y, k) for x, y in pts], 11)
    for i in range(10): t = np.sin(np.pi * (i + .5) / 10) ** .5; c('head', Q[i], Q[i + 1], rad * (.60 + .40 * t), rad * (.60 + .40 * t), sm)
# U0 points outward: the lids fall towards the outer corner, that is the shy look
lid([(-.0395, -.002), (-.023, .0170), (.000, .0200), (.021, .0110), (.0395, -.0115)], .0092, 1.035, .0045); lid([(-.039, .012), (-.022, .0310), (.002, .0350), (.024, .0250), (.0400, .001)], .0110, 1.01, .012)
lid([(-.0395, -.005), (-.021, -.0200), (.002, -.0250), (.022, -.0230), (.0395, -.0130)], .0070, 1.035, .0045); lid([(-.034, -.014), (-.016, -.0290), (.006, -.0345), (.026, -.0310), (.0390, -.0190)], .0075, 1.02, .008)
e('jaw', (0, -.080, .090), (.136, .052, .220), .05); e('jaw', (0, -.078, .290), (.092, .041, .092), .04); e('jaw', (0, -.105, .02), (.100, .050, .150), .06)
MY = lambda a: -.0480 - .006 * np.exp(-(a / 14.) ** 2) + .004 * np.exp(-((a - 42) / 22.) ** 2) + .002 * smooth(70, 112, a)  # lip line by angle round the snout
A0 = b.arrays(); UL, LL, MP = [], [], []; O_ = h(0, -.050, .095)
for a in np.linspace(0, 112, 29):
    r_ = np.radians(a); q, n = _ray(A0, O_, V(np.sin(r_), 0, np.cos(r_)), .6); z = (q - K.hc) / H; n = unit(V(n[0], 0, n[2])); k = float(smooth(112, 70, a)); y = float(MY(a)); MP.append((z[0], y, z[2]))
    UL.append((V(z[0], y + .0140, z[2]) - n * (.0065 - .003 * k), .0145 * (.55 + .45 * k))); LL.append((V(z[0], y - .0135, z[2]) - n * (.0085 - .005 * k), .0140 * (.50 + .50 * k)))
for i in range(28): c('head', UL[i][0], UL[i + 1][0], UL[i][1], UL[i + 1][1], .010); c('jaw', LL[i][0], LL[i + 1][0], LL[i][1], LL[i + 1][1], .0025 if i < 23 else .007)
MP = catmull(MP, 200); mt = cKDTree(MP[:, [0, 2]]); LY = lambda q: MP[mt.query(np.c_[np.abs(q[:, 0]), q[:, 2]], workers=-1)[1], 1]
K.my = lambda P: K.hc[1] + LY(K.hp(P)) * H; K.mz = (-.02, .46)
# gill: a soft crescent behind the jaw muscle
g_ = catmull([V(.176, .040, -.175), V(.205, -.005, -.200), V(.196, -.055, -.190), V(.150, -.095, -.165)], 8)
for i in range(7): p, n = _ray(b.arrays(), h(0, g_[i][1], g_[i][2]), V(1, 0, 0) if i < 5 else unit(V(1, -.5, 0)), .4); b.cut(f's{N_-1}', p, V(.0065, .022, .010), .008)
K.dec.append(dict(o=h(*(EY + D0 * ER)), d=D0, z=.034 * H))
def eyeballs(iris, one, S=384):
    """Real round eyes behind sculpted lids. Yellow, very large pupil, dark white, light that comes from inside."""
    from PIL import Image; VV, NN, UU, FF, cols, ems, n = [], [], [], [], [], [], 0; na, nr, TM = 48, 14, np.radians(80)
    for k, m in enumerate((1, -1)):
        g = unit(V(.50 * m, .05, .86)); u = unit(np.cross(UP, g)); v = np.cross(g, u); th = np.linspace(0, 1, nr) ** .9 * TM; P, T_ = [], []
        for t in th:
            for a in np.arange(na) / na * 2 * np.pi: P.append(g * np.cos(t) + (u * np.cos(a) + v * np.sin(a)) * np.sin(t)); T_.append((.5 + .49 * t / TM * np.cos(a), .5 - .49 * t / TM * np.sin(a)))
        P = np.array(P); o = h(*(EY * V(m, 1, 1))); f = np.array([t for i in range(nr - 1) for j in range(na) for t in ([i * na + j, (i + 1) * na + j, i * na + (j + 1) % na], [i * na + (j + 1) % na, (i + 1) * na + j, (i + 1) * na + (j + 1) % na])])
        w = f[na * 4]; f = f if np.cross(P[w[1]] - P[w[0]], P[w[2]] - P[w[0]]) @ P[w[0]] > 0 else f[:, ::-1]; VV.append(o + P * (ER * H + .0022)); NN.append(P); UU.append(np.array(T_) * V(1, .5) + V(0, .5 * k)); FF.append(f + n); n += len(P)
        y, x = np.mgrid[0:S, 0:S] / (S - 1); x, y = (x - .5) / .49, (.5 - y) / .49; ro = np.hypot(x, y) * 80.; an = np.arctan2(y, x); fib = noise3(np.c_[(np.cos(an) * 8).ravel(), (np.sin(an) * 8).ravel(), (ro * .05).ravel()], 1., 3).reshape(S, S)
        RI, PU = 32., 17.5; ir = smooth(RI + 1.2, RI - 1.2, ro); pu = smooth(PU + 1.0, PU - 1.0, ro); u_ = np.clip((ro - PU) / (RI - PU), 0, 1); I = mix(hexc('#ffe45a'), hexc('#d98a10'), smooth(.15, .95, u_)) * (.78 + .44 * fib)[..., None]; I = I * (1 - .70 * smooth(.72, 1., u_))[..., None]; up = smooth(.0, .42, y)
        c_ = mix(np.broadcast_to(hexc('#0b2a30'), I.shape), I, ir); c_ = mix(c_, np.broadcast_to(hexc('#04070c'), c_.shape), pu); em = I * ((ir * (1 - pu)) * (.52 - .36 * up))[..., None]; c_ = c_ * (1 - .55 * up)[..., None]
        sp = smooth(1.15, .80, np.hypot((x + .15) / .075, (y - .15) / .065)) + .30 * smooth(1.2, .5, np.hypot((x - .16) / .06, (y + .17) / .04)); c_ = mix(c_, np.ones_like(c_), sp); em = mix(em, np.ones_like(em) * .8, sp); cols.append(c_); ems.append(em)
    im = lambda q: Image.fromarray((srgb(np.concatenate(q)).clip(0, 1) * 255 + .5).astype(np.uint8)); return dict(name='eye', v=np.vstack(VV), n=np.vstack(NN), uv=np.vstack(UU), f=np.vstack(FF), w=one(n, 'head'), color=im(cols).convert('RGBA'), emit=im(ems), rough=.18)
K._eyes = eyeballs; K.freeze(); K.hit = lambda o, d, far=.7: _ray(K.base, np.asarray(o, float), np.asarray(unit(d), float), float(far))
# ------------------------------------------------------------ the ribbon: one fin under the whole belly, in ripples that travel
def ribbon(s0, s1, n, hf, amp, wl, pal, up=False):
    ss = np.linspace(s0, s1, n); cv, bn = [], []
    for i, s in enumerate(ss):
        r = float(RR(s)); ht = float(hf(s)); ph = 2 * np.pi * s / wl; a = amp * min(1., ht / .10); y_ = 1 if up else -1; e_ = 1 + .10 * np.sin(ph * 2 + 1.)
        cv.append([V(0, Y0 + y_ * (r - .022), zr(s)), V(a * .35 * np.sin(ph), Y0 + y_ * (r + ht * .45 * e_), zr(s) - .02), V(a * np.sin(ph - .5), Y0 + y_ * (r + ht * e_), zr(s) - .05)]); bn.append(f's{bone_i(s)}')
    K.sheet(cv, bn, 0., 0., K.R(pal), 9, 1, (1, 0, 0), 1.); return len(K.sheets) - 1
ONE = [ribbon(.74, L - .02, 330, HB, .075, .60, 'fin')]
# crest: soft swept rays with a web between their roots, a spark on every tip
CZ = [(.150, .15), (.100, .24), (.045, .31), (-.015, .35), (-.080, .36), (-.150, .34), (-.225, .30), (-.305, .24), (-.390, .17), (-.475, .10)]; CV = []
for i, (z, hh) in enumerate(CZ):
    p, n = K.hit(V(0, Y0, K.hc[2] + z * H), V(0, 1, 0)); p[0] = 0; bn = 'head' if z > -.16 else f's{N_-1}'; a = np.radians(28 + 4.2 * i); d1 = V(0, np.cos(a * .55), -np.sin(a * .55)); d2 = V(0, np.cos(a * 1.25), -np.sin(a * 1.25)); d3 = V(0, np.cos(a * 1.9), -np.sin(a * 1.9)); l_ = hh * H; q = [p - d1 * .018, p + d1 * l_ * .36, p + d1 * l_ * .36 + d2 * l_ * .34, p + d1 * l_ * .36 + d2 * l_ * .34 + d3 * l_ * .32]; K.hard2(q, [.0100, .0072, .0046, .0005], 'ray', bn, False, n=24, seg=8, up=(1, 0, 0)); CV.append(([q[0], q[1], lerp(q[2], q[3], .30)], bn))
CC = [CV[0]] + [x for i in range(len(CV) - 1) for x in ([((np.array(CV[i][0]) + np.array(CV[i + 1][0])) / 2 - V(0, .02, .0) * V(0, 1, 0)[None] * np.array([0, .4, 1.6])[:, None], CV[i + 1][1])] + [CV[i + 1]])]; K.sheet([q for q, _ in CC], [w for _, w in CC], 0., 0., K.R('fin'), 9, 2, (1, 0, 0), .92); ONE.append(len(K.sheets) - 1)
# small round pectoral fans, the only paired fins it has
q0, n0 = K.hit(V(0, Y0 - .02, zr(.20)), V(1, -.25, 0)); K.pair('pfa', f's{N_-1}', q0); PF = []
for i, a in enumerate(np.radians(np.linspace(-38, 62, 9))): d = unit(V(.72, -.10 - .50 * np.sin(a), -.62 * np.cos(a) - .10)); l_ = .235 * (1 - .20 * abs(np.sin(a - .2))); r0 = q0 - n0 * .012 + V(0, -.034, -.010) * np.sin(a); PF.append([r0, r0 + d * l_ * .5 + V(.012, .012, 0), r0 + d * l_ + V(.0, -.012, -.02)])
K.sheet(PF, ['pfaR'] * 9, .02, .035, K.R('fin'), 12, 4, (0, 1, 0), 1.); NS = len(K.sheets)
_sh = K._sheets
def sheets(*a):  # the middle fins exist once, only the pectorals are mirrored
    d = _sh(*a); n = len(d['v']) // 2; r = np.minimum((d['uv'][:, 1] * NS).astype(int), NS - 1); keep = ~((np.arange(2 * n) >= n) & np.isin(r, ONE)); f = d['f'][keep[d['f']].all(1)]; use = np.unique(f); m = np.zeros(2 * n, int); m[use] = np.arange(len(use)); rb = r == ONE[0]; d['w'] = np.array(d['w'], np.float32); d['w'][rb] = skinw(d['v'][rb], d['w'][rb], [q[0] for q in K.b.bones]); d.update(v=d['v'][use], n=d['n'][use], uv=d['uv'][use], w=d['w'][use], f=m[f]); return d
K._sheets = sheets; K.ONE = ONE
def skinw(P, W, bn):  # long smooth bends: every point follows three neighbouring bones, body and fin alike
    s = (L - ZT) - P[:, 2]; u = np.interp(-s, -SB, np.arange(N_ + 1.)).clip(1e-6, N_ - 1e-6); i = u.astype(int); t = u - i; B = np.zeros_like(W); o = np.arange(len(P)); ix = np.array([bn.index(f's{j}') for j in range(N_)])
    for d, w in ((-1, .5 * (1 - t) ** 2), (0, .5 + t * (1 - t)), (1, .5 * t * t)): np.add.at(B, (o, ix[np.clip(i + d, 0, N_ - 1)]), w)
    k = smooth(.12, .42, s)[:, None] * (W[:, [bn.index(q) for q in ('pfaR', 'pfaL')]].sum(1) < .5)[:, None]; return (W * (1 - k) + B * k).astype(np.float32)
import kit as _kit; _sk = _kit.skin; _kit.skin = lambda A, P, nb, side: skinw(P, _sk(A, P, nb, side), [q[0] for q in K.b.bones]); K.skinw = skinw
def finpaint(P, u, t, c_, e_):
    ln = np.abs(((P[:, 2] * 26) % 1) - .5) * 2; ry = smooth(.72, .95, ln) * smooth(1.02, .5, t); c_ = mix(c_, hexc('#0e4a52'), ry * .55); rim = smooth(.86, .97, t); c_ = mix(c_, hexc('#ffd1e6'), rim * .75); return c_, e_ + hexc('#ff4fae') * (.05 + .16 * rim)[:, None]
K.sheetfn = {'fin': finpaint}
# ------------------------------------------------------------ windings of light: five to a group, widest in the middle, and one slow pulse that runs along them
def around(P): s = np.clip((L - ZT) - P[:, 2], 0, L); r = RR(s); return s, r, np.arctan2(np.abs(P[:, 0]), P[:, 1] - Y0)
PER, NW, GAP = .46, 5, .050
def windings(P):
    s, r, th = around(P); lean = .055 * (1 - np.cos(th)); q = s + lean - .62; g = np.floor(q / PER); z = (q / PER - g - .5) * PER; k = np.round(z / GAP); on = (np.abs(k) <= NW // 2) * (q > 0) * (s < L - .22); d = np.abs(z - k * GAP); w = (.0155 - .0033 * np.abs(k)) * smooth(.10, .55, th) * smooth(2.72, 2.05, th) * smooth(L - .2, L - 2.6, s) ** .35 * (.55 + .45 * r / .15); pulse = .34 + .66 * np.exp(-((((g - 4.) % 9) - 1.5) / 1.6) ** 2); return on * smooth(w + .0028, w - .0018, d) * (w > .002), on * np.exp(-np.clip(d - w, 0, None) / .014) * (w > .002), pulse, smooth(.0, 1., 1 - d / np.maximum(w, 1e-4))
SL = [(z, np.radians(a)) for z, a in ()]
skin0 = K._skin; YEL, HOT, MAG = hexc('#ffc81e'), hexc('#fff3b0'), hexc('#e23a9b')
def skin(P, N):
    c_, hm, ro, em = skin0(P, N); s, r, th = around(P); q = K.hp(P); hd = smooth(-.36, -.16, q[:, 2]); m1 = noise3(P, 7., 4) - .5; m2 = noise3(P, 30., 3) - .5; c_ = c_ * (1 + .55 * m1 + .22 * m2)[:, None]
    pit = smooth(.30, .12, np.linalg.norm(((np.c_[s, th * .15] / .034 + .35 * np.stack([m1, m2], 1)) % 1) - .5, axis=1)) * smooth(2.4, 1.6, th) * (1 - hd); c_ = c_ * (1 - .22 * pit)[:, None]; hm = hm - .0010 * pit  # sensory pits
    ln, hal, pu, core = windings(P); ln, hal = ln * (1 - hd), hal * (1 - hd); c_ = mix(c_, MAG * .55, np.clip(hal * .55 - ln, 0, 1) * (.4 + .6 * pu)); col = mix(hexc('#a86a0c'), mix(YEL, HOT, core * .8), smooth(.36, .85, pu)); c_ = mix(c_, col, ln); hm = hm + .0022 * ln; em = em + YEL * (hal * .10 * pu)[:, None]; em = mix(em, col * (.05 + .85 * smooth(.34, .95, pu))[:, None], ln)
    tip = smooth(L - .42, L - .12, s); c_ = mix(c_, YEL, tip); em = mix(em, YEL * .8, tip)  # the end of the tail is the lamp the light never catches
    x = np.abs(q[:, 0]); yy = q[:, 1] - LY(q); fr_ = (q[:, 2] > -.06); li = np.exp(-(yy / .0028) ** 2) * fr_ * smooth(-.05, .02, q[:, 2]); lp = np.exp(-(yy / .020) ** 2) * fr_ * smooth(-.05, .02, q[:, 2]); c_ = mix(c_, hexc('#7f3f66'), lp * .30); c_ = c_ * (1 - .58 * li)[:, None]; hm = hm - .003 * li
    ge = np.exp(-(np.linalg.norm((q * V(np.sign(q[:, 0]) + (q[:, 0] == 0), 1, 1)[0] if False else np.c_[x, q[:, 1:]]) - (EY + D0 * ER), axis=1) / .062) ** 4); c_ = mix(c_, hexc('#0a3339'), ge * .45)
    d, j = GT.query(np.c_[x, q[:, 1:]], workers=-1); gl = np.exp(-(d / .012) ** 2); c_ = mix(c_, hexc('#7a1f4c'), gl * .8); em = em + hexc('#ff4fae') * (gl * .05)[:, None]
    d, j = FT.query(np.c_[x, q[:, 1:]], workers=-1); sp = smooth(1.15, .75, d / FR_[j]); c_ = mix(c_, YEL, sp); em = mix(em, YEL * .55, sp); c_ = mix(c_, hexc('#0a3339'), np.exp(-(d / (FR_[j] * 2.2)) ** 2) * (1 - sp) * .6)  # freckles of light on the cheeks
    d, _ = PT.query(np.c_[x, q[:, 1:]], workers=-1); pp = smooth(.0062, .0030, d) * smooth(-.40, -.30, q[:, 2]); c_ = c_ * (1 - .55 * pp)[:, None]; hm = hm - .0022 * pp; cr = hd * smooth(.02, .13, q[:, 1]); c_ = c_ * (1 - .38 * cr)[:, None]; bl = hd * smooth(.52, .60, noise3(P, 11., 3)) * smooth(-.02, .05, q[:, 1]); c_ = mix(c_, hexc('#082327'), bl * .6)
    return c_, hm, np.clip(ro - .10 + .10 * m2, .25, .8), em
GT = cKDTree(catmull(list(g_), 120)); FQ = [(.070, .100, .110, .0072), (.052, .104, .165, .0058), (.036, .088, .215, .0046), (.155, .020, .115, .0075), (.170, .012, .055, .0088), (.176, .004, -.010, .0098), (.176, -.004, -.080, .0088)]; FP, FR_ = [], []
for x, y, z, r in FQ: p, n = K.hit(h(0, .0, z), V(x, y, 0)); FP.append((p - K.hc) / H); FR_.append(r)
FT, FR_ = cKDTree(np.array(FP)), np.array(FR_)
PQ = []
for cv, n_ in (([(.022, .3, .372), (.050, .3, .320), (.062, .3, .235), (.052, .3, .160), (.060, .3, .080), (.085, .3, .000), (.095, .3, -.090), (.090, .3, -.190)], 17),): 
    for x, _, z in catmull([V(*q) for q in cv], n_): p, n = K.hit(h(x, .02, z), V(0, 1, .0)); PQ.append((p - K.hc) / H)
for y0, z0, z1, n_ in ((-.012, .330, -.180, 15), (-.092, .310, -.150, 14), (-.120, .220, -.120, 10)):
    for i, z in enumerate(np.linspace(z0, z1, n_)): p, n = K.hit(h(0, y0 - .006 * np.sin(i * .9), z), V(1, 0, .15 if z > .2 else 0)); PQ.append((p - K.hc) / H)
PT = cKDTree(np.array(PQ)); K._skin = skin
belly = lambda A, N: smooth(1.75, 2.55, np.arctan2(A[:, 0], A[:, 1] - Y0)) * .9 * (lambda q: np.maximum(smooth(-.10, -.25, q[:, 2]), smooth(-.005, .035, LY(q) - .010 - q[:, 1])))(K.hp(A))
K.coat('#0b3339', '#13616a', '#4fa39a', 'slick', .05, relief=.6, rough=.42, under=belly, nose=None, mouthc='#241a30', marks=[lambda A, N, q, P: (smooth(.004, .030, LY(q) - .012 - q[:, 1] + .2 * smooth(-.02, -.30, q[:, 2])) * smooth(1.9, 2.7, np.arctan2(A[:, 0], A[:, 1] - Y0)) * smooth(L - ZT - 2.2, L - ZT - .5, P[:, 2]) * .85, '#d9487f', 0.)])
# ------------------------------------------------------------ pose: every bone takes the frame of the swimming line
prev = rot(0, np.degrees(YAW), 0); K.pose['root'] = [0, YAW, 0]
for i in range(N_): r = fr(SM[i]) @ prev.T; K.pose[f's{i}'] = eul(r); prev = fr(SM[i])
hd = rot(13, 0, 0) @ rot(0, 1, 0) @ fr(0); K.pose['head'] = eul(hd @ rot(0, 0, 0) @ prev.T); K.pose['jaw'] = [.0, 0, 0]; K.pose['pfaR'] = [0, .1, .25]; K.pose['pfaL'] = [0, .1, -.05]
K.save(tris=92000)
