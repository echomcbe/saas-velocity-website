"""KAIROTH, the Hour That Waits: a young stag-god over whom what he will be stands like a wave about to break; one body of living sea. About 18 m tall.
Power: his own time, the water of the wave pours through hide, mane and trees, he takes back the last three seconds; attack: The Wave That Waits

Draft for the sheet (round 6), not a game model yet: it writes the meshes of the creature with their paint to an .npz, myth_time_shot.py draws them.
  tools/forge/small.sh PYTHON tools/forge/creatures/myth_time.py OUT.npz
Outline, proportions, cameras and the wave are those of sheet 5 (the shapes below come from its scripts); hide, muscle, head, eyes, foam, mane and pines are new.
"""
import sys, math, time
import numpy as np
from numba import njit, prange
from scipy.spatial import cKDTree
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.ndimage import map_coordinates
V = lambda *a: np.array(a, float); PI = np.pi
unit = lambda v: v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-9)
sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
mix = lambda a, b, t: a + (b - a) * np.asarray(t)[..., None]
EYE_UP, EYE_LO, EYE_IN, EYE_OUT = 29, 27, 60, 52
_pv, _sw = math.radians(-22.), math.radians(-8.); HEAD0 = np.array((3.50, 12.85, 0.))      # the head half turned, so that its length is seen
def HEADR(v): x, y, z = v; x, y = x * math.cos(_pv) - y * math.sin(_pv), x * math.sin(_pv) + y * math.cos(_pv); return np.array((x * math.cos(_sw) + z * math.sin(_sw), y, z * math.cos(_sw) - x * math.sin(_sw)))
HEADP = lambda p: HEAD0 + HEADR(np.array(p, float)) * 1.30
# ---------------------------------------------------------------- soft shapes (distance field of round pieces)
@njit(cache=True, fastmath=True)
def pd(q, x, y, z):
    if q[0] == 2: return x * q[4] + y * q[5] + z * q[6] - q[7]
    if q[0] == 0:
        ax, ay, az, ra, bx, by, bz, rb = q[4], q[5], q[6], q[7], q[8], q[9], q[10], q[11]; f = q[13]
        if q[14] > 0:      # width changes smoothly along the piece
            ex, ey = bx - ax, by - ay; t = ((x - ax) * ex + (y - ay) * ey + (z - az) * (bz - az)) / (ex * ex + ey * ey + (bz - az) ** 2 + 1e-9); f += (q[14] - f) * min(1., max(0., t))
        z = az + (z - az) / f; bz = az + (bz - az) / f; dx, dy, dz = bx - ax, by - ay, bz - az; l = dx * dx + dy * dy + dz * dz + 1e-9; t = ((x - ax) * dx + (y - ay) * dy + (z - az) * dz) / l; t = min(1., max(0., t)); d = math.sqrt((x - ax - dx * t) ** 2 + (y - ay - dy * t) ** 2 + (z - az - dz * t) ** 2) - ra - (rb - ra) * t; return d * min(1., f)
    if q[0] == 3:      # blade: a ridge line, wide to the front (sharp edge) and to the back (round), thin across
        dx, dy, dz = q[8] - q[4], q[9] - q[5], q[10] - q[6]; l2 = dx * dx + dy * dy + dz * dz + 1e-9; t0 = ((x - q[4]) * dx + (y - q[5]) * dy + (z - q[6]) * dz) / l2; t = min(1., max(0., t0)); ex, ey, ez = x - q[4] - dx * t, y - q[5] - dy * t, z - q[6] - dz * t; nx, ny, nz = q[20], q[21], q[22]; l = math.sqrt(l2); mx, my, mz = (ny * dz - nz * dy) / l, (nz * dx - nx * dz) / l, (nx * dy - ny * dx) / l
        v = abs(ex * nx + ey * ny + ez * nz); u = ex * mx + ey * my + ez * mz; ax = (t0 - t) * l; front = u >= 0; u = math.sqrt(u * u + ax * ax); w = (q[14] + (q[17] - q[14]) * t if front else q[15] + (q[18] - q[15]) * t) + 1e-3; h = q[16] + (q[19] - q[16]) * t + 1e-3; r = u / w
        if front:
            if r >= 1: return math.sqrt((u - w) ** 2 + v * v)
            return (v - h * (1 - r ** 1.7)) / math.sqrt(1 + (1.7 * h / w * r ** .7) ** 2)
        k0 = math.sqrt(r * r + (v / h) ** 2)
        if k0 < .05: return -min(w, h)
        k1 = math.sqrt((u / w ** 2) ** 2 + (v / h ** 2) ** 2) + 1e-9; return max(k0 * (k0 - 1) / k1, math.sqrt(u * u + v * v) - max(w, h), -min(w, h))
    c, s = math.cos(q[12]), math.sin(q[12]); u, v, w = x - q[4], y - q[5], z - q[6]; u, v = u * c + v * s, v * c - u * s; rx, ry, rz = q[8], q[9], q[10]; k0 = math.sqrt((u / rx) ** 2 + (v / ry) ** 2 + (w / rz) ** 2); k1 = math.sqrt((u / rx ** 2) ** 2 + (v / ry ** 2) ** 2 + (w / rz ** 2) ** 2) + 1e-9; return k0 * (k0 - 1) / k1
FX, FY, FH = -15., -2., .08
@njit(cache=True, fastmath=True)
def fold(F, x, y, z):
    """long folds of the coat: they run with the animal, from the crest of the wave over tail and flank to the shoulder"""
    u, v = (x - FX) / FH, (y - FY) / FH; i, j = int(math.floor(u)), int(math.floor(v))
    if i < 0 or j < 0 or i > F.shape[0] - 2 or j > F.shape[1] - 2: return 0.
    u -= i; v -= j; a, b, c, e = (1 - u) * (1 - v), u * (1 - v), (1 - u) * v, u * v; A = a * F[i, j, 3] + b * F[i + 1, j, 3] + c * F[i, j + 1, 3] + e * F[i + 1, j + 1, 3]
    if A < .002: return 0.
    s = a * F[i, j, 0] + b * F[i + 1, j, 0] + c * F[i, j + 1, 0] + e * F[i + 1, j + 1, 0]; w = a * F[i, j, 1] + b * F[i + 1, j, 1] + c * F[i, j + 1, 1] + e * F[i + 1, j + 1, 1]; q = abs(z) * (a * F[i, j, 2] + b * F[i + 1, j, 2] + c * F[i, j + 1, 2] + e * F[i + 1, j + 1, 2]); r = math.sqrt(w * w + q * q)
    if r < .6 or r > 1.75: return 0.
    g = min(1., (r - .6) / .25) * min(1., (1.75 - r) / .45); an = math.atan2(q, w); g *= min(1., an / .35) * min(1., (math.pi - an) / .4); sd = 1.3 if z > 0 else 0.
    t = an / math.pi * 6.4 + .45 * math.sin(.42 * s + sd + 1.6 * an) + .22 * math.sin(.95 * s - 1.7 * an + 2 * sd); k = math.floor(t); f = t - k; f = f / .66 if f < .66 else (1 - f) / .34; f = f * f * (3 - 2 * f)
    return A * g * f * (.58 + .42 * math.sin(.55 * s + 2.4 * k + sd))
@njit(cache=True, fastmath=True)
def mp(Q, BB, F, x, y, z):
    best, gi = 1e9, -1
    for g in range(len(BB)):
        i0, i1 = int(BB[g, 6]), int(BB[g, 7]); bx = max(BB[g, 0] - x, 0., x - BB[g, 3]); by = max(BB[g, 1] - y, 0., y - BB[g, 4]); bz = max(BB[g, 2] - z, 0., z - BB[g, 5]); b2 = bx * bx + by * by + bz * bz
        if b2 > .0625:
            if b2 >= best * best and best > 0: continue
            bd = math.sqrt(b2)
            if bd > .6:
                if bd < best: best, gi = bd, int(Q[i0, 3])
                continue
        if b2 > 0 and best < 0: continue
        d = 1e9; ec = 1e9
        for i in range(i0, i1):
            k = Q[i, 2]
            if Q[i, 1] == 1 and Q[i, 23] > 0:      # too far to matter: skip
                lim = d + k + Q[i, 23]
                if d < 1e8 and lim > 0 and Q[i, 27] == 0 and (x - Q[i, 24]) ** 2 + (y - Q[i, 25]) ** 2 + (z - Q[i, 26]) ** 2 > lim * lim: continue
            c_ = Q[i, 27]
            if c_ > 0:      # one spindle: its pieces join without extra thickness, only the whole is blended
                far = False
                if Q[i, 1] == 1 and d < 1e8:
                    lim = (d + k) / min(1., Q[i, 13], Q[i, 14]) + Q[i, 23]; far = d > -k and lim > 0 and (x - Q[i, 24]) ** 2 + (y - Q[i, 25]) ** 2 + (z - Q[i, 26]) ** 2 > lim * lim
                if not far: ec = min(ec, pd(Q[i], x, y, z))
                if i + 1 < i1 and Q[i + 1, 27] == c_: continue
                e = ec; ec = 1e9
                if e > 1e8: continue
            else: e = pd(Q[i], x, y, z)
            if Q[i, 1] == 2: h = max(k - abs(d - e), 0.) / k; d = max(d, e) + h * h * k * .25
            elif Q[i, 1] > 0:
                if d > 1e8: d = e
                else: h = max(k - abs(d - e), 0.) / k; d = min(d, e) - h * h * k * .25
            else: e = -e; h = max(k - abs(d - e), 0.) / k; d = max(d, e) + h * h * k * .25
        if g == 0 and F.shape[0] > 1 and abs(d) < 1.: d -= fold(F, x, y, z) * min(1., (1. - abs(d)) / .5)
        if d < best: best, gi = d, int(Q[i0, 3])
    return best, gi
class Shape:
    def __init__(s): s.q, s.g = [], []
    def group(s, age=0., light=0, box=None): s.g.append((age, light)); s.bx = getattr(s, 'bx', {}); s.bx[len(s.g) - 1] = box; return s
    def plane(s, n, o, k=.05): s.q.append([2, 2, k, len(s.g) - 1, *n, o, 0, 0, 0, 0, 0, 1]); return s
    def cone(s, a, ra, b, rb, k=.3, op=1, flat=1.): s.q.append([0, op, k, len(s.g) - 1, *a, ra, *b, rb, 0, flat]); return s
    def ball(s, c, r, k=.3, op=1, rot=0.): r = [r] * 3 if np.isscalar(r) else r; s.q.append([1, op, k, len(s.g) - 1, *c, 0, *r, 0, np.radians(rot), 1]); return s
    def chain(s, P, R, n=40, k=.3, flat=1., op=1):
        from scipy.interpolate import CubicSpline
        P = np.array(P, float); u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t = np.linspace(0, u[-1], n); C = CubicSpline(u, P)(t); from scipy.interpolate import PchipInterpolator as Pc; r = Pc(u, R)(t); f = flat if np.isscalar(flat) else None
        for i in range(n - 1): s.cone(C[i], r[i], C[i + 1], r[i + 1], k, op, f if f else float(np.interp(i / n, np.linspace(0, 1, len(flat)), flat)))
        return C, r
    def mus(s, P, R, k=.15, flat=1., op=1, n=0):
        from scipy.interpolate import CubicSpline, PchipInterpolator as Pc
        global MID
        MID += 1; P = np.array([np.asarray(p, float) for p in P]); u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = n or max(6, min(26, 5 * len(P))); t = np.linspace(0, u[-1], n); C = CubicSpline(u, P)(t) if len(P) > 2 else P[0] + (P[1] - P[0]) * (t / u[-1])[:, None]; r = Pc(u, R)(t); F = np.interp(t / u[-1], np.linspace(0, 1, np.size(flat)), np.atleast_1d(flat))
        for i in range(n - 1): q = [0, op, k, len(s.g) - 1, *C[i], r[i], *C[i + 1], r[i + 1], 0, float((F[i] + F[i + 1]) / 2)]; q[13] = float(F[i]); s.q.append(q + [float(F[i + 1])] + [0.] * 12 + [MID])
        return C
    def blade(s, P, wf, wb, h, n=40, k=.06, N=(0, 0, 1), op=1):
        from scipy.interpolate import CubicSpline, PchipInterpolator as Pc
        P = np.array(P, float); u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t = np.linspace(0, u[-1], n); C = CubicSpline(u, P)(t); A, B_, H = [Pc(u, q)(t) for q in (wf, wb, h)]; N = np.array(N, float)
        for i in range(n - 1):
            d = C[i + 1] - C[i]; d /= np.linalg.norm(d); m = N - d * (N @ d); m /= np.linalg.norm(m); s.q.append([3, op, k, len(s.g) - 1, *C[i], max(A[i], B_[i], H[i]), *C[i + 1], max(A[i + 1], B_[i + 1], H[i + 1]), 0, 1, A[i], B_[i], H[i], A[i + 1], B_[i + 1], H[i + 1], *m])
        return C
    def arrays(s):
        Q = np.array([list(q) + [0.] * (28 - len(q)) for q in s.q], float)
        for q in Q:
            if q[0] in (0, 3): q[24:27] = (q[4:7] + q[8:11]) / 2; q[23] = np.linalg.norm(q[8:11] - q[4:7]) / 2 + max(q[7], q[11]) * max(1, q[13], q[14] if q[0] == 0 else 1)
        o = np.argsort(Q[:, 3], kind='stable'); Q = Q[o]; B = []; keep = sorted(set(Q[:, 3].astype(int)))
        for g in np.unique(Q[:, 3]):
            z = Q[(Q[:, 3] == g) & (Q[:, 1] == 1)]; lo, hi = [], []
            if s.bx.get(int(g)) is not None: B.append(np.asarray(s.bx[int(g)], float)); continue
            for q in z:
                if q[0] == 0: a, b = q[4:7], q[8:11]; r = max(q[7], q[11]) * max(1, q[13], q[14]) + q[2] * .3 + .22; lo.append(np.minimum(a, b) - r); hi.append(np.maximum(a, b) + r)
                else: r = max(q[8:11]) + q[2] * .3; lo.append(q[4:7] - r); hi.append(q[4:7] + r)
            B.append(np.r_[np.min(lo, 0), np.max(hi, 0)])
        ids = Q[:, 3].astype(int); st = np.r_[0, np.where(np.diff(ids))[0] + 1]; en = np.r_[st[1:], len(ids)]; return Q, np.c_[np.array(B)[:, :6], st, en].astype(float)
# ---------------------------------------------------------------- the creature
BODY, HORN, MOSS, LID, LIGHT, SPLASH, OLD, SPRAY, NAIL, DROP, FIG = range(1, 12); MANE, LATE, NAPE = [], [], []; MID = 0
def G(S, m): S.group(m, 1 if m == LIGHT else 0)
WAVE = [(-2.6, 8.65, 0), (-4.2, 7.85, 0), (-5.8, 6.25, 0), (-7.7, 4.85, 0), (-10.1, 5.2, 0), (-11.7, 7.9, 0), (-11.8, 11.6, 0), (-10.0, 15.2, 0), (-6.7, 17.8, 0), (-2.6, 19.0, 0), (1.8, 18.9, 0), (5.7, 17.5, 0), (8.2, 15.0, 0), (8.9, 12.9, 0)]
WR = [1.15, 1.02, .98, 1.14, 1.45, 1.80, 1.88, 1.78, 1.58, 1.34, 1.10, .82, .46, .04]; WF = [.86, .95, 1.12, 1.38, 1.7, 1.95, 2.1, 2.2, 2.25, 2.25, 2.2, 2.1, 2.0, 1.8]
def bez(P, n): from scipy.interpolate import CubicSpline as CS; P = np.array(P, float); u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; return CS(u / u[-1], P)(np.linspace(0, 1, n)), np.interp(np.linspace(0, 1, n), u / u[-1], np.arange(len(P)))
WC, WI = bez(WAVE, 400); WT = cKDTree(WC); Wr = np.interp(WI, np.arange(len(WR)), WR); Wf = np.interp(WI, np.arange(len(WF)), WF); Wt = np.gradient(WC, axis=0); Wt /= np.linalg.norm(Wt, axis=1)[:, None]; Wn = np.stack([-Wt[:, 1], Wt[:, 0], 0 * Wt[:, 0]], 1)      # Wn looks inwards or outwards
Wn = Wn * np.sign(((V(-2, 9, 0) - WC) * Wn).sum(1))[:, None] * -1.      # outwards
def field():
    """where each point lies along the one line shoulder - croup - tail - wave, and how far from it"""
    B = [(2.9, 8.7, 0), (1.3, 8.4, 0), (-.7, 8.55, 0)]; C, I = bez(B + WAVE, 900); R = np.interp(I, np.arange(17), [1.3, 1.62, 1.5] + WR); Fl = np.interp(I, np.arange(17), [.86, .88, .92] + WF); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; N = np.stack([T[:, 1], -T[:, 0]], 1); N[(N[:, 1] < 0) & (C[:, 0] > -9) & (C[:, 1] < 10)] *= 1.
    X, Y = np.meshgrid(FX + FH * np.arange(320), FY + FH * np.arange(320), indexing='ij'); P = np.stack([X, Y], -1).reshape(-1, 2); d, i = cKDTree(C[:, :2]).query(P); D = P - C[i, :2]; v = (D * N[i]).sum(1) / np.maximum(R[i], .05); s_ = L[i] + (D * T[i, :2]).sum(1); A = R[i] * np.interp(L[i], [0, 1.0, 4., 8., 14., L[-1] - 4, L[-1]], [0, .03, .062, .10, .115, .10, .0])
    A = A * sm(3.0, 4.6, -P[:, 0] + 3. * sm(15., 16.5, P[:, 1]))      # no folds on the young body: the wave alone keeps them
    return np.stack([s_, v, 1 / (np.maximum(R[i], .05) * Fl[i]), A], -1).reshape(320, 320, 4)
FIELD = field(); NOF = np.zeros((1, 1, 4))
def at(u): i = int(u * 399); return WC[i], Wt[i], Wn[i], Wr[i], Wf[i]
def splash(S, x, z, r, h, seed, n=7):
    r_ = np.random.default_rng(seed); G(S, SPLASH); m = 20; f = lambda a, q, y: (x + q * np.cos(a), y, z + q * np.sin(a))
    for i in range(m): a = i / m * 2 * np.pi; S.cone(f(a, r * .70, .02), .09, f(a, r * .86, h * .26), .03, .10)
    S.ball((x, 0, z), (r * 2.2, .05, r * 2.2), .2)
    for i in range(n): a = (i + .5 + r_.uniform(-.25, .25)) / n * 2 * np.pi; k = r_.uniform(.6, 1.35); G(S, SPLASH); S.chain([f(a, r * .84, h * .20), f(a, r * .98, h * .6 * k), f(a, r * 1.35, h * .95 * k)], [.09, .042, .008], 8, .08); G(S, SPLASH); S.ball(f(a, r * 1.62, h * 1.22 * k), (.05, .075, .05), .02)
EYEC = []; LATE = []
def limb(S, s, J, fore):
    """a strong sound leg: full masses, soft joints, the muscles only a little above them"""
    a, b, c, d = [V(p[0], p[1], p[2] * s) for p in J]; o = lambda x, y=0, z=0: V(x, y, z * s); m = lambda P, R, k=.2, f=1.: S.mus(P, R, k, f, 1, 44); mix = lambda p, q, t: p + (q - p) * t
    if fore:
        top = V(.95, 10.0, .52 * s); m([top, mix(top, a, .5) + o(-.05, .05, .14), a + o(-.05, .05, .02), mix(a, b, .5) + o(.12, 0, .02), b + o(.12, -.1)], [.30, .64, .74, .60, .43], .30, [.70, .78, .84, .9, .95])      # shoulder flowing into the upper arm
        m([a + o(-1.15, .55, -.06), mix(a, b, .45) + o(-.62, .15, .02), b + o(-.18, .05, 0)], [.34, .58, .30], .22, .80); m([b + o(-.34, .16), b + o(-.16, -.1)], [.17, .24], .20)      # triceps, elbow
        m([b + o(.05, .15), mix(b, c, .24) + o(.08, 0, .03), mix(b, c, .62) + o(.03), c + o(.03, .1), mix(c, d, .22) + o(.01), mix(c, d, .6), d], [.56, .62, .44, .36, .31, .275, .30], .25); m([b + o(-.10, .1), mix(b, c, .34) + o(-.17), mix(b, c, .8) + o(-.10)], [.30, .32, .12], .25); tn = -.15
    else:
        m([a + o(.15, .35, -.15), mix(a, b, .45) + o(.22, .05, .06), b + o(.05, .15)], [.92, 1.0, .50], .34, [.72, .70, .85]); m([a + o(-.75, .1, -.12), mix(a, b, .5) + o(-.62, -.10, .02), mix(b, c, .32) + o(-.15, .05)], [.66, .70, .27], .24, [.70, .66, .9])      # thigh and hamstring, one round strong mass
        m([b + o(.0, .35), b + o(.05, 0), mix(b, c, .30) + o(-.05, 0, .02), mix(b, c, .70) + o(.02), c + o(.05, .10), mix(c, d, .22) + o(.02), mix(c, d, .6), d], [.44, .50, .56, .385, .335, .31, .28, .30], .28); m([mix(b, c, .22) + o(-.26, -.02), mix(b, c, .6) + o(-.24), c + o(-.20, .20), c + o(-.14, -.3)], [.26, .19, .125, .08], .22); tn = -.15
    m([mix(c, d, .15) + o(tn, 0), mix(c, d, .5) + o(tn - .02), d + o(tn + .02, .1)], [.09, .085, .12], .16); m([d, d + o(.13, -.26), d + o(.30, -.52)], [.285, .25, .30], .16); T_ = []      # sinew, pastern
    for dz in (-1, 1):      # two broad claws standing like a hoof, two small ones behind
        T_.append(([d + o(.22, -.42, .13 * dz), d + o(.42, -.66, .18 * dz), d + o(.66, -.88, .20 * dz), d + o(.84, -1.02, .17 * dz)], [.20, .235, .19, .045])); T_.append(([d + o(-.20, -.02, .13 * dz), d + o(-.31, -.18, .16 * dz), d + o(-.30, -.36, .16 * dz)], [.08, .085, .015]))
    return T_
FORE = {1: [(2.45, 8.15, .98), (1.55, 6.60, 1.12), (1.85, 3.45, 1.10), (1.85, 1.10, 1.12)], -1: [(2.55, 8.20, .98), (2.0, 6.60, 1.12), (2.95, 3.55, 1.16), (3.25, 1.10, 1.20)]}
HIND = {1: [(-2.55, 8.6, .74), (-1.70, 6.05, 1.14), (-3.55, 3.80, 1.02), (-3.30, 1.10, 1.06)], -1: [(-2.55, 8.6, .74), (-2.15, 6.05, 1.14), (-4.15, 3.85, 1.04), (-4.20, 1.10, 1.10)]}
STAND = [(2.3, 1.12), (3.7, -1.20), (-2.85, 1.06), (-3.75, -1.10)]

def head(S):
    """long and narrow, a noble deer and a seahorse in one: brow and cheekbone run in one line into the horn; closed calm mouth; one eye young, one ancient"""
    EYEC.clear(); MANE.clear(); LATE.clear()
    K = 1.30; H = HEADP; m = lambda P, R, k=.15, f=1., op=1, n=34: S.mus([H(p) for p in P], [r * K for r in R], k * K, f, op, n)
    m([(-.25, -.06, 0), (.15, .06, 0), (.60, .10, 0), (1.00, .07, 0), (1.35, .0, 0)], [.34, .41, .40, .31, .25], .24, [.90, .96, .98, .82, .68])      # narrow skull
    m([(.95, .05, 0), (1.50, -.10, 0), (2.05, -.26, 0), (2.60, -.42, 0), (2.98, -.50, 0)], [.29, .205, .160, .130, .100], .16, [.60, .55, .55, .64, .72])      # long fine muzzle, one straight line from the brow
    m([(2.86, -.49, 0), (3.06, -.53, 0)], [.118, .080], .08, .8)      # soft nose
    m([(.05, -.34, 0), (.50, -.48, 0), (1.05, -.45, 0), (1.75, -.47, 0), (2.45, -.55, 0), (2.92, -.585, 0)], [.31, .35, .21, .115, .075, .050], .18, [.80, .72, .66, .62, .66, .75])      # throat and lower jaw
    for s in (1, -1):
        m([(.05, -.15, .24 * s), (.45, -.40, .26 * s), (.95, -.48, .13 * s)], [.17, .23, .07], .10)      # the round of the jaw, clear edge
        e = V(.80, .08, .36 * s); n = unit(V(.66, .02, .75 * s)); u = unit(V(.75, -.14, -.66 * s)); u = unit(u - n * (u @ n)); v = np.cross(n, u); v = v * np.sign(v[1]); R = .41
        S.ball(H(e + n * .07), R * K * 1.08, .09 * K, -1)      # the socket: the eye lies deep
        ax = tuple(unit(HEADR(x_)) for x_ in (u, n, v)); EYEC.append((H(e), unit(HEADR(n)), R * K, s, ax))
        q = np.linspace(-1, 1, 17); arch = 1 - np.abs(q) ** 2.2
        for sg, op in ((1, EYE_UP), (-1, EYE_LO)):
            el = np.radians(sg * (op + 9) * arch); az = np.radians(np.where(q < 0, EYE_IN + 4, EYE_OUT + 4) * q); m([e + (R + .026) * (n * np.cos(E) * np.cos(A) + u * np.cos(E) * np.sin(A) + v * np.sin(E)) for E, A in zip(el, az)], [.062 * (1 - .35 * x * x) for x in q], .045, n=36)      # one smooth lid, no fold
        m([(2.45, -.26, .09 * s), (1.75, -.06, .22 * s), (1.22, .28, .42 * s), (.78, .50, .50 * s), (.30, .55, .44 * s), (-.02, .72, .24 * s), (-.20, 1.02, .07 * s)], [.012, .055, .095, .100, .085, .070, .045], .09, n=50)      # ONE line: nose, brow, into the horn
        m([(1.95, -.36, .11 * s), (1.30, -.27, .33 * s), (.72, -.28, .50 * s), (.20, -.10, .53 * s), (-.05, .24, .46 * s), (.02, .52, .36 * s)], [.010, .060, .095, .080, .055, .030], .08, n=44)      # cheekbone, meets the brow behind the eye
        m([(.02, .30, .30 * s), (-.36, .52, .46 * s), (-.82, .68, .58 * s), (-1.38, .76, .60 * s)], [.09, .135, .10, .004], .10, .42); m([(-.14, .46, .46 * s), (-.55, .63, .56 * s), (-1.0, .73, .62 * s)], [.02, .075, .008], .05, .55, -1)      # slim ears laid back
        for k_ in range(3 if s > 0 else 0): pass
        tw = .16 * (s < 0)
        for k_, (l, dy) in enumerate(((2.2, -.14 + tw * .3), (2.5, -.34 + tw * .3), (2.4, -.60), (2.0, -.86))):      # guides of the mane
            q0 = V(-.14 - .02 * k_, .10 - .16 * k_, .34 * s); MANE.append(np.array([H(a) for a in (q0, q0 + V(-.28 * l, .06 + .30 * dy, .17 * s), q0 + V(-.66 * l, .02 + .85 * dy, .24 * s), q0 + V(-l, -.16 + 1.6 * dy, .10 * s))]))
    def skin(p, d, k):      # a point of the skin seen from outside
        Q_, B_ = S.arrays(); p, d = H(p), unit(HEADR(V(*d))); p = p - d * 1.2
        for _ in range(90):
            w = mp(Q_, B_, NOF, *p)[0]
            if w < .003: break
            p = p + d * w * .8
        return p + d * k
    for s in (1, -1):
        S.mus([skin((2.88, -.45, .0), (-.2, -.1, -s), .0), skin((2.96, -.475, .0), (-.4, 0, -s), .012), skin((2.99, -.52, .0), (-.4, 0, -s), .0)], [.006, .034, .007], .03, 1., -1, 14)      # fine nostril
        S.mus([skin((3.08, -.55, 0), (-1, 0, -.02 * s), .0), skin((2.75, -.545, 0), (0, 0, -s), .0), skin((2.2, -.515, 0), (0, 0, -s), .0), skin((1.75, -.485, 0), (0, 0, -s), -.01)], [.014, .016, .013, .003], .03, 1., -1, 30)      # calm closed mouth
    m([(.35, .25, 0), (-.25, .12, 0), (-.75, -.30, 0)], [.30, .37, .34], .25, .85)
    CR = [(1.42, .30, 0), (1.05, .50, 0), (.62, .72, 0), (.16, 1.02, .01), (-.22, 1.46, .02), (-.38, 1.96, .02), (-.27, 2.42, .01), (.10, 2.82, -.02), (.62, 3.04, -.04)]; RR = [.008, .065, .125, .18, .19, .16, .118, .068, .005]
    m([(1.3, .24, 0), (.95, .40, 0), (.50, .55, 0), (.0, .60, 0)], [.04, .10, .17, .20], .18, .65)
    HO.group(0, 0); HO.mus([H(p) for p in CR], [r * K for r in RR], .05 * K, .46, 1, 60)
    return H((-.05, .50, 0))
def young(S, *a):
    G(S, BODY); m = lambda P, R, k=.3, f=1.: S.mus(P, R, k, f, 1, 60)
    m([(1.72, 8.45, 0), (.60, 8.42, 0), (-.85, 8.62, 0), (-2.1, 8.76, 0), (-3.2, 8.45, 0), (-4.3, 7.8, 0)], [1.66, 1.86, 1.58, 1.42, 1.26, 1.0], .3, [.74, .77, .82, .88, .90, .95])      # deep chest, level back, strong croup
    m([(2.55, 10.2, 0), (2.85, 9.2, 0), (2.72, 8.1, 0), (2.10, 7.15, 0), (1.1, 6.75, 0)], [.74, .92, .88, .66, .40], .60, .92)      # full breast, no edge under it
    m([(1.05, 9.75, 0), (1.95, 10.75, 0), (2.70, 11.6, 0), (3.15, 12.25, 0), (3.45, 12.7, 0)], [1.45, 1.24, 1.02, .84, .70], .45, [.64, .66, .72, .84, .95])      # a stag's neck
    for s in (1, -1):
        m([(2.95, 9.2, .34 * s), (2.85, 8.5, .70 * s), (2.45, 7.7, .98 * s)], [.46, .60, .44], .30); m([(2.85, 9.9, .28 * s), (2.85, 10.7, .50 * s), (3.0, 11.5, .50 * s), (3.35, 12.25, .44 * s)], [.24, .28, .25, .14], .20); m([(1.0, 10.2, .50 * s), (1.80, 11.0, .54 * s), (2.6, 11.85, .44 * s)], [.32, .34, .20], .40)      # breast, neck
        m([(.6, 9.80, .40 * s), (-.9, 9.70, .42 * s), (-2.3, 9.75, .44 * s), (-3.5, 9.15, .38 * s)], [.24, .34, .36, .20], .30); m([(-.2, 7.35, .66 * s), (-1.2, 7.45, .70 * s), (-1.95, 7.1, .86 * s)], [.22, .30, .26], .36)      # back, flank
    for s in (1, -1):      # real shoulder, rib and thigh under the hide
        m([(1.15, 10.15, .55 * s), (1.85, 9.15, 1.00 * s), (2.35, 8.15, 1.05 * s)], [.20, .58, .34], .16, .72); m([(1.5, 8.6, 1.02 * s), (.9, 7.8, 1.10 * s)], [.34, .24], .14, .7); m([(2.55, 9.55, .60 * s), (2.95, 8.75, .80 * s), (2.55, 7.85, 1.02 * s)], [.14, .28, .18], .12, .8)
        m([(.75, 8.6, .80 * s), (.1, 7.95, 1.00 * s), (-.8, 8.15, .85 * s)], [.45, .72, .40], .30, .8)
        for j in range(3): m([(.55 - .52 * j, 9.3, .98 * s), (.30 - .55 * j, 8.4, 1.22 * s), (.45 - .55 * j, 7.5, .96 * s)], [.06, .10, .05], .20, .7)
        m([(-2.35, 9.55, .70 * s), (-3.05, 8.75, 1.10 * s), (-2.45, 7.55, 1.12 * s), (-1.85, 6.75, 1.12 * s)], [.36, .80, .56, .24], .18, .68); m([(-3.5, 9.0, .55 * s), (-3.8, 8.0, .90 * s), (-3.3, 6.7, 1.0 * s)], [.25, .45, .2], .16, .75)
        S.mus([(-.9, 9.1, 1.62 * s), (-1.75, 8.0, 1.55 * s), (-1.5, 6.9, 1.6 * s)], [.10, .38, .12], .40, 1., -1, 14)
        m([(3.25, 12.15, .42 * s), (2.85, 11.0, .62 * s), (2.75, 9.8, .66 * s)], [.08, .17, .22], .16, .8)
    TT = [t for s in (1, -1) for J, f in ((FORE, 1), (HIND, 0)) for t in limb(S, s, J[s], f)]
    root = head(S); NP = [root, V(2.62, 12.95, 0), V(2.02, 12.25, 0), V(1.30, 11.4, 0), V(.45, 10.62, 0), V(-.8, 10.22, 0), V(-2.2, 10.20, 0), V(-3.4, 9.72, 0), V(-4.7, 8.55, 0), V(-6.2, 7.0, 0)]; G(S, BODY); m(NP, [.22, .24, .22, .19, .14, .10, .10, .11, .10, .02], .35, .60); NAPE[:] = NP[1:7]      # the one line: crest, nape, back, wave
    if a: a[0](S)
    for P, R in TT: NA.group(0, 0); NA.mus(P, R, .04, .92, 1, 12)
def tube_(S, n): i = np.unique(np.linspace(0, n, max(12, n // 9)).astype(int)); S.mus(WC[i], Wr[i], .5, Wf[i], 1, max(30, n // 3))
def carve(S):
    """the wave and its hollow"""
    tube_(S, 399); i = np.arange(96, 393, 8); ra = Wr[i] * (.62 + .25 * (i / 399.)) * sm(92, 178, i.astype(float)) + .02; S.mus(WC[i] - Wn[i] * Wr[i][:, None] * 1.05, ra, .35, Wf[i] * 1.25, -1, 90)
def scene():
    HO.q.clear(); HO.g.clear(); NA.q.clear(); NA.g.clear(); S = Shape(); young(S, carve); return S, HO, NA
HO, NA = Shape(), Shape()
# ---------------------------------------------------------------- from field to surface
@njit(parallel=True, cache=True)
def evaluate(Q, B, F, P):
    o = np.empty(len(P), np.float32)
    for i in prange(len(P)): o[i] = mp(Q, B, F, P[i, 0], P[i, 1], P[i, 2])[0]
    return o
@njit(parallel=True, cache=True)
def probe(Q, B, F, P, N, L, L2):
    """per point of the skin: how much body the low sun crosses to reach it, how thick the body is under it, how open it is, the two shadows"""
    o = np.zeros((len(P), 5))
    for q in prange(len(P)):
        x, y, z = P[q, 0], P[q, 1], P[q, 2]; nx, ny, nz = N[q, 0], N[q, 1], N[q, 2]
        for w in range(2):
            dx, dy, dz = (L[0], L[1], L[2]) if w == 0 else (-nx, -ny, -nz); T = 0.; r = .02
            for s in range(70):
                d = mp(Q, B, F, x - nx * .03 + dx * r, y - ny * .03 + dy * r, z - nz * .03 + dz * r)[0]
                if d > 0: break
                st = max(-d * .9, .05); T += st; r += st
                if T > 9: break
            o[q, w] = T
        ao = 0.
        for s in range(1, 6): r = .12 * s; ao += max(0., r - mp(Q, B, F, x + nx * r, y + ny * r, z + nz * r)[0]) / r / 5
        o[q, 2] = 1 - ao
        for w in range(2):
            ax, ay, az = (L[0], L[1], L[2]) if w == 0 else (L2[0], L2[1], L2[2]); sh = 1.
            if nx * ax + ny * ay + nz * az > -.05:
                r = .08
                for s in range(60):
                    d = mp(Q, B, F, x + nx * .08 + ax * r, y + ny * .08 + ay * r, z + nz * .08 + az * r)[0]
                    if d < .6: sh = min(sh, (14 if w == 0 else 5) * max(d, 0.) / r)
                    r += max(d * .6, .05)
                    if sh < .02 or r > 16: break
            o[q, 3 + w] = sh
    return o
def surface(S, lo, hi, s, F=None, coarse=4):
    """marching cubes on a fine grid, filled only near the skin"""
    from skimage.measure import marching_cubes
    Q, B = S.arrays(); F = NOF if F is None else F; lo = V(*lo); hi = V(*hi); c = s * coarse; n = np.ceil((hi - lo) / c).astype(int) + 1
    ax = [lo[i] + c * np.arange(n[i]) for i in range(3)]; G_ = evaluate(Q, B, F, np.stack(np.meshgrid(*ax, indexing='ij'), -1).reshape(-1, 3)).reshape(n)
    m = (n - 1) * coarse + 1; I = np.stack(np.meshgrid(*[np.arange(m[i], dtype=np.float32) / coarse for i in range(3)], indexing='ij'))
    D = map_coordinates(G_, I, order=1); del I; idx = np.argwhere(np.abs(D) < max(c * 1.5, .22)); D[tuple(idx.T)] = evaluate(Q, B, F, lo + idx * s)
    v, f, _, _ = marching_cubes(D, 0., spacing=(s, s, s)); v = v + lo; e = min(s * .5, .02)
    g = np.stack([evaluate(Q, B, F, v + np.eye(3)[i] * e) - evaluate(Q, B, F, v - np.eye(3)[i] * e) for i in range(3)], 1); nrm = unit(g.astype(float))
    c_ = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
    if (c_ * nrm[f[:, 0]]).sum() < 0: f = f[:, ::-1]
    return v, f.copy(), nrm
def keepfaces(v, f, n, m): f = f[m]; u = np.unique(f); r = np.full(len(v), -1); r[u] = np.arange(len(u)); return v[u], r[f], n[u]
# ---------------------------------------------------------------- loose meshes
PARTS = []
def part(kind, v, f, col, glow=(0, 0, 0), **a):
    n = len(v); d = dict(kind=kind, v=np.asarray(v, np.float32), f=np.asarray(f, np.int32), col=np.broadcast_to(col, (n, 3)).astype(np.float32), glow=np.broadcast_to(glow, (n, 3)).astype(np.float32))
    for k, q in a.items(): d[k] = np.asarray(q, np.float32)
    PARTS.append(d)
class Bag:
    """many small pieces that share one material"""
    def __init__(s): s.v, s.f, s.c, s.g, s.n = [], [], [], [], 0
    def add(s, v, f, col, glow=(0, 0, 0)):
        m = len(v); s.v.append(v); s.f.append(np.asarray(f) + s.n); s.c.append(np.broadcast_to(col, (m, 3))); s.g.append(np.broadcast_to(glow, (m, 3))); s.n += m
    def out(s, kind): part(kind, np.vstack(s.v), np.vstack(s.f), np.vstack(s.c), np.vstack(s.g))
def tube(P, R, sides=4, flat=1.):
    """a swept tube along the points P with a radius at each"""
    P = np.asarray(P, float); n = len(P); T = unit(np.gradient(P, axis=0)); up = V(0, 0, 1) if abs(T[0, 2]) < .9 else V(1, 0, 0); A = unit(np.cross(T, up)); Bn = np.cross(T, A); a = np.arange(sides) / sides * 2 * PI
    v = (P[:, None] + (A[:, None] * np.cos(a)[None, :, None] + Bn[:, None] * np.sin(a)[None, :, None] * flat) * np.asarray(R, float)[:, None, None]).reshape(-1, 3)
    i = (np.arange(n - 1)[:, None] * sides + np.arange(sides)[None]).ravel(); j = (np.arange(n - 1)[:, None] * sides + (np.arange(sides)[None] + 1) % sides).ravel(); f = np.r_[np.c_[i, j, j + sides], np.c_[i, j + sides, i + sides]]; return v, f
def spline(P, n):
    P = np.array(P, float); u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; return CubicSpline(u, P, bc_type='natural')(np.linspace(0, u[-1], n))
def ico(sub=2):
    t = (1 + 5 ** .5) / 2; v = [unit(V(*p)) for p in [(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t), (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)]]
    f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    for _ in range(sub):
        c = {}; g = []
        def mid(a, b):
            k = (min(a, b), max(a, b))
            if k not in c: c[k] = len(v); v.append(unit(v[a] + v[b]))
            return c[k]
        for a, b, d in f: x, y, z = mid(a, b), mid(b, d), mid(d, a); g += [(a, x, z), (b, y, x), (d, z, y), (x, y, z)]
        f = g
    return np.array(v), np.array(f)
ICO = ico(2)
def drop(bag, p, r, col, glow=(0, 0, 0), tall=1.15): v = ICO[0] * r; v = v * V(1, tall, 1); v[:, 1] += np.where(v[:, 1] > 0, v[:, 1] ** 2 / r * .2, 0); bag.add(v + p, ICO[1], col, glow)
# ---------------------------------------------------------------- light, colour, flow
def rot_(yaw, pitch=0.): y, p = np.radians(yaw), np.radians(pitch); f = -V(np.sin(y) * np.cos(p), -np.sin(p), np.cos(y) * np.cos(p)); r = V(np.cos(y), 0, -np.sin(y)); return np.stack([r, np.cross(r, f), -f])
YAW = 38.; L1 = unit(unit(V(-.44, .36, -.82)) @ rot_(YAW)); L2 = unit(unit(V(.40, .50, .77)) @ rot_(YAW))      # the low sun behind the wave, the key
NIGHT, SEA, PALE = V(.006, .020, .062), V(.010, .125, .120), V(.42, .72, .66)
class Flow:
    """a line the hide runs along: for a point near it, where it lies along the line and around it"""
    def __init__(s, P, R):
        P = np.array(P, float); u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t = np.linspace(0, u[-1], 700); s.C = CubicSpline(u, P, bc_type='natural')(t); s.R = np.interp(t, u, R); s.L = t; s.T = unit(np.gradient(s.C, axis=0)); s.A = unit(np.cross(V(0, 0, 1), s.T)); s.B = np.cross(s.T, s.A); s.tree = cKDTree(s.C)
    def at(s, P):
        _, i = s.tree.query(P, workers=-1); D = P - s.C[i]; a = np.arctan2((D * s.B[i]).sum(1), (D * s.A[i]).sum(1)); return s.L[i] + (D * s.T[i]).sum(1), a, np.linalg.norm(D, axis=1) - s.R[i], i
def flows():
    H = HEADP
    spine = [H((2.9, -.45, 0)), H((1.6, -.08, 0)), H((.3, .0, 0)), V(2.75, 11.6, 0), V(1.7, 10.2, 0), V(.7, 8.9, 0), V(-.9, 8.55, 0), V(-2.6, 8.65, 0)] + [V(*p) for p in WAVE[1:]]
    SP = Flow(spine, [.2, .4, .55, 1.0, 1.4, 1.7, 1.55, 1.2] + list(WR[1:])); legs = []
    for J, fore in ((FORE, 1), (HIND, 0)):
        for s in (1, -1):
            a, b, c, d = [V(p[0], p[1], p[2] * s) for p in J[s]]; top = V(.9, 10.1, .5 * s) if fore else V(-3.3, 9.9, .4 * s)
            legs.append(Flow([top, a, b, c, d, d + V(.6, -.9, 0)], [.9, .75, .55, .33, .28, .2]))
    return SP, legs
@njit(parallel=True, cache=True)
def _noise(P, f):
    o = np.zeros(len(P))
    def h(i, j, k): v = math.sin(i * 127.1 + j * 311.7 + k * 74.7) * 43758.5453; return v - math.floor(v)
    for q in prange(len(P)):
        x, y, z = P[q, 0] * f, P[q, 1] * f, P[q, 2] * f; i, j, k = math.floor(x), math.floor(y), math.floor(z); u, v, w = x - i, y - j, z - k; u, v, w = u * u * (3 - 2 * u), v * v * (3 - 2 * v), w * w * (3 - 2 * w); r = 0.
        for a in range(2):
            for b in range(2):
                for c in range(2): r += h(i + a, j + b, k + c) * (u if a else 1 - u) * (v if b else 1 - v) * (w if c else 1 - w)
        o[q] = r
    return o
def noise(P, f): return _noise(np.ascontiguousarray(P, np.float64), f)
@njit(parallel=True, cache=True)
def folds(F, P):
    o = np.zeros(len(P))
    for q in prange(len(P)): o[q] = fold(F, P[q, 0], P[q, 1], P[q, 2])
    return o
def paint_skin(v, n, pr, SP, legs):
    """hide of the young body: night blue in the core, sea green where thin, light belly; the water lines begin at the wave and thin out. The wave keeps the paint of sheet 5."""
    s0, a0, d0, _ = SP.at(v); best = np.full(len(v), 9e9); s1 = np.zeros(len(v)); a1 = np.zeros(len(v))
    for L in legs:
        s, a, d, _ = L.at(v); m = d < best; best[m] = d[m]; s1[m] = s[m]; a1[m] = a[m]
    start = SP.L[SP.tree.query(V(-2.6, 8.65, 0))[1]]; tailw = sm(1.6, 4.6, -v[:, 0]); wave = np.maximum(sm(2.8, 5.0, -v[:, 0]), sm(15.6, 16.6, v[:, 1])); w = sm(-.25, .35, d0 - best) * (1 - sm(3.0, 4.0, -v[:, 0])) * sm(15., 14., v[:, 1])
    Tn = pr[:, 1]; thin = np.exp(-Tn / .40); nz = noise(v, .55); nz2 = noise(v, 1.7)
    col = mix(NIGHT, SEA, np.clip(.75 * thin + .35 * (nz - .45) + .55 * tailw, 0, 1)) * (.85 + .30 * nz2)[:, None]
    belly = sm(.1, .9, -n[:, 1]) * sm(5.6, 7.0, v[:, 1]) + sm(.3, .95, n[:, 0]) * sm(2.0, 3.0, v[:, 0]) * sm(11.5, 9.5, v[:, 1]) * sm(6.0, 7.5, v[:, 1])
    col = mix(col, V(.085, .24, .25), np.clip(belly, 0, 1) * .75)
    face = np.exp(-((v - HEADP((1.2, .0, 0))) ** 2).sum(1) / 3.5); col = mix(col, V(.022, .095, .120) * (.8 + .4 * nz2)[:, None], .5 * face)
    lines = np.clip(1.15 - (start - s0) / 10., .12, 1.)      # strong at the root of the wave, fading towards the neck
    lines = np.where(w > .5, lines * sm(2.0, 8.5, v[:, 1]) * .7, lines) * (1 - .65 * face)
    glow = V(.003, .055, .045) * (thin ** 2 * 1.3 + .9 * tailw * (1 - wave))[:, None]      # light through every thin edge
    F0 = np.stack([np.cos(a0) * 13., np.sin(a0) * 13., s0 * .38], 1); F1 = np.stack([np.cos(a1) * 6., np.sin(a1) * 6., s1 * .5 + 31.], 1)
    ij = np.array([(v[:, 0] - FX) / FH, (v[:, 1] - FY) / FH]); f4 = np.stack([map_coordinates(FIELD[..., k], ij, order=1, mode='nearest') for k in range(4)], 1)
    return dict(col=col, glow=glow, f0=F0, f1=F1, w=w, lines=lines, wave=wave, face=face, f4=f4, ph=folds(FIELD, v), pr=pr)
# ---------------------------------------------------------------- foam, mane, hide strands, pines, eyes
def fingers():
    """the lip of the wave breaks into curling fingers of water, each of its own length, each ending in a round drop"""
    r = np.random.default_rng(21); bag = Bag(); db = Bag(); n = 30
    for i in range(n):
        u = .80 + .198 * (i + r.uniform(.1, .9)) / n; c, t, nn, rad, fl = at(u); z = math.sin(i * 2.4 + .7) * r.uniform(.35, 1.) * (.9 if i % 3 else .5)
        p = c + V(0, 0, z * rad * fl * .92) - nn * rad * (.30 + .5 * (1 - abs(z))) * r.uniform(.4, 1.)
        L = (r.uniform(.8, 2.0) if i % 3 else r.uniform(2.2, 3.8)) * (1.0 - .25 * abs(z))
        d0 = unit(V(t[0] + r.uniform(-.1, .25), t[1], z * .18)); a0 = math.atan2(d0[1], d0[0]); curl = r.uniform(.8, 2.4) * (-1 if r.uniform() < .86 else .5); q = p.copy(); P = [p - d0 * .55, p]; m = 22
        for k in range(m): k_ = (k + 1) / m; a = a0 + curl * k_ ** 1.8; q = q + V(math.cos(a), math.sin(a), d0[2] * (1 - k_)) * L / m; P.append(q.copy())
        P = np.array(P); R = np.interp(np.linspace(0, 1, len(P)), [0, .25, .7, 1], [.06, .17 + .03 * L, .070, .028]) * r.uniform(.8, 1.15)
        v, f = tube(P, R, 10, .72); tt = np.repeat(np.linspace(0, 1, len(P)), 10); bag.add(v, f, mix(V(.02, .24, .22), V(.62, .86, .82), sm(.25, .95, tt)), mix(V(.03, .28, .25), V(.30, .55, .50), tt))
        if i % 2 == 0:      # a little side finger
            j = int(m * .45); q = P[j].copy(); Ps = [q.copy()]; a = a0 + curl * .2 + .9 * np.sign(curl)
            for k in range(10): a += curl * .12; q = q + V(math.cos(a), math.sin(a), 0) * L * .034; Ps.append(q.copy())
            v, f = tube(Ps, np.linspace(.085, .015, len(Ps)), 8, .7); bag.add(v, f, V(.30, .62, .58), V(.12, .36, .33)); drop(db, Ps[-1] + unit(Ps[-1] - Ps[-2]) * .13, .055, V(.5, .8, .76), V(.14, .34, .31))
        e = unit(P[-1] - P[-2]); drop(db, P[-1] + e * .10, r.uniform(.07, .14), V(.55, .82, .78), V(.16, .38, .35))
        if r.uniform() < .6: drop(db, P[-1] + e * r.uniform(.35, .8) + V(0, -.15, 0), r.uniform(.04, .08), V(.55, .82, .78), V(.18, .40, .36))
    for i in range(26):      # loose drops that hang and do not fall
        x, z, y = r.uniform(7.5, 10.0), r.uniform(-2.0, 2.0), r.uniform(8.4, 13.2)
        if x < 8.0 and y < 11.6: continue
        drop(db, V(x, y, z), r.uniform(.05, .17) * (1 if y > 10 else .8), V(.55, .82, .78), V(.14, .36, .33), 1.2)
    for i in range(17):      # drops that stand still above the crest
        u = .47 + .50 * (i + r.uniform(.2, .8)) / 17; c, t, nn, rad, fl = at(u); a = r.uniform(-.7, .7); d = unit(nn * np.cos(a) + V(0, 0, 1) * np.sin(a)); p = c + nn * rad * np.cos(a) + V(0, 0, 1) * rad * fl * np.sin(a)
        drop(db, p + d * r.uniform(.3, 1.1), r.uniform(.07, .15), V(.55, .82, .78), V(.12, .32, .30))
    bag.out('finger'); db.out('drop')
    fine = Bag()      # fine spray off lip and crest
    for i in range(2200):
        u = 1 - r.uniform() ** 1.6 * .5; c, t, nn, rad, fl = at(u); a = r.uniform(-1.9, 1.9); o = nn * np.cos(a) + V(0, 0, 1) * np.sin(a)
        p = c + nn * rad * np.cos(a) + V(0, 0, 1) * rad * fl * np.sin(a) + o * r.exponential(.16) - t * r.exponential(.15) + V(0, -r.exponential(.6) * (u > .86), 0); s_ = r.uniform(.007, .022); fine.add(np.array([(1, 0, 0), (-.5, .87, 0), (-.5, -.87, 0), (0, 0, 1.)]) * s_ + p, [(0, 1, 2), (0, 3, 1), (1, 3, 2), (2, 3, 0)], V(.6, .85, .82), V(.3, .55, .52) * r.uniform(.2, 1.) ** 2)
    fine.out('spray')
def mane_guides(C):
    r = np.random.default_rng(11); G_ = []
    for i in range(20):
        u = i / 19.; s = 1 if i % 2 else -1; c = C[int(u * 52)] + V(0, -.05, .10 * s); l = (2.2 - 1.2 * u) * r.uniform(.85, 1.15); G_.append(spline([c, c + V(-.30, .16, .22 * s) * l, c + V(-.66, .06, .36 * s) * l, c + V(-1.0, -.20, .40 * s) * l], 26))
    return G_
def mane():
    """many thin locks of spray"""
    r = np.random.default_rng(31); bag = Bag(); db = Bag()
    locks = [(g, 24) for g in MANE] + [(g, 12) for g in mane_guides(spline(NAPE, 60))]
    for g, n in locks:
        g = spline(g, 24)
        for k in range(n):
            u = np.linspace(0, 1, 24); ln = r.uniform(.55, 1.18); j = np.minimum(u * ln, 1) * 23; P = np.stack([np.interp(j, np.arange(24), g[:, a]) for a in range(3)], 1); P += np.where(u * ln > 1, u * ln - 1, 0)[:, None] * (g[-1] - g[-4]) * 3
            off = V(r.normal(0, .10), r.normal(0, .11), r.normal(0, .10)); wav = V(0, 1, 0) * (np.sin(u * r.uniform(5, 9) + r.uniform(0, 6)) * r.uniform(.03, .11))[:, None]; P = P + off * (.45 + 1.6 * u[:, None]) + wav * u[:, None]
            R = r.uniform(.018, .036) * np.interp(u, [0, .2, .7, 1], [.7, 1., .55, .08]); v, f = tube(P, R, 4, .6); tt = np.repeat(u, 4); b = r.uniform(.5, 1.2)
            bag.add(v, f, mix(V(.012, .12, .12), V(.55, .82, .80), sm(.15, .95, tt)) * b, mix(V(.002, .030, .030), V(.14, .34, .33), sm(.2, 1., tt)) * b)
            if r.uniform() < .2: drop(db, P[-1] + unit(P[-1] - P[-2]) * .07, r.uniform(.022, .045), V(.6, .85, .82), V(.25, .5, .46))
    bag.out('mane'); db.out('drop')
    return sum(n for _, n in locks)
def hide_strands(v, n, c, Q, B, SP, legs, count):
    """long fine threads that lie on the hide and lift a little at back and tail: they run from the wave towards the neck"""
    r = np.random.default_rng(41); near_head = np.linalg.norm(v - HEADP((1.2, -.1, 0)), axis=1) < 2.8
    p = np.where(near_head | (v[:, 1] < 6.0) | (c > .5), 0., .10 + 1.0 * sm(.5, 1., np.abs(n[:, 1])) + 1.6 * sm(1.0, 5.0, -v[:, 0])); p = p / p.sum(); start = r.choice(len(v), count, p=p)
    P = v[start].astype(float); N = 30; path = np.zeros((count, N, 3)); step = np.where(c[start] > .05, .16, .10) * r.uniform(.6, 1.35, count)
    for k in range(N):
        path[:, k] = P; T = SP.T[SP.tree.query(P)[1]]
        g = unit(np.stack([evaluate(Q, B, FIELD, P + np.eye(3)[i] * .03) - evaluate(Q, B, FIELD, P - np.eye(3)[i] * .03) for i in range(3)], 1).astype(float))
        T = unit(T - g * (T * g).sum(1)[:, None]); P = P - T * step[:, None] * np.where(c[start] > .2, -1, 1)[:, None]      # out of the wave into the neck
        for _ in range(2): P = P - g * (evaluate(Q, B, FIELD, P) - .022)[:, None]
    bag = Bag(); u = np.linspace(0, 1, N)
    for i in range(count):
        g = n[start[i]]; lift = r.uniform(0, 1) ** 4 * .35; Pt = path[i] + g * (lift * u ** 2)[:, None]
        if np.linalg.norm(np.diff(Pt, axis=0), axis=1).max() > .6: continue
        q, f = tube(Pt, r.uniform(.006, .014) * np.sin(PI * (u * .94 + .03)), 3); b = r.uniform(.3, 1.) ** 2
        bag.add(q, f, mix(SEA, PALE, b * .8), V(.002, .035, .032) + V(.045, .15, .13) * b)
    bag.out('strand')
def pines(Q, B):
    """old wind-bent pines that lean with the wind of the wave: fine needle clouds, roots that grip the crest"""
    bark, need = Bag(), Bag()
    d_ = lambda p: mp(Q, B, FIELD, p[0], p[1], p[2])[0]
    def onskin(p, lift=0.):
        for _ in range(8):
            g = unit(V(*[d_(p + e * .03) - d_(p - e * .03) for e in np.eye(3)])); p = p - g * (d_(p) - lift)
        return p
    for seed, (u, a, h) in enumerate(((.580, .20, 1.40), (.665, -.10, 1.70), (.755, .14, 1.22))):
        r = np.random.default_rng(seed + 3); c, t, nn, rad, fl = at(u); base = onskin(c + nn * rad * math.cos(a) + V(0, 0, 1) * rad * fl * math.sin(a))
        T = [base + V(*p) * h for p in ((0, -.2, 0), (.02, .22, .02), (.24, .52, -.06), (.62, .70, .03), (.92, .94, 0), (1.42, .98, .05))]
        P = spline(T, 30); P += r.normal(0, .016, P.shape) * h; q, f = tube(P, np.interp(np.linspace(0, 1, 30), [0, .15, .5, 1], [.20, .11, .068, .016]) * h, 9); bark.add(q, f, V(.045, .034, .028))
        for k in range(9):      # roots over the back of the wave
            b = k / 9 * 2 * PI + r.uniform(-.3, .3); pts = [base + V(0, .18, 0) * h]; p = base.copy(); d = V(math.cos(b), 0, math.sin(b)); L = r.uniform(.9, 2.1) * h
            for j in range(1, 14): d = unit(d + r.normal(0, .25, 3) * V(1, 0, 1)); p = onskin(p + d * L / 13, .015); pts.append(p.copy())
            q, f = tube(pts, np.linspace(.085, .008, len(pts)) * h, 6); bark.add(q, f, V(.055, .044, .034))
        for s_, z, l, up in ((.45, .5, 1.0, .0), (.58, -.55, 1.15, .05), (.72, .35, 1.0, .05), (.82, -.25, .9, .10), (1., .05, .8, .04), (.92, .15, .5, .20)):
            c0 = P[int(s_ * 29)]; e = c0 + V(.42, .06 + up, z) * h * l; br = spline([c0, (c0 + e) / 2 + V(0, .08, 0) * h, e], 12); q, f = tube(br, np.linspace(.042, .012, 12) * h, 5); bark.add(q, f, V(.040, .032, .027))
            for tw in range(20):      # tufts of needles on the flat cloud
                o = V(r.normal(.14, .24), r.normal(.04, .05), r.normal(0, .19)) * h * l; tc = e + o; q, f = tube([e + o * .2, tc], [.012 * h, .006 * h], 3); bark.add(q, f, V(.036, .03, .026))
                m = 46; dirs = unit(np.c_[r.normal(.55, 1., m), np.abs(r.normal(.3, .55, m)), r.normal(0, 1., m)]); ln = r.uniform(.11, .20, m) * h; side = unit(np.cross(dirs, V(.3, 1, .2)))
                vv = np.stack([tc + side * .007 * h, tc - side * .007 * h, tc + dirs * ln[:, None]], 1).reshape(-1, 3); br_ = r.uniform(.5, 1.4); need.add(vv, np.arange(m * 3).reshape(m, 3), V(.012, .062, .038) * br_, np.tile([V(0, .004, .002), V(0, .004, .002), V(.008, .048, .028) * br_], (m, 1)))
    bark.out('bark'); need.out('needle')
def eyes():
    """one young and bright, one ancient; each with one deep pupil and a thin smooth lid ring"""
    ring = Bag(); cam = unit(V(math.sin(math.radians(YAW)), .05, math.cos(math.radians(YAW))))
    for e, n, R, s, (u, w_, vv) in EYEC:
        old = s > 0; m, k = 180, 90; rad = np.linspace(0, 1.45, k); th = np.linspace(0, 2 * PI, m + 1)[:-1]; e1 = unit(np.cross(V(0, 1, 0), n)); e2 = np.cross(n, e1)
        ball = e + R * (n * np.cos(rad)[:, None, None] + (e1 * np.cos(th)[:, None] + e2 * np.sin(th)[:, None])[None] * np.sin(rad)[:, None, None]); ball = ball.reshape(-1, 3)
        i = (np.arange(k - 1)[:, None] * m + np.arange(m)[None]).ravel(); j = (np.arange(k - 1)[:, None] * m + (np.arange(m)[None] + 1) % m).ravel(); f = np.r_[np.c_[i, j + m, j], np.c_[i, i + m, j + m]]
        rr = np.repeat(rad, m); tt = np.tile(th, k); fib = noise(np.c_[np.cos(tt) * 11, np.sin(tt) * 11, rr * 2.5], 1.) - .5; x = np.clip((rr - .20) / (.68 - .20), 0, 1); q = (ball - e) / R
        low = np.clip(.5 - q[:, 1] * 1.3, 0, 1); pupil = .20 if old else .25
        if old:      # deep dark amber with rings of years and a thin gold ring round the pupil
            col = mix(V(.55, .17, .010), V(.055, .012, .002), x ** .8) * (1 + 1.6 * fib)[:, None] * (.72 + .28 * np.cos(rr * 46))[:, None]; col = mix(col, V(.95, .55, .08), sm(.035, .0, np.abs(rr - .235))); g = col * (.05 + .35 * low)[:, None]; white = V(.022, .012, .006)
        else:      # clear bright gold, open and awake
            col = mix(V(1.0, .72, .10), V(.55, .24, .012), x) * (1 + .7 * fib)[:, None]; g = col * (.22 + .55 * low)[:, None]; white = V(.16, .30, .26)
        iris = sm(pupil - .012, pupil + .02, rr); lim = sm(.66, .74, rr); col = mix(V(.002, .002, .003), col, iris); col = mix(col, white, lim); glow = g * (iris * (1 - lim))[:, None]
        glow = glow + (sm(.9905, .9945, q @ unit(n + V(0, .38, 0) + cam * .45)) * (1.2 if old else 2.6))[:, None]
        if not old: glow = glow + (sm(.9965, .998, q @ unit(n - V(0, .34, 0) + cam * .15)) * 1.2)[:, None]
        part('eye', ball, f, col, glow)
        qs = np.linspace(-1, 1, 60); arch = 1 - np.abs(qs) ** 2.2
        for sg, op in ((1, EYE_UP), (-1, EYE_LO)):
            el = np.radians(sg * op * arch); az = np.radians(np.where(qs < 0, EYE_IN, EYE_OUT) * qs); P = e + (R + .014) * np.stack([n * np.cos(E) * np.cos(A) + u * np.cos(E) * np.sin(A) + vv * np.sin(E) for E, A in zip(el, az)])
            q_, f_ = tube(P, np.interp(qs, [-1, -.5, .5, 1], [.012, .026, .026, .012]), 8); ring.add(q_, f_, V(.004, .012, .020))
    ring.out('lid')
def splashes():
    r = np.random.default_rng(61); bag = Bag()
    for x, z in STAND:
        for k in range(34):
            a = r.uniform(0, 2 * PI); R0 = r.uniform(.42, .72); h = r.uniform(.12, .55); R1 = R0 + r.uniform(.15, .65); P = spline([V(x + R0 * math.cos(a), 0, z + R0 * math.sin(a)), V(x + (R0 + R1) / 2 * math.cos(a), h * .8, z + (R0 + R1) / 2 * math.sin(a)), V(x + R1 * math.cos(a), h, z + R1 * math.sin(a))], 9)
            q, f = tube(P, np.linspace(.050, .004, 9), 5); bag.add(q, f, V(.14, .34, .36), V(.02, .10, .10)); drop(bag, P[-1] + unit(P[-1] - P[-2]) * .08, r.uniform(.022, .045), V(.3, .55, .55), V(.05, .14, .14))
    bag.out('splash')
def person():
    p = V(7.6, 0, -3.2); bag = Bag()
    def m(P, R): q, f = tube(spline([p + V(*a) for a in P], 14), np.interp(np.linspace(0, 1, 14), np.linspace(0, 1, len(R)), R), 10); bag.add(q, f, V(.17, .18, .19))
    for s in (1, -1): m([(0, .0, .13 * s), (0, .5, .13 * s), (0, .98, .10 * s)], [.06, .075, .11]); m([(0, 1.55, .22 * s), (.0, 1.2, .30 * s), (.03, .85, .28 * s)], [.07, .055, .035])
    m([(0, .92, 0), (0, 1.25, 0), (0, 1.56, 0), (0, 1.66, 0)], [.17, .18, .19, .05]); drop(bag, p + V(0, 1.82, 0), .14, V(.17, .18, .19)); bag.out('figure')
def build(out):
    t0 = time.time(); say = lambda *a: print(*a, int(time.time() - t0), 's', flush=True)
    SK, HO_, NA_ = scene(); say('shapes')
    Q, B = SK.arrays(); HB = (V(2.3, 11.0, -2.6), V(9.4, 16.4, 2.6)); inbox = lambda v: (((v > HB[0] + .03) & (v < HB[1] - .03)).all(1))
    v, f, n = surface(SK, (-14.8, .2, -5.6), (10.4, 21.8, 5.6), .066, FIELD); v, f, n = keepfaces(v, f, n, ~inbox(v)[f].all(1)); say('body', len(f))
    hv, hf, hn = surface(SK, HB[0], HB[1], .026); hv, hf, hn = keepfaces(hv, hf, hn, inbox(hv)[hf].all(1)); say('head', len(hf))
    AV = np.vstack([v, hv]); AF = np.vstack([f, hf + len(v)]); AN = np.vstack([n, hn]); pr = probe(Q, B, FIELD, AV, AN, L1, L2); say('probe')
    SP, legs = flows(); d = paint_skin(AV, AN, pr, SP, legs); c = d['wave']; PARTS.append(dict(kind='skin', v=AV.astype(np.float32), f=AF.astype(np.int32), n=AN.astype(np.float32), **{k: np.asarray(q, np.float32) for k, q in d.items()})); say('paint')
    for S, kind, col, glow in ((HO_, 'horn', V(.55, .66, .64), V(.02, .06, .055)), (NA_, 'nail', V(.16, .22, .23), V(0, 0, 0))):
        lo = np.min([np.minimum(q[4:7], q[8:11]) for q in S.q], 0) - .4; hi = np.max([np.maximum(q[4:7], q[8:11]) for q in S.q], 0) + .4; a, b, c_ = surface(S, lo, hi, .03); part(kind, a, b, col, glow, n=c_)
    say('horn nails')
    nm = mane(); say('mane strands', nm); hide_strands(AV, AN, c, Q, B, SP, legs, 1500 - nm); say('hide strands', 1500 - nm); fingers(); pines(Q, B); eyes(); splashes(); person(); say('rest')
    D = {}
    for i, p in enumerate(PARTS):
        for k, q in p.items(): D[f'{i:02d}_{k}'] = q
    # for the renderer: the wave of sheet 5
    D['meta'] = np.array([*(EYEC[0][0] * .5 + EYEC[1][0] * .5), YAW]); D['wc'] = WC; D['wr'] = Wr; D['wf'] = Wf
    np.savez(out, **D); say('tris', sum(len(p['f']) for p in PARTS))
if __name__ == '__main__': build(sys.argv[1])
