# Makes the mountains on the horizon: three islands of steep rock, cut by simulated rain and falling stones.
# python3 tools/far.py [preview folder]  ->  assets/far0-2.webp (slope east, slope south, how open to the sky; alpha: where snow and rubble gather) and assets/far.png (heights)
import numpy as np, sys, os, re
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); src = open(HERE + '/terrain.py').read(); exec(src[:src.index('\nM = 512;')])
def talus(h, cell, lim, n):                       # loose stone slides until the slope can hold it
    for _ in range(n):
        d = np.zeros_like(h)
        for ax, s in ((0, 1), (0, -1), (1, 1), (1, -1)):
            q = np.roll(h, s, ax); e = np.maximum(0, h - q - lim * cell) * .12; d -= e; d += np.roll(e, -s, ax)
        h += d
    return h
def sky(h, cell):                                 # how much open sky each spot sees, from eight directions
    n = h.shape[0]; o = np.zeros_like(h)
    for a in range(8):
        dx, dy = np.cos(a * np.pi / 4), np.sin(a * np.pi / 4); m = np.zeros_like(h)
        for r in (2, 4, 7, 12, 20, 34, 56): m = np.maximum(m, (np.roll(np.roll(h, -int(round(dy * r)), 0), -int(round(dx * r)), 1) - h) / (r * cell))
        o += 1 - m / np.sqrt(1 + m * m)
    return o / 8
def flow(h, cell, seed):                          # where things that slide down end up passing: gullies and fans
    n = h.shape[0]; f = np.zeros_like(h); r = np.random.default_rng(seed); gy, gx = np.gradient(blur(h, 1.2), cell)
    for _ in range(14):
        m = 60000; x = r.random(m) * (n - 3) + 1; y = r.random(m) * (n - 3) + 1; vx = np.zeros(m); vy = np.zeros(m)
        for _ in range(70):
            i, j = x.astype(int), y.astype(int); vx = vx * .5 - gx[j, i]; vy = vy * .5 - gy[j, i]; l = np.hypot(vx, vy) + 1e-6; x = np.clip(x + vx / l, 1, n - 2); y = np.clip(y + vy / l, 1, n - 2); np.add.at(f, (y.astype(int), x.astype(int)), 1)
    return np.log1p(f)
def ridge_line(X, Z, pts, w):                     # distance to a crooked crest, and how high the crest is there
    best = np.full(X.shape, 1e9); hh = np.zeros(X.shape)
    for (x0, z0, h0), (x1, z1, h1) in zip(pts, pts[1:]):
        dx, dz = x1 - x0, z1 - z0; t = np.clip(((X - x0) * dx + (Z - z0) * dz) / (dx * dx + dz * dz), 0, 1); d = np.hypot(X - x0 - dx * t, Z - z0 - dz * t); q = h0 + (h1 - h0) * t - d * w; q = np.where(d < 90, h0 + (h1 - h0) * t - (d * d / 180 + 45) * w, q); m = q > hh; hh = np.where(m, q, hh); best = np.where(m, d, best)
    return hh, best
SHAPES = [ # crests: x, z, height
    dict(seed=101, w=.86, crests=[[(-900, 180, 120), (-420, 60, 420), (0, 0, 830), (360, -160, 470), (860, -260, 160)], [(0, 0, 830), (90, 380, 430), (240, 860, 90)], [(-420, 60, 420), (-560, -420, 260), (-640, -800, 60)]]),
    dict(seed=211, w=.8, crests=[[(-980, 60, 90), (-620, 20, 520), (-300, 110, 400), (0, -20, 700), (280, 60, 520), (520, -40, 640), (940, 90, 130)], [(0, -20, 700), (-60, -430, 330), (60, -840, 60)], [(520, -40, 640), (560, 420, 260), (500, 780, 50)], [(-620, 20, 520), (-700, 450, 170)]]),
    dict(seed=307, w=.95, crests=[[(-1080, -240, 200), (-800, -120, 430), (-560, -170, 330), (-300, 0, 560), (-60, -60, 460), (180, 40, 640), (430, -30, 500), (700, 110, 560), (1040, 160, 210)], [(180, 40, 640), (260, 430, 240)], [(-300, 0, 560), (-330, -400, 240)], [(700, 110, 560), (760, -280, 220)]])]
M = 512; C = S * 2; ax = (np.arange(M) - M / 2) * C; out = []; pre = sys.argv[1] if len(sys.argv) > 1 else None
for n_, s in enumerate(SHAPES):
    X, Z = np.meshgrid(ax, ax); sd = s['seed']; wx = fbm(M, 4, 5, sd) * 150; wz = fbm(M, 4, 5, sd + 10) * 150; h = np.zeros((M, M))
    for c in s['crests']: q, _ = ridge_line(X + wx, Z + wz, c, s['w']); h = np.maximum(h, q)
    rg = fbm(M, 5, 6, sd + 20, True, .52, 110); sp = fbm(M, 9, 4, sd + 40, True, .5, 70); h = h * (.8 + .16 * rg + .08 * sp) + (70 * (rg - .5) + 46 * (sp - .45)) * smooth(10, 160, h); R = np.hypot(X, Z); h = h * smooth(1480, 1180, R) + 30 * smooth(1350, 900, R) * smooth(0, 60, h) - 26 * (1 - smooth(4, 60, h))
    h = erode(h, C, 170000, 50, sd + 1, .55); h = talus(h, C, 1.5, 24); h = up(h); XX, ZZ = np.meshgrid((np.arange(N) - N / 2) * S, (np.arange(N) - N / 2) * S)
    h += (fbm(N, 22, 5, sd + 30, True, .55, 40) - .5) * 30 * smooth(20, 260, h); h += (fbm(N, 60, 4, sd + 50, True, .55, 14) - .5) * 9 * smooth(60, 300, h); h = erode(h, S, 110000, 30, sd + 2, .45); h = talus(h, S, 2.0, 6)
    gy, gx = np.gradient(h, S); l = np.sqrt(1 + gx * gx + gy * gy); o = sky(h, S); f = flow(h, S, sd + 3); f = np.clip(f / np.percentile(f, 99.5), 0, 1); cur = blur(h, 5) - h; dep = np.clip(.5 + cur * .11 + (f - .45) * .5, 0, 1)
    a = np.stack([-gx / l * .5 + .5, -gy / l * .5 + .5, np.clip(o, 0, 1), .08 + .92 * dep], -1); Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8), 'RGBA').save(HERE + '/../assets/far%d.webp' % n_, quality=80, alpha_quality=70, method=6, exact=True)
    out.append(h[::4, ::4]); print(n_, 'height', round(h.max()), 'steep', round(float(np.percentile(np.hypot(gx, gy)[h > 20], 90)), 2), os.path.getsize(HERE + '/../assets/far%d.webp' % n_) // 1024, 'KB', flush=True)
    if pre: # what it looks like from the sea
        L = np.array([-.62, .42, .66]); L = L / np.linalg.norm(L); sh = np.clip(-gx / l * L[0] + L[1] / l - gy / l * L[2], 0, 1); W = 900; im = np.zeros((420, W, 3)) + np.array([.5, .6, .75]); hz = np.full(W, 419)
        for d in range(1700, 5200, 4):
            z = 1500 + 1700 - d; 
            if not -1530 < z < 1530: continue
            px = (np.arange(W) - W / 2) / 700 * d; i = np.clip((px / S + N / 2).astype(int), 0, N - 1); j = int(z / S + N / 2); y = (330 - (h[j, i] - 60) / d * 700).astype(int); ok = (np.abs(px) < 1530) & (h[j, i] > 0)
            sl = l[j, i]; sn = smooth(210, 330, h[j, i] + (dep[j, i] - .5) * 260 - (o[j, i] - .7) * -80) * smooth(2.1, 1.35, sl - (dep[j, i] - .5) * .9); rock = np.array([.2, .185, .17])[None] * (.75 + .5 * dep[j, i][:, None]); low = np.array([.05, .075, .035])[None]; g = smooth(1.5, 1.25, sl) * smooth(260, 150, h[j, i]); col = rock * (1 - g[:, None]) + low * g[:, None]; col = col * (1 - sn[:, None]) + np.array([.8, .84, .9])[None] * sn[:, None]; col = col * ((sh[j, i][:, None] * np.array([2.3, 1.9, 1.5])) + np.array([.42, .52, .7]) * o[j, i][:, None])
            for x in np.nonzero(ok & (y < hz))[0]: im[max(0, y[x]):hz[x], x] = col[x]; hz[x] = max(0, y[x])
        Image.fromarray((np.clip(im, 0, 1) ** .45 * 255).astype(np.uint8)).save(pre + '/far%d.png' % n_)
H = np.concatenate(out, 0); q = np.clip((H + 64) * 32, 0, 65535).astype(np.uint16); Image.fromarray(np.stack([q >> 8, q & 255, q * 0], -1).astype(np.uint8), 'RGB').save(HERE + '/../assets/far.png', optimize=True); print('far.png', H.shape, os.path.getsize(HERE + '/../assets/far.png') // 1024, 'KB')
