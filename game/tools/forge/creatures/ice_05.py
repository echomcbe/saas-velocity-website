"""ICE 5. Narwhal. NARBOREA, the Lance of the Aurora.
Power: the point of her lance, where the thread gathers into a ball of light; rings of ice slide off it, and the thread sweeps over the sky with a curtain of aurora falling after it that freezes at the hem, Aurora Ribbon and Loose Rings.
ONE IDEA: she is wound out of the northern lights, and somebody is unwinding her. In front a whale; behind the shoulders her skin parts into ribbons of aurora that keep the shape of a whale for a while and then stream away.
WHAT CANNOT BE:
  * between the ribbons there is no flesh. There is a spool, and on it the green thread the rest of her is made of.
  * the thread runs through her, climbs the groove of the lance, leaves it at the tip and goes on up into the sky. Nobody has seen the other end.
HER RING: a thin spiral of clear ice three times round the lance, green light sliding along it.
SHAPE MOTIF: the winding line (thread, lance, ring of ice, ribbons, even the iris). OUTLINE: a long lance and a round brow in front, and for a tail two fans of streaming silk.
FLOW: from the tips of the ribbons along the flank to the lip, round and round the lance, and off into the sky.
COLOUR: violet night with star-white freckles that close up to a white belly, emerald light, a magenta fringe.
WHY ICE: narwhals live between the floes of the Arctic all year and never leave them, under the brightest auroras there are."""
import sys, os, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.interpolate import PchipInterpolator as PI
import kit as kit_, hero as hero_
GLOW = '#2ff2a2'
X_ = hexc
NIGHT, SLATE, PALE, WHITE, SHADE, INK, GREEN, TEAL = [X_(q) for q in ('#170c46', '#3a249a', '#b9b0ff', '#f4f2ff', '#8d84e8', '#0c0626', '#2ff2a2', '#1aa6b8')]
MAGENTA, VIOLET = X_('#ff4fcb'), X_('#6a4bea')
def dense_unwrap(groups):
    """Texture density by region, each region cut free as a whole (the library enlarges the head with one hard cut that smears the triangles on it). Lives in this file only."""
    base = kit_.unwrap
    def f_(v, f, n, size):
        c = v[f].mean(1); g = np.full(len(f), len(groups)); sc = [k for k, _ in groups] + [1.]
        for i, (_, t) in list(enumerate(groups))[::-1]: g[t(c)] = i
        m = len(v); mi, f2, uv = base(np.concatenate([v * k for k in sc]), f + (g * m)[:, None], np.concatenate([n] * len(sc)), size); return mi % m, f2, uv
    kit_.unwrap = f_
class Whale(Beast):
    def _pal(s, p, t, x, P, N, wob=0.):
        k = p.get('kind'); n = len(t); f = N @ unit(V(.45, .65, .60))
        if k == 'tusk':      # x: 0 bottom of the groove, 1 top of the winding
            c = mix(X_('#4a38b8'), X_('#cfd8ff'), smooth(.30, .85, x)) * (1 + .22 * f)[:, None]; c = mix(c, X_('#f7fffc'), .5 * smooth(.6, 1., t)); g = smooth(.34, .08, x); hue = mix(GREEN * np.ones((n, 3)), X_('#a8ffe0'), smooth(.45, 1., t)); c = mix(c, hue, g); st_ = noise3(np.c_[x * 5, t * 60, P[:, 0] * 0], 1., 2) - .5; c = c * (1 + .14 * st_)[:, None]; root = smooth(.05, .0, t); c = mix(c, X_('#5a46c8'), root * .6); return c, .0008 * st_, .22 + .2 * root, hue * (g * (.62 + .25 * np.sin(t * 9.)) * (1 - root))[:, None]
        if k == 'wave':      # t: 0 inner edge, 1 crest; x: along the ribbon
            c = ramp(['#2a2a9a', '#2f9fc0', '#7deccb', '#e4fff6'], np.clip(t + .14 * f, 0, 1)) * (1 + .24 * f)[:, None]; ln = smooth(.60, .72, noise3(np.c_[t * 3.5, x * 26, x * 0], 1., 2)); c = mix(c, X_('#e6fff6'), ln * .45); fo = smooth(.80, .93, t + .10 * (noise3(P, 40., 2) - .5)); c = mix(c, WHITE, fo); return c, .0008 * ln, .16 + .4 * fo, GREEN * (.24 * (1 - fo) * smooth(1.05, .2, t))[:, None]
        if k == 'thread': c = ramp(['#1fd08c', '#4dffb4', '#d6fff0'], np.full(n, .45) + .4 * f); return c, 0 * t, np.full(n, .4), GREEN * (1.15 * p.get('g', 1.) * np.ones(n))[:, None]
        return super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): return paint(s, P, N)
K = Whale('ice_05'); b = K.b; B = b.bone; K.lift = .62; K.alive = .45; K.shade = (.52, .60, .78)
def pal(n, kind, c=('#ffffff',), glow=0., **k): K.pal(n, list(c), glow=glow); K.pals[n].update(kind=kind, **k)
for q in ('tusk', 'wave', 'thread'): pal(q, q)
rj = lambda a: K.r.uniform(-a, a)
# ================= body: a full round barrel, a bulging forehead, a tail that is all muscle. z, y, half width, half height
ST = np.array([(1.215, 1.215, .080, .085), (1.170, 1.218, .175, .185), (1.080, 1.222, .250, .270), (.930, 1.222, .305, .325), (.720, 1.205, .335, .350), (.420, 1.198, .388, .405), (.050, 1.198, .392, .412), (-.330, 1.205, .335, .375), (-.700, 1.222, .240, .310), (-1.000, 1.238, .145, .220), (-1.250, 1.248, .085, .140), (-1.480, 1.252, .062, .080)])
q_ = np.linspace(0, len(ST) - 1, 700); CZ, CY, CW, CH = [PI(range(len(ST)), ST[:, i])(q_) for i in range(4)]; atz = lambda z, A_: np.interp(-np.asarray(z), -CZ, A_)
K.H = H = 1.; HC = K.hc = V(0, 1.21, .93); K.S, K.L = 1.2, 1.; K.nk = [V(0, 1.21, .78)]; K.nb = V(0, 1.21, .70); K.tail = [V(0, 1.25, -1.3)] * 2; h = K.h
CENT = [.62, .22, -.18, -.56, -.90, -1.20]
B('root', None, [0, 0, 0]); B('body1', 'root', V(0, 1.2, CENT[1])); B('body0', 'body1', V(0, 1.2, CENT[1] + .10))
for i in range(2, 6): B(f'body{i}', f'body{i-1}', V(0, float(atz(CENT[i], CY)), CENT[i] + .18))
B('head', 'body0', V(0, 1.21, .80)); B('jaw', 'head', V(0, 1.10, .92))
g_ = np.linspace(0, 699, 60).astype(int); CORE = PI([-1.30, -.90, -.45, -.15, .12, .36, .50], [.020, .035, .22, .50, .77, .945, 1.])                                     # behind the shoulders only a spool is left inside
for a, c in zip(g_[:-1], g_[1:]):
    if CZ[c] < -1.28: break
    z = (CZ[a] + CZ[c]) / 2; ka, kc = (float(CORE(CZ[q])) if CZ[q] < .52 else 1. for q in (a, c)); bn = 'head' if z > .84 else f'body{int(np.argmin(np.abs(np.array(CENT) - z)))}'; b.slab(bn, V(0, CY[a], CZ[a]), V(0, CY[c], CZ[c]), CW[a] * ka, CW[c] * kc, V(0, 1, 0), float((CH[a] + CH[c]) / (CW[a] + CW[c])), .05 if ka > .6 else .02)
e, c = K._e, K._c
e('head', (0, .080, .115), (.225, .205, .200), .10); e('head', (0, -.100, .215), (.122, .062, .085), .06); e('jaw', (0, -.185, .120), (.150, .082, .150), .07); e('head', (.165, -.110, .010), (.098, .115, .140), .10)      # forehead, upper lip, chin, cheek
b.ell('body0', (.225, 1.13, .56), (.150, .180, .230), .12, rot(-12));
# mouth: small, high at the corners. That is how a narwhal is made, and it suits her
MZ, MYY = np.array([1.050, 1.068, 1.095, 1.145, 1.300]), np.array([1.082, 1.078, 1.072, 1.066, 1.062]); my_ = PI(MZ, MYY); K.nz = .30; K.nos = []; K.my = lambda P: my_(np.clip(P[:, 2], MZ[0], MZ[-1])); K.mz = (MZ[0] - HC[2], MZ[-1] - HC[2])
b.cut('head', V(0, 1.565, .70), V(.050, .030, .022), .020)                                                                                 # blowhole
T0, TA = V(.034, 1.132, 1.150), unit(V(.012, .085, 1.)); b.ell('head', T0 + TA * .050, (.090, .080, .050), .035)                              # the lip that holds the tusk
# eye: small, set low and wide like hers really is, with soft folds around it
AT, LK = (.262, -.010, .100), unit(V(.80, .05, .58)); a_ = np.array(AT); yw = np.degrees(np.arctan2(LK[0], LK[2])); K.tilt = 4
b.cut('head', h(*(a_ + LK * .030)), V(.076, .062, .036), .028, rot(0, yw, 4)); b.ell('head', h(*(a_ - LK * .034)), V(.060, .057, .056), .012, rot(0, yw, 0))
EYES['narwal'] = [(-1.06, -.24), (-.66, .20), (-.04, .42), (.58, .40), (1.10, .06), (.70, -.46), (.04, -.70), (-.62, -.58)]
K.look('narwal', at=AT, look=tuple(LK), size=.0640, top='#2ff2a2', low='#ff4fcb', tilt=-2, lid=0, slit=.40, tall=.40, iris=(.02, -.10, .70), glow=.55)
def lid(rng, off, r, d_, k, s_=1.08):
    """Folds of skin that follow the outline of the eye."""
    q = K.dec[0]; p = catmull([(*EYES['narwal'][i], 0) for i in rng], 9)[:, :2]; o = q['o'] + (q['u'] * p[:, :1] * s_ + q['v'] * (p[:, 1:] * s_ + off)) * q['z'] + q['d'] * d_
    for i in range(8): b.cap('head', o[i], o[i + 1], r * (1 - .40 * abs(i - 4) / 4), r * (1 - .40 * abs(i - 3) / 4), k)
lid((0, 1, 2, 3, 4), .22, .0095, .002, .013); lid((0, 7, 6, 5, 4), -.18, .0072, -.002, .009); lid((0, 7, 6, 5, 4), -.70, .0070, -.008, .012, 1.22); lid((0, 1, 2, 3, 4), .74, .0070, -.006, .012, 1.22)
# paddles: short and broad, the tips curled up as in old narwhals
def paddle(n, parent, C_, W_, nrm, flat, bones, k0=.08):
    P = catmull([V(*q) for q in C_], 61); w = PI(np.linspace(0, 1, len(W_)), W_)(np.linspace(0, 1, 61)); par = parent; M = catmull([V(*q) for q in nrm], 61)
    for i in range(bones): K.pair(n + 'abc'[i], par, P[int(60 * i / bones)]); par = n + 'abc'[i]
    for i in range(60): T = unit(P[i + 1] - P[i]); m = unit(M[i] - T * (M[i] @ T)); b.slab(n + 'abc'[min(bones - 1, i * bones // 60)] + 'R', P[i], P[i + 1], w[i], w[i + 1], m, flat * (1.45 - .8 * i / 60), k0 if i < 2 else .005)          # sixty short pieces: with fewer the fin has steps
    return P, w
PF, PW = paddle('pf', 'body0', [(.255, 1.035, .600), (.410, .925, .565), (.580, .850, .460), (.720, .870, .330), (.790, .955, .230)], [.105, .150, .175, .130, .022], [(.45, .85, .20), (.45, .85, .2), (.25, .95, .2), (-.35, .90, .2), (-.75, .60, .2)], .20, 2)
K.pair('fla', 'body5', V(.045, 1.252, -1.30)); B('veil0', 'flaR', V(.55, 1.29, -1.80)); B('veil1', 'flaL', V(-.55, 1.29, -1.80))
MZ = MZ
K.nline = catmull([V(0, 1.2, .5), V(0, 1.21, .78), HC], 40); K.bline = catmull([V(0, 1.2, .6), V(0, 1.2, 0), V(0, 1.23, -.8), V(0, 1.25, -1.3)], 60)
K.freeze()
from eyes import alive
def eye_paint(x, y, shape, top='', low='', pupil='', lash='', white=None, slit=.4, tall=.4, iris=(0, 0, .7), edge=.13, glow=.6, spark=1.):
    """The iris is a curtain of northern light seen from below: emerald rays that stand round the pupil, violet where they end. One fine thread lies in it, unwound once."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, ir = iris; r = np.hypot(x - ix, y - iy) / ir; a = np.arctan2(y - iy, x - ix); ca, sa = np.cos(a).ravel(), np.sin(a).ravel(); W = mix(np.broadcast_to(X_('#150b40'), n + (3,)), X_('#4a34b8'), smooth(.4, -.6, y))
    fo = noise3(np.c_[ca * 2.2, sa * 2.2, 0 * ca], 1., 2).reshape(n) - .5; ry = noise3(np.c_[ca * 9, sa * 9, r.ravel() * .5], 1., 3).reshape(n); hem = .62 + .34 * fo; g = mix(X_('#1fd08a') * np.ones(n + (3,)), X_('#8dffc8'), smooth(.62, .38, r)); g = mix(g, X_('#17907e'), smooth(.45, .75, r + .3 * fo)); g = mix(g, X_('#7a48e0'), smooth(-.06, .20, r - hem - .12)); g = mix(g, X_('#c04cc8'), smooth(.90, 1.0, r) * .5); g = g * (.55 + .95 * smooth(.25, .75, ry))[..., None]
    sp = np.abs(r - (.60 + .16 * ((a / 6.283 + .30) % 1))) ; th = smooth(.022, .004, sp) * smooth(.02, .12, (a / 6.283 + .30) % 1) * smooth(.98, .80, (a / 6.283 + .30) % 1); g = mix(g, X_('#c8ffe2'), th * .24); g = g * (1 - .35 * smooth(0, .55, y - iy))[..., None]; im = smooth(1.03, .97, r); c = mix(W, g, im); e = g * (im * glow)[..., None]
    pm = smooth(1.08, .92, r / slit); c = mix(c, X_('#070318'), pm); e = e * (1 - pm)[..., None]; sh = smooth(-.36, .02, d) * smooth(-.05, .30, y); c = c * (1 - .50 * sh)[..., None]; e = e * (1 - .5 * sh)[..., None]
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(X_('#0a0522'), c.shape), c, inn); e = e * inn[..., None]; up = edge * (.50 + .70 * smooth(-.25, .25, y)); return alive(np.dstack([c, smooth(.012, -.012, d - up)]), e, x, y, iris=iris, pupil=(slit, slit), calm=0.45, edge=edge)          # eyes.py: depth, soft pupil, shadow of the lid, wet rim
hero_.eye_paint = eye_paint
# ================= tools
def add(v, f, tt, xx, pal_, bone, mirror=False): K.parts.append(((np.asarray(v, float), np.asarray(f), np.c_[np.asarray(tt, float) + 2 * K.T(pal_), np.asarray(xx, float)]), 8, bone, mirror))
def grid(G, tt, xx, pal_, bone, mirror=False, wrap=True, out=None):
    """Skin over a grid of points G[i, j]; j runs round when wrap. out: centre of every row, to turn the faces outward."""
    n, m = G.shape[:2]; f = np.array([q for i in range(n - 1) for j in range(m if wrap else m - 1) for q in ([i * m + j, (i + 1) * m + j, i * m + (j + 1) % m], [i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m])]); v = G.reshape(-1, 3)
    if out is not None: nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (nn * (v[f].mean(1) - np.repeat(out, m, 0)[f[:, 0]])).sum() > 0 else f[:, ::-1]
    add(v, f, np.asarray(tt).ravel(), np.asarray(xx).ravel(), pal_, bone, mirror)
# ================= the lance: two windings, always to the left, light in the groove
TL_ = 1.62; Q = align(TA); tq, ta_, tu = Q[:, 0], Q[:, 1], Q[:, 2]; ta_ = ta_ if ta_ @ TA > 0 else -ta_
def axis(t): return T0 + TA * (TL_ * np.asarray(t))[..., None] + V(0, .055, 0) * (np.asarray(t) ** 2)[..., None]                                          # a hint of a curve, no broomstick
NT_, MT_ = 230, 36; tt_ = np.linspace(0, 1, NT_) ** .92; an = np.arange(MT_) / MT_ * 6.283; TW = 6.283 * 9.; rad_ = np.interp(tt_, [0, .05, .5, .9, 1.], [.060, .064, .044, .018, .0035]); wind = lambda a, t: .5 + .5 * np.cos(2 * a - TW * 2 * t); W2 = wind(an[None], tt_[:, None]) ** .55
R_ = rad_[:, None] * (.80 + .26 * W2); G = axis(tt_)[:, None] + (tq[None, None] * np.cos(an)[None, :, None] + tu[None, None] * np.sin(an)[None, :, None]) * R_[..., None]; hand = np.sign(np.dot(np.cross(tq, tu), TA))                       # hand: which way the grid runs round
grid(G, np.repeat(tt_[:, None], MT_, 1), W2, 'tusk', 'head', out=axis(tt_)); add(np.vstack([G[-1], [axis(1.) + TA * .008]]), np.array([[j, (j + 1) % MT_, MT_] if hand < 0 else [(j + 1) % MT_, j, MT_] for j in range(MT_)]), np.ones(MT_ + 1), np.ones(MT_ + 1), 'tusk', 'head')
def tube(C, rr, pal_, bone, m=6, x=None):
    """The thread."""
    C = np.asarray(C, float); T = unit3(np.gradient(C, axis=0)); U1 = unit3(np.cross(T, V(.3, .1, 1.) if abs(T[0, 2]) < .8 else V(0, 1, .1))); U2 = np.cross(T, U1); a = np.arange(m) / m * 6.283; G = C[:, None] + (U1[:, None] * np.cos(a)[None, :, None] + U2[:, None] * np.sin(a)[None, :, None]) * np.broadcast_to(rr, len(C))[:, None, None]; grid(G, np.repeat(np.linspace(0, 1, len(C))[:, None], m, 1), np.zeros(G.shape[:2]), pal_, bone, out=C)
tw = np.linspace(.0, 1., 220); aw_ = TW * tw + np.pi / 2; er_ = tq[None] * np.cos(aw_)[:, None] + tu[None] * np.sin(aw_)[:, None]; THR = axis(tw) + er_ * (np.interp(tw, tt_, rad_) * .98 + .004)[:, None]; tube(THR, .0085 * (1 - .45 * tw), 'thread', 'head', 5)                                       # the thread climbs the lance in its groove
B('veil2', 'head', axis(1.)); q0 = THR[-1]; SKYT = catmull([THR[-12], q0, q0 + V(.00, .05, .22), q0 + V(.02, .20, .46), q0 + V(.10, .48, .56), q0 + V(.20, .80, .34), q0 + V(.12, 1.00, -.14), q0 + V(-.16, 1.06, -.66), q0 + V(-.12, 1.10, -1.20), q0 + V(.18, 1.22, -1.72), q0 + V(.30, 1.44, -2.10)], 170); B('veil3', 'veil2', SKYT[75]); B('veil4', 'veil3', SKYT[120])
def needle(p_, d, L_, w, bone, pal_='wave', m=5):
    """A hewn needle of ice."""
    p_, d = np.asarray(p_, float), unit(d); u1 = unit(np.cross(d, V(.31, .2, 1.))); u2 = np.cross(d, u1); a = np.arange(m) / m * 6.283 + rj(1.); C = p_ + d * (np.array([0, .30, .62, 1.]) * L_)[:, None]; G = C[:, None] + (u1 * np.cos(a)[:, None] + u2 * np.sin(a)[:, None])[None] * (np.array([.62, 1., .66, .02]) * w)[:, None, None]; v = []
    for i in range(3):
        for j in range(m): A_, B_, C_, D_ = G[i, j], G[i + 1, j], G[i, (j + 1) % m], G[i + 1, (j + 1) % m]; v += [A_, B_, C_, C_, B_, D_]
    v = np.array(v); f = np.arange(len(v)).reshape(-1, 3); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (nn * (v[f].mean(1) - (p_ + d * L_ * .4))).sum() > 0 else f[:, ::-1]; v = v[f.ravel()]; f = np.arange(len(v)).reshape(-1, 3); t = np.clip((v - p_) @ d / L_, 0, 1); add(v, f, .10 + .85 * t, np.repeat(K.r.uniform(0, 1, len(f)), 3), pal_, bone)
POSE = dict(root=[-.26, 0, -.12], body0=[-.06, .10, 0], head=[-.06, .12, .06], body2=[.16, -.12, 0], body3=[.20, -.16, 0], body4=[.18, -.14, -.06], body5=[.12, .06, -.10], flaR=[-.10, 0, .10], flaL=[-.10, 0, -.10], pfaR=[.10, -.10, -.16], pfaL=[0, .10, .10])
# HER POWER, the source: at the point of the lance the thread winds itself into a ball of light
a = np.linspace(0, 6.283 * 9, 260); th_ = np.arccos(np.cos(a / 9 * 2.5)); c0 = axis(1.) + TA * .030; BALL = c0 + .040 * np.stack([np.sin(a) * np.sin(a * .37), np.cos(a), np.sin(a) * np.cos(a * .37)], 1); tube(BALL, .0062, 'thread', 'head', 5)
# and rings of ice slide off it, one after another, along the thread
SKT = unit3(np.gradient(SKYT, axis=0)); SKL = np.r_[0, np.cumsum(np.linalg.norm(np.diff(SKYT, axis=0), axis=1))]
for i, (d_, r0) in enumerate(((.17, .070), (.33, .108), (.54, .150))):
    j = int(np.searchsorted(SKL, d_ + SKL[16])); T_ = unit(SKT[j] + V(rj(.16), rj(.16), 0)); u1 = unit(np.cross(T_, V(0, 1, .1))); u2 = np.cross(T_, u1); B(f'ring{i}', 'head', SKYT[j]); a = np.arange(40) / 40 * 6.283; k_ = r0 * (1 + .035 * np.sin(a * 5 + i) + .02 * np.sin(a * 11 + i)); C = SKYT[j] + (u1 * np.cos(a)[:, None] + u2 * np.sin(a)[:, None]) * k_[:, None]; er2 = unit3(C - SKYT[j]); q_ = np.arange(7) / 7 * 6.283; tk = (.0095 + .045 * r0) * (1 + .28 * np.sin(a * 4 + i * 2) + .12 * np.sin(a * 9 + i)); G = C[:, None] + (er2[:, None] * np.cos(q_)[None, :, None] * 1.5 + T_[None, None] * np.sin(q_)[None, :, None] * .8) * tk[:, None, None]; G = np.concatenate([G, G[:1]]); grid(G, np.repeat((.5 + .5 * np.cos(q_))[None], 41, 0), np.repeat(np.linspace(0, 1, 41)[:, None], 7, 1), 'wave', f'ring{i}', out=np.r_[C, C[:1]])
    for q in range(9): a_q = K.r.uniform(0, 6.283); e_q = u1 * np.cos(a_q) + u2 * np.sin(a_q); K.ball(SKYT[j] + e_q * r0 * K.r.uniform(.8, 1.15) - T_ * K.r.uniform(.02, .12), K.r.uniform(.003, .008), 'wave', f'ring{i}', False)
# the curtain that falls from the thread; its hem has already frozen into needles
DWN = -((rot(*np.degrees(POSE['head'])) @ rot(*np.degrees(POSE['body0'])) @ rot(*np.degrees(POSE['root']))).T)[:, 1]
CI0, CI1, CM = 44, 169, 9; ci = np.arange(CI0, CI1 + 1, 1); cs_ = (ci - CI0) / (CI1 - CI0); CHH = np.interp(cs_, [0, .10, .30, .55, .80, 1.], [.03, .30, .62, .74, .58, .22]) * (1 + .10 * np.sin(cs_ * 23)); csd = unit3(np.cross(SKT[ci], V(0, 1, 0))); cd = np.linspace(0, 1, CM); CUR = SKYT[ci][:, None] + DWN[None, None] * (CHH[:, None] * cd[None])[..., None] + csd[:, None] * ((.075 * np.sin(cs_ * 31)[:, None] + .035 * np.sin(cs_ * 67 + 1)[:, None]) * cd[None] ** .8 + .10 * cd[None] ** 2)[..., None]
skb = lambda j: 'veil2' if j < 75 else 'veil3' if j < 120 else 'veil4'
for i in range(20, len(ci) - 14):
    if K.r.uniform() > .30 + .28 * np.sin(cs_[i] * 40): continue
    L_ = K.r.uniform(.05, .11) * K.r.choice([1., 1.3, 2.4]) * (.35 + CHH[i]); needle(CUR[i, -1] - DWN * .050, DWN + V(rj(.05), 0, rj(.05)), L_ + .05, .0075 + .035 * L_, skb(ci[i]))
# the world answers: she swims in air as in water. Under her the ground rings like a pond, and frost stands up along the rings (only for the picture; in the game she leaves light)
B('perch', 'root', V(0, 0, 0)); FLY = -.300
for i, (rx, rz) in enumerate(((.42, .78), (.66, 1.12), (.94, 1.48))):
    a = np.linspace(0, 6.283, 121); w_ = 1 + .02 * np.sin(a * 6 + i) + .012 * np.sin(a * 13 + 2 * i); C = np.stack([np.sin(a) * rx * w_, 0 * a + FLY + .004, .35 + np.cos(a) * rz * w_], 1); 
    for k in range(3 + i): a0 = k / (3 + i) * 120 + 9 * i; q_ = np.arange(int(a0), int(a0 + 120 / (3 + i) * .72)); tube(C[q_ % 120], .010 * np.sin(np.linspace(.05, 3.09, len(q_))) ** .6 * (1 - .18 * i), 'thread', 'perch', 5)
for q in range(13):
    a_q = q * 2.4 + rj(.2); R_ = K.r.uniform(.35, 1.0); c0 = V(np.sin(a_q) * .85 * R_, FLY - .012, .35 + np.cos(a_q) * 1.36 * R_); g = K.r.uniform(.6, 1.2)
    for k in range(7): e_q = V(np.sin(k * .9 + q), 0, np.cos(k * .9 + q)); needle(c0 + e_q * .012, V(0, 1, 0) * (1.3 if k == 0 else .75) + e_q * (.12 if k == 0 else .75), g * (.19 if k == 0 else K.r.uniform(.07, .13)), g * (.017 if k == 0 else .011), 'perch')
# ================= HER RING: the frozen wave, three times round
NW = 230; s_ = np.linspace(0, 1, NW); ts = .120 + .60 * s_ ** .94; aw = 6.283 * 3.05 * s_ + 2.6; ro_ = np.interp(s_, [0, .05, .16, .45, .8, .95, 1.], [.062, .104, .128, .106, .078, .052, .036]); wd = np.interp(s_, [0, .06, .20, .55, .88, 1.], [.006, .026, .046, .040, .026, .004]); er = tq[None] * np.cos(aw)[:, None] + tu[None] * np.sin(aw)[:, None]; cc = axis(ts)
cusp = np.abs(np.sin(s_ * 6.283 * 12.5 + 1.2 * np.sin(s_ * 17))) ** .75 * (.6 + .4 * np.sin(s_ * 31 + 1)); beta = np.radians(np.interp(s_, [0, .3, 1.], [52, 46, 34])); dw = er * np.sin(beta)[:, None] + TA[None] * np.cos(beta)[:, None]; nw = er * np.cos(beta)[:, None] - TA[None] * np.sin(beta)[:, None]
SEC = [(-.50, .00), (-.42, .15), (-.10, .18), (.20, .12), (.44, .06), (.60, .0), (.44, -.055), (.20, -.09), (-.10, -.12), (-.42, -.11)]; tv = [.0, .10, .36, .62, .85, 1., .85, .62, .36, .10]
G = np.stack([cc + er * ro_[:, None] + dw * (wd * (u if u < .3 else u * (.86 + .34 * cusp)))[:, None] + nw * (wd * w_ + .10 * wd * (u + .5) ** 2)[:, None] for u, w_ in SEC], 1); grid(G, np.repeat(np.array(tv)[None], NW, 0), np.repeat(s_[:, None], len(SEC), 1), 'wave', 'head', out=cc + er * ro_[:, None])
# ================= she is as long as a boat: crusts of ice crystals on brow and back, and small fish that swim along
def fish(p, d, L_, bone):
    """An ice fish: a drop with a forked tail."""
    d = unit(V(*d)); sd = unit(np.cross(d, V(0, 1, 0))); up = np.cross(sd, d); m = 8; a = np.arange(m) / m * 6.283; s0 = np.array([0, .12, .34, .62, .84, .92]); w0 = np.array([.02, .10, .145, .085, .028, .020]); G = p + (d * ((.5 - s0) * L_)[:, None])[:, None] + (sd[None] * np.cos(a)[:, None] * .55 + up[None] * np.sin(a)[:, None])[None] * (w0 * L_)[:, None, None]; grid(G, np.repeat((.35 + .5 * s0)[:, None], m, 1), np.zeros((6, m)), 'wave', bone, out=p + d * ((.5 - s0) * L_)[:, None]); q = p - d * L_ * .40
    for sg in (-1, 1): needle(q, -d * .8 + up * sg * .75, L_ * .24, L_ * .035, bone, 'wave', 4)
for i, (q, d, L_) in enumerate((((.52, .98, .98), (.12, .05, 1), .115), ((.64, 1.07, .80), (.05, .10, 1), .090), ((.58, .87, .72), (.10, -.02, 1), .100), ((.72, .95, .55), (.0, .06, 1), .075), ((-.56, 1.02, .90), (-.1, .08, 1), .105), ((.60, 1.16, .56), (.08, .02, 1), .070))): B(f'orb{i}', 'body0', V(*q)); fish(V(*q), d, L_, f'orb{i}')
for i in range(64):
    q = K.r.choice(7); a0, z0, sp = ((.20, .95, .12), (-.35, .74, .10), (.60, .60, .10), (-.10, .52, .09), (.95, .86, .08), (-.80, .60, .08), (.35, 1.10, .06))[q]; a = a0 + K.r.normal() * sp * 1.4; z = min(1.12, z0 + K.r.normal() * sp); p, n = K.hit(V(0, float(atz(z, CY)), z), V(np.sin(a), np.cos(a), 0), .8); L_ = min(.075, .020 * np.exp(K.r.normal() * .55)); needle(p - n * .004, n + V(rj(.5), rj(.3), rj(.5)), L_, L_ * .24, 'head' if z > .80 else 'body0')
# ================= THE UNWINDING: twelve ribbons that are her skin first, then aurora
NR, NS, NX = 12, 96, 7; Z0, ZP = .46, -1.22; s1 = .56                                                                                             # from the shoulder to the root of the tail they lie on the shape of a whale
def on_body(a, z, r): return np.stack([np.sin(a) * atz(z, CW) * r, atz(z, CY) + np.cos(a) * atz(z, CH) * r, z], -1)
END = [(.86, 1.40, -1.50), (1.04, 1.44, -1.86), (.92, 1.36, -2.22), (.66, 1.30, -2.52), (.38, 1.20, -2.74), (.13, 1.24, -2.92)]; RIB = []
twist = lambda s: -1.25 * smooth(0, 1, s) ** 1.0
order = sorted(range(NR), key=lambda k: np.cos((k + .5) / NR * 6.283 + twist(1.))); sgn = {}; rank = {}
for c_ in (1, -1): q = [k for k in range(NR) if np.sign(np.sin((k + .5) / NR * 6.283 + twist(1.))) == c_]; q.sort(key=lambda k: -np.cos((k + .5) / NR * 6.283 + twist(1.))); [(sgn.__setitem__(k, c_), rank.__setitem__(k, i)) for i, k in enumerate(q)]
for k in range(NR):
    a0 = (k + .5) / NR * 6.283; u = np.linspace(0, 1, NS); X = np.linspace(-1, 1, NX); ub = np.clip(u / s1, 0, 1); z = lerp(Z0, ZP, ub); hw = np.pi / NR * np.interp(ub, [0, .12, .35, .7, 1.], [1.06, 1.0, .82, .70, .92]); loose = smooth(.10, .75, ub) * (.030 + .050 * ((k * 5) % 3) / 2) * (1 + .5 * np.sin(ub * 9 + k * 2.1)); a = a0 + twist(ub) + .10 * smooth(.1, .8, ub) * np.sin(ub * 7 + k * 1.7)
    rr = (1.022 + loose[:, None] + .030 * smooth(.1, .5, ub)[:, None] * X[None] ** 2 * (1 if k % 2 else -.6)); G = on_body(a[:, None] + X[None] * hw[:, None], np.repeat(z[:, None], NX, 1), rr); M = G[:, NX // 2]                                       # rows on the body
    ex, ey, ez = END[min(5, rank[k])]; c_ = sgn[k]; i1 = int(np.searchsorted(u, s1)); p1 = M[i1 - 1]; t1 = unit(M[i1 - 1] - M[i1 - 5]); L_ = np.linalg.norm(V(c_ * ex, ey, ez) - p1); wv_ = lerp(.05, .10, rank[k] / 5); path = catmull([p1, p1 + V(c_ * ex * .30, .02 + .03 * (k % 2), (ez - p1[2]) * .24), p1 + V(c_ * ex * .68, (ey - p1[1]) * .55 + wv_, (ez - p1[2]) * .50), V(c_ * ex * .96, ey - wv_ * .7, lerp(p1[2], ez, .78)), V(c_ * ex, ey + wv_, ez)], NS - i1 + 1)[1:]
    T = unit3(np.gradient(np.vstack([p1, path]), axis=0))[1:]; fan = np.linspace(0, 1, len(path)); side0 = unit(G[i1 - 1, -1] - G[i1 - 1, 0]); flat_ = unit3(np.cross(T, V(0, 1, 0))); flat_ = flat_ * np.sign((flat_ @ side0) + 1e-9)[0]; sd = unit3(lerp(side0[None], flat_, smooth(0, .40, fan)[:, None])); w0 = np.linalg.norm(G[i1 - 1, -1] - G[i1 - 1, 0]) / 2; wd_ = np.interp(fan, [0, .30, .60, 1.], [w0, .105, .125, .030]); up = unit3(np.cross(sd, T)); roll = .5 * np.sin(fan * 6 + k) * fan
    G[i1:] = path[:, None] + sd[:, None] * (X[None] * wd_[:, None] * np.cos(roll)[:, None])[..., None] + up[:, None] * ((X[None] * np.sin(roll)[:, None] + .16 * (X[None] ** 2) * (1 if k % 2 else -1)) * wd_[:, None])[..., None]; RIB.append(dict(G=G, u=u, side=c_, k=k))
def weights(P, u, c_, ix, nb):
    """The ribbons bend with the whale as long as they lie on her, then with the fluke, and their ends are free."""
    names, C = chainw(P[:, 2]); W = np.zeros((len(P), nb), np.float32); f_ = smooth(s1 - .04, s1 + .12, u); e_ = smooth(.70, .96, u); W[:, [ix[q] for q in names]] = C * (1 - f_)[:, None]; W[:, ix['flaR' if c_ > 0 else 'flaL']] += f_ * (1 - e_); W[:, ix['veil0' if c_ > 0 else 'veil1']] += f_ * e_; return W / W.sum(1, keepdims=True)
def cloths(ix, nb):
    im = lambda q, *a_: Image.fromarray((q.clip(0, 1) * 255 + .5).astype(np.uint8), *a_); Sw, Sh = 1536, 112; OUT = []; ends_ = []
    for kind in ('ribbon', 'veil'):
        VV, FF, UU, WW, CC, EE = [], [], [], [], [], []; i0, i9 = (0, int(NS * .74)) if kind == 'ribbon' else (int(NS * .50), NS); n_ = i9 - i0
        for rb in RIB:
            G, k = rb['G'][i0:i9], rb['k']; uu, vv = np.meshgrid(np.linspace(.001, .999, n_), np.linspace(.03, .97, NX), indexing='ij'); f = np.array([q for i in range(n_ - 1) for j in range(NX - 1) for q in ([i * NX + j, (i + 1) * NX + j, i * NX + j + 1], [i * NX + j + 1, (i + 1) * NX + j, (i + 1) * NX + j + 1])]); FF.append(f + sum(len(q) for q in VV)); VV.append(G.reshape(-1, 3)); UU.append(np.c_[uu.ravel(), (vv.ravel() + k) / NR]); WW.append(weights(G.reshape(-1, 3), np.repeat(rb['u'][i0:i9], NX), rb['side'], ix, nb))
            x = (np.arange(Sw) + .5) / Sw * (n_ - 1); y = np.clip(((np.arange(Sh) + .5) / Sh - .03) / .94, 0, 1) * (NX - 1); a, b_ = np.floor(x).astype(int).clip(0, n_ - 2), np.floor(y).astype(int).clip(0, NX - 2); fx, fy = (x - a)[None, :, None], (y - b_)[:, None, None]; P = (G[a][:, b_].transpose(1, 0, 2) * (1 - fx) + G[a + 1][:, b_].transpose(1, 0, 2) * fx) * (1 - fy) + (G[a][:, b_ + 1].transpose(1, 0, 2) * (1 - fx) + G[a + 1][:, b_ + 1].transpose(1, 0, 2) * fx) * fy
            u = np.repeat(np.interp(x, np.arange(n_), rb['u'][i0:i9])[None], Sh, 0).ravel(); v = np.repeat(((np.arange(Sh) + .5) / Sh)[:, None], Sw, 1).ravel(); P = P.reshape(-1, 3); r1 = noise3(np.c_[u * 5 + k * 7, v * 13, 0 * u], 1., 3); r2 = noise3(np.c_[u * 2.2 + k * 3, v * 4, 0 * u + 9], 1., 2); e_ = np.abs(v * 2 - 1); c = ramp(['#1a1266', '#0f6a8a', '#22e09a', '#7dffc8', '#26c9a6', '#3a5fe0', '#7a3fe0'], np.clip(.02 + (u - .10) * 1.12 + .30 * (r1 - .5) + .16 * (r2 - .5), 0, 1)); c = c * (.62 + .75 * smooth(.30, .72, r1))[:, None]; fr = smooth(.66, .97, e_ + .20 * (r1 - .5)) * smooth(.10, .28, u); c = mix(c, MAGENTA, fr * .80); em = c * (.42 * smooth(.10, .34, u) * (.45 + .9 * smooth(.35, .7, r1)))[:, None] + MAGENTA * (.10 * fr)[:, None]
            sk = smooth(.34, .13, u + .12 * (r1 - .5))
            if kind == 'ribbon' and k >= 0:
                N = np.zeros_like(P); yz = P - np.stack([0 * u, atz(P[:, 2], CY), P[:, 2]], 1); N = unit3(yz / np.stack([atz(P[:, 2], CW) ** 2, atz(P[:, 2], CH) ** 2, 1 + 0 * u], 1)); m = sk > .01; cs, _, _, es = paint(K, P[m], N[m], False); c[m] = mix(c[m], cs, sk[m]); em[m] = em[m] * (1 - sk[m])[:, None] + es * sk[m][:, None]
            line = smooth(.90, .99, e_) * smooth(.02, .12, u) * smooth(.5, .2, u); c = mix(c, GREEN, line * .7); em += GREEN * (line * .5)[:, None]
            if kind == 'ribbon': al = smooth(.04, .10, smooth(.74, .50, u) * 1.25 - r1 * smooth(.46, .56, u) * 1.0)
            else: al = np.clip((.30 + .80 * smooth(.34, .66, r1)) * smooth(.50, .62, u) * smooth(1., .80, u) * smooth(1., .82, e_), 0, .92)
            CC.append(np.dstack([srgb(c.reshape(Sh, Sw, 3)), al.reshape(Sh, Sw)])); EE.append(srgb(em.reshape(Sh, Sw, 3)))
        if kind == 'veil':                                                                                                                       # and the thread that goes on up into the sky
            m = 6; C = SKYT; T = unit3(np.gradient(C, axis=0)); U1 = unit3(np.cross(T, V(1, .1, .2))); U2 = np.cross(T, U1); a = np.arange(m) / m * 6.283; rr = .0065 * (1 - .55 * np.linspace(0, 1, len(C))); G = C[:, None] + (U1[:, None] * np.cos(a)[None, :, None] + U2[:, None] * np.sin(a)[None, :, None]) * rr[:, None, None]; nq = len(C); f = np.array([q for i in range(nq - 1) for j in range(m) for q in ([i * m + j, (i + 1) * m + j, i * m + (j + 1) % m], [i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m])]); FF.append(f + sum(len(q) for q in VV)); VV.append(G.reshape(-1, 3)); UU.append(np.c_[np.repeat(np.linspace(.002, .998, nq), m), np.full(nq * m, NR + .5)]); W = np.zeros((nq * m, nb), np.float32); g = np.repeat(smooth(0, .35, np.linspace(0, 1, nq)), m); skyw(W, np.repeat(np.arange(nq), m), ix); WW.append(W); UU = [q * (V(1, NR, 0)[:2] if i < NR else 1) / V(1, NR + 1, 0)[:2] for i, q in enumerate(UU)]
            x = np.repeat(((np.arange(Sw) + .5) / Sw)[None], Sh, 0); CC.append(np.dstack([srgb(mix(np.broadcast_to(X_('#7dffc8'), (Sh, Sw, 3)), X_('#b06cff'), smooth(.45, 1., x))), smooth(1., .55, x)])); EE.append(srgb(mix(np.broadcast_to(GREEN, (Sh, Sw, 3)), VIOLET, smooth(.45, 1., x)) * .9))
        v, f = np.vstack(VV), np.vstack(FF); OUT.append(dict(name=kind, v=v, n=kit_.normals(v, f), uv=np.vstack(UU), f=f, w=np.vstack(WW), color=im(np.concatenate(CC), 'RGBA'), emit=im(np.concatenate(EE)), rough=.55, double=True, blend=kind == 'veil'))
    n_ = len(ci); uu, vv = np.meshgrid(np.linspace(.001, .999, n_), np.linspace(.002, .998, CM), indexing='ij'); f = np.array([q for i in range(n_ - 1) for j in range(CM - 1) for q in ([i * CM + j, (i + 1) * CM + j, i * CM + j + 1], [i * CM + j + 1, (i + 1) * CM + j, (i + 1) * CM + j + 1])]); v = CUR.reshape(-1, 3); W = np.zeros((len(v), nb), np.float32); skyw(W, np.repeat(ci, CM), ix)
    u, w = np.meshgrid((np.arange(1536) + .5) / 1536, (np.arange(384) + .5) / 384); fl = lambda q: q.reshape(384, 1536); r1 = fl(noise3(np.c_[u.ravel() * 60, w.ravel() * .8, 0 * u.ravel()], 1., 3)); r2 = fl(noise3(np.c_[u.ravel() * 9, w.ravel() * .6, 0 * u.ravel() + 5], 1., 2)); ray = np.clip(.30 + 1.5 * (r1 - .40) + 1.0 * (r2 - .42), 0, 1); c = ramp(['#7a4bff', '#2fc8c0', '#23f09a', '#7dffc8', '#ff62d0'], np.clip(w * .98 + .16 * (r1 - .5), 0, 1).ravel()).reshape(384, 1536, 3); al = np.clip((.16 + .95 * ray) * smooth(1.02, .90, w + .10 * (r1 - .5)) * (.45 + .55 * smooth(0, .55, w)) * smooth(0, .07, u) * smooth(1., .72, u), 0, .88)
    OUT.append(dict(name='curtain', v=v, n=kit_.normals(v, f), uv=np.c_[uu.ravel(), vv.ravel()], f=f, w=W, color=im(np.dstack([srgb(c), al]), 'RGBA'), emit=im(srgb(c * (.30 + .75 * ray)[..., None])), rough=.6, double=True, blend=True)); return OUT
def skyw(W, j, ix):
    """The sky thread and its curtain hang on three free bones, one after the other."""
    a, b_, c_ = smooth(0, 34, j), smooth(60, 92, j), smooth(106, 136, j); W[:, ix['head']] = 1 - a; W[:, ix['veil2']] = a * (1 - b_); W[:, ix['veil3']] = a * b_ * (1 - c_); W[:, ix['veil4']] = a * b_ * c_
K.cloths = cloths
# ================= paint
EY = K.dec[0]; PT = cKDTree(PF); r = K.r
FQ_ = r.uniform([-.45, .72, -.10], [.45, 1.66, 1.25], (5200, 3)); FQ_[:, 0] = np.abs(FQ_[:, 0]); FQ_ = FQ_[np.abs(field(K.base, FQ_)) < .05]; FT_ = cKDTree(FQ_); FR_ = r.uniform(.45, 1., len(FQ_)) ** 1.6
def paint(s, P, N, spool=True):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; x, y, z = A.T; zc = np.clip(z, -1.48, 1.17); v = np.arctan2(x / atz(zc, CW), (y - atz(zc, CY)) / atz(zc, CH)) / np.pi; hm, em, ro = np.zeros(n), np.zeros((n, 3)), np.full(n, .40); big = noise3(P, 2.6, 3)
    dl, jl = PT.query(A, workers=-1); limb = smooth(PW[jl] * 1.15 + .02, PW[jl] * .95, dl) * smooth(1., 4., jl) * (z < .75); vv = v + .12 * (big - .5) - .10 * smooth(.95, 1.15, z)
    c = ramp(['#120838', '#22136a', '#3a26a4', '#5b45d6', '#8b7cf0'], np.clip(vv * 1.12 - .05 + .18 * (noise3(P, 6., 3) - .5), 0, 1)); c = mix(c, ramp(['#22136a', '#4a34c4', '#7f6df0'], np.clip(jl / 24. * 1.1, 0, 1)), limb)
    d, j = FT_.query(A, k=2); de = smooth(.30, .86, vv)[:, None]; rr = FR_[j] * np.where(np.arange(2)[None] == 0, 1., 1.) * lerp(.0050, .0135, de) * (1 - .45 * limb[:, None]) * (FR_[j] > lerp(.42, .0, de)); fk = (smooth(1.15, .75, d / np.maximum(rr, 1e-5))).max(1); wh = smooth(.62, .80, vv + .10 * (noise3(P, 9., 3) - .5)) * (1 - limb); c = mix(c, WHITE, np.maximum(fk * .95, wh)); c = mix(c, PALE, wh * .35 * smooth(.3, -.8, N[:, 1])); em += X_('#cfc6ff') * (fk * (1 - de[:, 0]) * .30)[:, None]          # freckles: stars on the back, close together below until the belly is white
    mt = smooth(.46, .70, noise3(P * V(1, 1, .45), 30., 3) + .22 * (noise3(P, 80., 2) - .5)) * smooth(.62, .40, vv) * (1 - limb) * smooth(.012, .0, np.abs(field(K.base, A))); dk = smooth(.50, .40, noise3(P * V(1, 1, .7) + 4., 9., 3)) * smooth(.70, .35, vv) * (1 - limb); c = c * (1 - .26 * dk)[:, None]; c = mix(c, X_('#7a68f2'), mt * .36); hm += .0007 * mt + .0009 * (noise3(P * V(1, 1, .35), 60., 3) - .5); ro += .16 * (1 - mt) * (1 - limb)          # an old whale's hide: clouded like the night sky, pale where the sea has rubbed it
    # the seams along which she comes apart, and the spool under them
    a = np.arctan2(P[:, 0] / atz(zc, CW), (P[:, 1] - atz(zc, CY)) / atz(zc, CH)); ub = np.clip((Z0 - z) / (Z0 - ZP), 0, 1); sm = np.abs(((a - twist(ub)) / 6.283 * NR) % 1 - .5) * 2; seam = smooth(.955, .99, sm) * smooth(.74, .52, z) * smooth(.40, .46, z) * (1 - limb); seam = seam * float(spool); c = mix(c, GREEN, seam * .85); em += GREEN * (seam * .55)[:, None]; sp = float(spool) * smooth(.33, .25, z) * (1 - limb) * (np.hypot(P[:, 0] / atz(zc, CW), (P[:, 1] - atz(zc, CY)) / atz(zc, CH)) < 1.06)
    wl = .5 + .5 * np.cos(z * 6.283 / .021 + a); wl2 = noise3(np.c_[z * 40, a * 1.5, 0 * a], 1., 2); sc = mix(X_('#0c0530') * np.ones((n, 3)), mix(GREEN, X_('#1a5fd0'), smooth(.35, .7, wl2)), .15 + .75 * wl); c = mix(c, sc, sp); em = em * (1 - sp)[:, None] + mix(GREEN, X_('#1a8fd0'), smooth(.35, .7, wl2)) * (sp * (.10 + .50 * wl ** 2))[:, None]; hm += .003 * wl * sp
    ed = limb * smooth(.80, 1.0, dl / np.maximum(PW[jl], .02)) * smooth(6, 14, jl); c = mix(c, GREEN, ed * .5); em += GREEN * (ed * .25)[:, None]
    # face
    d = A - EY['o']; u, w = d @ EY['u'] / EY['z'], d @ EY['v'] / EY['z']; near = np.linalg.norm(d, axis=1) < EY['z'] * 3.2; r_ = np.hypot(u * .80, w); so = smooth(1.55, 1.05, r_) * near; c = mix(c, X_('#1c1058'), so * .45); lid = smooth(.16, .05, np.abs(r_ - 1.36)) * smooth(.15, .7, w) * near; c = mix(c, X_('#7f6df0'), lid * .32); hm += .0030 * lid - .0030 * smooth(.10, .03, np.abs(r_ - 1.58)) * smooth(.15, .7, w) * near; em *= (1 - so)[:, None]; c = mix(c, INK, smooth(1.10, .96, np.hypot(u * .88, (w + .12) * 1.62)) * near); tr = 0. * w; c = mix(c, GREEN, tr * .7); em += GREEN * (tr * .35)[:, None]               # one loose turn of the thread under the eye
    ly = K.my(P); lip = smooth(.0056, .0022, np.abs(y - ly)) * smooth(MZ[0] - .012, MZ[0] + .012, z); c = mix(c, INK, lip * .80); em *= (1 - lip)[:, None]
    bl = smooth(1.10, .80, np.linalg.norm((A - V(0, 1.548, .70)) / V(.062, .050, .030), axis=1)); c = mix(c, INK, bl * .85); return c, hm, ro, em
K.coat('#22136a', '#5b45d6', '#f4f2ff')
# ================= weights: the trunk bends in one smooth line, the flukes grow out of it
def chainw(z): g = [smooth(q - w, q + w, z) for q, w in ((.80, .14), (.42, .24), (.02, .24), (-.37, .24), (-.73, .22), (-1.06, .20))]; o, left = [], np.ones(len(z)); [(o.append(left * gi), left := left * (1 - gi)) for gi in g]; o.append(left); return ['head', 'body0', 'body1', 'body2', 'body3', 'body4', 'body5'], np.stack(o, 1)
def reweigh(v, W, bn):
    W = np.array(W, float); ix = {q: i for i, q in enumerate(bn)}; names, C = chainw(v[:, 2]); ii = [ix[q] for q in names]; body = W.max(1) < 1 - 1e-9; body |= field(K.base, np.c_[np.abs(v[:, 0]), v[:, 1:]]) < .004; W[body] *= 1.; t = W[:, ii].sum(1) + W[:, ix['root']]; W[:, ix['root']] = np.where(body, 0, W[:, ix['root']]); W[np.ix_(body, ii)] = (C * t[:, None])[body]
    return W / W.sum(1, keepdims=True)
K.reweigh = reweigh; write_ = kit_.write_glb
def write_glb_(path, bones, parts, **k):
    names = [q[0] for q in bones]; parts[0]['w'] = reweigh(np.asarray(parts[0]['v'], float), parts[0]['w'], names).astype(np.float32); M = cloths({q: i for i, q in enumerate(names)}, len(names)); [m.pop('blend') for m in M]; write_(path, bones, parts + M, **k)
    d = open(path, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20 + n])          # the writer only knows cut-out edges; light needs real transparency
    for m in J['materials']:
        if m['name'].startswith('eye'): m['pbrMetallicRoughness']['roughnessFactor'] = .85; m['extras'] = {'alive': 1}          # matt: the light on the eye is painted, gloss on top looks like plastic
        if m['name'] in ('veil', 'curtain'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); d = d[:8] + struct.pack('<I', 12 + 8 + len(j) + len(d) - 20 - n) + struct.pack('<I', len(j)) + b'JSON' + j + d[20 + n:]; open(path, 'wb').write(d)
kit_.write_glb = write_glb_
# ================= pose: a slow curve through open water, the lance rising
K.pose = POSE
from scipy.spatial.transform import Rotation
K.pose['perch'] = [float(q) for q in Rotation.from_matrix(rot(*np.degrees(K.pose['root'])).T).as_euler('xyz')]                                    # the ground stays level while she dives
RT = cKDTree(np.vstack([q['G'].reshape(-1, 3) for q in RIB])); RU = np.concatenate([np.repeat(q['u'], NX) for q in RIB])
def loose(a, b_): return lambda A, N, q, P: (lambda d, j: (smooth(a, b_, RU[j]) * (d < .02) * (P[:, 2] < .3),))(*RT.query(P))
K.parts = [q for q in K.parts if q[2] != 'perch']          # picture floors stay empty: the ice that answers on the ground is drawn by the game (js/combat/fx/bring.js)
from wonder import wonder
wonder(K, shed=[loose(.62, .98)], into='light', flow=[loose(.25, .9)], trace='light', power=tuple(axis(1.)), reach=.45)
dense_unwrap([(1.9, lambda c: (c[:, 2] > .72) & (field(K.base, np.c_[np.abs(c[:, 0]), c[:, 1:]]) < .01)), (1.25, lambda c: c[:, 2] > 1.10)])
K.save(res=.0085, tris=36000, head_tex=1.)
