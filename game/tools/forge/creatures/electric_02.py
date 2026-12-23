"""ELECTRIC 2. RIBBOLT, the lamp in the brown water.
One idea: a piece of the night river got up and swam away through the air, and the lights of the village are still mirrored in it.
Impossible body: his skin is dark water, not skin. Along his sides stand the lamps of the houses on the bank, and under every lamp its own trembling reflection. He shines with lights that are not there.
Something that cannot be: the end of his tail is not joined to him any more. It came loose in three turns that hang in the air round a ball of light, the lamp he keeps burning for the village. A spark crosses the gap.
Invented outline: a coil that floats, a hem of silk that never stops rippling, and two long ribbons that stream from his cheeks.
Real animal behind it: Electrophorus, the electric eel of the brown Amazon floodplain, the strongest living battery. It has one long fin under the belly, and to hit hard it curls until the circuit closes.
Face: shy. Broad and soft, huge eyes in which the lamp is mirrored too, lids that fall to the outer corner, a small closed mouth.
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
K.pal('fin', ['#123a5e', '#7a2a9a', '#ff5fb4'], glow=0., rough=.42); K.pal('silk', ['#123a5e', '#7a2a9a', '#ff5fb4'], rough=.42); K.pal('fan', ['#123a5e', '#7a2a9a', '#ff5fb4'], rough=.42); K.pal('lamp', ['#ffffff']); K.pal('globe', ['#ff9a3c', '#ffd35a', '#fff4c0'], glow=.85, rough=.3); K.pal('loop', ['#ffffff']); K.pal('ray', ['#0f4f55', '#8f1f66', '#e23a9b', '#ffd83a', '#fff3b0'], glow=(.0, .80), rough=.4); K.pal('spark', ['#ffd83a', '#fff6c0', '#ffd83a'], glow=.95)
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
TT = C[-1]; YAW = float(np.arctan2(-TT[0], -TT[2])); ZT = float(np.hypot(TT[0], TT[2])); Y0 = 1.; zr = lambda s: (L - s) - ZT; SB = np.r_[np.linspace(L, L - 2.1, 13)[:-1], np.linspace(L - 2.1, 0, N_ - 11)]; SM = (SB[1:] + SB[:-1]) / 2; js = np.interp(np.arange(N_ * 3) / 3., np.arange(N_ + 1), SB); H = 1.0; K.serpent([(0, Y0, zr(q)) for q in js], RR(js), H=H, head=(0, Y0 + .012, zr(0) + .150), bones=N_, k=.03); H = K.H; h = K.h; bone_i = lambda s: int(np.clip(np.searchsorted(-SB, -s, side='right') - 1, 0, N_ - 1))
at = lambda s, A: np.stack([np.interp(s, S, A[:, i]) for i in range(3)], -1)
def fr(s): M = np.stack([np.interp(s, S, FR[:, i, j]) for i in range(3) for j in range(3)]).reshape(3, 3); U_, _, Vt = np.linalg.svd(M); return U_ @ Vt
def eul(R): return [float(np.arctan2(R[2, 1], R[2, 2])), float(-np.arcsin(np.clip(R[2, 0], -1, 1))), float(np.arctan2(R[1, 0], R[0, 0]))]
# ------------------------------------------------------------ head: broad and flat, jaw muscles, a shelf of a brow, thick lips, nostril tubes
c, e = K._c, K._e; K.nz = .36; K.nos = []
e('head', (0, .040, -.03), (.190, .166, .215), .06); e('head', (0, .010, .100), (.178, .136, .150), .08); e('head', (0, -.038, .190), (.124, .078, .092), .08); e('head', (.100, -.040, -.030), (.090, .100, .165), .07)
c('head', (.040, .118, .185), (.105, .138, .155), .016, .020, .050); c('head', (.105, .138, .155), (.170, .098, .070), .020, .016, .055); b.cut('head', h(.020, .002, .288), V(.0058, .0036, .012) * H, .006 * H)
EY, ER = V(.094, .046, .158), .0720; LK = ER / .043; D0 = unit(V(.36, .03, .93)); U0 = unit(np.cross(UP, D0)); V0 = np.cross(D0, U0)
b.cut('head', h(*(EY + D0 * .064)), V(.066, .055, .040) * H, .030 * H, np.stack([U0, V0, D0], 1)); b.ell('head', h(*EY), V(1, 1, 1) * ER * H, .004 * H)
def onball(x, y, k=1.): x, y = x / ER, y / ER; return EY + (U0 * x + V0 * y + D0 * np.sqrt(max(0., 1 - x * x - y * y))) * ER * k
def lid(pts, rad, k, sm):
    Q = catmull([onball(x * LK, y * LK, k) for x, y in pts], 11)
    for i in range(10): t = np.sin(np.pi * (i + .5) / 10) ** .5; c('head', Q[i], Q[i + 1], rad * (.60 + .40 * t), rad * (.60 + .40 * t), sm)
# U0 points outward: the lids fall towards the outer corner, that is the shy look
lid([(-.0395, .002), (-.027, .0250), (-.004, .0288), (.021, .0196), (.0400, -.0070)], .0085, 1.035, .010)
lid([(-.0395, -.004), (-.025, -.0245), (.001, -.0315), (.024, -.0280), (.0400, -.0120)], .0072, 1.035, .010)
e('jaw', (0, -.084, .060), (.142, .062, .175), .06); e('jaw', (0, -.088, .165), (.100, .046, .080), .06); e('jaw', (0, -.105, .02), (.100, .050, .150), .06)
MY = lambda a: -.0720 + .0040 * np.exp(-(a / 10.) ** 2) - .0050 * np.sin(np.pi * np.clip(a / 44., 0, 1)) + .015 * smooth(26, 50, a)  # lip line by angle round the snout
A0 = b.arrays(); UL, LL, MP = [], [], []; O_ = h(0, -.050, .080)
for a in np.linspace(0, 50, 29):
    r_ = np.radians(a); q, n = _ray(A0, O_, V(np.sin(r_), 0, np.cos(r_)), .6); z = (q - K.hc) / H; n = unit(V(n[0], 0, n[2])); k = float(smooth(50, 22, a)); y = float(MY(a)); MP.append((z[0], y, z[2]))
    UL.append((V(z[0], y + .0095, z[2]) - n * (.0095 - .003 * k), .0095 * (.45 + .55 * k))); LL.append((V(z[0], y - .0095, z[2]) - n * (.0100 - .004 * k), .0095 * (.45 + .55 * k)))
MP = catmull(MP, 200); mt = cKDTree(MP[:, [0, 2]]); LY = lambda q: MP[mt.query(np.c_[np.abs(q[:, 0]), q[:, 2]], workers=-1)[1], 1]
K.my = lambda P: K.hc[1] + LY(K.hp(P)) * H; K.mz = (-.02, .46)
K.dec.append(dict(o=h(*(EY + D0 * ER)), d=D0, z=.034 * H))
def eyeballs(iris, one, S=384):
    """Real round eyes behind sculpted lids. Dark water: the lamp hangs in them, and its reflection trembles below."""
    from PIL import Image; VV, NN, UU, FF, cols, ems, n = [], [], [], [], [], [], 0; na, nr, TM = 48, 14, np.radians(80)
    for k, m in enumerate((1, -1)):
        g = unit(V(.15 * m + .03, -.03, 1.)); u = unit(np.cross(UP, g)); v = np.cross(g, u); th = np.linspace(0, 1, nr) ** .9 * TM; P, T_ = [], []
        for t in th:
            for a in np.arange(na) / na * 2 * np.pi: P.append(g * np.cos(t) + (u * np.cos(a) + v * np.sin(a)) * np.sin(t)); T_.append((.5 + .49 * t / TM * np.cos(a), .5 - .49 * t / TM * np.sin(a)))
        P = np.array(P); o = h(*(EY * V(m, 1, 1))); f = np.array([t for i in range(nr - 1) for j in range(na) for t in ([i * na + j, (i + 1) * na + j, i * na + (j + 1) % na], [i * na + (j + 1) % na, (i + 1) * na + j, (i + 1) * na + (j + 1) % na])])
        w = f[na * 4]; f = f if np.cross(P[w[1]] - P[w[0]], P[w[2]] - P[w[0]]) @ P[w[0]] > 0 else f[:, ::-1]; VV.append(o + P * (ER * H + .0022)); NN.append(P); UU.append(np.array(T_) * V(1, .5) + V(0, .5 * k)); FF.append(f + n); n += len(P)
        y, x = np.mgrid[0:S, 0:S] / (S - 1); x, y = (x - .5) / .49, (.5 - y) / .49; ro = np.hypot(x, y) * 80.; an = np.arctan2(y, x); fib = noise3(np.c_[(np.cos(an) * 8).ravel(), (np.sin(an) * 8).ravel(), (ro * .05).ravel()], 1., 3).reshape(S, S)
        RI, PU = 50., 21.; wo = 1.6 * np.sin(x * 34) + 1.1 * np.sin(x * 61 + 1.); ir = smooth(RI + 1.2, RI - 1.2, ro); pu = smooth(PU + 1.0, PU - 1.0, ro); u_ = np.clip((ro - PU) / (RI - PU), 0, 1); gy = np.clip(.5 - y / 1.15, 0, 1); I = mix(hexc('#7d1f86'), hexc('#ff8a3c'), smooth(.20, .62, gy)); I = mix(I, hexc('#ffe05a'), smooth(.55, .92, gy)); I = I * (.86 + .28 * fib)[..., None] * (1 - .62 * smooth(.80, 1., u_))[..., None]; I = mix(I, hexc('#ffd84a'), (smooth(.16, .0, np.abs(u_ - .05)) * .9))
        ds = np.zeros_like(ro)
        for yy, ww, tt in ((-.30, .27, .022), (-.375, .33, .020), (-.445, .24, .017), (-.51, .15, .014)): ds = np.maximum(ds, smooth(1.25, .75, np.abs(y - yy - wo * .0045) / (tt * np.sqrt(np.clip(1 - (x / ww) ** 2, .02, 1)))) * (np.abs(x) < ww))
        I = mix(I, hexc('#fff7cf'), ds); up = smooth(.0, .55, y); c_ = mix(np.broadcast_to(hexc('#0a2433'), I.shape), I, ir); c_ = mix(c_, np.broadcast_to(hexc('#05060f'), c_.shape), pu); em = I * ((ir * (1 - pu)) * (.46 + .34 * ds - .22 * up))[..., None]; c_ = c_ * (1 - .45 * up)[..., None]
        sp = smooth(1.15, .80, np.hypot((x + .15) / .075, (y - .15) / .065)) + .30 * smooth(1.2, .5, np.hypot((x - .16) / .06, (y + .17) / .04)); c_ = mix(c_, np.ones_like(c_), sp); em = mix(em, np.ones_like(em) * .8, sp); cols.append(c_); ems.append(em)
    im = lambda q: Image.fromarray((srgb(np.concatenate(q)).clip(0, 1) * 255 + .5).astype(np.uint8)); return dict(name='eye', v=np.vstack(VV), n=np.vstack(NN), uv=np.vstack(UU), f=np.vstack(FF), w=one(n, 'head'), color=im(cols).convert('RGBA'), emit=im(ems), rough=.18)
K._eyes = eyeballs; K.freeze(); K.hit = lambda o, d, far=.7: _ray(K.base, np.asarray(o, float), np.asarray(unit(d), float), float(far))
# ------------------------------------------------------------ the ribbon: one fin under the whole belly, in ripples that travel
def ribbon(s0, s1, n, hf, amp, wl, pal, up=False):
    ss = np.linspace(s0, s1, n); cv, bn = [], []
    for i, s in enumerate(ss):
        r = float(RR(s)); ht = float(hf(s)); ph = 2 * np.pi * s / wl; a = amp * min(1., ht / .10); y_ = 1 if up else -1; e_ = 1 + .16 * np.sin(ph * 1. + 1.) + .07 * np.sin(ph * 2.7)
        cv.append([V(0, Y0 + y_ * (r - .022), zr(s)), V(a * .35 * np.sin(ph), Y0 + y_ * (r + ht * .45 * e_), zr(s) - .02), V(a * np.sin(ph - .5), Y0 + y_ * (r + ht * e_), zr(s) - .05)]); bn.append(f's{bone_i(s)}')
    K.sheet(cv, bn, 0., 0., K.R(pal), 9, 1, (1, 0, 0), 1.); return len(K.sheets) - 1
ONE = [ribbon(.74, L - .02, 330, HB, .110, .72, 'fin')]
# two long ribbons stream from behind the cheeks, up and out, like silk in slow water
VB = 6; vp = catmull([V(*q) for q in ((.150, .030, -.120), (.265, .150, -.170), (.380, .360, -.210), (.560, .540, -.260), (.780, .600, -.330), (.940, .720, -.400), (.980, .930, -.470), (.860, 1.110, -.540))], 61); vp = K.hc + vp * H
for i in range(VB): K.pair(f'veil{i}', 'head' if i == 0 else f'veil{i-1}', vp[i * 10])
cv, bn = [], []
for i in range(61):
    t = i / 60; T = unit(vp[min(60, i + 1)] - vp[max(0, i - 1)]); a = np.radians(-30 + 150 * t + 34 * np.sin(t * 9.)); n1 = unit(np.cross(T, V(0, 0, 1))); n2 = np.cross(T, n1); w = np.interp(t, [0, .08, .30, .62, .86, 1.], [.060, .120, .165, .175, .105, .004]) * H * 1.15 * (1 + .10 * np.sin(t * 21)); d = n1 * np.cos(a) + n2 * np.sin(a); d2 = -n1 * np.sin(a) + n2 * np.cos(a)
    cv.append([vp[i] - d * w * .5, vp[i] + d2 * w * .16, vp[i] + d * w * .5]); bn.append(f'veil{min(VB - 1, i // 10)}R')
K.sheet(cv, bn, 0., 0., K.R('silk'), 9, 1, (1, 0, 0), 1.); VEIL = len(K.sheets) - 1
q0, n0 = K.hit(V(0, Y0 - .02, zr(.20)), V(1, -.25, 0)); K.pair('pfa', f's{N_-1}', q0); PF = []
for i, a in enumerate(np.radians(np.linspace(-44, 70, 11))): d = unit(V(.72, -.10 - .50 * np.sin(a), -.62 * np.cos(a) - .10)); l_ = .34 * (1 - .24 * abs(np.sin(a - .2))); r0 = q0 - n0 * .012 + V(0, -.034, -.010) * np.sin(a); PF.append([r0, r0 + d * l_ * .5 + V(.012, .012, 0), r0 + d * l_ + V(.0, -.012, -.02)])
K.sheet(PF, ['pfaR'] * 11, .03, .05, K.R('fan'), 12, 4, (0, 1, 0), 1.); NS = len(K.sheets)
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
    vl = np.full(len(P), vl); m1 = noise3(P * V(1, 1, 1), 5., 3) - .5; k = np.where(vl, np.clip(u * 1.1, 0, 1), np.clip(t, 0, 1)); c_ = ramp(['#17406a', '#5b2c9c', '#c22f97', '#ff6fb8', '#ffc37a'], np.clip(k * .92 + .20 * m1, 0, 1)); ed = np.where(vl, np.maximum(smooth(.90, .99, t), smooth(.10, .01, t)), smooth(.90, .985, t))
    ln = np.abs(((np.where(vl, u * 26, P[:, 2] * 15) + 1.1 * t + .5 * m1) % 1) - .5) * 2; ry = smooth(.80, .98, ln) * smooth(1.05, .3, t); c_ = mix(c_, hexc('#2a2470'), ry * np.where(vl, .0, .45)); sh = smooth(.35, .75, noise3(P * V(1, .6, 1.4), 9., 3)); c_ = mix(c_, hexc('#ff9fd2'), sh * .25 * k); c_ = mix(c_, hexc('#ffe39a'), ed * .9)
    return c_, e_ + hexc('#ff4fae') * (.05 + .09 * k)[:, None] + hexc('#ffc93a') * (ed * .34)[:, None]
K.sheetfn = {'fin': finpaint, 'fan': finpaint, 'silk': lambda *a: finpaint(*a, vl=True)}
# ------------------------------------------------------------ the skin is the river at night: long slow ripples, and the lamps of the village with their reflections
def around(P): s = np.clip((L - ZT) - P[:, 2], 0, L); r = RR(s); return s, r, np.arctan2(np.abs(P[:, 0]), P[:, 1] - Y0)
PER = .47; DSH = [(.050, .040, .0080, .003), (.074, .060, .0080, -.005), (.098, .042, .0072, .006), (.121, .052, .0066, -.004), (.143, .030, .0058, .004), (.164, .038, .0050, -.003), (.184, .018, .0045, .002), (.203, .010, .0040, .000)]
def lamps(P):
    """Lamp, reflections, soft halo, how far down the reflection we are, and how bright this lamp burns."""
    s, r, th = around(P); u = (s - .78) / PER; g = np.floor(u); z = (u - g - .5) * PER; on = (s > .78) * (s < L - 1.05); k = r / .160; a = (th - .66 - .10 * np.sin(g * 2.3)) * r / k; z = z / k + .010 * np.sin(g * 5.1); wv = .0016 * np.sin(z * 58 + g)
    lamp = smooth(1.12, .84, np.hypot(z, a) / (.026 + .003 * np.sin(g * 3.7))); da = np.zeros(len(P)); dn = np.zeros(len(P))
    for a0, w, t, dx in DSH: w = w * (1 + .18 * np.sin(g * 1.9 + a0 * 40)); q = smooth(1.2, .75, np.abs(a - a0 - wv) / (t * np.sqrt(np.clip(1 - ((z - dx) / w) ** 2, .01, 1)))) * (np.abs(z - dx) < w); dn = np.where(q > da, a0 / .21, dn); da = np.maximum(da, q)
    hal = np.exp(-(np.hypot(z / .080, (a - .085) / .115)) ** 2); pul = (.34 + .66 * np.exp(-((((g - 3.) % 8) - 2.) / 1.7) ** 2)) * smooth(.8, 2.6, s); return lamp * on, da * on, hal * on, dn, pul
skin0 = K._skin; YEL, HOT, MAG, AMB = hexc('#ffcf2e'), hexc('#fff6cc'), hexc('#ff4fae'), hexc('#ff9a34')
def skin(P, N):
    c_, hm, ro, em = skin0(P, N); s, r, th = around(P); q = K.hp(P); hd = smooth(-.36, -.16, q[:, 2]); x = np.abs(q[:, 0]); m1, m2 = noise3(P, 6., 4) - .5, noise3(P, 30., 3) - .5
    Q = np.c_[np.sign(P[:, 0]) * th * r * 1., s * .22, np.zeros(len(P))]; f1 = noise3(Q + (m1 * .03)[:, None], 13., 3) - .5; f2 = noise3(Q * V(1, 1.4, 1) + 7., 26., 3) - .5; k = np.clip(th / 3.0, 0, 1); dp = smooth(1.5, L - 1., s)
    bd = ramp(['#04151f', '#07303c', '#0f5b66', '#1f8a8c', '#7a3f9a'], np.clip(.18 + .56 * k + .55 * m1, 0, 1)); bd = mix(bd, ramp(['#0a1030', '#1b2560', '#3a3a9a', '#6a4bb8', '#b24ab0'], np.clip(.20 + .56 * k + .55 * m1, 0, 1)), dp * .85)
    rp = smooth(.055, .008, np.abs(f1)) * smooth(-.25, .10, m1); rp2 = smooth(.05, .01, np.abs(f2)) * .5; wa = np.clip(np.maximum(rp, rp2), 0, 1); bd = mix(bd, mix(hexc('#3fb7b4'), hexc('#8f7be0'), dp), wa * (.36 - .16 * k)); hb = .0042 * f1 + .0018 * f2 + .0014 * rp
    c_ = mix(bd, c_, hd * 0.); lm, da, ha, dn, pu = lamps(P); o = 1 - hd; lm, da, ha = lm * o, da * o, ha * o; col = mix(HOT, YEL, smooth(.0, .35, dn)); col = mix(col, AMB, smooth(.35, .75, dn)); col = mix(col, MAG, smooth(.75, 1.05, dn) * .7); c_ = mix(c_, mix(AMB, MAG, .45), ha * (.10 + .34 * pu)); em = mix(AMB, MAG, .3) * (ha * .10 * pu)[:, None]; di = da * (.35 + .65 * pu); c_ = mix(c_, col, di); em = mix(em, col * (.16 + .62 * pu)[:, None], da); c_ = mix(c_, HOT, lm * (.55 + .45 * pu)); em = mix(em, mix(YEL, HOT, .6) * (.28 + .70 * pu)[:, None], lm); hm = hb * (1 - .8 * np.maximum(da, lm)) + .0016 * da
    tip = smooth(L - .30, L - .04, s); c_ = mix(c_, YEL, tip); em = mix(em, YEL * .75, tip)
    # face: calm water, dark above, pale below, the lids a touch of magenta
    lv = np.clip(.52 - 3.1 * q[:, 1] - .25 * N[:, 1] + .55 * m1, 0, 1); fc = ramp(['#052130', '#0a3f4c', '#13707a', '#46b3a8', '#a9e4cf'], lv); f3 = noise3(np.c_[q[:, 0], q[:, 1] * 2.2, q[:, 2] * .55] * H + (m1 * .03)[:, None], 11., 3) - .5; rf = smooth(.030, .006, np.abs(f3)) * smooth(-.02, .06, q[:, 1]); fc = mix(fc, hexc('#59d0c6'), rf * .15); ck = np.exp(-(np.hypot((q[:, 2] - .175) / .055, (q[:, 1] + .040) / .024)) ** 2) * (x > .06); fc = mix(fc, hexc('#f0589f'), ck * .50); ge = np.exp(-(np.linalg.norm(np.c_[x, q[:, 1:]] - (EY + D0 * ER), axis=1) / .080) ** 6); fc = mix(fc, hexc('#0c2a4c'), ge * .45); fc = fc
    yy = q[:, 1] - LY(q); fr_ = smooth(.058, .075, q[:, 2]) * 0 + (np.abs(np.degrees(np.arctan2(x, q[:, 2] - .080))) < 50); fr_ = fr_ * smooth(50, 44, np.degrees(np.arctan2(x, q[:, 2] - .080))); li = np.exp(-(yy / .0030) ** 2) * fr_; lp = np.exp(-(yy / .012) ** 2) * fr_; fc = mix(fc, hexc('#b2447f'), lp * .30); fc = fc * (1 - .62 * li)[:, None]; fh = .0012 * m2 - .0045 * li; c_ = mix(c_, fc, hd); hm = hm * (1 - hd) + fh * hd; em = em * (1 - hd)[:, None]
    return c_, hm, np.clip(.30 + .10 * m2 + .16 * hd, .2, .8), em
K._skin = skin
belly = lambda A, N: smooth(1.75, 2.55, np.arctan2(A[:, 0], A[:, 1] - Y0)) * .9 * (lambda q: np.maximum(smooth(-.10, -.25, q[:, 2]), smooth(-.005, .035, LY(q) - .010 - q[:, 1])))(K.hp(A))
K.coat('#0b3339', '#13616a', '#4fa39a', 'slick', .05, relief=.6, rough=.42, under=belly, nose=None, mouthc='#241a30')
_unused = ([lambda A, N, q, P: (smooth(.004, .030, LY(q) - .012 - q[:, 1] + .2 * smooth(-.02, -.30, q[:, 2])) * smooth(1.9, 2.7, np.arctan2(A[:, 0], A[:, 1] - Y0)) * smooth(L - ZT - 2.2, L - ZT - .5, P[:, 2]) * .85, '#d9487f', 0.)])
# ------------------------------------------------------------ pose: every bone takes the frame of the swimming line
prev = rot(0, np.degrees(YAW), 0); K.pose['root'] = [0, YAW, 0]
for i in range(N_): r = fr(SM[i]) @ prev.T; K.pose[f's{i}'] = eul(r); prev = fr(SM[i])
hd = rot(32, 0, 0) @ rot(0, 1, 0) @ fr(0); K.pose['head'] = eul(hd @ rot(0, 0, 0) @ prev.T); K.pose['jaw'] = [.0, 0, 0]; K.pose['pfaR'] = [0, .1, .25]; K.pose['pfaL'] = [0, .1, -.05]
K.pose['pfaR'] = [0, .1, .25]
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
b.bone('orb0', 's0', back(LC)); a_ = np.linspace(-np.pi / 2, np.pi / 2, 19); pf = [(.185 * np.cos(t) * (1 - .10 * np.sin(t)), .195 * np.sin(t)) for t in a_]; v, f = lathe(pf); v = LC + v @ AR.T; part(v, f, np.repeat(np.linspace(0, 1, 19), 28), 'lamp', 'orb0')
# three loose turns of the tail round the lamp. Each one is open, ends in a point, and touches nothing
for j, (y, R_, a0, tr) in enumerate(((.150, .215, 20, .020), (-.010, .300, 150, .026), (-.170, .205, 285, .018))):
    b.bone(f'ring{j}', 'orb0', back(LC + AX * y)); th_ = np.radians(a0 + np.linspace(0, 318, 61)); C_ = np.stack([R_ * np.cos(th_), y + .060 * np.linspace(-.5, .5, 61), R_ * np.sin(th_)], 1); rr = tr * np.interp(np.linspace(0, 1, 61), [0, .10, .28, .72, .90, 1], [.05, .55, 1., 1., .55, .05]); tg = unit3(np.gradient(C_, axis=0)); o_ = unit3(C_ * V(1, 0, 1)); u_ = np.cross(tg, o_); sg = 12; ph = np.arange(sg) / sg * 6.2832; v = np.concatenate([C_[i] + rr[i] * (np.cos(ph)[:, None] * o_[i] + np.sin(ph)[:, None] * u_[i]) for i in range(61)]); f = np.array([t for i in range(60) for k in range(sg) for t in ([i * sg + k, (i + 1) * sg + k, i * sg + (k + 1) % sg], [i * sg + (k + 1) % sg, (i + 1) * sg + k, (i + 1) * sg + (k + 1) % sg])])
    q = v[f]; nn = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]); cc = np.repeat(C_, sg, 0)[f].mean(1); f = f if (nn * (q.mean(1) - cc)).sum() > 0 else f[:, ::-1]; part(LC + v @ AR.T, f, np.tile((np.cos(ph) + 1) / 2, 61), 'loop', f'ring{j}', 1)
def spark(a, c_, amp, r_, bn, n=6):
    """One plain running spark: uneven jumps, no side arms."""
    d = unit(c_ - a); s_ = unit(np.cross(d, CF)); g = np.random.default_rng(8); U_ = np.r_[0, np.sort(np.linspace(.18, .84, n - 1) + g.uniform(-.05, .05, n - 1)), 1]; P = [lerp(a, c_, u) + s_ * amp * (1 if j % 2 else -1) * g.uniform(.4, 1.3) * (0 < j < n) for j, u in enumerate(U_)]; Q = [back(lerp(P[j], P[j + 1], t)) for j in range(n) for t in np.linspace(0, 1, 6, endpoint=False)] + [back(P[-1])]; K.hard2(Q, [r_ * .3, r_, r_, r_ * .3], 'spark', bn, False, n=48, seg=6)
# three small globes of light have come loose and hang over the coil like lamps over the water
Rg, Tg = glob('s22'); GC = W_((.06, 1.98, .02)) - MID + UP * K.lift * 0
for j, (a, r_) in enumerate(((100, .062), (215, .046), (335, .036))):
    a = np.radians(a); q = GC + CR * .20 * np.cos(a) + UP * .13 * np.sin(a) + CF * .10 * np.sin(a); b.bone(f'orb{j+1}', 's22', (q - Tg) @ Rg); v, f = lathe([(r_ * np.cos(t), r_ * np.sin(t)) for t in np.linspace(-np.pi / 2, np.pi / 2, 11)], 16); u = v[f]; f = f if (np.cross(u[:, 1] - u[:, 0], u[:, 2] - u[:, 0]) * u.mean(1)).sum() > 0 else f[:, ::-1]; K.parts.append(((((q + v) - Tg) @ Rg, f, np.c_[2 * K.T('globe') + np.clip(v[:, 1] / r_ * .5 + .5, .01, .99), np.zeros(len(v))]), 8, f'orb{j+1}', False))
spark(TIP + UP * -.01, LC + AX * .205, .034, .0110, 'orb0')
_pal = K._pal
def palpaint(p, t, x, P, N, wob=0.):
    if p is K.pals['lamp']:
        Q = (P @ R0.T + T0 - LC) @ AR; an = np.arctan2(Q[:, 2], Q[:, 0]); y = Q[:, 1] / .195; hl = (an / 6.2832 - y * 1.6) % 1; w = smooth(.075, .030, np.abs(hl - .5)) * smooth(.86, .70, np.abs(y)); g = 1 - np.abs(y); c_ = mix(hexc('#ff9a2a'), hexc('#ffe27a'), smooth(.0, .8, g)); c_ = mix(c_, hexc('#fffbe6'), w); return c_, .002 * w, np.full(len(P), .3), c_ * (.62 + .36 * w)[:, None]
    if p is K.pals['loop']:
        m = noise3(P, 9., 3) - .5; c_ = mix(hexc('#ffb03a'), ramp(['#0f5b66', '#07303c', '#2b2a78', '#7a3f9a'], np.clip(t + .5 * m, 0, 1)), smooth(.04, .30, t)); li = smooth(.22, .04, t); return c_, .002 * m, np.full(len(P), .32), hexc('#ffb52e') * (li * .55)[:, None]
    return _pal(p, t, x, P, N, wob)
K._pal = palpaint
from wonder import wonder
wonder(K, flow=['fin', 'silk', 'fan'], ends=[K.m_region(0, vp[-1], (.42, .42, .42), soft=.7)], into='light', trace='ripples', heart=tuple(back(LC)))
K.save(tris=92000)
