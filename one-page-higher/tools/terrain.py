# Makes the first mountain: an island with a snowy peak, worn down by simulated rain, with flat ground for the climbs and a smooth run for the skis.
# python3 tools/terrain.py   ->  assets/land.png (height in red and green), assets/land.json
import numpy as np, json, os
from PIL import Image
N, S = 1024, 3.0; rs = np.random.default_rng(7); HERE = os.path.dirname(os.path.abspath(__file__)) + '/../assets/'
def noise(n, cells, seed):                       # smooth tiling noise
    r = np.random.default_rng(seed); g = r.random((cells, cells)) * 2 - 1; t = np.arange(n) / n * cells; i = t.astype(int); f = t - i; f = f * f * f * (f * (f * 6 - 15) + 10); a = i % cells; b = (i + 1) % cells
    top = g[a][:, a] * (1 - f)[None] + g[a][:, b] * f[None]; bot = g[b][:, a] * (1 - f)[None] + g[b][:, b] * f[None]; return top * (1 - f)[:, None] + bot * f[:, None]
def turned(n, c, seed, ang, wx=0, wz=0):          # noise read at an angle, so ridges never line up with the grid
    m = 1024; q = noise(m, max(4, int(c * 1.6)), seed); t = (np.arange(n) / n - .5) * m / 1.6; X, Z = np.meshgrid(t, t); X = X + wx; Z = Z + wz; a, b = np.cos(ang), np.sin(ang); x = (X * a - Z * b) % m; z = (X * b + Z * a) % m; i = x.astype(int); j = z.astype(int); u = x - i; v = z - j; i2 = (i + 1) % m; j2 = (j + 1) % m; return (q[j, i] * (1 - u) + q[j, i2] * u) * (1 - v) + (q[j2, i] * (1 - u) + q[j2, i2] * u) * v
def fbm(n, c, o, seed, ridge=False, gain=.5, warp=0):
    s = np.zeros((n, n)); a = 1; w = 1; wx = turned(n, 3, seed + 90, .7) * warp; wz = turned(n, 3, seed + 91, 1.9) * warp
    for k in range(o):
        q = turned(n, c * 2 ** k, seed + k, .6 + k * 1.13, wx, wz)
        if ridge: q = 1 - np.abs(q) * 1.7; q = q * q * np.clip(w, 0, 1); w = q * 1.6; s += a * q
        else: s += a * q
        a *= gain
    return s
def blur(h, r):
    k = np.fft.fftfreq(h.shape[0]); g = np.exp(-2 * (np.pi * r) ** 2 * (k[:, None] ** 2 + k[None] ** 2)); return np.real(np.fft.ifft2(np.fft.fft2(h) * g))
def smooth(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def erode(h, cell, drops, steps, seed, power=1.0):
    n = h.shape[0]; r = np.random.default_rng(seed)
    for _ in range(drops // 24000):
        m = 24000; x = r.random(m) * (n - 3) + 1; y = r.random(m) * (n - 3) + 1; dx = np.zeros(m); dy = np.zeros(m); v = np.ones(m); w = np.ones(m); s = np.zeros(m); on = np.ones(m, bool)
        for _ in range(steps):
            i = x.astype(int); j = y.astype(int); u = x - i; q = y - j; a, b, c, d = h[j, i], h[j, i + 1], h[j + 1, i], h[j + 1, i + 1]; gx = (b - a) * (1 - q) + (d - c) * q; gy = (c - a) * (1 - u) + (d - b) * u; h0 = a * (1 - u) * (1 - q) + b * u * (1 - q) + c * (1 - u) * q + d * u * q
            dx = dx * .1 - gx * .9; dy = dy * .1 - gy * .9; l = np.hypot(dx, dy) + 1e-9; dx /= l; dy /= l; nx = x + dx; ny = y + dy; on &= (nx > 1) & (ny > 1) & (nx < n - 3) & (ny < n - 3) & (h0 > -4); nx = np.where(on, nx, x); ny = np.where(on, ny, y)
            i2 = nx.astype(int); j2 = ny.astype(int); u2 = nx - i2; q2 = ny - j2; h1 = h[j2, i2] * (1 - u2) * (1 - q2) + h[j2, i2 + 1] * u2 * (1 - q2) + h[j2 + 1, i2] * (1 - u2) * q2 + h[j2 + 1, i2 + 1] * u2 * q2; dh = h1 - h0
            cap = np.maximum(-dh / cell, .012) * v * w * 5 * power; dep = np.where(dh > 0, np.minimum(dh, s), np.where(s > cap, (s - cap) * .3, 0)); er = np.where((dh <= 0) & (s <= cap), np.minimum((cap - s) * .3, -dh), 0); ch = np.where(on, dep - er, 0); s -= ch
            for jj, ii, ww in ((j, i, (1 - u) * (1 - q)), (j, i + 1, u * (1 - q)), (j + 1, i, (1 - u) * q), (j + 1, i + 1, u * q)): np.add.at(h, (jj, ii), ch * ww)
            v = np.sqrt(np.maximum(0, v * v - dh / cell * .6 + .01)); v = np.minimum(v, 3); w *= .985; x, y = nx, ny
    return h
def up(h): n = h.shape[0]; t = np.linspace(0, n - 1.001, n * 2); i = t.astype(int); f = t - i; a = h[i] * (1 - f)[:, None] + h[i + 1] * f[:, None]; return a[:, i] * (1 - f)[None] + a[:, i + 1] * f[None]

M = 512; ax = (np.arange(M) - M / 2) * S * 2; X, Z = np.meshgrid(ax, ax); wx = fbm(M, 3, 4, 21) * 120; wz = fbm(M, 3, 4, 31) * 120; R = np.hypot(X + wx * .9, (Z + wz * .9) * .98); T = np.arctan2(X, Z)
coast = 1010 + 90 * np.sin(T * 3 + 1.1) + 60 * np.sin(T * 5 + 2.2) + 80 * fbm(M, 5, 4, 41); k = np.clip(1 - R / coast, 0, 1); ridge = fbm(M, 3, 6, 51, True, .5, 130); fine = fbm(M, 9, 5, 61, True, .5, 60)
h = 560 * k ** 1.5 * (.6 + .4 * ridge) + 120 * k ** .7 * (ridge - .6) + 26 * fine * smooth(.02, .4, k) + 34 * smooth(0, .05, k) - 34 * smooth(0, .12, R / coast - 1) - 6
h += 150 * np.exp(-(np.hypot(X + wx * .1, Z + wz * .1) / 95) ** 1.2)      # the summit
h = erode(h, S * 2, 330000, 46, 3); h = up(h); X, Z = np.meshgrid((np.arange(N) - N / 2) * S, (np.arange(N) - N / 2) * S)
h += fbm(N, 40, 4, 71, True) * 5 * smooth(10, 120, h) - 2; h = erode(h, S, 260000, 34, 4, .8)
at = lambda x, z: float(h[int(np.clip(round(z / S + N / 2), 0, N - 1)), int(np.clip(round(x / S + N / 2), 0, N - 1))])
pk = np.unravel_index(np.argmax(np.where(np.hypot(X, Z) < 200, h, 0)), h.shape); peak = [float(X[pk]), float(Z[pk]), float(h[pk])]
# --- the ski run: a wandering line from the summit toward the sunset in the west, with a steady fall
P = np.array([[peak[0] - 14, peak[1] - 12], [-80, -80], [-170, -40], [-230, 90], [-340, 130], [-430, 10], [-470, -140], [-590, -190], [-690, -90], [-740, 60], [-850, 110], [-930, 20], [-985, -20]], float)
def spline(P, n):
    out = []; Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    for i in range(1, len(Q) - 2):
        t = np.linspace(0, 1, n, endpoint=False)[:, None]; a, b, c, d = Q[i - 1:i + 3]; out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])
L = spline(P, 40); d = np.r_[0, np.cumsum(np.hypot(*np.diff(L, axis=0).T))]; n = int(d[-1] / 4); s = np.linspace(0, d[-1], n); L = np.c_[np.interp(s, d, L[:, 0]), np.interp(s, d, L[:, 1])]
t = s / s[-1]; top = peak[2] - 6; prof = top * (1 - t) ** 1.12 * (1 - .06 * np.sin(t * np.pi)) + 2.6 * t; prof += 5.5 * np.sin(t * np.pi * 9) * smooth(.03, .12, t) * (1 - smooth(.8, .95, t)) * .8; prof = np.minimum.accumulate(prof - np.arange(n) * .02) + np.arange(n) * .02
best = np.full(h.shape, 1e9); hh = np.zeros(h.shape); al = np.zeros(h.shape)
for i in range(n):
    x, z = L[i]; a = int((x + N / 2 * S) / S); b = int((z + N / 2 * S) / S); q = 34; ys = slice(max(0, b - q), min(N, b + q)); xs = slice(max(0, a - q), min(N, a + q)); D = np.hypot(X[ys, xs] - x, Z[ys, xs] - z); m = D < best[ys, xs]; best[ys, xs][m] = D[m]; hh[ys, xs][m] = prof[i]; al[ys, xs][m] = i
hh = np.where(best < 90, hh, h); hb = blur(np.where(best < 1e8, hh, h), 1.6); bowl = hb + np.clip(best / 26, 0, 3) ** 2 * 3.2; h = bowl * (1 - smooth(16, 88, best)) + h * smooth(16, 88, best)
# --- three walls to climb, all facing south
for zc, half, cx, amp in ((206, 330, -20, 13), (1160, 150, -150, 9)):       # a long band of cliffs, so the climb is the only way up
    line = Z - zc - 16 * np.sin(X * .017 + 1) * smooth(24, 90, np.abs(X + 40 if zc == 206 else X + 150)); w = smooth(half, half * .55, np.abs(X - cx)); h += w * amp * (np.where(line < 0, 1, -1) * smooth(0, 5, np.abs(line)) * (1 - smooth(14, 120 if zc == 206 else 60, np.abs(line))))
sites = []; HT = 24
for name, x, z in (('shore', -150, 0), ('middle', -40, 0), ('crown', peak[0] + 4, 0)):
    if name == 'shore': zs = np.arange(500, 1200, S); z = float(next(v for v in zs if at(x, v) < 14)); base = 9.0
    elif name == 'middle': zs = np.arange(200, 800, S); z = 206.0; base = 214.0
    else: z = peak[1] + 15; base = peak[2] - HT - 1.5
    lx = X - x; lz = Z - z; wide = smooth(62, 26, np.abs(lx)); front = base - np.clip(lz - 7, 0, 99) * (.55 if name == 'crown' else .32) + .5 * fbm(N, 60, 3, 91); back = base + HT + np.clip(-lz - 5, 0, 99) * (-.12 if name == 'crown' else .28); g = np.where(lz > -3, front, back); ww = wide * smooth(-34 if name != 'crown' else -16, -10, lz) * smooth(46, 16, lz); h = h * (1 - ww) + g * ww; sites.append(dict(name=name, x=float(x), z=float(z), base=float(base), top=float(base + HT)))
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from trail import journey; h, trails, places, way, sand = journey(h, X, Z, S, sites, L); q = np.zeros((N, N, 3), np.uint8); q[..., 0] = np.clip(255 - way * 12, 0, 255); q[..., 1] = np.clip(sand * 255, 0, 255); q[..., 2] = np.clip(255 * max(0, 1), 0, 255) * 0; Image.fromarray(q).save(HERE + 'way.png', optimize=True)
h = np.maximum(h, -40); lo, hi = -40.0, float(np.ceil(h.max() + 1)); v = np.round((h - lo) / (hi - lo) * 65535).astype(np.uint32); im = np.zeros((N, N, 3), np.uint8); im[..., 0] = v >> 8; im[..., 1] = v & 255; im[..., 2] = np.clip(255 - best * 3, 0, 255); Image.fromarray(im).save(HERE + 'land.png', optimize=True)
json.dump(dict(n=N, cell=S, lo=lo, hi=hi, peak=peak, sites=sites, trail=trails, places=places, run=[[round(float(a), 1), round(float(b), 1), round(float(c), 1)] for (a, b), c in zip(L, prof)], length=float(d[-1])), open(HERE + 'land.json', 'w'))
# --- which way each patch faces, and how high the sun must be before it is lit (the sun always sets in the same place)
g = np.gradient(blur(h, .6), S); nn = np.dstack([-g[1], np.ones_like(h), -g[0]]); nn /= np.linalg.norm(nn, axis=2)[..., None]; sx, sz = np.array([-1, .55]) / np.hypot(1, .55); hor = np.zeros_like(h); J, I = np.mgrid[0:N, 0:N]; q = 2.0
while q < 520:
    i = np.clip(np.round(I + sx * q).astype(int), 0, N - 1); j = np.clip(np.round(J + sz * q).astype(int), 0, N - 1); hor = np.maximum(hor, (h[j, i] - h - .6) / (q * S)); q *= 1.09
hor = np.degrees(np.arctan(blur(hor, 1.0))); im = np.dstack([nn[..., 0] * .5 + .5, nn[..., 2] * .5 + .5, np.sqrt(np.clip(hor, 0, 45) / 45)]); Image.fromarray((im * 255).clip(0, 255).astype(np.uint8)).save(HERE + 'face.webp', quality=93, method=6)
g = np.gradient(h, S); nrm = np.dstack([-g[1], np.ones_like(h), -g[0]]); nrm /= np.linalg.norm(nrm, axis=2)[..., None]; sh = np.clip(nrm @ np.array([-.75, .5, .43]), 0, 1); c = np.where(h[..., None] < 0, [.1, .25, .4], np.where((h[..., None] > 330) & (nrm[..., 1:2] > .7), [.95, .97, 1], np.where(nrm[..., 1:2] < .72, [.5, .45, .4], [.2, .35, .18]))); pv = (np.clip(c * (.25 + .9 * sh[..., None]), 0, 1) * 255).astype(np.uint8)
for x, y in L: pv[int(y / S + N / 2), int(x / S + N / 2)] = [255, 60, 30]
Image.fromarray(pv).save('/tmp/claude-0/s/386481457695/scratchpad/mm/land.png'); print('peak', [round(q) for q in peak], 'run', round(d[-1]), 'm', sites, os.path.getsize(HERE + 'land.png') // 1000, 'KB')
