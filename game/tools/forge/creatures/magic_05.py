"""MAGIC 5. Nautilus: SPIRALORE, the library below.

One idea: a nautilus builds a new chamber every year and never throws an old one away, so its shell is the oldest library in the sea. Here the
chambers stand open: every one is a small lit room with shelves, and the rooms run round and round into the middle, always smaller, always one more.
Real nautilus: a pearl shell that grows by three with every turn, violet-brown flames over its back, a leather hood that shuts the door, a large
eye low on the side, some ninety thin ringed arms, a funnel under them. It sleeps in the deep by day and rises every night. Exaggerated: the
chambers, which nobody sees until the shell is cut, and the eye.
Ring: the shell itself, a spiral that is lit from inside and seems to go in further than it should.
Why each part: lit rooms (what it remembers) - flames on the outside like the marbled boards of an old book - hood like a heavy door with a reading
visor - one large golden eye on each side, whose iris is the same spiral (it has read everything) - curling arms with dots and rings of light
along them (its own handwriting) - thin beard of small arms (they turn the pages) - funnel (it swims backwards).
Shape motif: the spiral. Big: the shell. Medium: the curled arms. Small: the iris, the shelves.
Colour: 55 pearl, 32 violet, 13 gold lamplight.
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
GLOW = '#f1c55b'; pi = np.pi
K = Beast('magic_05'); b = K.b; B = b.bone; H = K.H = .70; K.lift = .32
VE = lambda *c, **k: dict(c=list(c), **k)
K.pal('shell', ['#f3ecf7', '#e6dcf0'], rough=.26); K.pal('frame', ['#a9741f', '#f1c55b', '#ffe6a0'], glow=.12, rough=.30); K.pal('board', ['#8a5a2c', '#c98a3e'], glow=.22, rough=.6); K.pal('book', ['#7a4fc0', '#c98fd6'], glow=.10, rough=.6); K.pal('lamp', ['#ffd98a', '#fff3cf'], glow=1., rough=.5)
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
pl = np.linspace(0, 2 * pi, 72, endpoint=False); LP = S(.0, np.where(pl > pi, 2 * pi - pl, pl), np.where(pl > pi, -1., 1.), .02); tube(LP, .0125, V(0, .3, .95), 'frame', 'hips', seg=8, closed=True)
# window frames, shelves and books
rng = np.random.default_rng(4); BV, BF, BT, BX = [], [], [], []
def box(Q8, t0, t1, c):
    """Eight corners (u0/u1, foot/head, back/front) as a book: spine, two covers, head and foot, every face on its own points so that the edges stay sharp."""
    q = np.asarray(Q8).reshape(2, 2, 2, 3); sp = (q[0, :, 1] + q[1, :, 1]) / 2 + (q[0, :, 1] + q[1, :, 1] - q[0, :, 0] - q[1, :, 0]) * .055  # round spine
    for face in ([q[0, 0, 1], sp[0], sp[1], q[0, 1, 1]], [sp[0], q[1, 0, 1], q[1, 1, 1], sp[1]], [q[0, 0, 0], q[0, 0, 1], q[0, 1, 1], q[0, 1, 0]], [q[1, 0, 1], q[1, 0, 0], q[1, 1, 0], q[1, 1, 1]], [q[0, 1, 0], q[0, 1, 1], q[1, 1, 1], q[1, 1, 0]]):
        n = sum(map(len, BV)); BV.append(np.array(face)); BF.extend([[n, n + 1, n + 2], [n, n + 2, n + 3]]); BT.append(np.array([t0, t0, t1, t1])); BX.append(np.full(4, c))
for sg in (1., -1.):
    for i in range(NR):
        big = rout(room(i, .5)) / R0; per = np.linspace(0, 1, 40 if i < 12 else 24 if i < 20 else 14, endpoint=False); up_, vp = [], []
        for p in per:  # walk round the window: outer arch, side, inner arch, side
            if p < .36: u = lerp(UA, 1 - UA, p / .36); up_.append(u); vp.append(PA + arch(u))
            elif p < .5: u = 1 - UA; up_.append(u); vp.append(lerp(PA + arch(u), PB - arch(u), (p - .36) / .14))
            elif p < .86: u = lerp(1 - UA, UA, (p - .5) / .36); up_.append(u); vp.append(PB - arch(u))
            else: u = UA; up_.append(u); vp.append(lerp(PB - arch(u), PA + arch(u), (p - .86) / .14))
        tube(S(room(i, np.array(up_)), np.array(vp), sg, -.006), .0088 * big ** .95, V(sg, 0, 0), 'frame', 'hips', seg=6 if i < 14 else 4, closed=True)
        if i > 17: continue
        nsh = 3 if i < 6 else 2
        for k in range(nsh):
            pf_ = lerp(PA, PB, (k + 1) / nsh) - (.03 if k == nsh - 1 else 0.); pt_ = lerp(PA, PB, k / nsh) + .055 + (.03 if k == 0 else 0.); u0 = UA + .01
            if k < nsh - 1: Q = lambda u, p, s_: S(room(i, u), p, sg, s_); us_ = np.linspace(UA + .004, 1 - UA - .004, 4); [box([Q(ua, pf_ + .030, .46), Q(ua, pf_ + .030, .05), Q(ua, pf_, .46), Q(ua, pf_, .05), Q(ub, pf_ + .030, .46), Q(ub, pf_ + .030, .05), Q(ub, pf_, .46), Q(ub, pf_, .05)], 0., 1., 1.) for ua, ub in zip(us_, us_[1:])]
            u = u0 + rng.uniform(0, .03); free = rng.uniform(.0, .22) if rng.random() < .6 else 0.
            while u < 1 - UA - .05 - free:
                wd = rng.uniform(.060, .115) * (1 if i < 10 else 1.5); ht = rng.uniform(.62, .97); dp = rng.uniform(.10, .20); lean = 0. if rng.random() < .85 else .05; c = rng.integers(0, 7) / 8. + .03; Q = lambda uu, h_, s_: S(room(i, uu + lean * h_), lerp(pf_, pt_, h_ * ht), sg, s_); a, c2 = u, min(u + wd, 1 - UA - .012)
                box([Q(a, 0, .46), Q(a, 0, dp), Q(a, 1, .46), Q(a, 1, dp), Q(c2, 0, .46), Q(c2, 0, dp), Q(c2, 1, .46), Q(c2, 1, dp)], 0., 1., c); u += wd + .008 + lean * .6
BV, BF, BT, BX = np.vstack(BV), np.array(BF), np.concatenate(BT), np.concatenate(BX); side_ = BV[:, 0] > 0; fc = np.cross(BV[BF[:, 1]] - BV[BF[:, 0]], BV[BF[:, 2]] - BV[BF[:, 0]]); cen = np.array([BV[k - k % 20:k - k % 20 + 20].mean(0) for k in range(0, len(BV), 20)]); bad = (fc * (BV[BF].mean(1) - cen[BF[:, 0] // 20])).sum(1) < 0; BF[bad] = BF[bad][:, ::-1]; hardpart(BV, BF, BT, BX, 'book')
K.ball(C0, .040, 'lamp', 'hips', False)

# ------------------------------------------------------------------ skeleton and body: a leather head that looks out of the door
AP = S(0., 0., 1, 1.); FW = V(0, np.cos(AL0), -np.sin(AL0)); UPa = np.cross(FW, V(1, 0, 0)); K.hc = hc = AP + FW * .22 + V(0, .03, 0); h = K.h
B('root', None, [0, 0, 0]); B('hips', 'root', C0); B('chest', 'hips', AP - FW * .10); B('neck', 'chest', AP + FW * .06); B('head', 'neck', h(0, .02, -.10)); B('jaw', 'head', h(0, -.32, .0))
K.fr = K.bk = [V(.1, .8, 0)] * 4; K.S, K.L, K.nk, K.nb, K.tail = .1, .4, [AP], AP, [C0, C0]
c_, e_ = K._c, K._e; K.nz = .42; Rm = np.stack([V(1, 0, 0), UPa, FW], 1)
b.ell('chest', AP - FW * .02, [.372, .326, .15], .05, Rm); e_('head', (0, .0, .0), (.385, .330, .330), .10); e_('head', (0, -.04, .22), (.270, .235, .180), .10)
e_('head', (.330, .015, .130), (.150, .185, .185), .07)  # the bulge that carries the eye
# hood: a leather door that lies on the head; its rim runs down behind the eyes and ends in front in a short visor
b.slab('head', h(0, .270, -.36), h(0, .300, .10), .300 * H, .325 * H, unit(V(0, 1, -.10)), .30, .09 * H); b.slab('head', h(0, .300, .10), h(0, .255, .335), .325 * H, .170 * H, unit(V(0, 1, .22)), .32, .07 * H); c_('head', (0, .385, -.26), (0, .345, .26), .060, .028, .12)
c_('head', (.385, -.040, -.190), (.388, .165, -.090), .050, .048, .07); c_('head', (.388, .165, -.090), (.372, .222, .110), .050, .042, .06); c_('head', (.372, .222, .110), (.215, .262, .330), .042, .038, .06); c_('head', (.215, .262, .330), (0, .262, .425), .038, .040, .06)
# funnel
b.chain(['jaw', 'jaw', 'jaw'], [h(0, -.27, -.06), h(0, -.37, .10), h(0, -.44, .27)], [.150 * H, .115 * H, .092 * H], .05); b.cut('jaw', h(0, -.452, .30), [.052 * H, .052 * H, .11 * H], .012, rot(23))
# eyes: large, gold, calm; the visor lies over them like a lid
EA, EL, EZ, ET_ = V(.440, -.020, .200), (.82, .04, .57), .128, 5.
ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); a_ = np.radians(ET_); eu, ev = eu * np.cos(a_) + ev * np.sin(a_), ev * np.cos(a_) - eu * np.sin(a_); ez = EZ * H; pf = K.drop(b.arrays(), h(*EA)[None], ed)[0] - ed * .022 * H; EO = pf + ed * .002 * H
b.slab('head', pf - ed * .012 * H, pf + ed * .11 * H, 1.28 * ez, 1.28 * ez, ev, .72, .020 * H, -1); b.ell('head', pf - ed * .100 * H, [1.42 * ez, 1.20 * ez, .100 * H], .005 * H, np.stack([eu, ev, ed], 1))
ALM = [(-1.10, -.12), (-.78, .20), (-.10, .35), (.56, .28), (1.08, -.06), (.84, -.44), (.28, -.72), (-.32, -.72), (-.86, -.50)]
BALL = lambda x, y: (-.100 + .114 * np.sqrt(np.clip(1 - (x / 1.42) ** 2 - (y / 1.20) ** 2, .02, 1))) * H
on_eye = lambda x, y: EO + (np.multiply.outer(x, eu) + np.multiply.outer(y, ev)) * ez + np.multiply.outer(BALL(x, y), ed)
for pts, off, rad in ((ALM[:5], .13, [.0060, .0160, .0230, .0250, .0230, .0160, .0070]), ([(-1.05, .40), (-.60, .70), (0, .82), (.60, .72), (1.10, .34)], .08, [.0040, .0100, .0140, .0150, .0140, .0100, .0040]), ([ALM[4], *ALM[5:], ALM[0]], .11, [.0070, .0130, .0170, .0180, .0170, .0130, .0060]), ([(1.12, -.62), (.45, -1.06), (-.35, -1.08), (-1.05, -.74)], .06, [.0030, .0080, .0110, .0115, .0110, .0080, .0030])):
    C = catmull(np.c_[np.array(pts), np.zeros(len(pts))], 21)[:, :2]; T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); C = C + np.c_[-T[:, 1], T[:, 0]] * off; Lp = on_eye(C[:, 0], C[:, 1]); rr = np.interp(np.linspace(0, 1, 21), np.linspace(0, 1, 7), rad) * H
    for i in range(20): b.cap('head', Lp[i] - ed * rr[i] * .25, Lp[i + 1] - ed * rr[i + 1] * .25, rr[i], rr[i + 1], .009 * H)
K.decal(tuple(EA), EL, EZ, ALM, tilt=ET_, lid=0, paint=dict(top='#8a5a1c', low='#241748', pupil='#150c2c', lash='#160f30', slit=.60, tall=.46, iris=(-.02, -.15, .66), edge=.10, glow=.05))
K.dec[-1]['o'] = EO
import hero
def spiral_eye(x, y, shape, base=hero.eye_paint, **k):
    """Lamp gold, with a spiral in the iris that turns into a level, patient pupil."""
    c, e = base(x, y, shape, **dict(k, spark=0., pupil=k['low'], slit=.01)); ins = smooth(.0, -.08, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape)); ix, iy, ir = k['iris']; r = np.hypot(x - ix, y - iy) / ir; an = np.arctan2(y - iy, x - ix)
    G = ramp(['#fff0b8', '#f7cf62', '#d8902c', '#8a4d1c'], np.clip((r - .25) / .75, 0, 1).ravel()).reshape(x.shape + (3,)); sp = np.abs((np.log(np.maximum(r, .05)) / np.log(1.62) * 1. - an / (2 * pi)) % 1 - .5) * 2; G = mix(G, hexc('#7a3f1c'), smooth(.34, .14, sp) * smooth(.30, .42, r) * .75); G = G * (1 + .12 * np.sin(an * 40 + r * 5) * smooth(.4, .8, r))[..., None]
    I = mix(hexc('#2c1c58'), hexc('#1a1036'), smooth(-.5, .4, y)); I = mix(I, G, smooth(1.03, .97, r)); I = mix(I, hexc('#4a2410'), smooth(.90, 1., r) * smooth(1.05, 1., r)); pm = smooth(1.08, .94, (np.abs((x - ix) / (.46 * ir)) ** 2.4 + np.abs((y - iy) / (.23 * ir)) ** 2.4) ** (1 / 2.4)); I = mix(I, hexc(k['pupil']), pm); I = I * (1 - .50 * smooth(.10, .44, y))[..., None]
    rgb = mix(c[..., :3], I, ins); g = smooth(1.35, .60, np.hypot((x - ix + .24) / .135, (y - iy - .22) / .110)) * .95 * ins; rgb = mix(rgb, V(1, .98, .94), g); iris = smooth(1.03, .97, r) * (1 - pm) * ins; return np.dstack([rgb, c[..., 3:]]), mix(mix(e * 0, I * .55, iris), V(.75, .73, .72), g)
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
        mx = V(sg, 1, 1); C, R = arm(h(*(V(*p) * mx + V(0, .055, 0))), V(*d) * mx, V(*n) * mx, L * H * 1.12, tn, r0 * H, .0052 * H, sag, st_); nm = 'RL'[sg < 0]; ii = [0, 14, 32, 54, 78]
        for j, q in enumerate(ii): B(f't{i}{"abcde"[j]}{nm}', f't{i}{"abcde"[j-1]}{nm}' if j else 'neck', C[q])
        ARM.append((C, R, i, nm, 'arm')); b.cap('head', C[0] - unit(C[4] - C[0]) * .05, C[9], R[0] * 1.62, R[9] * 1.34, .022)
SM = [((-.030, .010, .37), (.05, .35, .9), (0, 1, 0), .40, .9), ((.055, .050, .36), (.25, .38, .9), (.3, 1, 0), .44, 1.0), ((.150, .005, .325), (.5, .02, .85), (.5, .8, .2), .55, 1.0), ((-.150, .000, .325), (-.45, -.05, .85), (-.5, .8, .2), .52, 1.1), ((.120, -.100, .325), (.35, -.55, .75), (.4, .5, .7), .72, 1.1), ((-.125, -.110, .32), (-.30, -.60, .75), (-.4, .5, .7), .66, 1.0),
      ((.020, -.120, .355), (.06, -.75, .65), (.1, .3, .9), .78, 1.0), ((-.045, -.145, .345), (-.12, -.85, .52), (-.2, .3, .9), .84, 1.2), ((.070, -.180, .325), (.16, -.92, .38), (.2, .2, .9), .86, 1.1), ((-.090, -.200, .305), (-.22, -.92, .32), (-.4, .2, .8), .74, 1.1), ((.0, -.215, .30), (.02, -.98, .22), (.1, .2, .9), .92, 1.2), ((.185, -.135, .285), (.60, -.66, .46), (.7, .5, .3), .62, 1.0), ((-.190, -.140, .285), (-.62, -.62, .46), (-.7, .5, .3), .66, 1.1), ((.0, -.040, .385), (.02, -.15, .98), (.1, .9, 0), .46, 1.2),
      ((.100, .115, .330), (.30, .45, .84), (.2, 1, 0), .36, .9), ((-.105, .110, .330), (-.34, .40, .84), (-.2, 1, 0), .40, 1.0), ((.010, .090, .370), (-.05, .55, .83), (.1, 1, 0), .34, 1.0), ((.205, -.030, .285), (.72, -.20, .66), (.6, .7, .2), .50, 1.0), ((.110, -.040, .350), (.30, -.10, .95), (.3, .9, 0), .48, 1.1), ((-.095, -.030, .355), (-.26, -.20, .94), (-.3, .9, 0), .52, 1.0), ((.215, -.190, .240), (.62, -.76, .20), (.8, .4, .2), .60, 1.1), ((-.210, -.040, .280), (-.74, -.20, .60), (-.6, .7, .2), .48, 1.0)]
for k, (p, d, n, L, tn) in enumerate(SM): C, R = arm(h(*(V(*p) + V(0, .055, 0))), d, n, L * H, tn, (.0205, .0175, .0190)[k % 3] * H, .0030 * H, .45, .50, m=56, lean=.03); ARM.append((C, R, None, None, 'arm2')); b.cap('head', C[0] - unit(C[3] - C[0]) * .04, C[7], R[0] * 1.9, R[7] * 1.55, .014)
K.freeze()
for C, R, i, nm, pal in ARM: s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; ph = s_ / (.017 if pal == 'arm' else .012); tube(C, R * (1 + .075 * np.cos(2 * pi * ph / (1 + .0 * ph))), V(0, -1, -.1), pal, 'neck', seg=12 if pal == 'arm' else 7)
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
K.coat('#5a3aa4', '#7a4fc0', '#c08ad4', 'hide', .040, .8, bellyw=.35, marks=MK, nose=None, mouthc='#241748', tone=.20, gap=.36, rough=.50)
BOOK = ['#7a4fc0', '#4a2f8c', '#c98fd6', '#f3ecf7', '#b4524e', '#2f6f8e', '#e0a53c']
base_hard = K._hard
def hard(k, P, sv, N, ed_):
    c, hm, r, e = base_hard(k, P, sv, N, ed_)
    if k != 8: return c, hm, r, e
    i = np.floor(sv / 2 + 1e-4).astype(int); t = np.clip(sv - 2 * i, 0, 1) / .995; x = np.clip(K.sidev, 0, 1)
    z = i == K.pi['shell']
    if z.any():
        th, ph = t[z] * TM, x[z] * pi; u = (th - TH0) / DT; ri = np.floor(u); u = u - ri; ar = arch(u); inside = (ri >= 0) & (ri < NR) & (u > UA) & (u < 1 - UA) & (ph > PA + ar) & (ph < PB - ar); arc = rout(th) * .667; Pz = P[z]
        w1, w2 = noise3(Pz, 5., 3) - .5, noise3(Pz * V(1, 1, 1), 1.7, 2) - .5; pearl = mix(hexc('#f6f0f8'), hexc('#e3d6ee'), smooth(-.2, .3, w1)); ir = .5 + .5 * np.sin(9 * w2 + ph * 3.2 + th * 1.1); pearl = mix(pearl, ramp(['#f7d9e6', '#e9e2fb', '#d7ecf0', '#f8efdc'], np.clip(ir, 0, 1)), .42)
        # flames: over the outer back, thinner towards the flank, none near the mouth
        fq = th / .185 + 1.1 * w1 + .55 * np.sin(ph * 2.3 + th); cell = np.floor(fq); fr = np.abs(fq - cell - .5) * 2; rnd = np.modf(np.abs(np.sin(cell * 12.9898)) * 43758.5453)[0]; reach = np.radians(34 + 26 * rnd); full = lerp(.72, .0, np.clip(ph / reach, 0, 1) ** 1.6); on = smooth(full + .06, full - .06, fr) * smooth(1.02, .96, ph / reach) * smooth(np.radians(38), np.radians(70), th + .5 * w1); fl = ramp(['#4a2a94', '#7a4fc0', '#b17fd0'], np.clip(ph / reach + .3 * w1, 0, 1)); col = mix(pearl, fl, on * .94)
        g = np.sin(th * 95 + 6 * w1) * .5 + .5; col = col * (1 - .055 * g * smooth(.2, .9, noise3(Pz, 12., 2)))[:, None]; seam = smooth(.055, .0, np.minimum(u, 1 - u)) * (ri >= 0) * smooth(np.radians(40), np.radians(60), ph); col = mix(col, hexc('#b79ad0'), seam * .35); dk = smooth(PB, pi, ph) * .45; col = col * (1 - dk)[:, None]
        glowr = np.exp(-((u - .5) / .34) ** 2) * np.exp(-((ph - (PA + PB) / 2 + .12) / .46) ** 2); lamp = ramp(['#4a2414', '#a55a22', '#f0a640', '#ffe3a0'], np.clip(glowr * 1.05, 0, 1)); col = mix(col, lamp, inside * 1.); near = (ri >= 0) & (ri < NR); spill = near * ~inside * np.exp(-np.maximum(np.abs(u - .5) - (.5 - UA), 0) / .05) * np.exp(-np.maximum(np.maximum(PA + ar - ph, ph - PB + ar), 0) / .10); col = mix(col, hexc('#ffd894'), spill * .30)
        c[z] = col; e[z] = lamp * (inside * .85)[:, None] + hexc('#ffc46a') * (spill * .10)[:, None]; hm[z] = -.0012 * g * ~inside; r[z] = np.where(inside, .7, .24 + .10 * g)
    z = i == K.pi['book']
    if z.any():
        bi = np.clip(np.round((x[z] - .03) * 8), 0, 8).astype(int); isb = bi < 7; cb = np.array([hexc(q) for q in BOOK] + [hexc('#a8672c')] * 2)[np.minimum(bi, 8)]; tt = t[z]; band = np.maximum(smooth(.035, .020, np.abs(tt - .16)), smooth(.035, .020, np.abs(tt - .84))) * isb; cb = mix(cb, hexc('#f1c55b'), band); c[z] = cb * (.80 + .25 * tt)[:, None]; e[z] = cb * V(1., .72, .42) * .22 + hexc('#f1c55b') * (band * .22)[:, None]
    for nm, cl in (('arm', ['#4a2f8c', '#6d47b6', '#9d6bd0', '#d79fdc']), ('arm2', ['#6d47b6', '#a26fd2', '#dca9de', '#f3dcf2'])):
        z = i == K.pi[nm]
        if z.any():
            tt = t[z]; c[z] = ramp(cl, np.clip(tt * 1.0 + .12 * (noise3(P[z], 14., 2) - .5), 0, 1)); L = .86 if nm == 'arm' else .5; rg = np.cos(2 * pi * tt * L / (.017 if nm == 'arm' else .012)); c[z] = c[z] * (.90 + .12 * rg)[:, None]
            if nm == 'arm':  # its handwriting: dots and small rings of light, smaller and smaller towards the tip
                q = np.log(1.06 - np.clip(tt, 0, 1)) * -9.; cell = np.floor(q); v_ = (q - cell - .5); u_ = (np.abs((x[z] + .0) % 1 - .5) - .0); W_ = .046 * H * (1.06 - tt) ** .85; ds = v_ * (1.06 - tt) / 9. * L; dx = (np.abs((x[z] - HALF) % 1.) ) ; dx = np.minimum(dx, 1 - dx) * 2 * pi * W_; rad = .50 * W_ + .0012; rr = np.hypot(ds, dx) / rad; ring = cell.astype(int) % 3 == 0; on = np.where(ring, smooth(.30, .18, np.abs(rr - .80)), smooth(.56, .44, rr)) * smooth(.06, .12, tt) * smooth(.97, .90, tt); c[z] = mix(c[z], hexc('#ffe39a'), on); e[z] = hexc('#f7cf62') * (on * .80)[:, None]
    return c, hm, r, e
HALF = .5
K._hard = hard
base_skin = K._skin
def skin(P, N): N = N * np.c_[np.where(P[:, 0] < 0, -1., 1.), np.ones((len(P), 2))]; return base_skin(P, N)
K._skin = skin; K.shade = (.50, .42, .72)
if __name__ == '__main__': K.save(tris=26000)
