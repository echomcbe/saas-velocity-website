# Shapes the cave out of a block of rock and writes its surface, floor and points of light.
# python cave.py out.npz [cell]
import sys, numpy as np
from scipy import ndimage as nd
from skimage import measure
out, C = sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else .16
rng = np.random.default_rng(7)
LO, HI = np.array([-9., -23.4, -8.]), np.array([173., 13.6, 58.])
N = np.ceil((HI - LO) / C).astype(int); X, Y, Z = [np.float32(LO[i] + C * np.arange(N[i])) for i in range(3)]
LAKE, POOL = -19.4, -3.18
print('grid', N, N.prod() / 1e6, 'M')
def noise(cell, seed, stretch=(1, 1, 1)):      # smooth bumps about `cell` metres across, -1 to 1
    r = np.random.default_rng(seed); s = [max(4, int(np.ceil(N[i] * C / (cell * stretch[i]))) + 3) for i in range(3)]; g = np.float32(r.uniform(-1, 1, s)); g = nd.spline_filter(g, 3, output=np.float32)
    o = np.empty(N, np.float32); q = [np.float32(1 + np.arange(N[i]) * C / (cell * stretch[i])) for i in range(3)]; step = 64
    for a in range(0, N[0], step): o[a:a + step] = nd.map_coordinates(g, np.meshgrid(q[0][a:a + step], q[1], q[2], indexing='ij'), order=3, prefilter=False)
    return o * 1.35
def noise2(cell, seed):
    r = np.random.default_rng(seed); s = [int(np.ceil(N[i] * C / cell)) + 4 for i in (0, 2)]; g = r.uniform(-1, 1, s); q = np.meshgrid(1 + np.arange(N[0]) * C / cell, 1 + np.arange(N[2]) * C / cell, indexing='ij'); return np.float32(nd.map_coordinates(g, q, order=3) * 1.35)
smin = lambda a, b, k: (lambda h: b + (a - b) * h - k * h * (1 - h))(np.clip(.5 + .5 * (b - a) / k, 0, 1)); smax = lambda a, b, k: -smin(-a, -b, k)
ss = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))
# The way through: x, z, floor, half width, height, roughness
A = [(-9, -1.5, .5, 3.4, 4.6, .3), (-3, -.6, .2, 2.9, 3.9, .3), (2, .2, -.1, 2.2, 3.1, .28), (7, 1.4, -.5, 1.7, 2.6, .25), (12, 3.2, -1, 1.45, 2.05, .2), (16, 5.4, -1.45, 1.6, 2.0, .1), (20, 8.2, -1.85, 1.6, 1.95, .08), (24, 11, -2.3, 1.7, 2.3, .2), (29, 13.4, -2.8, 2.6, 3.4, .3), (41, 17.6, -3.2, 2.4, 3.6, .3), (45.4, 19.4, -3.5, 1.1, 3.3, .14), (48, 20.7, -3.7, .46, 3.7, .06), (51, 22.9, -3.95, .43, 4.1, .06), (54, 24.3, -4.2, .5, 3.9, .07), (57.5, 25.3, -4.5, 1.4, 3.2, .18), (61.5, 26.1, -4.6, 2.2, 3.4, .2)]
B = [(119, 36.4, -19, 3.2, 4.2, .3), (126, 38.2, -18.8, 2, 3.3, .3), (131, 41, -18.5, 1.5, 2.6, .22), (136, 43.2, -18.2, 1.9, 2.8, .25), (143, 44, -18, 3, 4, .3), (150, 42.6, -17.7, 1.6, 2.6, .22), (155.5, 39, -17.3, 1.6, 2.7, .22), (160, 33.4, -17, 2.6, 3.4, .3), (163, 26, -16.7, 2.4, 3.4, .3), (163.4, 19.6, -15.6, 1.5, 2.6, .2), (160.6, 13.6, -13.6, 1.4, 2.5, .2), (155.4, 8.8, -11.4, 1.45, 2.5, .2), (149, 5.2, -9.3, 1.6, 2.7, .22), (142, 3, -7.6, 1.9, 3.1, .25), (136, 1.8, -6.6, 2.5, 3.8, .3), (128, .8, -6, 3.4, 4.8, .3)]
ROOMS = [((35, 0.2, 15), (11.5, 6.2, 7.6), .55), ((94, -8.6, 30), (34.5, 16.5, 23), 1.7), ((143.4, -15.4, 44.4), (7, 5.4, 6.2), .4), ((162.6, -14.6, 29.6), (5, 4.6, 8), .3)]
gx, gz = np.meshgrid(X, Z, indexing='ij'); F = np.full(gx.shape, -3., np.float32); best = np.full(gx.shape, 1e9, np.float32); amp = np.full(gx.shape, .3, np.float32); D = np.full(N, 9., np.float32); way = np.full(gx.shape, 1e9, np.float32)
for P in (A, B):
    for a, b in zip(P[:-1], P[1:]):
        dx, dz = b[0] - a[0], b[1] - a[1]; t = np.clip(((gx - a[0]) * dx + (gz - a[1]) * dz) / (dx * dx + dz * dz), 0, 1); d = np.hypot(gx - a[0] - dx * t, gz - a[1] - dz * t); q = [np.float32(a[i] + (b[i] - a[i]) * t) for i in range(2, 6)]; m = d < best; F[m] = q[0][m]; amp[m] = q[3][m]; best = np.minimum(best, d); way = np.minimum(way, d)
        w, h = q[1], q[2]; lo = int(max(0, (min(a[0], b[0]) - 6 - LO[0]) / C)); hi = int(min(N[0], (max(a[0], b[0]) + 6 - LO[0]) / C)); s = slice(lo, hi); cy = (q[0] + h * .46)[s][:, None, :]; e = np.hypot((d / w)[s][:, None, :], (Y[None, :, None] - cy) / (h * .54)[s][:, None, :]); D[s] = smin(D[s], np.float32((e - 1) * np.minimum(w, h * .54)[s][:, None, :]), .5)
for c, r, am in ROOMS:
    x = (X - c[0])[:, None, None]; y = (Y - c[1])[None, :, None]; z = (Z - c[2])[None, None, :]; k0 = np.sqrt((x / r[0]) ** 2 + (y / r[1]) ** 2 + (z / r[2]) ** 2); k1 = np.sqrt((x / r[0] ** 2) ** 2 + (y / r[1] ** 2) ** 2 + (z / r[2] ** 2) ** 2) + 1e-6; D = smin(D, np.float32(k0 * (k0 - 1) / k1), 1.2)
    k2 = np.sqrt(((gx - c[0]) / r[0]) ** 2 + ((gz - c[2]) / r[2]) ** 2); amp = np.float32(np.maximum(amp, am * ss(1.25, .8, k2)))
# (the hole in the roof over the island is cut after the rock is roughened)
# rough rock: big swells, water-worn hollows, and beds of stone laid down in layers
a3 = amp[:, None, :]; n1, n2, n3 = noise(5.2, 1), noise(2.1, 2), noise(.85, 3); D += a3 * (.95 * n1 + .5 * (np.abs(n2) - .35) + .2 * n3); warp = Y[None, :, None] * .66 + n1 * .8 + n2 * .25 + .06 * X[:, None, None]; saw = (warp % 1); D += np.minimum(a3, .45) * .5 * (ss(0, .82, saw) * ss(1, .86, saw) - .45) * np.clip(.55 + 1.3 * n2, 0, 1); del saw, warp, n3
# broken rock: every piece between two cracks is tilted a little its own way
from scipy.spatial import cKDTree
near = np.argwhere((np.abs(D) < 1.3)); print('near the surface', len(near) / 1e6, 'M'); P0 = np.float32(LO + near * C); val = np.zeros(len(near), np.float32); am = a3[near[:, 0], 0, near[:, 2]]
for size, k, sd in [(2.6, .42, 5), (1.15, .5, 6)]:
    r = np.random.default_rng(sd); n = int(np.prod(HI - LO) / size ** 3); pt = np.float32(LO + r.random((n, 3)) * (HI - LO)); di = r.normal(size=(n, 3)); di /= np.linalg.norm(di, axis=1)[:, None]; of = r.uniform(-.3, .3, n); st = np.array([.75, 1.25, .8], np.float32); _, i = cKDTree(pt * st).query(P0 * st, workers=4); val += np.float32(((P0 - pt[i]) * di[i]).sum(1) * k + of[i] * size * .35) * np.clip(am * (2.2 if size > 2 else 1.5), .12 if size < 2 else .1, .8 if size > 2 else .42)
D[near[:, 0], near[:, 1], near[:, 2]] += val; del near, P0, val
hx, hz = 101.5, 32.; ang = np.arctan2(Z[None, None, :] - hz, X[:, None, None] - hx); r = np.hypot(X[:, None, None] - hx - (Y[None, :, None] - 5) * .10, (Z[None, None, :] - hz) * 1.15); D = smin(D, np.float32(np.where(Y[None, :, None] > 1, r - (1.9 + .05 * np.abs(Y[None, :, None] - 8) + .3 * np.sin(ang * 3 + 1) + .16 * np.sin(ang * 7 + Y[None, :, None] * .5)), 9)), .7); del ang, r
# a smooth, hollow wall for the old paintings
D = smin(D, np.float32((np.sqrt(((X[:, None, None] - 163.4) / 4.6) ** 2 + ((Y[None, :, None] + 14.7) / 3.3) ** 2 + ((Z[None, None, :] - 29.8) / 8) ** 2) - 1) * 3.3), .5)
# floors
f1, f2, f3 = noise2(3.2, 11), noise2(1.15, 12), noise2(.45, 13); hall = ((gx - 94) / 35) ** 2 + ((gz - 30) / 24) ** 2 < 1.15; room = ((gx - 35) / 11) ** 2 + ((gz - 15) / 8) ** 2; F = nd.gaussian_filter(F, 1.4 / C); G = F + .07 * f1 + .05 * f2 + .02 * f3; G = np.where(room < 1.3, G + (-3.1 + .2 * f1 + .1 * f2 - G) * ss(1.2, .5, room), G)
bed = np.interp(gx, [60, 64, 71, 74, 78, 110, 114, 118, 124, 130], [-18.3, -18.55, -19.32, -20.2, -21.7, -21.6, -20.1, -19.25, -18.9, -18.7]) + .22 * f1 + .1 * f2 + .02 * f3; side = np.abs(gz - 30) / 23; bed += ss(.72, 1.05, side) * 1.3
ri = np.hypot((gx - 101.5) / 6.4, (gz - 32) / 5.2); isle = -18.35 - 1.05 * ri ** 2 - 1.4 * np.maximum(0, ri - 1) + .16 * f1 + .1 * f2; bed = np.where(ri < 2.4, smax(bed, isle, .5), bed)
STONES = [(107.9, 33.2, .95), (109.7, 33.6, .8), (111.5, 34.5, .9), (113.2, 34.4, .75), (114.9, 35.3, .95), (116.7, 35.6, .85)]
shelf = np.min([np.hypot(gx - s[0], gz - s[1]) for s in STONES], axis=0); bed = np.maximum(bed, -19.72 - .9 * np.maximum(0, shelf - 1.6))
for i, (x, z, q) in enumerate(STONES): e = np.hypot((gx - x), (gz - z) * 1.12) / q + .12 * f2; bed = np.where(e < 1.6, smax(bed, -19.13 - .05 * i % .07 - .06 * e ** 2 - 1.3 * np.maximum(0, e - .82) ** .8, .1), bed)
G = np.where(hall & (gx > 58), bed, G)
# the old mine: a square gallery cut by hand out of the hall of teeth, a store room, and a window over the lake
MINE = [(33.6, 9.6, -3.12, 1.5, 2.7), (33.9, 5.2, -3.14, 1.35, 2.45), (37.4, 1.2, -3.16, 1.35, 2.45), (45.5, -2, -3.2, 1.35, 2.45), (54, -3.6, -3.24, 1.35, 2.45), (61.5, -3, -3.28, 1.5, 2.6), (66, -1.4, -3.3, 3.9, 3.3), (68.6, 3.6, -3.3, 1.3, 2.5), (71.2, 9, -3.3, 1.5, 2.6), (73, 14.2, -3.3, 1.7, 2.9)]
dm = np.full(gx.shape, 1e9, np.float32); fm = np.full(gx.shape, -3.2, np.float32); wm_ = np.full(gx.shape, 1.3, np.float32)
for a, b in zip(MINE[:-1], MINE[1:]):
    dx, dz = b[0] - a[0], b[1] - a[1]; t = np.clip(((gx - a[0]) * dx + (gz - a[1]) * dz) / (dx * dx + dz * dz), 0, 1); d = np.hypot(gx - a[0] - dx * t, gz - a[1] - dz * t); f, w, h = [np.float32(a[i] + (b[i] - a[i]) * (t if abs(a[3] - b[3]) < 1 else np.clip((t - (.62 if b[3] > a[3] else 0)) / .38, 0, 1))) for i in (2, 3, 4)]; m = d < dm; fm[m] = f[m]; wm_[m] = w[m]; dm = np.minimum(dm, d)
    s = slice(int(max(0, (min(a[0], b[0]) - 6 - LO[0]) / C)), int((max(a[0], b[0]) + 6 - LO[0]) / C)); cy = (f + h * .5)[s][:, None, :]; e = (np.abs((d / w)[s][:, None, :]) ** 5 + np.abs((Y[None, :, None] - cy) / (h * .5)[s][:, None, :]) ** 5) ** .2; D[s] = smin(D[s], np.float32((e - 1) * np.minimum(w, h * .5)[s][:, None, :] + .12 * n2[s]), .12)
G = np.where((dm < wm_ + .7) & (gz < 13.2) & ~((gx < 35.6) & (gz > 8.2)), fm + .025 * f2 + .012 * f3, G); way = np.minimum(way, dm)
ledge = (gx > 57) & (gx < 66.5) & (np.abs(gz - 26.2) < 9)
D = smax(D, np.float32(G)[:, None, :] - Y[None, :, None], .35)
# the ledge above the drop: rock that sticks out of the wall into the great dark
lx = (X[:, None, None] - 58) / 5.6; lz = (Z[None, None, :] - 26.2) / 3.5; ly = (Y[None, :, None] + 6.05) / 1.5; sh = np.float32((np.sqrt(np.abs(lx) ** 3 + np.abs(lz) ** 3 + np.abs(ly) ** 3 + 1e-6) ** (2 / 3) - 1) * 1.5) + .22 * n1 + .16 * n2; D = smax(D, -sh, .4); lt = np.float32(np.where(np.hypot((gx - 58) / 5.3, (gz - 26.2) / 3.1) < 1, -4.58 + .04 * f2, -99))
del lx, ly, lz, sh, n1, n2
cid = lambda x, z: (int((x - LO[0]) / C), int((z - LO[2]) / C)); yi = lambda y: int((y - LO[1]) / C)
def roof(x, z, y0):
    i, k = cid(x, z); c = D[i, :, k]; j = yi(y0); 
    while j < N[1] - 1 and c[j] < 0: j += 1
    return LO[1] + j * C if j < N[1] - 1 else None
calc = np.full(N, 9., np.float32)
def carve(x, z, y0, y1, r, f, k):      # f(px, py, pz) -> distance to the new stone (negative inside)
    a = np.maximum(0, ((np.array([x - r, y0, z - r]) - LO) / C).astype(int)); b = np.minimum(N, ((np.array([x + r, y1, z + r]) - LO) / C).astype(int) + 2)
    if (b <= a).any(): return
    s = tuple(slice(a[i], b[i]) for i in range(3)); q = np.float32(f(X[s[0]][:, None, None], Y[s[1]][None, :, None], Z[s[2]][None, None, :])); D[s] = smax(D[s], -q, k); calc[s] = np.minimum(calc[s], q)
def tite(x, z, yc, L, r0, k=.22):
    p, q, bx, bz = rng.uniform(0, 6.28), rng.uniform(4, 8), rng.normal(0, .03) * L, rng.normal(0, .03) * L
    def f(px, py, pz):
        t = (yc - py) / L; u = np.clip(t, 0, 1); rad = r0 * (.88 * (1 - u) ** 1.2 + .1 * (1 - u) + .025) * (1 + .1 * np.sin(py * q + p) * (1 - u)) + np.maximum(0, -t) * L * .6; h = np.hypot(px - x - bx * u ** 2, pz - z - bz * u ** 2); d = (h - rad) * .96; return np.maximum(d, np.where(t > 1, np.hypot(h, (t - 1) * L), -9))
    carve(x, z, yc - L - .3, yc + r0 * 1.2, r0 * 1.9 + .3 + abs(bx) + abs(bz), f, k)
def mite(x, z, yf, L, r0, k=.22):
    p, q = rng.uniform(0, 6.28), rng.uniform(3, 6)
    def f(px, py, pz):
        t = (py - yf) / L; u = np.clip(t, 0, 1); rad = r0 * (.45 * (1 - u) + .55 * np.sqrt(np.maximum(0, 1 - u ** 3))) * (1 + .13 * np.sin(py * q * 1.6 + p)) + np.exp(-np.maximum(0, py - yf) / .22) * r0 * .7; h = np.hypot(px - x, pz - z); return np.maximum((h - rad) * .9, (t - 1) * L * .8)
    carve(x, z, yf - .6, yf + L + .4, r0 * 2 + .5, f, k)
def column(x, z, yf, yc, r0):
    p, H = rng.uniform(0, 6.28), yc - yf
    def f(px, py, pz):
        t = np.clip((py - yf) / H, 0, 1); an = np.arctan2(pz - z, px - x); rad = r0 * (1 + .9 * (2 * t - 1) ** 4 + .12 * np.sin(py * 3.1 + p) + .07 * np.sin(an * 9 + p + py * .4) + .05 * np.sin(py * 9)); return (np.hypot(px - x, pz - z) - rad) * .85
    carve(x, z, yf - .6, yc + .8, r0 * 2.4 + .4, f, .4)
def flow(x, z, yt, yb, r0, r1, nx, nz):      # a waterfall of stone down a wall
    yt = (roof(x, z, yb + 1.4) or yt) + .3; H = yt - yb; p = rng.uniform(0, 6.28)
    def f(px, py, pz):
        t = np.clip((yt - py) / H, 0, 1); an = np.arctan2(pz - z, px - x); step = (t * 5 + .15 * np.sin(an * 3 + p)) % 1; rad = (r0 * (1 + .7 * np.maximum(0, .16 - t) / .16) + (r1 - r0) * t ** 1.7) * (1 + .055 * np.sin(an * 21 + p + t * 3) + .05 * np.sin(an * 9 - p)) + .2 * step ** 2.2; return np.maximum((np.hypot(px - x, pz - z) - rad) * .8, py - yt - .3 * np.sqrt(np.maximum(0, 1 - np.hypot(px - x, pz - z) / (r0 + .01))))
    carve(x, z, yb - .8, yt + .8, r1 * 1.4 + .4, f, .5)
drip = []; cl = lambda x, z: .5 + .5 * np.sin(x * .9 + 1.3 * np.sin(z * .7)) * np.cos(z * 1.1 + np.sin(x * .5))
print('formations')
def block(x, z, yf, r):      # a fallen stone: a lump cut by flat faces
    n = rng.normal(size=(11, 3)); n /= np.linalg.norm(n, axis=1)[:, None]; e = r * rng.uniform(.62, 1, 11); sq = rng.uniform(.6, .9)
    def f(px, py, pz):
        a, b, c = px - x, (py - yf - r * .25) / sq, pz - z; d = -9 + 0 * (a + b + c)
        for i in range(11): d = np.maximum(d, a * n[i, 0] + b * n[i, 1] + c * n[i, 2] - e[i])
        return d * .85
    carve(x, z, yf - r * 1.1, yf + r * 1.4, r * 1.25, f, .06)
def along(P, n, lo, hi, r0, r1):
    P = np.array(P); 
    for i in range(n):
        j = rng.integers(1, len(P) - 1); t = rng.random(); a, b = P[j - 1], P[j]; p = a + (b - a) * t; d = np.array([a[1] - b[1], b[0] - a[0]]); d /= np.hypot(*d); s = rng.choice([-1, 1]) * p[3] * rng.uniform(lo, hi); x, z = p[0] + d[0] * s, p[1] + d[1] * s
        if p[3] < 1 or 43 < x < 57: continue
        block(x, z, G[cid(x, z)], rng.uniform(r0, r1) * (1.5 if rng.random() < .12 else 1))
along(A[1:9], 46, .55, 1.0, .1, .34); along(B, 90, .55, 1.0, .1, .36)
for i in range(170):
    a = rng.uniform(0, 6.28); q = rng.uniform(.72, .99); x, z = 94 + 34 * q * np.cos(a), 30 + 23 * q * np.sin(a); r = rng.uniform(.25, .8) * (2.1 if rng.random() < .16 else 1)
    if way[cid(x, z)] < r + 1.3 or (x < 76 and abs(z - 27) < 3 + r) or (x > 112 and abs(z - 36) < 3 + r): continue
    block(x, z, G[cid(x, z)], r)
for x, z, r in [(66.5, 22.6, 1.1), (68.2, 32.4, .9), (64.6, 31.6, 1.5), (70.6, 21.4, .7), (72.5, 33.6, 1.2), (97.4, 34.6, .8), (105, 29.4, .7), (103.8, 35.6, .5), (98, 28.6, .45), (119.5, 41, 1.3), (121, 32.6, 1.2)]: block(x, z, G[cid(x, z)], r)
for i in range(900):      # the hall of teeth
    x, z = 35 + rng.uniform(-10.5, 10.5), 15 + rng.uniform(-6.8, 6.8); a, b = cid(x, z); w = way[a, b]; yf = G[a, b]
    if ((x - 35) / 10.8) ** 2 + ((z - 15) / 7) ** 2 > 1 or rng.random() > .2 + .8 * cl(x, z): continue
    yc = roof(x, z, yf + 1.2)
    if yc is None: continue
    big = rng.random() < .2; L = rng.uniform(1.2, 3.6) if big else rng.uniform(.25, 1.3); r0 = L * rng.uniform(.085, .14) + .06
    if w < 1.7: L = min(L, yc - yf - 2.35)
    L = min(L, (yc - yf) * .8)
    if L < .25: continue
    tite(x, z, yc, L, r0); drip.append((x, yc - L, z, yf))
    if big and w > 1.75 and rng.random() < .75: mite(x + rng.normal(0, .04), z + rng.normal(0, .04), yf, min(rng.uniform(.4, 1.7), (yc - yf - L) * .8), r0 * rng.uniform(1.1, 1.7))
for x, z, q in [(30.5, 9.8, .34), (33.4, 20.3, .42), (38.6, 10.4, .5), (40.2, 21, .36), (36.4, 9, .26), (28.8, 18.3, .3), (43, 13.4, .34), (34.6, 20.9, .24)]:
    yf = G[cid(x, z)]; yc = roof(x, z, yf + 1); 
    if yc: column(x, z, yf, yc, q)
flow(26.6, 9, 1.2, -3.2, .5, 2.3, 1, 1); flow(44.2, 22.4, 1.4, -3.5, .4, 1.9, -1, -1); flow(38, 7.4, 2, -3.2, .6, 2.2, 0, 1)
for i in range(2600):      # the great hall: long ones over the water, and a forest of them round the edges
    x, z = 94 + rng.uniform(-33, 33), 30 + rng.uniform(-22, 22); e = ((x - 94) / 33) ** 2 + ((z - 30) / 22) ** 2
    if e > 1 or rng.random() > .12 + .88 * cl(x * .35, z * .35) or np.hypot(x - hx - .5, z - hz) < 4 or (x < 70 and abs(z - 27) < 3.5): continue
    yf = G[cid(x, z)]; yc = roof(x, z, max(yf, LAKE) + 1.5)
    if yc is None or yc - LAKE < 3: continue
    big = rng.random() < .16; L = min(rng.uniform(2.8, 9) if big else rng.uniform(.5, 2.8), (yc - LAKE) * .56); r0 = L * rng.uniform(.075, .125) + .08; tite(x, z, yc, L, r0, .3); drip.append((x, yc - L, z, max(yf, LAKE)))
    if big and e > .55 and (yf > LAKE - .8) and way[cid(x, z)] > 2.4: mite(x, z, yf, rng.uniform(.8, 3.4), r0 * rng.uniform(1.2, 1.9), .3)
for x, z, q in [(66, 13.5, .8), (72.5, 48, .95), (84, 50.6, .7), (110, 12, .9), (120, 47.6, .85), (121.5, 22, .7), (90, 10.4, .75)]:
    yf = G[cid(x, z)]; yc = roof(x, z, max(yf, LAKE) + 1.5)
    if yc: column(x, z, yf, yc, q)
flow(62.5, 38.5, -6, -18.8, 1, 4.4, 1, -1); flow(122.5, 30, -9, -19.2, .8, 3.6, -1, 0); flow(80, 52.4, -5, -21, 1, 4.6, 0, -1); flow(104, 8.6, -4, -21, 1.2, 4.4, 0, 1); flow(64.5, 19, -7, -18.8, .7, 3, 1, 1)
for i in range(260):      # the little room and the painted room keep a few
    x, z = [(143.4 + rng.uniform(-5.5, 5.5), 44.4 + rng.uniform(-5, 5)), (161 + rng.uniform(-3, 2), 30 + rng.uniform(-7, 7))][i % 2]; a, b = cid(x, z); yf = G[a, b]; yc = roof(x, z, yf + 1.3)
    if yc is None or yc - yf < 2.9 or rng.random() > .3 + .6 * cl(x, z): continue
    L = min(rng.uniform(.2, 1.1), yc - yf - 2.4); tite(x, z, yc, L, L * .12 + .05); drip.append((x, yc - L, z, yf))
# shut the two ends far outside, and the top of the chimney
D[0] = D[-1] = 1; D[:, 0] = D[:, -1] = 1; D[:, :, 0] = D[:, :, -1] = 1
lab, n = nd.label(D < 0); keep = lab[cid(30, 13.4)[0], yi(-1.5), cid(30, 13.4)[1]]; D[(lab != keep) & (D < 0)] = .3; sol, n = nd.label(D > 0); big = np.argmax(np.bincount(sol.ravel())[1:]) + 1; print('loose stones', n - 1); D[(sol != big) & (D > 0)] = -.3; del lab, sol
D[np.abs(D) < 1e-4] = 1e-4; V, T, _, _ = measure.marching_cubes(D, 0); V = V * C + LO; print('surface', len(V), len(T))
# the floor he walks on, 20 cm apart
fc = .2; fx = np.arange(LO[0], HI[0], fc); fz = np.arange(LO[2], HI[2], fc); H = np.full((len(fx), len(fz)), -99., np.float32); M = np.zeros(H.shape, np.uint8); top = np.full(H.shape, 0, np.float32)
for i, x in enumerate(fx):
    for k, z in enumerate(fz):
        a, b = cid(x, z); g = max(G[a, b], lt[a, b] if x < 64 else -99); c = D[a, :, b]; j = yi(g + .75)
        if j >= N[1] - 2 or c[j] >= 0: H[i, k] = g; continue
        while j > 0 and c[j] < 0: j -= 1
        H[i, k] = LO[1] + C * (j + c[j] / (c[j] - c[j + 1])); q = yi(g + .75)
        while q < N[1] - 1 and c[q] < 0: q += 1
        top[i, k] = LO[1] + q * C - H[i, k]; M[i, k] = top[i, k] > 1.15
np.savez(out, V=np.float32(V), T=np.uint32(T), H=H, M=M, top=top, D=np.float16(D[::1]), calc=np.float16(np.minimum(calc, 9)), lo=LO, C=C, fc=fc, drip=np.float32(drip), way=way, G=G, A=np.array(A), B=np.array(B), mine=np.array(MINE), stones=np.array(STONES)); print('floor', M.mean(), 'drips', len(drip))
