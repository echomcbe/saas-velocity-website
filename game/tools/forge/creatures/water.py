"""WATER. THE DROWNED MOON. An ancient, calm, curious leviathan rising in loops out of the sea.
Built from lofted surfaces (hard creases, real overlapping scales and plates) instead of soft blobs.
water.py out.glb [tex]"""
import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from forge import *
from kit import unit, lerp, band
out, TEX = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048
rng = np.random.default_rng(7); X = hexc
GLOW = '#12b8d8'  # backdrop light
X_ = V(1, 0, 0); MIR = V(-1, 1, 1)
# ================= spine path (x = 0), head first
PTS = [V(0, y, z) for z, y in ((.62, 2.48), (.30, 2.48), (.02, 2.28), (-.12, 1.92), (-.02, 1.50), (.28, 1.10), (.38, .66), (.14, .33), (-.24, .20), (-.50, .62), (-.82, 1.22), (-1.14, 1.16), (-1.36, .58), (-1.48, .06), (-1.70, -.10), (-1.94, .14), (-2.10, .60), (-2.34, .86), (-2.56, .58), (-2.68, .06), (-2.88, -.10), (-3.04, .24), (-3.04, .66), (-3.00, 1.04), (-3.14, 1.40))]
C = catmull(PTS, 1200); SL = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; LEN = SL[-1]
TG = np.gradient(C, axis=0); TG /= np.linalg.norm(TG, axis=1, keepdims=True)
at_i = lambda k: SL[int(round(k / (len(PTS) - 1 - 1e-9) * 1199))]  # arclength of control point k
S_ = [at_i(k) for k in range(len(PTS))]
RAD = [.19, .215, .21, .235, .27, .33, .39, .40, .345, .31, .295, .275, .25, .235, .22, .205, .19, .18, .165, .14, .135, .122, .108, .088, .060]
def path(s): s = np.clip(s, 0, LEN); p = np.stack([np.interp(s, SL, C[:, i]) for i in range(3)], -1); t = np.stack([np.interp(s, SL, TG[:, i]) for i in range(3)], -1); return p, t / np.linalg.norm(t, axis=-1, keepdims=True)
def radius(s): return np.interp(s, S_, RAD)
def body(s, th, off=0.):
    """Point on the body: s metres from the head, th angle from the top of the back (0) to the belly (pi), off above the skin."""
    s, th = np.broadcast_arrays(np.asarray(s, float), np.asarray(th, float)); p, t = path(s); D = np.cross(X_, t); r = radius(s); a = np.abs(np.angle(np.exp(1j * th)))
    g = lambda x, c, w: np.exp(-((x - c) / w) ** 2)
    k = 1 + .10 * g(a, 0, .22) + .075 * g(a, .95, .30) - .045 * g(a, 1.55, .16) + .05 * g(a, 2.15, .28) - .035 * g(a, 2.62, .14) + .06 * g(a, np.pi, .3)
    k = k + .26 * g(s, S_[6] + .05, .22) * g(a, 1.95, .45) + .025 * np.sin(s * 11) * g(a, 1.0, .5) * (s < S_[6])
    bend = g(s, S_[3], .22) + g(s, S_[5] + .05, .20) + .7 * g(s, S_[8], .25)
    k = k - .075 * bend * g(a, 1.85, .75) * np.cos(s * 44 + th * 2.2 + 2.0 * np.sin(s * 9)) ** 8 - .02 * g(a, 1.7, .9) * np.cos(s * 17 - th * 3.1) ** 6
    rr = r * k + off
    return p + D * (np.cos(th) * rr * 1.10)[..., None] + X_ * (np.sin(th) * rr * .88)[..., None]
def body_n(s, th):
    e = 1e-3; a = body(s + e, th) - body(s - e, th); b = body(s, th + e) - body(s, th - e); n = np.cross(b, a); n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-12
    flip = np.sum(n * (body(s, th) - path(np.asarray(s, float) + 0 * np.asarray(th))[0]), -1) < 0; return np.where(flip[..., None], -n, n)
# ================= bones
BONES, BI = [], {}
def bone(n, q, p): BI[n] = len(BONES); BONES.append((n, q, np.array(p, float)))
bone('root', None, [0, 0, 0]); bone('hips', 'root', path(S_[11])[0]); bone('spine', 'hips', path(S_[9])[0]); bone('chest', 'spine', path(S_[7])[0]); bone('neck', 'chest', path(S_[5])[0]); bone('head', 'neck', path(0.05)[0])
HC = path(0)[0] + V(0, .035, -.02); bone('jaw', 'head', HC + V(0, -.085, .0))
p_ = 'hips'
for i, k in enumerate((12, 14, 17, 20, 23)): bone(f'tail{i}', p_, path(S_[k])[0]); p_ = f'tail{i}'
for c, sg in (('L', -1), ('R', 1)): bone('fa' + c, 'chest', [.32 * sg, .56, .32]); bone('fb' + c, 'fa' + c, [.82 * sg, .71, .28])
NB = len(BONES)
SEG = [('head', 0), ('neck', .10), ('chest', S_[5]), ('spine', S_[8] - .05), ('hips', S_[9] + .05), ('tail0', S_[12]), ('tail1', S_[14]), ('tail2', S_[17]), ('tail3', S_[20]), ('tail4', S_[23])]
def w_s(s, width=.14):
    """Bone weights for points at arclength s."""
    s = np.atleast_1d(np.asarray(s, float)); W = np.zeros((len(s), NB), np.float32); cur = np.ones(len(s))
    for i, (n, a) in enumerate(SEG):
        nxt = smooth(SEG[i + 1][1] - width, SEG[i + 1][1] + width, s) if i + 1 < len(SEG) else 0 * s; W[:, BI[n]] += cur * (1 - nxt); cur = cur * nxt
    return W
w_b = lambda n, m: np.tile(np.eye(NB, dtype=np.float32)[BI[n]], (m, 1))
def w_mirror(W):
    o = W.copy()
    for a, b in (('faL', 'faR'), ('fbL', 'fbR')): o[:, BI[a]], o[:, BI[b]] = W[:, BI[b]], W[:, BI[a]]
    return o
# ================= geometry helpers
ATL = dict(body=[], head=[], cards=[], fins=[])
def grid_faces(nu, nv): i, j = np.meshgrid(np.arange(nu - 1), np.arange(nv - 1), indexing='ij'); a = (i * nv + j).ravel(); return np.r_[np.c_[a, a + nv, a + 1], np.c_[a + 1, a + nv, a + nv + 1]]
def add(atlas, G, W, pid=0, ref=None, ex=None, mirror=False, uvr=None):
    """G: (nu, nv, 3) grid of points. ref: points inside the form, so normals face outward. ex: extra numbers per point."""
    nu, nv = G.shape[:2]; v = G.reshape(-1, 3); f = grid_faces(nu, nv)
    if ref is not None:
        n = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); c = v[f].mean(1); r = np.broadcast_to(ref, G.shape).reshape(-1, 3)[f].mean(1)
        if np.sum(n * (c - r)) < 0: f = f[:, ::-1]
    u, t = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing='ij'); uv = np.c_[u.ravel(), t.ravel()]
    ex = np.zeros((len(v), 2)) if ex is None else np.asarray(ex, float).reshape(-1, 2)
    size = (np.linalg.norm(np.diff(G, axis=0), axis=2).sum(0).max(), np.linalg.norm(np.diff(G, axis=1), axis=2).sum(1).max())
    W = np.asarray(W, np.float32); W = np.tile(W, (len(v), 1)) if W.size == NB else W.reshape(len(v), -1)
    ATL[atlas].append(dict(v=v, f=f, uv=uv, w=W, id=pid, ex=ex, size=size, uvr=uvr))
    if mirror: ATL[atlas].append(dict(v=v * MIR, f=f[:, ::-1], uv=uv, w=w_mirror(W), id=pid, ex=ex, size=size, uvr=uvr, twin=len(ATL[atlas]) - 1))
def tube(pts, rad, n=20, seg=10, flat=1., up=(1, 0, 0), ridge=None):
    """Grid for a tapered tube; flat squashes it across `up`."""
    Cc = catmull(pts, n); T = np.gradient(Cc, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); up = np.array(up, float)
    A = up - T * (T @ up)[:, None]; A /= np.linalg.norm(A, axis=1, keepdims=True) + 1e-9; B = np.cross(T, A); r = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(rad)), rad); a = np.linspace(0, 2 * np.pi, seg + 1)
    return Cc[:, None] + (A[:, None] * (np.cos(a) * flat)[None, :, None] + B[:, None] * np.sin(a)[None, :, None]) * r[:, None, None], Cc[:, None]
def card(tile, G, W, mirror=False, ref=None):
    """A small piece that shares a painted tile: G (nu, nv, 3), u across, v root to tip."""
    add('cards', G, W, tile, ref=ref, mirror=mirror, uvr=((tile % 4) / 4 + .012, (tile // 4) / 4 + .012, .226, .226))
TILE = dict(sc0=0, sc1=1, sc2=2, spine=3, tooth=4, spot=5, dim=6, fil=7, blade=8, horn=9, stem=10, eye=11, barb=12, black=13, moon=14)
def cone(tile, pts, rad, W, mirror=False, n=12, seg=7, flat=1., up=(1, 0, 0)):
    G, ref = tube(pts, rad, n, seg, flat, up); card(TILE[tile], G.transpose(1, 0, 2), W if np.size(W) == NB else np.asarray(W).reshape(n, seg + 1, -1).transpose(1, 0, 2), mirror, ref.transpose(1, 0, 2) if False else np.broadcast_to(ref, G.shape).transpose(1, 0, 2))
# ================= 1. the body
ns, nt = 290, 40; s_ = np.linspace(0, LEN, ns); th_ = np.linspace(0, 2 * np.pi, nt + 1); SS, TT = np.meshgrid(s_, th_, indexing='ij')
add('body', body(SS, TT), w_s(SS.ravel()), 0, ref=path(SS)[0], ex=np.c_[SS.ravel(), np.abs(np.angle(np.exp(1j * TT.ravel())))])
# belly plates: overlapping curved bands, each back edge standing proud
s = .09
while s < LEN - .55:
    L_ = (.055 + .13 * radius(s)) * np.exp(rng.normal() * .22); t = np.linspace(0, 1, 6); q = np.linspace(-1, 1, 19)
    T_, Q_ = np.meshgrid(t, q, indexing='ij'); wid = 1.05 * (1 + rng.normal() * .07); skew = rng.normal() * .35; ph = rng.uniform(0, 6)
    TH = np.pi + Q_ * wid + rng.normal() * .05; S2 = s + T_ * L_ * 1.55 - .55 * L_ * Q_ ** 2 + skew * L_ * Q_ + .10 * L_ * np.sin(Q_ * 4 + ph) * T_
    off = radius(S2) * (-.012 + (.075 + rng.normal() * .012) * np.sin(T_ * np.pi * .56) ** 2) * (1 - .9 * Q_ ** 4); off[-1] -= radius(s) * .035
    add('body', body(S2, TH, off), w_s(S2.ravel()), 1, ref=path(S2)[0], ex=np.c_[S2.ravel(), T_.ravel()]); s += L_ * (1 + rng.normal() * .06)
# scales: staggered rows of keeled, overlapping shields over the back and flanks
def scale(s, th, size, lift, tile, sg):
    r = radius(s); w = size * .66 / r; L_ = size * 1.75
    P = [[(-.30, -.8, -.004), (-.42, 0, .004), (-.30, .8, -.004)], [(.18, -1.0, .15), (.14, 0, .42), (.18, 1.0, .15)], [(.66, -.16, .40), (.80, 0, .52), (.66, .16, .40)]]
    G = np.array([[body(s + a * L_, sg * (th + b * w), c * size * lift if abs(c) > .01 else c) for a, b, c in row] for row in P])
    card(tile, G.transpose(1, 0, 2), w_s(np.array([[s + a * L_ for a, b, c in row] for row in P]).T.ravel()), ref=path(s)[0])
s = .06; row = 0
while s < LEN - .16:
    r = radius(s); size = np.clip(r * .31, .036, .095); hi = np.pi - 1.02 if s < LEN - .5 else np.pi - .5
    n = max(2, int(r * (hi - .16) / (size * 1.02)))
    for i in range(n):
        th = .14 + (i + .5 * (row % 2)) * (hi - .14) / n + rng.normal() * .03
        big = (1 + .30 * np.exp(-((th - .55) / .45) ** 2) - .22 * (th > 1.6)) * np.exp(rng.normal() * .20) * (1 + .18 * np.sin(s * 7 + th * 3))
        for sg in (1, -1): scale(s + rng.normal() * .004, th, size * big * (.92 + .16 * rng.random()), .62, TILE['sc0'] + int(rng.integers(3)), sg)
    s += size * 1.02; row += 1
# bioluminescent river: brightest and densest at the throat and gills, thinning to the tail
def spot(s, th, r_, tile, sg, off=.020):
    a = np.linspace(0, 2 * np.pi, 7); G = np.array([[body(s + np.cos(q) * r_ * k * 1.5, sg * (th + np.sin(q) * r_ * k / radius(s)), off + r_ * .18 * (1 - k * k)) for q in a] for k in (.04, 1.)])
    card(TILE[tile], G.transpose(1, 0, 2), w_s(s), ref=path(s)[0])
for sg in (1, -1):
    s = .12; i = 0
    while s < S_[9]:
        f = s / S_[9]; spot(s, 1.52 + .10 * np.sin(s * 3.0), (.036 - .020 * f) * (1.0, .72)[i % 2], 'spot', sg)
        s += .11 + .10 * f; i += 1
# ================= 2. the sail: rhythm of long spines and torn web
def sheet(curves, weights, pid, K=7, mirror=False):
    """Membrane between curves (each (n,3)); weights per curve (n, NB)."""
    K = max(5, int(K * .7))
    for i in range(len(curves) - 1):
        k = np.linspace(0, 1, K)[:, None, None]; G = curves[i][None] * (1 - k) + curves[i + 1][None] * k; W = weights[i][None] * (1 - k) + weights[i + 1][None] * k
        add('fins', G, W.astype(np.float32), pid, ex=np.c_[np.repeat(np.linspace(0, 1, K), G.shape[1]), np.full(K * G.shape[1], i)], mirror=mirror)
SAIL = []
s = .10; i = 0
env = lambda s: np.interp(s, [0, .5, 1.1, 1.8, S_[6], S_[8], S_[10], S_[11], S_[13], S_[15], S_[17], S_[18], S_[20], S_[22], S_[23]], [.30, .50, .66, .46, .24, .20, .56, .50, .22, .22, .42, .34, .20, .26, .18])
while s < S_[23]:
    h = env(s) * (1.0, .78)[i % 2]; p, t = path(s); D = np.cross(X_, t); base = body(s, 0, -.02); d = unit(D + t * .60)
    if base[1] > .26:
        q = [base, base + d * h * .42 + t * h * .02, base + d * h * .74 + t * h * .22, base + d * h * .86 + t * h * .55]
        cone('spine', q, [.030 * (.5 + h), .018 * (.5 + h), .009, .0015], w_s(s)[0], n=14, seg=6, flat=.55)
        SAIL.append((catmull(q, 14), w_s(np.full(14, s)), s))
    s += .17 + .10 * radius(s); i += 1
for a, b in zip(SAIL[:-1], SAIL[1:]):
    if b[2] - a[2] < .3: sheet([a[0], b[0]], [a[1], b[1]], 1, K=8)
# ================= 3. front flippers: shoulder, upper arm, wrist and four long rays
def limb(pts, rad, wts, pid=2):
    G, ref = tube(pts, rad, 26, 16, .72, (0, 1, 0)); W = np.zeros((26, 17, NB), np.float32); t = np.linspace(0, 1, 26)
    for n, a, b in wts: W[..., BI[n]] = (smooth(a - .12, a + .12, t) * smooth(b + .12, b - .12, t))[:, None]
    W /= W.sum(2, keepdims=True); add('body', G, W, pid, ref=np.broadcast_to(ref, G.shape), ex=np.c_[np.repeat(t, 17), np.zeros(26 * 17)], mirror=True)
A0 = V(.19, .50, .30); EL = V(.64, .66, .48); WR = V(1.00, .72, .52); TIPS = [V(1.48, 1.18, .12), V(1.70, .72, .16), V(1.42, .32, .20), V(.94, .24, .12)]
limb([A0, V(.42, .62, .34), EL, WR, V(1.24, .90, .46), V(1.40, 1.05, .32), TIPS[0]], [.21, .17, .12, .082, .048, .026, .004], (('chest', -1, .10), ('faR', .10, .42), ('fbR', .42, 2)))
RAYS = [[A0, EL, WR, V(1.28, .96, .38), TIPS[0]], [V(.32, .48, .24), V(.72, .58, .40), V(1.10, .66, .32), V(1.45, .69, .22), TIPS[1]], [V(.30, .44, .16), V(.60, .48, .30), V(.90, .46, .28), V(1.18, .40, .24), TIPS[2]], [V(.26, .38, .06), V(.42, .36, .14), V(.62, .31, .16), V(.78, .27, .14), TIPS[3]]]
def ray_w(c): d = np.abs(c[:, 0]); W = np.zeros((len(c), NB), np.float32); a = smooth(.28, .50, d); b = smooth(.70, .95, d); W[:, BI['chest']] = 1 - a; W[:, BI['faR']] = a * (1 - b); W[:, BI['fbR']] = a * b; return W
rc = [catmull(r, 22) for r in RAYS]; sheet(rc, [ray_w(c) for c in rc], 2, K=10, mirror=True)
for r in RAYS[1:]: c = catmull(r, 16); cone('spine', c, [.035, .022, .012, .002], ray_w(c)[:, None, :].repeat(8, 1), True, n=16, seg=7, flat=.8, up=(0, 1, 0))
for s0, k in ():  # smaller paired fins down the loop
    c = []
    for j, (dy, dz, L_) in enumerate(((.02, -.30, .62), (-.14, -.38, .55), (-.26, -.34, .38))):
        o = body(s0 + j * .07, 1.95, -.02); c.append(catmull([o, o + V(.20, dy * .4, dz * .3) * k * 1.2, o + V(.36, dy, dz) * k * 1.2, o + V(.40, dy * 1.2, dz - L_ * .5) * k * 1.2], 18))
    sheet(c, [w_s(np.full(18, s0 + j * .07)) for j in range(3)], 2, K=8, mirror=True); cone('spine', c[0][::2], [.024 * k, .015 * k, .007, .0015], w_s(s0)[0], True, n=10, seg=6, flat=.7, up=(0, 1, 0))
# ================= 4. veil tail: long torn silk with coral edges
TE = path(LEN - .10)[0]; VS = V(1.0, 1.15, 1.30); wt = w_b('tail4', 26)
VEIL = [[(0, .10, -.02), (0, .48, -.10), (.02, .80, -.40), (.03, .92, -.86), (.05, .78, -1.42)],
        [(0, .10, -.08), (.08, .28, -.34), (.17, .42, -.66), (.24, .42, -.94), (.28, .30, -1.14)],
        [(0, .02, -.10), (.10, .04, -.34), (.22, .02, -.56), (.30, -.04, -.70), (.34, -.14, -.80)],
        [(0, -.08, -.08), (.08, -.20, -.34), (.19, -.30, -.70), (.27, -.42, -1.06), (.30, -.62, -1.30)],
        [(0, -.14, -.02), (.02, -.36, -.14), (.05, -.54, -.46), (.09, -.66, -.88), (.10, -.86, -1.20)]]
vc = [catmull([TE + V(*q) * VS for q in c], 26) for c in VEIL]; sheet(vc, [wt] * 5, 3, K=14, mirror=True)
for c in vc: cone('spine', c[:-2:2], [.030, .017, .009, .004, .001], w_b('tail4', 1)[0], True, n=16, seg=6, flat=.7)
for dy, x in ((.55, .10), (-.30, .16)):  # loose silk streamers
    c = [catmull([TE + V(*q) for q in ((x * s2, 0, 0), (x + .05 * s2, dy * .5, -.55), (x * 1.6 + .10 * s2, dy * .9, -1.10), (x * 2.0 + .06 * s2, dy * .7, -1.60), (x * 2.1, dy * .9, -2.02))], 26) for s2 in (0, 1)]
    sheet(c, [wt] * 2, 4, K=6, mirror=True)
# ================= 5. the head
HS = 2.02; H_ = lambda *a: HC + HS * V(*a)
# z, top, ridge(x,y), flank(x,y), cheek(x,y), lip(x,y), palate
SK = np.array([[-.14, .085, .070, .075, .115, .020, .110, -.045, .075, -.085, -.065],
               [.00, .150, .095, .135, .165, .060, .165, -.040, .122, -.095, -.062],
               [.12, .150, .112, .132, .122, .048, .178, -.030, .130, -.090, -.058],
               [.23, .116, .098, .104, .104, .036, .156, -.030, .116, -.084, -.054],
               [.33, .090, .056, .078, .066, .024, .094, -.034, .086, -.078, -.050],
               [.47, .060, .040, .050, .070, .010, .080, -.036, .070, -.072, -.047],
               [.63, .042, .028, .035, .050, .004, .058, -.034, .051, -.064, -.043],
               [.75, .034, .030, .026, .054, -.004, .060, -.032, .052, -.060, -.042],
               [.83, .000, .016, -.004, .028, -.018, .030, -.036, .024, -.056, -.044],
               [.855, -.030, .004, -.032, .006, -.036, .006, -.042, .005, -.048, -.044]])
def sk_row(z): return np.array([np.interp(z, SK[:, 0], SK[:, i]) for i in range(1, 11)])
def knots(z):
    a = sk_row(z); return np.array([(0, a[0]), (a[1], a[2]), (a[3], a[4]), (a[5], a[6]), (a[7], a[8]), (0, a[9])])
CR = catmull(SK, 46)
def sk_knots(z): a = np.array([np.interp(z, CR[:, 0], CR[:, i]) for i in range(1, 11)]); return np.array([(0, a[0]), (a[1], a[2]), (a[3], a[4]), (a[5], a[6]), (a[7], a[8]), (0, a[9])])
def grow(o):
    """Uneven, grown surface: swellings and hollows so nothing is machined flat."""
    f = o.reshape(-1, 3) + V(3, 3, 3); d = (noise3(f, 11., 2) - .5) * .022 + (noise3(f, 31., 2) - .5) * .007; r = o.reshape(-1, 3) * V(1, 1, 0); r = r / (np.linalg.norm(r, axis=1, keepdims=True) + 1e-9)
    return o + (r * (d * smooth(.0, .05, np.abs(o.reshape(-1, 3)[:, 0])))[:, None]).reshape(o.shape)
def skull(z, q, off=0.):
    """Point on the right half of the upper skull: q 0 = midline on top, 1 ridge, 2 eye line, 3 cheek, 4 lip, 5 palate."""
    z, q = np.broadcast_arrays(np.asarray(z, float), np.clip(np.asarray(q, float), 0, 5)); o = np.zeros(z.shape + (3,))
    for i in np.ndindex(z.shape):
        K_ = sk_knots(z[i]); j = min(4, int(q[i])); t = q[i] - j; p = lerp(K_[j], K_[j + 1], t); d = K_[j + 1] - K_[j]; n = unit(V(-d[1], d[0])); n = n if j < 4 else V(0, -1)
        p = p + n * np.broadcast_to(off, z.shape)[i]; o[i] = (max(p[0], 0), p[1], z[i])
    return HC + HS * grow(o)
zz = np.linspace(-.14, .855, 56)
for j in range(5):
    qq = np.linspace(j, j + 1, 4 if j < 4 else 3); Z, Q = np.meshgrid(zz, qq, indexing='ij'); G = skull(Z, Q)
    add('head', G, w_b('head', 1)[0], 0 if j < 4 else 3, ref=HC + HS * np.stack([0 * Z, 0 * Z - .03, Z], -1), ex=np.c_[Z.ravel(), Q.ravel()], mirror=True)
def plate(z0, z1, qa, qb, th=.012, lift=.030, pid=1, nz=16, nq=13, rise=None):
    """An armour plate lying on the skull. z0(q) back edge, z1(q) front edge (functions of 0..1 across), its back end lifted."""
    a = np.linspace(0, 1, nq); t = np.linspace(0, 1, nz); ph = rng.uniform(0, 6, 2); j0 = .022 * np.sin(a * 17 + ph[0]) * np.sin(a * 6 + ph[1]) + rng.normal(size=nq) * .007; Z = np.array([lerp(z0(a) + j0, z1(a) - j0 * .4, ti) for ti in t]); Q = np.tile(lerp(qa, qb, a), (nz, 1)); A = np.tile(a, (nz, 1)); T = np.tile(t[:, None], (1, nq))
    e = np.minimum(np.minimum(A, 1 - A) * 5, np.minimum(T * 6, (1 - T) * 8)); bevel = np.sqrt(np.clip(e, 0, 1))
    off = -.004 + th * bevel + lift * np.clip(1 - T, 0, 1) ** 2 * bevel
    if rise is not None: off = off + rise(A, T) * bevel
    G = skull(Z, Q, off); add('head', G, w_b('head', 1)[0], pid, ref=HC + HS * np.stack([0 * Z, 0 * Z - .04, Z], -1), ex=np.c_[A.ravel(), T.ravel()], mirror=True)
I = lambda pts: (lambda a: np.interp(a, np.linspace(0, 1, len(pts)), pts))
# rostrum, bridge, forehead crown, brow, cheek, lip rail: layered like shells, each lifting over the one behind
plate(I([.24, .40, .26, .34, .44]), I([.60, .66, .62, .58, .54]), 0, 2.6, .012, .016)
plate(I([.50, .60, .47, .63, .56]), I([.858, .852, .84, .81, .80]), 0, 3.0, .012, .012)
plate(I([-.10, .16, .00, .26]), I([.46, .56, .47, .40]), 0, 1.25, .020, .026)
plate(I([.02, -.02, -.12, -.26]), I([.46, .42, .36, .29]), .70, 1.55, .032, .042, rise=lambda A, T: .050 * np.exp(-((A - .90) / .26) ** 2))
plate(I([.00, -.12, -.02, -.16, .02]), I([.28, .36, .44, .42, .36]), 2.85, 3.75, .014, .028)
# lower jaw
JW = np.array([[-.06, -.085, .085, -.092, .118, -.125, .070, -.170, -.180], [.05, -.100, .115, -.090, .140, -.132, .085, -.185, -.200], [.20, -.118, .118, -.086, .128, -.125, .075, -.172, -.190], [.45, -.100, .078, -.078, .082, -.104, .045, -.138, -.150], [.66, -.086, .052, -.067, .056, -.088, .030, -.112, -.122], [.77, -.074, .040, -.060, .044, -.076, .022, -.096, -.104], [.815, -.068, .006, -.064, .008, -.074, .005, -.082, -.084]])
JC = catmull(JW, 40)
def jk(z): a = [np.interp(z, JC[:, 0], JC[:, i]) for i in range(1, 9)]; return np.array([(0, a[0]), (a[1], a[2]), (a[3], a[4]), (a[5], a[6]), (0, a[7])])
def jawp(z, q, off=0.):
    z, q = np.broadcast_arrays(np.asarray(z, float), np.clip(np.asarray(q, float), 0, 4)); o = np.zeros(z.shape + (3,))
    for i in np.ndindex(z.shape):
        K_ = jk(z[i]); j = min(3, int(q[i])); t = q[i] - j; p = lerp(K_[j], K_[j + 1], t); d = K_[j + 1] - K_[j]; n = unit(V(d[1], -d[0])) if j > 0 else V(0, 1); p = p + n * np.broadcast_to(off, z.shape)[i]; o[i] = (max(p[0], 0), p[1], z[i])
    return HC + HS * o
zz = np.linspace(-.06, .815, 40)
for j in range(4):
    Z, Q = np.meshgrid(zz, np.linspace(j, j + 1, 4), indexing='ij'); G = jawp(Z, Q)
    add('head', G, w_b('jaw', 1)[0], 3 if j == 0 else 2, ref=HC + HS * np.stack([0 * Z, 0 * Z - .12, Z], -1), ex=np.c_[Z.ravel(), Q.ravel() + 10], mirror=True)
def jplate(z0, z1, qa, qb, th, lift, pid=4):
    a = np.linspace(0, 1, 9); t = np.linspace(0, 1, 16); Z = np.array([lerp(z0(a), z1(a), ti) for ti in t]); Q = np.tile(lerp(qa, qb, a), (16, 1)); A = np.tile(a, (16, 1)); T = np.tile(t[:, None], (1, 9)); bevel = np.sqrt(np.clip(np.minimum(np.minimum(A, 1 - A) * 5, np.minimum(T * 6, (1 - T) * 8)), 0, 1))
    G = jawp(Z, Q, -.003 + th * bevel + lift * (1 - T) ** 2 * bevel); add('head', G, w_b('jaw', 1)[0], pid, ref=HC + HS * np.stack([0 * Z, 0 * Z - .12, Z], -1), ex=np.c_[A.ravel(), T.ravel()], mirror=True)
jplate(I([.02, -.12, -.02, -.16]), I([.34, .42, .36, .30]), 1.55, 2.75, .014, .034)
# fleshy lips, wet gums, nostril rims
def flesh(pts, rad, pid, bn, n=50, seg=10, mirror=True):
    G, ref = tube(pts, rad, n, seg, 1., (1, 0, 0)); ph = rng.uniform(0, 6); t = np.linspace(0, 1, n)[:, None, None]; G = ref + (G - ref) * (1 + .22 * np.sin(t * 61 + ph) * np.sin(t * 23) + .08 * np.sin(t * 140))
    add('head', G, w_b(bn, 1)[0], pid, ref=np.broadcast_to(ref, G.shape), ex=np.c_[np.repeat(np.linspace(0, 1, n), seg + 1), np.zeros(n * (seg + 1))], mirror=mirror)
zl = np.linspace(-.03, .85, 16)
flesh([skull(z, 3.97, -.002) for z in zl], np.array([.016, .019, .017, .013, .011, .009]) * HS, 5, 'head')
flesh([skull(z, 4.45, .000) + HS * V(0, -.006, 0) for z in zl], np.array([.012, .016, .015, .012, .009, .006]) * HS, 6, 'head', 40, 8)
zj = np.linspace(-.02, .81, 16)
flesh([jawp(z, 1.0, -.003) for z in zj], np.array([.017, .018, .015, .011, .009, .007]) * HS, 5, 'jaw')
flesh([jawp(z, .72, .000) + HS * V(0, -.004, 0) for z in zj], np.array([.014, .015, .012, .009, .007, .005]) * HS, 6, 'jaw', 40, 8)
# needle teeth, rooted in the lips
for z, L_ in ((.832, .072), (.785, .105), (.70, .038), (.63, .065), (.53, .082), (.44, .050), (.35, .036)):
    for sg in (0,):
        L_ = L_ * np.exp(rng.normal() * .18); a = skull(z, 3.93); b = a + HS * V(.010 + rng.normal() * .006, -L_ * .55, -.004 + rng.normal() * .008); c = a + HS * V(.010 - .004, -L_, -.022)
        cone('tooth', [a + HS * V(-.006, .014, 0), a + HS * V(.002, -.004, 0), b, c], [.0115 * HS, .0105 * HS, .0060 * HS, .0006], w_b('head', 1)[0], True, n=9, seg=6)
for z, L_ in ((.755, .088), (.665, .060), (.575, .050), (.485, .040), (.395, .028)):
    L_ = L_ * np.exp(rng.normal() * .18); a = jawp(z, 1.05); cone('tooth', [a + HS * V(-.006, -.014, 0), a + HS * V(.000, .002, 0), a + HS * V(.010, L_ * .6, -.004), a + HS * V(.008, L_, -.020)], [.0095 * HS, .0090 * HS, .0050 * HS, .0006], w_b('jaw', 1)[0], True, n=9, seg=6)
# the eyes: long glowing almonds under the brow, in a black hollow
EZ, EQ = .228, 2.08
def eye_pt(u, v, off): return skull(EZ + u * .122, EQ + v * .86 * (1 - np.abs(u) ** 2.1) + u * -.28, off + .030)
u_ = np.linspace(-1, 1, 17); v_ = np.linspace(-1, 1, 9); U, W_ = np.meshgrid(u_, v_, indexing='ij')
dome = lambda k: .004 + k * np.clip(1 - U ** 2, 0, 1) ** .5 * np.clip(1 - W_ ** 2, 0, 1) ** .5
card(TILE['black'], eye_pt(U * 1.28, W_ * 1.30, .0035), w_b('head', 1)[0], True)
card(TILE['eye'], eye_pt(U, W_ * .82, .006 + .016 * np.clip(1 - U ** 2, 0, 1) * np.clip(1 - W_ ** 2, 0, 1)), w_b('head', 1)[0], True)
# eyelids: a heavy, folded upper lid (calm) and a soft lower one, closing over the eyeball
for v0, v1, off, fold in ((-1.75, -.46, .034, .006), (1.75, .66, .024, .004)):
    u = np.linspace(-1.22, 1.24, 25); k = np.linspace(0, 1, 9); U2, K2 = np.meshgrid(u, k, indexing='ij'); Vv = lerp(v0, v1, K2) * (1 - .12 * U2 ** 2)
    o_ = .008 + off * np.sin(K2 * np.pi * .62) ** .8 * np.clip(1.3 - U2 ** 2, 0, 1) ** .5 + fold * np.sin(K2 * 14) * (1 - K2)
    o_[:, -1] = .017; G = eye_pt(U2, Vv, o_)
    add('head', G, w_b('head', 1)[0], 7, ref=G - V(0, 0, 0) - (eye_pt(U2, Vv, o_ + .05) - G), ex=np.c_[U2.ravel(), K2.ravel()], mirror=True)
# crest blades sweeping back from brow and cheek, big to small
for pts, wd in (([(.085, .135, .02), (.14, .23, -.18), (.21, .29, -.42), (.26, .40, -.66)], .062), ([(.14, .06, -.02), (.21, .07, -.19), (.28, .07, -.36), (.34, .13, -.56)], .046)):
    q = [H_(*p) for p in pts]; cone('horn', q, [wd * HS * .7, wd * HS, wd * HS * .55, .001], w_b('head', 1)[0], True, n=20, seg=6, flat=.5, up=unit(V(1, -.35, .1)))
# the lance: one fine horn from the brow
lance = [H_(0, .11, .34), H_(0, .25, .46), H_(0, .43, .53), H_(0, .66, .54), H_(0, .90, .48)]
cone('horn', lance, [.052 * HS, .033 * HS, .019 * HS, .009 * HS, .0008], w_b('head', 1)[0], n=40, seg=8)
# chin barbels, long and fine
for p0, pts in (((.04, -.135, .70), ((.07, -.23, .72), (.10, -.33, .64), (.12, -.37, .52), (.16, -.35, .44))),):
    q = [H_(*p0)] + [H_(*p) for p in pts]; cone('barb', q, [.014, .0085, .0045, .0022, .0005], w_b('jaw' if p0[1] < -.1 else 'head', 1)[0], True, n=34, seg=5)
# light deep in the throat
a_ = np.linspace(0, 2 * np.pi, 17); card(TILE['spot'], np.array([[H_(np.cos(q) * .075 * k, -.085 + np.sin(q) * .040 * k, .03 + .02 * (1 - k)) for q in a_] for k in (.02, .55, 1.)]).transpose(1, 0, 2), w_b('head', 1)[0])
# gill crown: three pairs of feathered plumes, big, middle, small
for gi, (root, pts) in enumerate((((.105, .085, -.08), ((.23, .25, -.20), (.33, .46, -.36), (.40, .60, -.62), (.44, .60, -.86))), ((.135, .005, -.10), ((.31, .07, -.22), (.47, .14, -.40), (.57, .17, -.64), (.63, .10, -.86))), ((.115, -.075, -.08), ((.25, -.14, -.19), (.36, -.22, -.33), (.43, -.23, -.53), (.46, -.33, -.69))))):
    q = [H_(*root)] + [H_(*p) for p in pts]; wh = w_b('head', 1)[0]; c = catmull(q, 60); sc = (1.0, .92, .76)[gi]
    cone('stem', q, [.036 * sc, .024 * sc, .014 * sc, .007, .002], wh, True, n=24, seg=8)
    GW = GW if gi else []; GW.append(c[:44:2])
for sg in (1,):
    low = catmull([H_(.09, -.12, -.06), H_(.17, -.22, -.14), H_(.24, -.30, -.24), H_(.28, -.36, -.36)], 22)
    sheet([*GW, low], [w_b('head', 22)] * 4, 5, K=11, mirror=True)
MID = lambda a, b, k: (a[k] + b[k]) / 2
M_VEIL = [(MID(vc[1], vc[2], 15), .120, 2), (MID(vc[0], vc[1], 17), .088, .75), (MID(vc[2], vc[3], 17), .080, .75)]
M_FLIP = [(MID(rc[0], rc[1], 12), .085, 2), (MID(rc[1], rc[2], 14), .062, .75), (MID(rc[2], rc[3], 14), .045, .55)]
M_FRILL = [(MID(GW[0], GW[1], 13), .105, 2), (MID(GW[1], GW[2], 13), .070, .7)]
# ================= paint
NAVY, ABYSS, TEAL, SEA = X('#071330'), X('#02050d'), X('#0a3050'), X('#0f6a86')
CYAN, ICE, CORAL, PEARL, SHADE, BELLY = X('#10d4f4'), X('#c8fbff'), X('#ff5f7e'), X('#e4e2d0'), X('#56708a'), X('#22405a')
def paint_body(pid, P, N, ex, uv):
    n1, n2, n3 = noise3(P, 4., 3), noise3(P, 38., 3), noise3(P, 90., 2); s, th = ex[:, 0], ex[:, 1]; G = np.zeros((len(P), 3)); h = (n2 - .5) * .004 + (n3 - .5) * .0012
    c = mix(NAVY, ABYSS, smooth(1.3, .2, th) * .8 + (n1 - .5) * .5); ro = .40 + .2 * (n2 - .5)
    c = mix(c, TEAL * 1.35, smooth(.9, 1.7, th) * smooth(2.7, 2.0, th) * .8)
    gill = 0 * s
    for k in range(4): d = np.abs(s - (.10 + .085 * k + .075 * (th - 1.7) ** 2)); gill = np.maximum(gill, smooth(.016, .004, d) * smooth(1.0, 1.35, th) * smooth(2.35, 2.0, th) * (1 - .17 * k))
    core = np.exp(-((s - .15) / .75) ** 2)
    isb = pid == 0; c = np.where((isb & (th > 2.1))[:, None], mix(c, ABYSS, smooth(2.1, 2.4, th)), c)
    h = np.where(isb, h - gill * .012, h); G += (gill * isb)[:, None] * CYAN * .75
    seam = smooth(2.15, 2.75, th) * core * isb; G += seam[:, None] * CYAN * .9; c = mix(c, SEA, seam * .5)
    bp = pid == 1
    if bp.any():
        t = th[bp]; ss = s[bp]; base = mix(BELLY, X('#2a5070'), smooth(.25, 1.1, ss) * .75 + (n1[bp] - .5) * .5); base = mix(ABYSS * 1.5, base, smooth(.12, .62, t)); base = mix(base, X('#5f8798'), smooth(.80, .97, t) * .6 * (1 - smooth(.6, 2.4, ss) * .6))
        base = base * (1 - .22 * smooth(.62, .8, noise3(P[bp] * V(1, 3, 3), 14., 2)))[:, None]; base = mix(base, X('#3a2444'), smooth(.55, .75, noise3(P[bp] + 7, 7., 3)) * .25); base = base * (1 - .3 * smooth(.85, .97, ridged(P[bp] * V(1, 2.5, 2.5), 22.)))[:, None]; c[bp] = base; ro[bp] = .52 + .12 * n2[bp]
        cr = np.exp(-((ss - .20) / .85) ** 2); wob = noise3(P[bp] * V(1, 2.2, 2.2), 7., 2) - .5; gl = smooth(.26, .42, t + wob * .35) * smooth(.66, .46, t + wob * .35) * cr * np.clip(.75 + wob * 2.4, .15, 1.15); G[bp] = (CYAN * (gl * 1.6)[:, None] + ICE * (gl * cr ** 3 * .9)[:, None]); c[bp] = mix(c[bp] * (1 - .45 * cr)[:, None], CYAN, gl * .7)
        h[bp] += -smooth(.85, .97, ridged(P[bp] * V(1, 2.5, 2.5), 22.)) * .003 + (n3[bp] - .5) * .002
    arm = pid == 2
    if arm.any():
        u = ex[arm, 0]; base = mix(NAVY, ABYSS, smooth(.2, .9, N[arm, 1]) * .7); base = mix(base, TEAL * .5, smooth(.0, -.6, N[arm, 1])); q = P[arm] * 24.; q[:, 2] += .5 * (np.floor(q[:, 0]) % 2); cell = np.linalg.norm((q[:, [0, 2]] % 1.) - .5, axis=1); h[arm] += smooth(.55, .1, cell) * .006; c[arm] = base * (1 - .35 * smooth(.38, .55, cell))[:, None]
        dot = 0 * u; G[arm] = CYAN * (dot * .6)[:, None]
    return c * (.90 + .2 * n2)[:, None], h, np.clip(ro, .2, .8), G
def ridged(P, f): return 1 - np.abs(noise3(P, f, 3) - .5) * 2
def paint_head(pid, P, N, ex, uv):
    n1, n2, n3 = noise3(P, 6., 3), noise3(P, 45., 3), noise3(P, 120., 2); a, b = ex[:, 0], ex[:, 1]; G = np.zeros((len(P), 3)); q = (np.abs(P * V(1, 0, 0)) + P * V(0, 1, 1) - HC) / HS
    wr = smooth(.86, .97, ridged(P * V(1, 1.6, 2.6), 15.)); h = (n2 - .5) * .004 + (n3 - .5) * .0014 - wr * .0035; ro = np.full(len(P), .60)
    c = mix(X('#0b1a38'), ABYSS, smooth(.45, .75, n1)); c = mix(c, X('#24163c'), smooth(.50, .72, noise3(P + 5, 8., 3)) * .8); c = mix(c, X('#12405a'), smooth(.55, .75, noise3(P + 11, 14., 2)) * .5); c = c * (1 - .45 * wr)[:, None]
    ey = np.hypot((q[:, 2] - EZ) / .15, (q[:, 1] - .035) / .085); c = mix(c, X('#01030a'), smooth(1.25, .75, ey))
    rings = smooth(.75, .95, np.sin(ey * 17 + n1 * 5)) * smooth(2.4, 1.5, ey) * smooth(.9, 1.2, ey); h = h - rings * .003; c = c * (1 - .3 * rings)[:, None]
    sk = pid == 0
    for k, (y0, sl, z0, z1) in enumerate(((-.005, .10, -.14, .10), (-.040, .02, -.14, .14), (.045, .28, -.14, .06))):
        l = smooth(.0085, .002, np.abs(q[:, 1] - (y0 - sl * (q[:, 2] - .1)) + (n1 - .5) * .02)) * smooth(z0, z0 + .03, q[:, 2]) * smooth(z1, z1 - .09, q[:, 2]) * sk * (q[:, 0] > .07); G += l[:, None] * CYAN * .55; c = mix(c, SEA, l * .6)
    m5 = pid == 5; c[m5] = mix(X('#0c0a1e'), X('#26163a'), smooth(.45, .75, n2[m5])); ro[m5] = .34; h[m5] = (n2[m5] - .5) * .004
    m6 = pid == 6; c[m6] = mix(X('#57203f'), X('#8a3a58'), smooth(.4, .7, n2[m6])); ro[m6] = .24
    m7 = pid == 7; c[m7] = mix(c[m7], X('#1a3454'), .65); c[m7] = mix(c[m7], X('#04060e'), smooth(.86, .99, b[m7])); c[m7] = mix(c[m7], X('#8d8a86'), smooth(.45, .1, b[m7]) * smooth(.5, .7, n1[m7]) * .5); ro[m7] = .46; h[m7] = -smooth(.8, .97, ridged(P[m7] * V(1, 3, 1), 30.)) * .003
    pl = (pid == 1) | (pid == 4)
    if pl.any():
        A, T = a[pl], b[pl]; edge = np.minimum(np.minimum(A, 1 - A) * 1.0, np.minimum(T * .8, (1 - T)) ); base = mix(SHADE, PEARL, smooth(.05, .55, T + (n1[pl] - .5) * .5))
        base = mix(base, X('#8ab8c8'), smooth(.45, .75, noise3(P[pl] + 3, 9., 3)) * .45); base = mix(base, X('#b7a8c4'), smooth(.55, .75, noise3(P[pl] + 9, 11., 2)) * .3)
        base = mix(base, NAVY, smooth(.34, .0, T) * .85)
        base = mix(X('#24465f'), base, smooth(.02, .11, edge))
        streak = noise3(P[pl] * V(14, 14, 1.6), 3., 3); base = base * (.80 + .36 * streak)[:, None]; base = mix(base, X('#b9a488'), smooth(.45, .75, noise3(P[pl] + 21, 7., 3)) * .45); growth = smooth(.55, .95, np.sin(T * 34 + 5 * noise3(P[pl], 9., 2))); base = base * (1 - .22 * growth * smooth(.75, .2, T))[:, None]; skin_in = smooth(.16, .0, edge + (n2[pl] - .5) * .16); base = mix(base, c[pl], skin_in)
        base = mix(base, SHADE * .55, smooth(.62, .74, noise3(P[pl], 70., 2)) * .45)
        base = mix(base, ABYSS, smooth(1.35, .85, ey[pl]) * .9)
        c[pl] = base; ro[pl] = .50 + .3 * n2[pl]; h[pl] = -growth * .0025 + (streak - .5) * .004 + (n3[pl] - .5) * .0012 - .002 * smooth(.6, .75, noise3(P[pl], 70., 2))
        inl = smooth(.022, .007, np.abs(A - .62 + .12 * T)) * smooth(.08, .3, T) * smooth(.95, .6, T) * (q[pl, 1] > .03) * (pid[pl] == 1); c[pl] = mix(c[pl], SEA, inl); G[pl] = CYAN * (inl * .45)[:, None]; h[pl] -= inl * .004
    jaw = pid == 2; c[jaw] = mix(c[jaw], X('#2c4560'), smooth(-.12, -.19, q[jaw, 1])); 
    for k in range(5): l = smooth(.008, .002, np.abs(q[:, 2] - (.02 + .07 * k + (q[:, 1] + .15) * .9))) * jaw * smooth(-.135, -.165, q[:, 1]) * (1 - .18 * k); G += l[:, None] * CYAN * .8
    m = pid == 3  # inside the mouth: deep, with light rising from the throat
    if m.any(): d = smooth(.42, .0, a[m]); c[m] = mix(X('#0b0614'), X('#123a55'), d); G[m] = CYAN * (d ** 1.6 * .75)[:, None]; ro[m] = .25
    nos = smooth(1.3, .6, np.hypot((q[:, 2] - .765 + (q[:, 0] - .02) * .7) / .030, (q[:, 0] - .030) / .011)) * (q[:, 1] > -.02) * ((pid == 0) | (pid == 1)); c = mix(c, X('#0b0816'), nos); h = h - nos * .006
    return c * (.92 + .16 * n2)[:, None], h, np.clip(ro, .15, .8), G
def paint_cards(pid, P, N, ex, uv):
    u = (uv[:, 0] * 4) % 1.; t = (uv[:, 1] * 4) % 1.; u = np.clip((u - .048) / .904, 0, 1); t = np.clip((t - .048) / .904, 0, 1)
    n2, n3 = noise3(P, 40., 3), noise3(P, 7., 3); Z = np.zeros((len(P), 3)); c = Z.copy(); G = Z.copy(); h = np.zeros(len(P)); ro = np.full(len(P), .4)
    edge = np.minimum(u, 1 - u) * 2
    for i, key in enumerate(('sc0', 'sc1', 'sc2')):
        m = pid == TILE[key]; base = (NAVY, X('#081c38'), X('#050d20'))[i]; q = mix(ABYSS, base * 1.25, smooth(.05, .55, t[m])); q = mix(q, X('#0f3656'), np.clip(smooth(.30, .06, edge[m]) * smooth(.25, .7, t[m]) + smooth(.82, .98, t[m]), 0, 1) * .75)
        keel = smooth(.09, .0, np.abs(u[m] - .5)) * smooth(.1, .5, t[m]); q = mix(q, X('#102c4c'), keel * .45); q = mix(q, X('#3a1f5c'), smooth(.5, .72, n3[m]) * .35); c[m] = q; h[m] = keel * .004 + (n2[m] - .5) * .002 - band((t[m] * 4) % 1., .5, .07, 1.) * .001; ro[m] = .38 + .25 * (n2[m] - .5)
    def put(key, col, glow=None, rough=.4):
        m = pid == TILE[key]; c[m] = col(m); ro[m] = rough
        if glow is not None: G[m] = glow(m)
    put('spine', lambda m: mix(mix(ABYSS, X('#153a5e'), smooth(.0, .5, t[m])), X('#9fd6d8'), smooth(.62, .98, t[m])), lambda m: CYAN * (smooth(.7, 1., t[m]) * .28)[:, None], .26)
    put('tooth', lambda m: mix(mix(X('#6a3c46'), X('#c8b48c'), smooth(.08, .4, t[m])), X('#f2efdf'), smooth(.4, .85, t[m])), lambda m: ICE * (smooth(.3, 1., t[m]) * .07)[:, None], .18)
    put('spot', lambda m: mix(CYAN, ICE, smooth(.6, .0, t[m])), lambda m: mix(CYAN * .85, ICE, smooth(.55, .0, t[m])), .3)
    put('dim', lambda m: mix(SEA, CYAN, smooth(.6, .0, t[m])), lambda m: CYAN * (.30 + .25 * smooth(.6, 0, t[m]))[:, None], .3)
    put('fil', lambda m: mix(mix(X('#04142a'), X('#0a5570'), smooth(.0, .55, t[m])), CORAL, smooth(.55, .95, t[m])), lambda m: mix(CYAN * .10, CORAL * .50, smooth(.5, .9, t[m])) * smooth(.15, .6, t[m])[:, None], .45)
    put('stem', lambda m: mix(NAVY, SEA, smooth(.0, .8, t[m])), lambda m: CYAN * (.12 + .5 * smooth(.1, .9, t[m]))[:, None] * smooth(.45, .7, noise3(P[m], 60., 2))[:, None] * 1.4, .35)
    put('blade', lambda m: mix(mix(SHADE * .7, SHADE, smooth(.0, .2, t[m])), X('#071830'), smooth(.20, .62, t[m])), lambda m: CYAN * (smooth(.82, 1., t[m]) * .5)[:, None], .24)
    put('horn', lambda m: mix(mix(SHADE, PEARL, smooth(.02, .35, t[m])), X('#a8ecf0'), smooth(.55, .95, t[m])) * (.80 + .2 * smooth(.3, .7, ((t[m] * 9 + u[m] * 1.5) % 1.)))[:, None], lambda m: CYAN * (smooth(.55, 1., t[m]) * .42)[:, None], .2)
    put('barb', lambda m: mix(NAVY, SEA, smooth(.2, .8, t[m])), lambda m: CYAN * (smooth(.80, .96, t[m]) * .9)[:, None], .4)
    put('black', lambda m: np.tile(X('#010207'), (m.sum(), 1)), None, .5)
    put('moon', lambda m: mix(ICE, CYAN, smooth(.55, 1., t[m])), lambda m: mix(ICE * .9, CYAN * .6, smooth(.3, 1., t[m])), .2)
    m = pid == TILE['eye']
    if m.any():
        x = u[m] * 2 - 1; y = t[m] * 2 - 1; r = np.hypot(x * .9, y); col = mix(ICE, CYAN, smooth(.05, .6, r)); col = mix(col, X('#04526e'), smooth(.62, 1., r)); pup = smooth(1.15, .8, np.hypot((x - .08) / .085, y / .72)); col = mix(col, X('#01121c'), pup); col = mix(col, X('#ffffff'), smooth(.16, .09, np.hypot(x + .24, y + .3))); c[m] = col * .6; G[m] = col * (1 - .9 * pup)[:, None] * (1.0 - .6 * smooth(.6, 1., r))[:, None]; ro[m] = .12
    return c * (.93 + .14 * n2)[:, None], h, ro, G
def moon_marks(P, marks):
    """marks: (centre, radius, shadow offset in radii: 2 = full, small = crescent). Round in the side plane."""
    o = np.zeros(len(P))
    for c, r, ph in marks:
        d = P[:, [2, 1]] - c[[2, 1]]; on = (np.abs(P[:, 0]) - abs(c[0])) ** 2 < .09; disc = smooth(1.08, .92, np.linalg.norm(d, axis=1) / r); sh = smooth(.92, 1.08, np.linalg.norm(d - V(.80, .60) * r * ph, axis=1) / r) if ph < 1.9 else 1.
        o = np.maximum(o, disc * sh * on)
    return o
def paint_fins(pid, P, N, ex, uv):
    res_frill = pid == 5
    k, i = ex[:, 0], ex[:, 1]; t = uv[:, 1]; n1, n2 = noise3(P, 6., 3), noise3(P, 28., 3); m = len(P); c = np.zeros((m, 3)); G = np.zeros((m, 3)); h = np.zeros(m); alpha = np.ones(m)
    sub = {1: 2, 2: 3, 3: 4, 4: 1}
    pid = np.where(pid == 5, 1, pid); frill = res_frill
    for p in (1, 2, 3, 4):
        q = pid == p
        if not q.any(): continue
        K, T, I_, nz, fine = k[q], t[q], i[q], n1[q], n2[q]; ph = (K * sub[p]) % 1.; ray = smooth(.11, .02, np.abs(ph - .5)); web = np.sin(np.pi * K)
        rag = noise3(np.c_[K * 9 + I_ * 3.1, I_ * 7.7, 0 * K], 1., 3) - .5; saw = np.abs(((K * sub[p] * 2 + rag * 1.6) % 1.) - .5) * 2
        edge = 1 - ({1: .34, 2: .15, 3: .24, 4: .05}[p] * np.clip(web, 0, 1) ** .75 + rag * {1: .26, 2: .10, 3: .26, 4: .2}[p] + saw * {1: .07, 2: .03, 3: .07, 4: .05}[p] * web)
        if p == 4: edge = 1 - .5 * np.abs(K - .5) ** 1.5 - rag * .3
        al = (T < np.clip(edge, .12, 1.)) | (web < .06)
        if p in (1, 3, 4):
            slit = noise3(np.c_[K * 16 + I_ * 5, T * 2.2 - K * 2, I_ * 1.0 + 0 * K], 1., 2); al &= ~((slit > {1: .68, 3: .60, 4: .66}[p]) & (T > .45) & (web > .15))
        tt = T / np.clip(edge, .2, 1.)
        if p == 1:
            col = mix(mix(ABYSS, X('#061c36'), smooth(.05, .55, tt)), X('#0b4660'), smooth(.55, 1., tt)); col = mix(col, NAVY * .6, ray * .6); rim = smooth(.83, .99, tt); col = mix(col, CYAN, rim * .7); mn = moon_marks(P[q], M_FRILL) * frill[q]; col = mix(col, ICE * .85, mn); g = CYAN * (rim * .26)[:, None] + CYAN * (mn * .55)[:, None]
        elif p == 2:
            col = mix(mix(ABYSS, X('#072442'), smooth(.1, .6, tt)), X('#0b4a66'), smooth(.6, 1., tt)); col = mix(col, X('#04101f'), ray * .65); rim = smooth(.86, .99, tt); col = mix(col, CORAL * .9, rim * .75); dots = moon_marks(P[q], M_FLIP); col = mix(col, ICE * .85, dots); g = CYAN * (dots * .55)[:, None] + CORAL * (rim * .22)[:, None]
        else:
            col = mix(mix(X('#02060f'), X('#05182e'), smooth(.05, .50, tt)), X('#073a54'), smooth(.45, .78, tt)); col = mix(col, CORAL * .8, smooth(.76, .94, tt)); col = col * (1 - .42 * ray)[:, None]; col = mix(col, ABYSS, smooth(.55, .8, noise3(P[q] * V(2, 1, 1), 7., 3)) * .4 * smooth(.9, .5, tt))
            dots = moon_marks(P[q], M_VEIL) if p == 3 else 0 * tt; col = mix(col, ICE, dots); g = col * (smooth(.72, .95, tt) * .30 + dots * .55)[:, None] * (1 - .5 * ray * (dots < .3))[:, None]
        c[q] = col * (.82 + .36 * fine)[:, None]; G[q] = g; h[q] = ray * .003 + (fine - .5) * .0015 + np.sin(ph * 6.283 * 3 + nz * 4) * .0004; alpha[q] = al
    return c, h, np.full(m, .82), G, alpha
# ================= bake and write
def pack(sizes, pad=.006):
    order = np.argsort([-b for a, b in sizes])
    def tryk(k):
        x = y = rowh = 0.; pos = [None] * len(sizes)
        for i in order:
            w, h = min(1 - 2 * pad, sizes[i][0] * k), sizes[i][1] * k
            if x + w + 2 * pad > 1: x, y, rowh = 0., y + rowh, 0.
            pos[i] = (x + pad, y + pad, w, h); x += w + 2 * pad; rowh = max(rowh, h + 2 * pad)
        return pos, y + rowh
    lo, hi = .001, 4.
    for _ in range(40):
        mid = (lo + hi) / 2; lo, hi = (mid, hi) if tryk(mid)[1] <= 1 else (lo, mid)
    return tryk(lo)[0]
def bake(name, paint, S, double=False, alpha=False):
    Q = ATL[name]; own = [i for i, p in enumerate(Q) if 'twin' not in p and p['uvr'] is None]
    if own:
        sz = [(max(a, .02), max(b, .02)) for a, b in (Q[i]['size'] for i in own)]
        for i, r in zip(own, pack(sz)): Q[i]['uvr'] = r
    for p in Q:
        if 'twin' in p: p['uvr'] = Q[p['twin']]['uvr']
    v = np.vstack([p['v'] for p in Q]); off = np.cumsum([0] + [len(p['v']) for p in Q]); f = np.vstack([p['f'] + o for p, o in zip(Q, off)]); W = np.vstack([p['w'] for p in Q])
    uv = np.vstack([p['uv'] * p['uvr'][2:] + p['uvr'][:2] for p in Q]); n = np.vstack([normals(p['v'], p['f']) for p in Q])
    # weld seams of each piece so shading is continuous where a tube or loft closes on itself
    for p, o in zip(Q, off):
        d = n[o:o + len(p['v'])]; key = np.round(p['v'] * 4000).astype(np.int64); _, inv = np.unique(key, axis=0, return_inverse=True); acc = np.zeros((inv.max() + 1, 3)); np.add.at(acc, inv.ravel(), d); acc /= np.linalg.norm(acc, axis=1, keepdims=True) + 1e-12; d[:] = acc[inv.ravel()]
    pid = np.concatenate([np.full(len(p['v']), p['id']) for p in Q]); ex = np.vstack([p['ex'] for p in Q]); uvp = np.vstack([p['uv'] for p in Q])
    keep = np.concatenate([np.full(len(p['f']), 'twin' not in p) for p in Q])
    if name == 'cards':  # tiles are shared: paint one representative of each
        seen = {}; keep = np.zeros(len(f), bool); a = 0
        for p in Q:
            if p['id'] not in seen and 'twin' not in p: seen[p['id']] = 1; keep[a:a + len(p['f'])] = True
            a += len(p['f'])
        u_, t_ = np.meshgrid(np.linspace(0, 1, 2), np.linspace(0, 1, 2), indexing='ij'); av, af, auv = [], [], []; ap = []
        for tile in range(15):
            r0 = V((tile % 4) / 4, (tile // 4) / 4); av_uv = np.array([(a, b) for a in (0, 1) for b in (0, 1)]) * .25 + r0; first = next((p for p in Q if p['id'] == tile), None)
            if first is None: continue
            c0 = first['v'].mean(0); pos = c0 + np.c_[av_uv[:, 0] - r0[0], av_uv[:, 1] - r0[1], np.zeros(4)] * .6
            ap.append(np.c_[pos, np.tile(V(0, 0, 1), (4, 1)), np.full(4, tile), np.zeros((4, 2)), av_uv]); auv.append(av_uv)
        A = np.vstack(ap).astype(np.float32); U = np.vstack(auv); F = np.vstack([np.array([[0, 2, 1], [1, 2, 3]]) + 4 * i for i in range(len(auv))])
    else:
        A = np.c_[v, n, pid, ex, uvp].astype(np.float32); U = uv; F = f[keep]
    O, MK = raster(U.astype(float), F.astype(np.int64), A, S); m = MK.astype(bool); q = O[m].astype(float); P, N = q[:, :3], q[:, 3:6] / (np.linalg.norm(q[:, 3:6], axis=1, keepdims=True) + 1e-9); ids = np.round(q[:, 6]).astype(int)
    res = paint(ids, P, N, q[:, 7:9], q[:, 9:11]); col, hm, ro, em = res[:4]
    shiny = np.isin(ids, (5, 6)) if name == 'head' else (ids == TILE['eye']) if name == 'cards' else np.zeros(len(ids), bool)
    ro = np.where(shiny, ro, lerp(ro, np.maximum(.62, .34 + .62 * ro), .6))
    if name != 'cards': hm = hm + (noise3(P, 160., 2) - .5) * .0012; col = mix(col, col * V(1.45, .80, 1.05), smooth(.52, .72, noise3(P + 31, 5., 3)) * .5)
    H2 = np.zeros((S, S)); H2[m] = hm
    def img(a, lin=False, extra=None):
        z = np.zeros((S, S, 3)); z[m] = a; z = bleed(z, MK); im = Image.fromarray(((z if lin else srgb(z)).clip(0, 1) * 255 + .5).astype(np.uint8))
        if extra is not None: al = np.zeros((S, S)); al[m] = extra; al = bleed(al[..., None], MK)[..., 0]; im.putalpha(Image.fromarray((al * 255).astype(np.uint8)))
        return im
    Pm = O[..., :3] if name != 'cards' else np.stack([*np.meshgrid(np.arange(S) * .3 / S, np.arange(S) * .3 / S), np.zeros((S, S))], 2)
    nm = Image.fromarray(((bleed(height_normal(H2, Pm, Pm, MK), MK) * .5 + .5) * 255 + .5).astype(np.uint8))
    print(name, len(f), 'tris', flush=True)
    return dict(name=name, v=v, n=n, uv=uv, f=f, w=W, color=img(col, extra=res[4] if alpha else None), orm=img(np.stack([np.ones(len(ro)), ro.clip(.05, 1), 0 * ro], 1), True), normal=nm, emit=img(em), double=double)
parts = [bake('body', paint_body, TEX), bake('head', paint_head, TEX), bake('cards', paint_cards, 1024, True), bake('fins', paint_fins, TEX, True, True)]
write_glb(out, BONES, parts, quality=86)
json.dump(dict(H=2.0, hc=[float(x) for x in H_(0, .04, .24)]), open(out + '.json', 'w'))
print('saved', os.path.getsize(out) // 1024, 'KB', sum(len(p['f']) for p in parts), 'tris')
