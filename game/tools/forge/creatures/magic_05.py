"""MAGIC 5. Nautilus: SPIRALORE, the library below. Nine metres.

One idea: a nautilus builds a new chamber every year and never throws an old one away, so its shell is the oldest library in the sea. Nothing in it
is written on paper: every chamber keeps one sign of light, large by the door, smaller and smaller towards the middle, always one more.
Real nautilus: a pearl shell that grows by three with every turn, violet-brown flames over its back, a leather hood that shuts the door, an eye low
on the side, some ninety thin ringed arms, a funnel under them. It sleeps in the deep by day and rises every night.
Power: it writes the next turn of its shell before it has grown. Over its back the spiral simply goes on in lines of light, chamber after chamber,
each with its sign, unfinished at the end; the pull of that spiral makes small things of the sea circle round it.
Ring: the shell itself, a spiral that is lit from inside and goes in further than it should.
Why each part: chambers of light (what it remembers) - flames like the marbled boards of an old book - hood like a heavy door - one calm golden eye on
each side, whose iris is the library once more, small rooms with a lamp in each - curling arms with dots and rings of light (its handwriting) - thin beard of small arms - funnel.
A giant: small eye, and on its back what settles in a few hundred years: barnacles, corals, sponges, kelp, a shoal that lives in its light.
Shape motif: the spiral. Big: the shell and the turn of light. Medium: the curled arms. Small: signs, iris, corals.
Colour: 55 pearl, 32 violet, 13 gold light.
Pose: it hangs in the water, a little tilted, and comes close to have a look at you."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit
from forge import _prim as kit_prim, _fieldn as forge_fieldn
from numba import njit, prange
import forge, math

# Which muscles matter near a point, judged against the surface as it is at that step (after carving). forge._near compares with the uncarved
# solid, so folds that sit inside a carved bowl vanish in some blocks and leave little square pits (dark specks in the ears).
@njit(fastmath=True)
def _keep(A, x, y, z, rho, out):
    d = 1e9; x = abs(x); m = 0
    for i in range(A.shape[0]):
        e = kit_prim(A, i, x, y, z); k = A[i, 20]
        if A[i, 21] > 0:
            if e < d + k + 2.6 * rho: out[m] = i; m += 1
            if e < d + k: h = max(k - abs(d - e), 0.) / k; d = min(d, e) - h * h * k * .25
        else:
            e = -e
            if e > d - k - 2.6 * rho: out[m] = i; m += 1
            if e > d - k: h = max(k - abs(d - e), 0.) / k; d = max(d, e) + h * h * k * .25
    return m
@njit(parallel=True, fastmath=True)
def _cells(A, P, od, st):
    o = np.empty(P.shape[0], np.float32)
    for c in prange(len(st) - 1):
        a0 = a1 = a2 = 1e9; b0 = b1 = b2 = -1e9; L = np.empty(A.shape[0], np.int64)
        for q in range(st[c], st[c + 1]): p = P[od[q]]; x = abs(p[0]); a0 = min(a0, x); b0 = max(b0, x); a1 = min(a1, p[1]); b1 = max(b1, p[1]); a2 = min(a2, p[2]); b2 = max(b2, p[2])
        m = _keep(A, (a0 + b0) / 2, (a1 + b1) / 2, (a2 + b2) / 2, .5 * math.sqrt((b0 - a0) ** 2 + (b1 - a1) ** 2 + (b2 - a2) ** 2) + 1e-4, L)
        for q in range(st[c], st[c + 1]): i = od[q]; o[i] = forge_fieldn(A, L, m, P[i, 0], P[i, 1], P[i, 2])
    return o
@njit(parallel=True, fastmath=True)
def _blocks(A, lo, n, s):
    G = np.full((n[0], n[1], n[2]), 1., np.float32); B = 8; rho = B * s * .5 * 1.7321
    for bi in prange((n[0] + B - 1) // B):
        L = np.empty(A.shape[0], np.int64)
        for bj in range((n[1] + B - 1) // B):
            for bk in range((n[2] + B - 1) // B):
                x, y, z = lo[0] + (bi * B + 3.5) * s, lo[1] + (bj * B + 3.5) * s, lo[2] + (bk * B + 3.5) * s; m = _keep(A, x, y, z, rho, L); d = forge_fieldn(A, L, m, x, y, z); far = abs(d) > B * s * 1.35
                for i in range(bi * B, min(n[0], bi * B + B)):
                    for j in range(bj * B, min(n[1], bj * B + B)):
                        for k in range(bk * B, min(n[2], bk * B + B)): G[i, j, k] = d if far else forge_fieldn(A, L, m, lo[0] + i * s, lo[1] + j * s, lo[2] + k * s)
    return G
forge._field_cells, forge.grid = _cells, _blocks
GLOW = '#f1c55b'; rgn = np.random.default_rng(8); pi = np.pi
K = Beast('magic_05'); b = K.b; B = b.bone; H = K.H = .70; K.lift = .32
VE = lambda *c, **k: dict(c=list(c), **k)
K.pal('shell', ['#f3ecf7', '#e6dcf0'], rough=.26); K.pal('frame', ['#a9741f', '#f1c55b', '#ffe6a0'], glow=.12, rough=.30); K.pal('grow', ['#ffd89a', '#fff0d0'], glow=.62, rough=.55); K.pal('lamp', ['#ffd98a', '#fff3cf'], glow=1., rough=.5); K.pal('sign', ['#ffc85a', '#fff0bd'], glow=(.80, 1.), rough=.5); K.pal('next', ['#ffe6a0', '#ffd070', '#c98af0', '#7a4fe0'], glow=(.95, .45), rough=.5); K.pal('nsign', ['#fff0bd', '#ffd98a'], glow=.95, rough=.5)
K.pal('barn', ['#b9a6c8', '#efe6f2', '#fffaf4'], rough=.75); K.pal('coral', ['#8a2f6e', '#e0709a', '#ffd0c0'], glow=.05, rough=.7); K.pal('coralb', ['#2f5a8a', '#58b4b8', '#d8fbe6'], glow=.06, rough=.7); K.pal('kelp', ['#2a3f5e', '#3f7f7a', '#a8d89a'], rough=.6); K.pal('fish', ['#7fd8e8', '#ffe9b8', '#ff9f8a'], glow=.30, rough=.45)
K.pal('arm', ['#4a2f8c', '#7a4fc0', '#c98fd6'], rough=.42); K.pal('arm2', ['#7a4fc0', '#c98fd6', '#f0d3ee'], rough=.42); K.pal('lash', ['#160f30'], rough=.6)
# ------------------------------------------------------------------ the spiral: one rule for shell, rooms, shelves and books
C0, R0, GR, AL0 = V(0, 1.50, -.24), .92, np.log(3.) / (2 * pi), np.radians(-72.); TM = 2.62 * 2 * pi
rout = lambda th: R0 * np.exp(-GR * th); rin = lambda th: rout(th + 2 * pi) * .955
def S(th, ph, sg=1., inn=0.):
    """A point of the shell: th = angle back from the mouth, ph = 0 on the outer back of the tube .. pi against the older turn, inn = how deep under the surface (1 = middle of the tube)."""
    th, ph, sg, inn = np.broadcast_arrays(np.asarray(th, float), ph, sg, inn); th = th + .20 * np.sin(ph) ** 2 * smooth(.0, 1.2, th); ro, ri = rout(th), rin(th); m, hh, w = (ro + ri) / 2, (ro - ri) / 2, .395 * R0 * np.exp(-GR * th * .74); fl = 1 + .085 * np.clip(1 - th / .32, 0, 1) ** 2; k = (1 - inn) * fl; r = m + hh * np.cos(ph) * k; x = sg * w * np.abs(np.sin(ph)) ** .92 * k; a = AL0 - th
    return np.stack([x, C0[1] + r * np.sin(a), C0[2] + r * np.cos(a)], -1)
NR, TH0, DT, UA = 27, np.radians(112.), np.radians(24.5), .13  # rooms: how many, where the newest begins, how wide, share of wall on each side
PA, PB = np.radians(56.), np.radians(124.)
arch = lambda u: .24 * (1 - np.sqrt(np.clip(1 - ((np.clip(u, UA, 1 - UA) - .5) / (.5 - UA)) ** 2 * .96, 0, 1)))  # how much the round top and sill of a window close in towards its sides
room = lambda i, u: TH0 + (i + u) * DT
def hardpart(v, f, t, x, pal, bone='hips', mirror=False): K.parts.append(((np.asarray(v, float), np.asarray(f), np.c_[np.asarray(t) * .995 + 2 * K.T(pal), np.asarray(x)]), 8, bone, mirror))
# shell surface; the sunken rooms are part of it
us = [0, UA * .5, UA - .004, UA + .012, .32, .5, .68, 1 - UA - .012, 1 - UA + .004, 1 - UA * .5]; TH, UU, RM = [], [], []
for t in np.linspace(0, TH0, 40, endpoint=False): TH.append(t); UU.append(-1.); RM.append(-1)
for i in range(NR):
    for u in us: TH.append(room(i, u)); UU.append(u); RM.append(i)
for t in np.linspace(room(NR, 0), TM, 14): TH.append(t); UU.append(-1.); RM.append(-1)
TH, UU, RM = np.array(TH), np.array(UU), np.array(RM); m_ = len(TH); JW = np.r_[np.linspace(0, 1, 9)[:-1], .992]; rows = []
for i in range(m_):
    ar = arch(UU[i]) if RM[i] >= 0 else arch(0.); a, c = PA + ar, PB - ar; ph = np.r_[a * JW, a + .012, lerp(a, c, .25), (a + c) / 2, lerp(a, c, .75), c - .012, c + .006, lerp(c, pi, .3), lerp(c, pi, .62), pi]; op = RM[i] >= 0 and UA < UU[i] < 1 - UA; de = np.zeros(len(ph)); de[9:14] = .46 if op else 0.; rows.append((ph, de))
n_ = len(rows[0][0]); V_, T_, X_ = [], [], []
for sg in (1, -1):
    for i in range(m_): ph, de = rows[i]; V_.append(S(TH[i], ph, sg, de)); T_.append(np.full(n_, TH[i] / TM)); X_.append(ph / pi)
idx = lambda sd, i, j: np.where((j == 0) | (j == n_ - 1), 0, sd) * m_ * n_ + i * n_ + j; I_, J_ = np.meshgrid(np.arange(m_ - 1), np.arange(n_ - 1), indexing='ij'); I_, J_ = I_.ravel(), J_.ravel(); f = []
for sd in (0, 1): q = [idx(sd, I_, J_), idx(sd, I_ + 1, J_), idx(sd, I_ + 1, J_ + 1), idx(sd, I_, J_ + 1)]; q = q if sd == 0 else q[::-1]; f += [np.stack([q[0], q[1], q[2]], 1), np.stack([q[0], q[2], q[3]], 1)]
f = np.vstack(f); V_ = np.vstack(V_); f = f[:, [0, 2, 1]] if np.cross(V_[f[5, 1]] - V_[f[5, 0]], V_[f[5, 2]] - V_[f[5, 0]]) @ (V_[f[5]].mean(0) - S(TH[0], 0., 1, 1.)) < 0 else f; hardpart(V_, f, np.concatenate(T_), np.concatenate(X_), 'shell')
# inside of the mouth, and its thick lip
ti = np.linspace(0, 1.0, 8); pi_ = np.linspace(0, 2 * pi, 40); G = np.array([S(t, np.where(pi_ > pi, 2 * pi - pi_, pi_), np.where(pi_ > pi, -1., 1.), .05) for t in ti]); f = []
for i in range(7):
    for j in range(39): a, c = i * 40 + j, (i + 1) * 40 + j; f += [[a, c, a + 1], [a + 1, c, c + 1]]
f = np.array(f); v = G.reshape(-1, 3); e = v[f[3]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ (S(0., 0., 1, 1.) - e.mean(0)) > 0 else f[:, ::-1]; hardpart(v, f, np.full(len(v), .002), np.full(len(v), .5), 'shell')
def tube(C, r, up, pal, bone, seg=8, closed=False, s0=0., s1=1., xs=1., mirror=False):
    C = np.asarray(C, float); m = len(C); r = np.broadcast_to(r, (m,)); T = unit3(np.roll(C, -1, 0) - np.roll(C, 1, 0)) if closed else unit3(np.gradient(C, axis=0)); U = [unit(V(*up) - T[0] * np.dot(V(*up), T[0]))]
    for i in range(1, m): U.append(unit(U[-1] - T[i] * np.dot(U[-1], T[i])))
    U = np.array(U)
    if closed:  # close the frame
        W0 = np.cross(T[0], U[0]); ue = unit(U[-1] - T[0] * np.dot(U[-1], T[0])); an = np.arctan2(ue @ W0, ue @ U[0]); k = -an * np.arange(m) / m; W = np.cross(T, U); U = U * np.cos(k)[:, None] + W * np.sin(k)[:, None]
    W = np.cross(T, U); a = np.arange(seg) / seg * 2 * pi; v = (C[:, None] + (U[:, None] * np.cos(a)[None, :, None] + W[:, None] * np.sin(a)[None, :, None]) * r[:, None, None]).reshape(-1, 3); f = []; M = m if closed else m - 1
    for i in range(M):
        for q in range(seg): j, p = ((i + 1) % m) * seg, (q + 1) % seg; f += [[i * seg + q, j + q, i * seg + p], [i * seg + p, j + q, j + p]]
    f = np.array(f); e = v[f[0]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ (e.mean(0) - C[0]) > 0 else f[:, ::-1]; t = np.linspace(s0, s1, m); K.parts.append(((v, f, np.c_[np.repeat(t, seg) * .995 + 2 * K.T(pal), np.tile(a / (2 * pi), m) * xs]), 8, bone, mirror))
pl = np.linspace(0, 2 * pi, 72, endpoint=False); LP = S(.0, np.where(pl > pi, 2 * pi - pl, pl), np.where(pl > pi, -1., 1.), .02); LW = .0088 * (1 + .34 * np.sin(pl * 5 + .6) + .26 * np.sin(pl * 11 + 2.) + .16 * np.sin(pl * 23.)); LP = LP + V(0, np.cos(AL0), -np.sin(AL0)) * (.006 * np.sin(pl * 7 + 1.) + .004 * np.sin(pl * 17))[:, None]; tube(LP, LW, V(0, .3, .95), 'grow', 'hips', seg=7, closed=True)   # the edge where it grows: uneven, still soft, still light
# frames of the chambers, and in every chamber its sign
def strokes(k):
    """Invented signs, as brush lines in a circle of radius 1: (points, thickness along the line)."""
    a = lambda d0, d1, n=16, R=1.: np.c_[np.cos(np.radians(np.linspace(d0, d1, n))), np.sin(np.radians(np.linspace(d0, d1, n)))] * R; dot = lambda x, y, q=.14: (np.array([[x - .02, y], [x, y], [x + .02, y]]), np.array([.7, 1., .7]) * q); th = lambda n, q=.10, e=.25: q * (e + (1 - e) * np.sin(pi * np.linspace(0, 1, n)) ** .7)
    if k == 0: return [(a(50, 310, 18, .86), th(18, .15, .12)), dot(.30, .0, .17)]                                                # moon that holds a seed
    if k == 1: return [(np.outer(np.linspace(-1, 1, 7) * (1. if i % 2 == 0 else .56), [np.cos(i * pi / 4 + .39), np.sin(i * pi / 4 + .39)]), th(7, .085, .1)) for i in range(4)]   # star with eight rays
    if k == 2: return [(a(-250, 70, 18, .62) + [0, .28], th(18, .10, .5)), dot(0, .28, .13), dot(-.52, -.72, .11), dot(0, -.86, .11), dot(.52, -.72, .11)]      # eye over three stones
    if k == 3: q = np.linspace(0, 1, 26); g_ = np.radians(560 * q); return [(np.c_[np.cos(g_), np.sin(g_)] * (.10 + .84 * q ** 1.2)[:, None], np.interp(q, [0, .7, 1], [.07, .13, .03]))]    # the shell
    if k == 4: q = np.linspace(0, 1, 20); g_ = 2 * pi * q; return [(np.c_[np.sin(g_) * .62 * np.sin(g_ / 2) ** .8, np.cos(g_) * -.80 - .06], th(20, .10, .5)), dot(0, .28, .16)][:2]          # drop
    if k == 5: x = np.linspace(-.9, .9, 14); return [(np.c_[x, .16 * np.sin(x * 5.2) - y0], th(14, .10, .15)) for y0 in (.0, .48)] + [dot(0, .56, .19)]                                       # moon over two waves
    if k == 7: y = np.linspace(-.92, .70, 12); st = lambda v: .20 * np.sin(v * 3.1); tw = lambda y0, sd: (np.c_[st(y0) + sd * np.linspace(0, .50, 6), y0 + .34 * np.linspace(0, 1, 6) ** .6], th(6, .085, .5)); return [(np.c_[st(y), y], th(12, .11, .45)), tw(-.45, 1), tw(-.05, -1), dot(st(-.45) + .56, .03, .15), dot(st(-.05) - .56, .43, .15), dot(st(.70), .92, .16)]    # twig with three seeds
    q = np.linspace(0, 1, 9); return [(np.c_[np.cos(c) * q - np.sin(c) * .30 * sg_ * np.sin(pi * q), np.sin(c) * q + np.cos(c) * .30 * sg_ * np.sin(pi * q)], th(9, .085, .2)) for c in np.radians([90, 210, 330]) for sg_ in (1, -1)]    # three petals
def sign(k, o, e1, e2, size, pal, bone, seg=5, coarse=1, thick=1.):
    for P, q in strokes(k % 8): P, q = (P[::coarse] if len(P) > 8 else P), (q[::coarse] if len(P) > 8 else q); tube(o + (P[:, :1] * e1 + P[:, 1:] * e2) * size, q * size * thick, np.cross(e1, e2), pal, bone, seg=seg, s0=.2, s1=.9)
for sg in (1., -1.):
    for i in range(NR):
        big = rout(room(i, .5)) / R0; per = np.linspace(0, 1, 40 if i < 12 else 24 if i < 20 else 14, endpoint=False); up_, vp = [], []
        for p in per:  # walk round the window: outer arch, side, inner arch, side
            if p < .36: u = lerp(UA, 1 - UA, p / .36); up_.append(u); vp.append(PA + arch(u))
            elif p < .5: u = 1 - UA; up_.append(u); vp.append(lerp(PA + arch(u), PB - arch(u), (p - .36) / .14))
            elif p < .86: u = lerp(1 - UA, UA, (p - .5) / .36); up_.append(u); vp.append(PB - arch(u))
            else: u = UA; up_.append(u); vp.append(lerp(PB - arch(u), PA + arch(u), (p - .86) / .14))
        tube(S(room(i, np.array(up_)), np.array(vp), sg, -.006), .0070 * big ** .95, V(sg, 0, 0), 'frame', 'hips', seg=6 if i < 14 else 4, closed=True)
        if i > 22: continue
        pm_ = (PA + PB) / 2; o = S(room(i, .5), pm_, sg, .02); e2 = S(room(i, .5), pm_ - .1, sg, .02) - S(room(i, .5), pm_ + .1, sg, .02); e1 = S(room(i, .55), pm_, sg, .02) - S(room(i, .45), pm_, sg, .02); wu, hv = np.linalg.norm(S(room(i, 1 - UA), pm_, sg) - S(room(i, UA), pm_, sg)), np.linalg.norm(S(room(i, .5), PA, sg) - S(room(i, .5), PB, sg)); e2 = unit(e2); nrm = unit(np.cross(e1, e2)); nrm = nrm if nrm[0] * sg > 0 else -nrm; e1 = unit(e1 - e2 * (e1 @ e2)); e1 = e1 if np.cross(e1, e2)[0] * sg > 0 else -e1
        sign(1 if i == 11 else (3, 0, 6, 2, 5, 7, 4)[i % 7], o + nrm * .010 * big, e1, e2, .37 * min(wu, hv), 'sign', 'hips', 5 if i < 9 else 4 if i < 16 else 3, 1 if i < 9 else 2, 1.1)
# the next turn, written in light before it is grown: outer line, walls, one sign to a chamber
B('veil0', 'hips', C0); real = lambda a: rout((AL0 - a) % (2 * pi)); A0, A1 = np.radians(38.), np.radians(246.); gap = lambda a: np.interp(np.degrees(a), [38, 70, 150, 215, 246], [.20, .33, .46, .56, .60]); PL = lambda a, k, x=0.: np.stack([np.broadcast_to(x, np.shape(a)) * 1., C0[1] + (real(a) + .035 + gap(a) * k) * np.sin(a), C0[2] + (real(a) + .035 + gap(a) * k) * np.cos(a)], -1)
aa = np.linspace(A0, A1, 90); q = np.linspace(0, 1, 90); tube(PL(aa, 1.), .0140 * np.interp(q, [0, .1, .6, 1], [.55, 1., .9, .55]), V(1, 0, 0), 'next', 'veil0', seg=6); tube(PL(aa[:78], 1.075), .0078 * np.interp(np.linspace(0, 1, 78), [0, .1, .6, 1], [.6, 1., .95, .7]), V(1, 0, 0), 'next', 'veil0', seg=4)
NW = 8
for i in range(NW + 1):
    a = lerp(A0 + .03, A1 - .20, i / NW); k = np.linspace(0, 1, 16); f0 = i / NW; ln = 1. if f0 < .7 else lerp(1., .45, (f0 - .7) / .3); tube(PL(a - .17 * np.sin(pi * k * ln) , k * ln), .0100 * np.interp(k, [0, .5, 1], [.75, 1., .8]) * lerp(1., .8, f0), V(1, 0, 0), 'next', 'veil0', seg=5, s0=f0 * .8, s1=f0 * .8 + .1)
    if i < NW: am = a + (A1 - .20 - A0 - .03) / NW * .5 - .10; o = PL(am, .52); e2 = V(0, np.sin(am), np.cos(am)); e1 = V(0, -np.cos(am), np.sin(am)); sign((7, 3, 6, 5, 0, 2, 4, 3)[i], o, -e1, e2, gap(am) * .30 * lerp(1., .8, f0), 'nsign', 'veil0', 6, 1, 1. - .35 * f0)
# what settles on a giant in a few hundred years
def on_shell(th, ph, sg): p = S(th, ph, sg); a_, b_ = S(th + .02, ph, sg) - S(th - .02, ph, sg), S(th, ph + .03, sg) - S(th, max(ph - .03, 0), sg); n = unit(np.cross(a_, b_)); return p, (n if n @ (p - S(th, ph, sg, .5)) > 0 else -n), unit(a_)
def barnacle(p, n, q):
    e1 = unit(np.cross(n, V(.3, 1, .2))); e2 = np.cross(n, e1); m = 7; an = np.arange(m) / m * 2 * pi; ph = rgn.uniform(0, 6); v = np.vstack([p + (e1 * np.cos(an)[:, None] + e2 * np.sin(an)[:, None]) * (q * rr_ * (1 + .12 * np.sin(3 * an + ph)))[:, None] + n * q * hh for rr_, hh in ((1.05, -.15), (.80, .55), (.50, .95), (.36, .90), (.22, .35))]); f = np.array([t for i in range(4) for j in range(m) for t in ([i * m + j, i * m + (j + 1) % m, (i + 1) * m + j], [i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j])]); e = v[f[0]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ (e.mean(0) - p) > 0 else f[:, ::-1]; hardpart(v, f, np.repeat([.0, .4, 1., .5, .0], m), np.full(len(v), .5), 'barn')
def twig(p, d, L, q, pal, deep=0):
    C = np.array([p - d * q, p + d * L * .5 + rgn.normal(size=3) * L * .07, p + d * L]); C = catmull(C, 7); tube(C, q * np.linspace(1., .55 if deep < 2 else .7, 7), V(.3, .2, 1), pal, 'hips', seg=5, s0=deep * .3, s1=min(1, deep * .3 + .4))
    if deep < 2:
        for _ in range(3 if deep == 0 else 2): j = int(rgn.integers(3, 7)); twig(C[j], unit(d + rgn.normal(size=3) * .55), L * rgn.uniform(.5, .72), q * .62, pal, deep + 1)
def weed(p, n, L, w, ph):
    m = 11; t = np.linspace(0, 1, m); d = unit(n * .8 + V(0, .5, -.2)); C = p + d * (t * L)[:, None] + V(0, -.45, -.55) * (L * t ** 2.2)[:, None] + V(1, 0, .3) * (L * .10 * np.sin(5 * t + ph) * t)[:, None]; sd = unit(np.cross(unit(C[-1] - C[0]), V(.2, .3, 1))); wd = w * (np.sin(pi * np.clip(t * .92 + .08, 0, 1)) ** .6) * (1 + .18 * np.sin(18 * t + ph)); v = np.vstack([C + sd * wd[:, None], C - sd * wd[:, None]]); g_ = np.array([q for i in range(m - 1) for q in ([i, i + 1, m + i], [i + 1, m + i + 1, m + i])]); hardpart(np.vstack([v, v]), np.vstack([g_, g_[:, ::-1] + 2 * m]), np.tile(t, 4), np.tile(np.r_[np.ones(m), np.zeros(m)], 2), 'kelp', 'hips')
spots = [(rgn.uniform(np.radians(62), np.radians(300)), rgn.uniform(.0, .62), rgn.choice([-1., 1.])) for _ in range(16)]   # little colonies on the back
for ci, (t0, p0, sg) in enumerate(spots):
    kc = np.exp(-GR * t0)
    for j in range(rgn.integers(4, 9)): p, n, _ = on_shell(t0 + rgn.normal() * .10, abs(p0 + rgn.normal() * .14), sg); barnacle(p, n, rgn.uniform(.010, .026) * lerp(.6, 1., kc))
    if ci % 2 == 0: p, n, _ = on_shell(t0 + .06, p0 * .7, sg); twig(p, unit(n + V(0, .35, 0)), rgn.uniform(.07, .115) * lerp(.65, 1., kc), .0085, 'coral' if ci % 4 else 'coralb')
    if ci % 3 == 1:
        for j in range(4): p, n, _ = on_shell(t0 + rgn.normal() * .08, abs(p0 + rgn.normal() * .10), sg); weed(p, n, rgn.uniform(.14, .26), .011, j * 1.7)
# the shoal that lives in its light: it goes round and round
SHO = C0 + V(0, .16, .10); B('ring0', 'hips', SHO)
for i in range(26): a = 2 * pi * (i / 26) * .62 + rgn.normal() * .05 + 1.9; o = SHO + V(np.sin(a), 0, np.cos(a)) * (1.12 + rgn.normal() * .07) + V(0, rgn.normal() * .10 + .10 * np.sin(a * 2), 0); d = unit(V(np.cos(a), rgn.normal() * .12, -np.sin(a))); u = V(0, 1, 0); q = rgn.uniform(.030, .046); sd = unit(np.cross(d, u)); v = np.array([o + d * q, o + u * q * .34, o - u * q * .34, o + sd * q * .16, o - sd * q * .16, o - d * q * .62, o - d * q * 1.15 + u * q * .36, o - d * q * 1.15 - u * q * .36]); f = np.array([[0, 1, 3], [0, 3, 2], [0, 4, 1], [0, 2, 4], [5, 3, 1], [5, 2, 3], [5, 1, 4], [5, 4, 2], [5, 6, 7], [5, 7, 6]]); c_0 = v[:6].mean(0); nn = np.cross(v[f[:8, 1]] - v[f[:8, 0]], v[f[:8, 2]] - v[f[:8, 0]]); fl = (nn * (v[f[:8]].mean(1) - c_0)).sum(1) < 0; f[:8][fl] = f[:8][fl][:, ::-1]; hardpart(v, f, np.array([.1, .4, .6, .5, .5, .8, 1., 1.]), np.full(8, .5), 'fish', 'ring0')
K.ball(C0, .040, 'lamp', 'hips', False)

# ------------------------------------------------------------------ skeleton and body: a leather head that looks out of the door
AP = S(0., 0., 1, 1.); FW = V(0, np.cos(AL0), -np.sin(AL0)); UPa = np.cross(FW, V(1, 0, 0)); K.hc = hc = AP + FW * .22 + V(0, .03, 0); h = K.h
B('root', None, [0, 0, 0]); B('hips', 'root', C0); B('chest', 'hips', AP - FW * .10); B('neck', 'chest', AP + FW * .06); B('head', 'neck', h(0, .02, -.10)); B('jaw', 'head', h(0, -.32, .0))
K.fr = K.bk = [V(.1, .8, 0)] * 4; K.S, K.L, K.nk, K.nb, K.tail = .1, .4, [AP], AP, [C0, C0]
c_, e_ = K._c, K._e; K.nz = .42; Rm = np.stack([V(1, 0, 0), UPa, FW], 1)
b.ell('chest', AP - FW * .02, [.372, .326, .15], .05, Rm); e_('head', (0, .0, .0), (.385, .330, .330), .10); e_('head', (0, -.04, .22), (.270, .235, .180), .10)
e_('head', (.325, .010, .130), (.158, .205, .205), .07)  # the bulge that carries the eye
# hood: a leather door that lies on the head; its rim runs down behind the eyes and ends in front in a short visor
b.slab('head', h(0, .270, -.36), h(0, .300, .10), .300 * H, .325 * H, unit(V(0, 1, -.10)), .30, .09 * H); b.slab('head', h(0, .300, .10), h(0, .255, .335), .325 * H, .170 * H, unit(V(0, 1, .22)), .32, .07 * H); c_('head', (0, .385, -.26), (0, .345, .26), .060, .028, .12)
c_('head', (.385, -.040, -.190), (.388, .165, -.090), .050, .048, .07); c_('head', (.388, .165, -.090), (.372, .222, .110), .050, .042, .06); c_('head', (.372, .222, .110), (.215, .262, .330), .042, .038, .06); c_('head', (.215, .262, .330), (0, .262, .425), .038, .040, .06)
# funnel
b.chain(['jaw', 'jaw', 'jaw'], [h(0, -.27, -.06), h(0, -.37, .10), h(0, -.44, .27)], [.150 * H, .115 * H, .092 * H], .05); b.cut('jaw', h(0, -.452, .30), [.052 * H, .052 * H, .11 * H], .012, rot(23))
# eyes: large, gold, calm; the visor lies over them like a lid
EA, EL, EZ, ET_ = V(.440, -.012, .215), (.82, .04, .57), .106, 5.
ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); a_ = np.radians(ET_); eu, ev = eu * np.cos(a_) + ev * np.sin(a_), ev * np.cos(a_) - eu * np.sin(a_); ez = EZ * H; pf = K.drop(b.arrays(), h(*EA)[None], ed)[0] - ed * .022 * H; EO = pf + ed * .002 * H
b.slab('head', pf - ed * .012 * H, pf + ed * .11 * H, 1.28 * ez, 1.28 * ez, ev, .72, .020 * H, -1); b.ell('head', pf - ed * .100 * H, [1.42 * ez, 1.20 * ez, .100 * H], .005 * H, np.stack([eu, ev, ed], 1))
ALM = [(-1.10, -.12), (-.78, .20), (-.10, .35), (.56, .28), (1.08, -.06), (.84, -.44), (.28, -.72), (-.32, -.72), (-.86, -.50)]
BALL = lambda x, y: (-.100 + .114 * np.sqrt(np.clip(1 - (x / 1.42) ** 2 - (y / 1.20) ** 2, .02, 1))) * H
on_eye = lambda x, y: EO + (np.multiply.outer(x, eu) + np.multiply.outer(y, ev)) * ez + np.multiply.outer(BALL(x, y), ed)
for pts, off, rad in ((ALM[:5], .13, [.0070, .0190, .0290, .0320, .0290, .0190, .0080]), ([(-1.20, .30), (-.66, .74), (0, .88), (.66, .76), (1.22, .26)], .08, [.0060, .0150, .0220, .0240, .0220, .0150, .0060]), ([ALM[4], *ALM[5:], ALM[0]], .11, [.0070, .0130, .0170, .0180, .0170, .0130, .0060]), ([(1.12, -.62), (.45, -1.06), (-.35, -1.08), (-1.05, -.74)], .06, [.0050, .0120, .0165, .0175, .0165, .0120, .0050])):
    C = catmull(np.c_[np.array(pts), np.zeros(len(pts))], 21)[:, :2]; T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); C = C + np.c_[-T[:, 1], T[:, 0]] * off; Lp = on_eye(C[:, 0], C[:, 1]); rr = np.interp(np.linspace(0, 1, 21), np.linspace(0, 1, 7), rad) * H * .74
    for i in range(20): b.cap('head', Lp[i] - ed * rr[i] * .25, Lp[i + 1] - ed * rr[i + 1] * .25, rr[i], rr[i + 1], .009 * H)
K.decal(tuple(EA), EL, EZ, ALM, tilt=ET_, lid=0, paint=dict(top='#8a5a1c', low='#241748', pupil='#150c2c', lash='#160f30', slit=.60, tall=.46, iris=(-.02, -.15, .66), edge=.10, glow=.05))
K.dec[-1]['o'] = EO
import hero
from eyes import alive
def spiral_eye(x, y, shape, base=hero.eye_paint, **k):
    """An iris of small lit rooms along a spiral, and a level, wavy slit, like the old animals of the sea have it."""
    c, e = base(x, y, shape, **dict(k, spark=0., pupil=k['low'], slit=.01)); ins = smooth(.0, -.08, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape)); ix, iy, ir = k['iris']; r = np.hypot(x - ix, y - iy) / ir; an = np.arctan2(y - iy, x - ix)
    # rooms: walls run along a spiral that widens outwards, cross walls between them; every room has a small lamp of its own, brighter near the pupil
    lr = np.log(np.maximum(r, .04)) / np.log(1.42) - an / (2 * pi); ring_ = np.floor(lr); fr_ = lr - ring_; cq = (an + 2 * pi * ring_) * 15 / (2 * pi) + .23 * ring_; cc = np.floor(cq); fc = cq - cc; rnd = np.modf(np.abs(np.sin(cc * 12.9898 + ring_ * 78.233)) * 43758.5453)[0]
    wl = np.minimum(np.minimum(fr_, 1 - fr_), np.minimum(fc, 1 - fc)); lamp = np.exp(-(((fr_ - .5) / .30) ** 2 + ((fc - .5) / .30) ** 2)) * (.45 + .55 * rnd); G = ramp(['#8a4a86', '#a8583a', '#8a4d1c', '#5a2a4a'], np.clip((r - .2) / .8, 0, 1).ravel()).reshape(x.shape + (3,)); G = mix(G, ramp(['#fff0b8', '#ffd268', '#f0a23c'], np.clip((r - .2) / .8, 0, 1).ravel()).reshape(x.shape + (3,)), lamp); G = mix(G, hexc('#2e1540'), smooth(.13, .04, wl) * .8)
    I = mix(hexc('#2c1c58'), hexc('#1a1036'), smooth(-.5, .4, y)); I = mix(I, G, smooth(1.03, .97, r)); I = mix(I, hexc('#2a1030'), smooth(.86, 1., r) * smooth(1.05, 1., r)); wv = .13 * (1 + .30 * np.sin((x - ix) / ir * 9.)); pm = smooth(1.10, .92, (np.abs((x - ix) / (.74 * ir)) ** 1.7 + np.abs((y - iy) / (wv * ir)) ** 1.7) ** (1 / 1.7)); I = mix(I, hexc('#ffdf8a'), smooth(1.55, 1.15, (np.abs((x - ix) / (.74 * ir)) ** 1.7 + np.abs((y - iy) / (wv * ir)) ** 1.7) ** (1 / 1.7)) * (1 - pm) * .55); I = mix(I, hexc(k['pupil']), pm); I = I * (1 - .55 * smooth(.08, .42, y))[..., None]
    rgb = mix(c[..., :3], I, ins); iris = smooth(1.03, .97, r) * (1 - pm) * ins; return alive(np.dstack([rgb, c[..., 3:]]), mix(e * 0, I * (.18 + .62 * np.clip(lamp, 0, 1))[..., None], iris), x, y, iris=(ix, iy, ir), calm=1, edge=.10)
hero.eye_paint = spiral_eye
def seat_eyes(iris, one, S=512, base=K._eyes):
    d = base(iris, one, S); n = len(d['v']) // 2; X, Y = np.meshgrid(np.linspace(-1.5, 1.5, 49), np.linspace(-1.1, 1.1, 37)); v = on_eye(X.ravel(), Y.ravel()) + ed * .0022; N = np.cross(np.gradient(v.reshape(37, 49, 3), axis=1), np.gradient(v.reshape(37, 49, 3), axis=0)).reshape(-1, 3); N = unit3(N); N = N if N[n // 2] @ ed > 0 else -N
    d['v'], d['n'] = np.vstack([v, v * V(-1, 1, 1)]), np.vstack([N, N * V(-1, 1, 1)]); d['rough'] = .42; return d
K._eyes = seat_eyes
# arms: eight long ones that curl at the end, and a beard of thin ones
ARM = []
def arm(p, d, n, L, turns, r0, r1, sag=.5, start=.46, m=110, lean=.05, wave=.0):
    """An arm from p towards d. It first swings away from n, then rolls up towards n in a spiral like the shell."""
    p, d = V(*p), unit(V(*d)); n = unit(V(*n) - d * np.dot(V(*n), d)); w = np.cross(d, n); t = np.linspace(0, 1, m); psi = -sag * np.sin(pi * np.clip(t / (start * 1.25), 0, 1)) + turns * 2 * pi * np.clip((t - start) / (1 - start), 0, 1) ** 1.55; D = np.cos(psi)[:, None] * d + np.sin(psi)[:, None] * n + w * (lean + wave * np.sin(5 * t))[:, None]; D = unit3(D); C = p + np.cumsum(D, 0) * L / m; C = np.vstack([p, C[:-1]]); return C, r0 * (1 - t) ** .85 + r1
for sg, S_ in ((1, [((.215, .055, .270), (.62, .16, .80), (.25, 1., -.1), .86, 1.40, .042, .5, .42), ((.235, -.085, .230), (.80, -.42, .55), (.55, .85, .25), 1.10, 1.45, .046, .6, .46), ((.140, -.190, .250), (.42, -.86, .42), (.35, .30, .9), 1.12, 1.50, .046, .4, .48), ((.075, -.050, .360), (.16, -.42, .95), (.10, 1., .10), .92, 1.55, .042, .5, .44)]),
               (-1, [((.215, .050, .270), (.55, .30, .80), (.30, 1., -.2), .74, 1.45, .042, .4, .40), ((.235, -.090, .230), (.88, -.25, .50), (.30, .95, .30), 1.02, 1.40, .046, .6, .44), ((.140, -.195, .250), (.52, -.80, .34), (.80, .30, .4), 1.18, 1.45, .046, .4, .52), ((.075, -.060, .355), (.30, -.62, .80), (.20, .75, .70), 1.02, 1.50, .042, .5, .50)])):
    for i, (p, d, n, L, tn, r0, sag, st_) in enumerate(S_):
        mx = V(sg, 1, 1); C, R = arm(h(*(V(*p) * mx + V(0, .055, 0))), V(*d) * mx, V(*n) * mx, L * H * 1.12, tn, r0 * H, .0085 * H, sag, st_); nm = 'RL'[sg < 0]; ii = [0, 14, 32, 54, 78]
        for j, q in enumerate(ii): B(f't{i}{"abcde"[j]}{nm}', f't{i}{"abcde"[j-1]}{nm}' if j else 'neck', C[q])
        ARM.append((C, R, i, nm, 'arm')); b.cap('head', C[0] - unit(C[4] - C[0]) * .05, C[9], R[0] * 1.62, R[9] * 1.34, .022)
SM = [((-.030, .010, .37), (.05, .35, .9), (0, 1, 0), .40, .9), ((.055, .050, .36), (.25, .38, .9), (.3, 1, 0), .44, 1.0), ((.150, .005, .325), (.5, .02, .85), (.5, .8, .2), .55, 1.0), ((-.150, .000, .325), (-.45, -.05, .85), (-.5, .8, .2), .52, 1.1), ((.120, -.100, .325), (.35, -.55, .75), (.4, .5, .7), .72, 1.1), ((-.125, -.110, .32), (-.30, -.60, .75), (-.4, .5, .7), .66, 1.0),
      ((.020, -.120, .355), (.06, -.75, .65), (.1, .3, .9), .78, 1.0), ((-.045, -.145, .345), (-.12, -.85, .52), (-.2, .3, .9), .84, 1.2), ((.070, -.180, .325), (.16, -.92, .38), (.2, .2, .9), .86, 1.1), ((-.090, -.200, .305), (-.22, -.92, .32), (-.4, .2, .8), .74, 1.1), ((.0, -.215, .30), (.02, -.98, .22), (.1, .2, .9), .92, 1.2), ((.185, -.135, .285), (.60, -.66, .46), (.7, .5, .3), .62, 1.0), ((-.190, -.140, .285), (-.62, -.62, .46), (-.7, .5, .3), .66, 1.1), ((.0, -.040, .385), (.02, -.15, .98), (.1, .9, 0), .46, 1.2),
      ((.100, .115, .330), (.30, .45, .84), (.2, 1, 0), .36, .9), ((-.105, .110, .330), (-.34, .40, .84), (-.2, 1, 0), .40, 1.0), ((.010, .090, .370), (-.05, .55, .83), (.1, 1, 0), .34, 1.0), ((.205, -.030, .285), (.72, -.20, .66), (.6, .7, .2), .50, 1.0), ((.110, -.040, .350), (.30, -.10, .95), (.3, .9, 0), .48, 1.1), ((-.095, -.030, .355), (-.26, -.20, .94), (-.3, .9, 0), .52, 1.0), ((.215, -.190, .240), (.62, -.76, .20), (.8, .4, .2), .60, 1.1), ((-.210, -.040, .280), (-.74, -.20, .60), (-.6, .7, .2), .48, 1.0)]
for k, (p, d, n, L, tn) in enumerate(SM): C, R = arm(h(*(V(*p) + V(0, .055, 0))), d, n, L * H, tn, (.0205, .0175, .0190)[k % 3] * H, .0072 * H, .45, .50, m=56, lean=.03); ARM.append((C, R, None, None, 'arm2')); b.cap('head', C[0] - unit(C[3] - C[0]) * .04, C[7], R[0] * 1.9, R[7] * 1.55, .014)
K.freeze()
for C, R, i, nm, pal in ARM: s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; ph = s_ / (.017 if pal == 'arm' else .012); tube(C, R * (1 + .075 * np.cos(2 * pi * ph / (1 + .0 * ph))), V(0, -1, -.1), pal, 'neck', seg=12 if pal == 'arm' else 6)
# weights: every arm bends over its own five bones; a thin arm goes with the long arm next to it
nm_ = [q[0] for q in b.bones]; ix = {q: i for i, q in enumerate(nm_)}; BIGA = [a for a in ARM if a[4] == 'arm']; KN = np.array([0, 14, 32, 54, 78]) / 109.
aT = cKDTree(np.vstack([a[0] for a in ARM])); aI = np.concatenate([np.full(len(a[0]), k) for k, a in enumerate(ARM)]); aS = np.concatenate([np.linspace(0, 1, len(a[0])) for a in ARM])
def armw(v):
    _, j = aT.query(np.asarray(v, float)); W = np.zeros((len(v), len(nm_)), np.float32)
    for k in np.unique(aI[j]):
        z = np.nonzero(aI[j] == k)[0]; t = aS[j][z]; C, R, i, nm, pal = ARM[k]
        if pal == 'arm2': q = min(BIGA, key=lambda a: np.linalg.norm(a[0][0] - C[0]) + .5 * np.linalg.norm(a[0][30] - C[20])); i, nm = q[2], q[3]; t = t * .55
        g = np.clip(np.interp(t, KN, np.arange(5.)) , 0, 4); lo = np.minimum(np.floor(g).astype(int), 4); fr = g - lo; fr = smooth(.25, 1., fr)
        for a_i in range(5): b_ = ix[f't{i}{"abcde"[a_i]}{nm}']; W[z, b_] += np.where(lo == a_i, 1 - fr, 0) + np.where(lo + 1 == a_i, fr, 0)
        n0 = smooth(.10, .0, t); W[z] *= (1 - n0)[:, None]; W[z, ix['neck']] += n0
    return W
K.softw = lambda v, sl: armw(v) if list(K.pi)[int(np.floor(np.asarray(sl).ravel()[0] / 2 + 1e-4))] in ('arm', 'arm2') else None
class SoftMesh(kit.Mesh):
    def add(s, v, f, mat, sl=None, w=None): q = K.softw(v, sl) if mat == 8 else None; super().add(v, f, mat, sl, w if q is None else q)
kit.Mesh = SoftMesh

# ------------------------------------------------------------------ pose
BN = lambda: ({n: p for n, p, _ in b.bones}, {n: q for n, _, q in b.bones}); PAR, AT = BN(); Wd = {}
def world(n): return np.eye(3) if n is None else Wd[n] if n in Wd else world(PAR[n])
def where(n): p = PAR[n]; return AT[n] if p is None else where(p) + world(p) @ (AT[n] - AT[p])
def put(n, M): R = M @ world(PAR[n]).T; K.pose[n] = [float(np.arctan2(R[2, 1], R[2, 2])), float(np.arcsin(np.clip(-R[2, 0], -1, 1))), float(np.arctan2(R[1, 0], R[0, 0]))]; Wd[n] = M
def turn(n, up=0., yaw=0., roll=0.): put(n, rot(-up, yaw, roll))  # up: degrees nose-up (a leg swings forward) against the standing pose, in the world
RY = float(os.environ.get('RY', 0)); turn('hips', float(os.environ.get('TI', 4)), RY, -4); turn('chest', 2, RY + 4, -2); turn('neck', 0, RY + 8, 0); turn('head', -4, RY + 12, 3); turn('jaw', -4, RY + 12, 3)

# ------------------------------------------------------------------ colour
def onskin(pts):
    o = np.array([V(*p) for p in pts])
    for _ in range(6): o = o - grads(K.base, o) * field(K.base, o)[:, None]
    return o
def hq(q): x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; return y - np.interp(z, [-.4, -.25, -.12, .05, .20, .33, .45], [-.12, -.05, .10, .165, .185, .205, .215]) - .02 * smooth(.38, .30, x) * smooth(.0, .2, z)
def hd(q): return smooth(-.004, .004, hq(q))
rs_ = np.random.default_rng(3); PT = onskin([h(rs_.uniform(0, .45), rs_.uniform(.18, .5), rs_.uniform(-.35, .55)) for _ in range(700)]); keep = []
for i, p in enumerate(PT):
    if all(np.linalg.norm(p - PT[j]) > .050 for j in keep): keep.append(i)
SPOT = PT[keep]; SPR = .0040 + .0095 * rs_.random(len(SPOT)) ** 2.2; spT = cKDTree(SPOT)
def m_hood(A, N, q, P): n1 = noise3(P, 7., 3); return hd(q), mix(hexc('#3d2676'), hexc('#6a43b4'), smooth(.35, .70, n1)), 0.
def m_spots(A, N, q, P): d, j = spT.query(A, workers=-1); return edge(d, SPR[j] * (1 + .25 * (noise3(P, 60., 2) - .5) * 2), .0016) * smooth(.05, .10, hq(q)) * .70, '#cdb2e6', 0.
def edge(d, w, s=.0016): return smooth(w + s, w - s, d)
def m_rim(A, N, q, P): d = np.abs(hq(q) - .016) * H; return smooth(.0070, .0048, d) * .95, '#f1c55b', .22
def m_hoodlow(A, N, q, P): return hd(q) * smooth(.12, .0, hq(q)) * .6, '#2c1a5e', 0.
def m_face(A, N, q, P): return smooth(.10, .34, q[:, 2]) * (1 - hd(q)) * .75, '#a873cf', 0.
def m_eyebag(A, N, q, P): d = np.linalg.norm(A - h(*EA), axis=1); return smooth(.150, .085, d) * (1 - hd(q)) * .55, '#3b2470', 0.
MK = [m_face, m_eyebag, m_hood, m_hoodlow, m_spots, m_rim]
K.coat('#5a3aa4', '#7a4fc0', '#c08ad4', 'hide', .040, .5, bellyw=.35, marks=MK, nose=None, mouthc='#241748', tone=.20, gap=.36, rough=.50)
base_hard = K._hard
def hard(k, P, sv, N, ed_):
    c, hm, r, e = base_hard(k, P, sv, N, ed_)
    if k != 8: return c, hm, r, e
    i = np.floor(sv / 2 + 1e-4).astype(int); t = np.clip(sv - 2 * i, 0, 1) / .995; x = np.clip(K.sidev, 0, 1)
    z = i == K.pi['shell']
    if z.any():
        th, ph = t[z] * TM, x[z] * pi; u = (th - TH0) / DT; ri = np.floor(u); u = u - ri; ar = arch(u); inside = (ri >= 0) & (ri < NR) & (u > UA) & (u < 1 - UA) & (ph > PA + ar) & (ph < PB - ar); arc = rout(th) * .667; Pz = P[z]
        w1, w2 = noise3(Pz, 5., 3) - .5, noise3(Pz * V(1, 1, 1), 1.7, 2) - .5; ir = (.42 * (N[z][:, 1] + .6 * np.abs(N[z][:, 0])) + .30 * w2 * 2 + th * .16 + .10 * np.sin(ph * 3.2 + th * 1.1)) % 1.; pearl = ramp(['#e9b4c9', '#c2a6e2', '#9fb4e6', '#a8d6dc', '#efdcc0', '#eebfa6', '#e9b4c9'], ir); pearl = mix(pearl, hexc('#f2e8f4'), .34 + .22 * smooth(-.2, .3, w1)); pearl = mix(pearl, hexc('#8f74bd'), smooth(1.2, 11., th) * .42)   # the colour follows the direction of the surface: rose, lilac, sea blue, the last gold
        # flames: over the outer back, thinner towards the flank, none near the mouth
        fq = th / .185 + 1.1 * w1 + .55 * np.sin(ph * 2.3 + th); cell = np.floor(fq); fr = np.abs(fq - cell - .5) * 2; rnd = np.modf(np.abs(np.sin(cell * 12.9898)) * 43758.5453)[0]; reach = np.radians(34 + 26 * rnd); full = lerp(.72, .0, np.clip(ph / reach, 0, 1) ** 1.6); on = smooth(full + .06, full - .06, fr) * smooth(1.02, .96, ph / reach) * smooth(np.radians(38), np.radians(70), th + .5 * w1); fl = ramp(['#4a2a94', '#7a4fc0', '#b17fd0'], np.clip(ph / reach + .3 * w1, 0, 1)); col = mix(pearl, fl, on * .94)
        g = np.sin(th * 95 + 6 * w1) * .5 + .5; col = col * (1 - .055 * g * smooth(.2, .9, noise3(Pz, 12., 2)))[:, None]; seam = smooth(.055, .0, np.minimum(u, 1 - u)) * (ri >= 0) * smooth(np.radians(40), np.radians(60), ph); col = mix(col, hexc('#b79ad0'), seam * .35); dk = smooth(PB, pi, ph) * .45; col = col * (1 - dk)[:, None]
        grow = smooth(.34, .0, th) * (.5 + .5 * np.sin(th * 150 + 5 * w1)); col = mix(col, hexc('#fff0d2'), smooth(.20, .0, th) * .45); col = col * (1 - .16 * grow)[:, None]   # the youngest finger of shell, still in fine steps
        scar = np.zeros(len(th)); deep_ = np.zeros(len(th))
        for t0, sl, p0, p1, sd_, wd in SCARS: q_ = (ph - p0) / (p1 - p0); d_ = np.abs(th - t0 - sl * q_ - .035 * np.sin(ph * 9 + t0 * 7) - .05 * w1) * rout(th); lv = smooth(-.02, .10, q_) * smooth(1.02, .85, q_) * ((Pz[:, 0] * sd_ > 0) | (ph < .25)) * ~inside; scar = np.maximum(scar, lv * smooth(wd * 2.6, wd * 1.1, d_)); deep_ = np.maximum(deep_, lv * smooth(wd, wd * .35, d_))
        col = mix(col, hexc('#f6e7dc'), scar * .75); col = mix(col, hexc('#5a3a6c'), deep_ * .85)   # old bites and cracks, healed with a pale seam
        glowr = np.exp(-((u - .5) / .34) ** 2) * np.exp(-((ph - (PA + PB) / 2 + .12) / .46) ** 2); wall = np.minimum(np.minimum(u - UA, 1 - UA - u) * 1.6, np.minimum(ph - PA - ar, PB - ar - ph)); rd = np.hypot((u - .5) / (.5 - UA), (ph - (PA + PB) / 2) / ((PB - PA) / 2)); lamp = ramp(['#ff9a46', '#e0607a', '#8a3aa8', '#432290', '#24145e'], np.clip(rd * 1.02 + .10 * w1, 0, 1)); lamp = mix(lamp, hexc('#ffcf80'), smooth(.030, .0, wall) * .55)   # the light comes out of the sign and dies away towards the corners of the room
        col = mix(col, lamp, inside * 1.); near = (ri >= 0) & (ri < NR); spill = near * ~inside * np.exp(-np.maximum(np.abs(u - .5) - (.5 - UA), 0) / .05) * np.exp(-np.maximum(np.maximum(PA + ar - ph, ph - PB + ar), 0) / .10); col = mix(col, hexc('#ffd894'), spill * .30)
        alg = smooth(.52, .70, noise3(Pz, 6.5, 4) + .22 * smooth(np.radians(50), 0, ph)) * smooth(np.radians(35), np.radians(75), th) * ~inside * smooth(np.radians(58), np.radians(30), ph); col = mix(col, mix(hexc('#2f4a63'), hexc('#5f9a8c'), noise3(Pz, 30., 2)), alg * .62); g = np.maximum(g, alg); pit = smooth(.70, .82, noise3(Pz, 55., 2)) * ~inside; col = col * (1 - .22 * pit)[:, None]; c[z] = col; e[z] = lamp * (inside * lerp(.80, .30, np.clip(rd, 0, 1)))[:, None] + hexc('#ffc46a') * (spill * .10)[:, None]; hm[z] = -.0012 * g * ~inside + .0034 * scar - .0060 * deep_ - .0010 * grow; r[z] = np.where(inside, .7, .24 + .10 * g)
    for nm, cl in (('arm', ['#4a2f8c', '#6d47b6', '#9d6bd0', '#d79fdc']), ('arm2', ['#6d47b6', '#a26fd2', '#dca9de', '#f3dcf2'])):
        z = i == K.pi[nm]
        if z.any():
            tt = t[z]; c[z] = ramp(cl, np.clip(tt * 1.0 + .12 * (noise3(P[z], 14., 2) - .5), 0, 1)); L = .86 if nm == 'arm' else .5; rg = np.cos(2 * pi * tt * L / (.017 if nm == 'arm' else .012)); c[z] = c[z] * (.90 + .12 * rg)[:, None]
            if nm == 'arm':  # its handwriting: dots and small rings of light, smaller and smaller towards the tip
                q = np.log(1.06 - np.clip(tt, 0, 1)) * -9.; cell = np.floor(q); v_ = (q - cell - .5); u_ = (np.abs((x[z] + .0) % 1 - .5) - .0); W_ = .046 * H * (1.06 - tt) ** .85; ds = v_ * (1.06 - tt) / 9. * L; dx = (np.abs((x[z] - HALF) % 1.) ) ; dx = np.minimum(dx, 1 - dx) * 2 * pi * W_; rad = .50 * W_ + .0012; rr = np.hypot(ds, dx) / rad; ring = cell.astype(int) % 3 == 0; on = smooth(.74, .40, rr * np.where(ring, .78, 1.12)) * smooth(.06, .12, tt) * smooth(.97, .90, tt); c[z] = mix(c[z], hexc('#ffe39a'), on); e[z] = hexc('#f7cf62') * (on * .80)[:, None]
    return c, hm, r, e
HALF = .5
SCARS = [(1.05, .42, .0, 1.02, 1., .0075), (1.24, -.20, .10, .80, 1., .0060), (2.55, .50, .0, 1.00, -1., .0075), (3.60, -.45, .05, .95, 1., .0070), (4.55, .30, .0, .90, -1., .0060)]   # angle, slant, from, to, side, width
K._hard = hard
base_skin = K._skin
def skin(P, N): N = N * np.c_[np.where(P[:, 0] < 0, -1., 1.), np.ones((len(P), 2))]; return base_skin(P, N)
K._skin = skin; K.shade = (.50, .42, .72)
from wonder import wonder
PWR = PL(np.radians(74.), .52)
wonder(K, colors=['#140b3a', '#7a4fe0', '#ffe39a'], ends=[('next', .60, .99)], flow=['arm'], into='light', trace='light', power=tuple(float(q) for q in PWR), reach=.24)
if __name__ == '__main__': K.save(tris=21500)
