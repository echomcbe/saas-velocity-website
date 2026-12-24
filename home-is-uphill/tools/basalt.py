# Makes the cliffs of The Stray: columns of black basalt, side by side, broken off at different heights. Tiles in both directions.
# python3 tools/basalt.py  ->  assets/isles/stray/cliff.webp (colour), cliff_n.webp (slope in red and green, depth in blue), crag.webp
import numpy as np
from PIL import Image
def gaussian_filter(a, sd, mode='wrap'):      # smooth, and joined at the edges
    f = np.fft.fftfreq(a.shape[0])[:, None] ** 2 + np.fft.rfftfreq(a.shape[1])[None] ** 2; return np.fft.irfft2(np.fft.rfft2(a) * np.exp(-2 * np.pi ** 2 * sd * sd * f), a.shape)
N = 2048; rng = np.random.default_rng(7); A = 'assets/'
y, x = np.mgrid[0:N, 0:N] / N
def noise(f, seed, fy=None):
    r = np.random.default_rng(seed); fy = fy or f; g = r.random((fy, f)); g = np.pad(g, ((0, 2), (0, 2)), mode='wrap'); u, v = x * f, y * fy; i, j = u.astype(int), v.astype(int); a, b = u - i, v - j; a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b); return (g[j, i] * (1 - a) + g[j, i + 1] * a) * (1 - b) + (g[j + 1, i] * (1 - a) + g[j + 1, i + 1] * a) * b
def fbm(f, seed, o=5): return sum(noise(f * 2 ** k, seed + k) / 2 ** k for k in range(o)) / sum(1 / 2 ** k for k in range(o))
lum = lambda f, s: np.asarray(Image.open(A + f).convert('L').resize((s, s), Image.LANCZOS)).astype(float) / 255
def columns(count, seed, sway):
    r = np.random.default_rng(seed); w = r.uniform(.72, 1.35, count); e = np.concatenate([[0], np.cumsum(w) / w.sum()]); X = (x + sway * (np.sin(6.2832 * (y + .1)) * .5 + np.sin(12.566 * (y + x) + 1) * .25)) % 1; k = np.clip(np.searchsorted(e, X.ravel(), 'right') - 1, 0, count - 1).reshape(X.shape); u = (X - e[k]) / (e[k + 1] - e[k]); H = np.zeros((N, N)); C = np.zeros((N, N)); J = np.zeros((N, N)); T = np.zeros((N, N))
    for c in range(count):
        m = k == c; U = u[m]; Y = y[m]; r1, r2 = sorted(r.uniform(.18, .82, 2)); r2 = max(r2, r1 + .22); d1, d2 = r.uniform(.72, 1, 2); face = np.interp(U, [0, r1, min(r2, .9), 1], [0, d1, d2, 0]) # the sides you can see of one column
        n = r.integers(5, 10); cut = np.sort(r.random(n)); seg = np.searchsorted(cut, Y) % n; step = r.uniform(-.34, .34, n) + (r.random(n) < .22) * -.6; tilt = r.uniform(-.1, .1, n); tone = r.uniform(-.09, .09, n) + r.uniform(-.1, .1)
        H[m] = face * .8 + step[seg] + tilt[seg] * (U - .5); C[m] = tone[seg]; T[m] = r.random()
        crack = np.zeros_like(U)
        for q in cut: d = np.abs((Y - q - (U - .5) ** 2 * r.uniform(-.02, .02) + .5) % 1 - .5); crack = np.maximum(crack, np.exp(-(d * N / 5.) ** 2))
        fine = np.sort(r.random(n * 3))
        for q in fine: d = np.abs((Y - q - (U - .5) ** 2 * .01 + .5) % 1 - .5); crack = np.maximum(crack, .45 * np.exp(-(d * N / 2.6) ** 2) * (np.abs(U - r.random()) < .5))
        J[m] = crack
    edge = np.minimum(u, 1 - u) * (e[k + 1] - e[k]) * N; gap = np.exp(-(edge / 5.) ** 2); return H, C, J, gap, edge, T
H, C, J, gap, edge, T = columns(17, 3, .010)
g1 = lum('rock.webp', N); g1 = g1 - gaussian_filter(g1, 14, mode='wrap'); g2 = lum('cliff.webp', N); g2 = g2 - gaussian_filter(g2, 20, mode='wrap'); wear = fbm(9, 40); chips = np.clip((fbm(26, 60) - .56) * 6, 0, 1) * np.exp(-(edge / 26.) ** 2)
D = H - J * .32 - gap * .5 - chips * .4 + (wear - .5) * .35 + g2 * .42 + g1 * .3; D = gaussian_filter(D, .8, mode='wrap'); low, high = np.percentile(D, [1, 99]); B = np.clip((D - low) / (high - low), 0, 1); B = B * .82 + .12
S = gaussian_filter(D, 1., mode='wrap'); k = 9.; gx = (np.roll(S, -1, 1) - np.roll(S, 1, 1)) * k; gy = (np.roll(S, -1, 0) - np.roll(S, 1, 0)) * k; l = np.sqrt(gx * gx + gy * gy + 1); nx, ny = -gx / l, gy / l
im = np.stack([nx * .5 + .5, ny * .5 + .5, B], -1); print('slope spread', (nx * 127).std().round(1), (ny * 127).std().round(1), 'depth', (B * 255).mean().round(1), (B * 255).std().round(1))
Image.fromarray((np.clip(im, 0, 1) * 255).astype('uint8')).save(A + 'isles/stray/cliff_n.webp', quality=90, method=6)
# the stone: blue-black, browner where it has weathered, grey crusts of lichen, some of it orange near the edges of the tops
v = .335 + C * .75 + g1 * .9 + g2 * .55 + (wear - .5) * .12 - gap * .13 - J * .11 + np.clip(D - np.roll(D, 6, 0), -.2, .3) * .2; v += np.exp(-(edge / 11.) ** 2) * (1 - gap) * .05
col = np.stack([v * 1.03, v * 1.0, v * .97], -1); rust = np.clip((fbm(6, 90) - .5) * 5, 0, 1)[..., None] * (.35 + .5 * T[..., None]); col = col * (1 - rust * .5) + np.stack([v * 1.24, v * 1.0, v * .74], -1) * rust * .5
li = np.clip((fbm(18, 120, 6) - .575) * 9, 0, 1) * np.clip((noise(5, 130) - .35) * 3, 0, 1); li *= (1 - J) * (1 - gap); tint = np.where((noise(7, 140) > .62)[..., None], [.70, .52, .23], [.60, .61, .54]); col = col * (1 - li[..., None] * .62) + tint * (.75 + g1[..., None] * 2 + v[..., None] * .5) * li[..., None] * .62
dirt = np.clip((noise(40, 150, 5) - .62) * 3, 0, 1) * np.clip((noise(8, 151) - .5) * 4, 0, 1); col = col + (np.array([.72, .72, .68]) - col) * (dirt * .4)[..., None]      # where birds have sat above
col = np.clip(col, .03, .95); Image.fromarray((col * 255).astype('uint8')).save(A + 'isles/stray/cliff.webp', quality=86, method=6); Image.fromarray((np.clip(col * 1.12, 0, 1) * 255).astype('uint8')).resize((1024, 1024), Image.LANCZOS).save(A + 'isles/stray/crag.webp', quality=84, method=6); print('colour', (col.reshape(-1, 3).mean(0) * 255).round(1))
