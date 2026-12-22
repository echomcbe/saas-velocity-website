"""Paints the world map from data/world.json. worldmap.py out.jpg [pixels]   Also prints the land area of each region."""
import json, os, sys, numpy as np
from scipy.ndimage import gaussian_filter, distance_transform_edt as edt, map_coordinates
from PIL import Image, ImageDraw, ImageFilter
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data'); W = json.load(open(os.path.join(D, 'world.json'))); N = int(sys.argv[2]) if len(sys.argv) > 2 else 1400; K = 80.; rng = np.random.default_rng(11)
def noise(f, o=4, s=0):
    r = np.zeros((N, N)); a = 1.; t = 0
    for i in range(o):
        n = max(int(f * 2 ** i), 2); g = np.random.default_rng(100 * s + i).random((n + 3, n + 3)); y, x = np.mgrid[0:N, 0:N] / N * n + 1; r += a * map_coordinates(g, [y, x], order=3, mode='nearest'); t += a; a *= .5
    return r / t
smooth = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); hexc = lambda s: np.array([int(s[i:i + 2], 16) / 255 for i in (1, 3, 5)]) ** 2.2
Y, X = np.mgrid[0:N, 0:N] / N * K; wx, wy = (noise(5, 5, 1) - .5) * 13, (noise(5, 5, 2) - .5) * 13; Xw, Yw = X + wx, Y + wy
land = [r for r in W['regions'] if not any(r.get(k) for k in ('sea', 'under', 'sky'))]
near = np.min([np.hypot(Xw - r['x'], Yw - r['y']) - (4 if r['name'] in ('Lanternport', 'Stormbreak Cliffs', 'Duskmoor') else 6) for r in land], 0); bay = np.minimum(np.hypot((Xw - 51) / 1.5, Yw - 70) - 5.5, np.hypot(Xw - 32, (Yw - 70) / 1.3) - 6.5); f = np.minimum(4.6 - near, bay * .8) + (noise(24, 4, 3) - .5) * 3; L = f > 0
d = np.stack([np.hypot(Xw - r['x'], Yw - r['y']) + (3.6 if r['name'] == 'The Halo' else 0) for r in land]); w = np.exp(-(d - d.min(0)) / 1.1); w /= w.sum(0); own = d.argmin(0)
ridge = 1 - np.abs(noise(14, 6, 4) - .5) * 3.2; fine = noise(60, 4, 5); base = np.tensordot([r['h'] for r in land], w, 1); H = base * (.35 + .9 * np.clip(ridge, 0, 1)) + .05 * fine
i = {r['name']: k for k, r in enumerate(land)}; cr = np.hypot(X - 19 + wx * .22, Y - 21 + wy * .22); H = np.maximum(H * (1 - .75 * np.exp(-(cr / 10) ** 2)), 1.35 * np.exp(-cr / 4.2) + .12 * ridge * smooth(12, 6, cr)); H = np.where(cr < 1.5, .75, H)
dune = w[i['Sunscar Desert']]; H += dune * .055 * np.sin((X * 1.0 + Y * .55 + wx * .9) * 3.4) ; hr = np.hypot(X - 40, Y - 39); halo = np.exp(-((hr - 4.1) / .42) ** 2); H = H * smooth(2.5, 7.5, hr) + .10 * (1 - smooth(2.5, 7.5, hr)) + halo * .32
coast = edt(L) / N * K; H = H * smooth(0, 1.6, coast) + .03
C = np.tensordot(np.array([hexc(r['tone']) for r in land]).T, w, 1).transpose(1, 2, 0); C *= (.72 + .56 * noise(40, 4, 6))[..., None]
def put(c, m): global C; C = C * (1 - m[..., None]) + hexc(c) * m[..., None]
trees = smooth(.50, .60, noise(170, 2, 7)); put('#1c3d24', trees * np.clip(w[i['Elderwood']] * 1.1 + w[i['Mirefen']] * .6 + w[i['Bloomvale']] * .25 + w[i['Goldgrass Plains']] * .10 + w[i['Duskmoor']] * .2, 0, 1) * .8); blo = smooth(.58, .64, noise(130, 2, 8)) * w[i['Bloomvale']]; put('#8fb35a', w[i['Bloomvale']] * .55 * (1 - blo))
snow = np.clip(w[i['Frostmantle']] * 1.25, 0, 1); put('#f3f8fc', smooth(.10, .34, H) * snow); put('#e6edf2', smooth(.62, .80, H) * w[i['Stormbreak Cliffs']] * .8); put('#6f8a5c', smooth(.40, .22, H) * w[i['Stormbreak Cliffs']] * .75); put('#1f1717', np.exp(-(cr / 5.5) ** 2) * .85); lava = smooth(.955, .99, ridge) * (cr < 6.5) * (cr > 1.4); put('#ff6a1c', np.clip(lava + (cr < 1.35), 0, 1)); put('#f3e4b0', np.clip(halo * 1.1, 0, 1)); put('#8a7f63', (hr < 3.4) * .6)
gy, gx = np.gradient(gaussian_filter(H, N / 1400) * N / 26); nz = 1 / np.sqrt(gx ** 2 + gy ** 2 + 1); sh = (-gx * -.62 - gy * -.62 + .75) * nz * 0 + np.clip((gx * .60 + gy * .60 + .62) * nz, 0, 1.6); C *= (.42 + .95 * sh)[..., None]
put('#e8d6a4', smooth(.55, .1, coast) * L * .75)
im = Image.fromarray(np.zeros((N, N), np.uint8)); dr = ImageDraw.Draw(im); q = N / K
for P in ([(38, 13), (35, 18), (34, 24), (31, 31), (33, 38), (31, 46), (28, 53), (25, 60), (24, 66)], [(43, 14), (48, 21), (49, 29), (47, 36), (47, 45), (44, 52), (45, 59), (47, 68)], [(63, 26), (66, 33), (70, 38), (74, 41), (79, 42)]):
    t = np.linspace(0, len(P) - 1, 400); x = gaussian_filter(np.interp(t, range(len(P)), [a[0] for a in P]), 22, mode='nearest') + .5 * np.sin(t * 5.1); y = gaussian_filter(np.interp(t, range(len(P)), [a[1] for a in P]), 22, mode='nearest') + .3 * np.cos(t * 6.3)
    for k in range(399): dr.line([x[k] * q, y[k] * q, x[k + 1] * q, y[k + 1] * q], fill=255, width=max(2, int(N / 1400 * (2 + 4 * k / 399))))
dr.ellipse([33.2 * q, 27.6 * q, 36.4 * q, 29.8 * q], fill=255); dr.ellipse([67 * q, 36.2 * q, 70.4 * q, 38.6 * q], fill=255); riv = np.asarray(im.filter(ImageFilter.GaussianBlur(N / 1400))) / 255.; put('#2f7fa8', riv * L)
sea = edt(~L) / N * K; deep = smooth(0, 13, sea); S = hexc('#2f93a8') * (1 - deep[..., None]) + hexc('#0d3a5c') * deep[..., None]; r1 = smooth(17, 3, np.hypot(X - 20, Y - 71) + (noise(10, 4, 9) - .5) * 14); S = S * (1 - .75 * r1[..., None]) + hexc('#45c4bd') * .75 * r1[..., None]; reef = smooth(.60, .68, noise(46, 3, 10)) * r1; S = S * (1 - .6 * reef[..., None]) + hexc('#e58f7a') * .6 * reef[..., None]
r2 = smooth(16, 2, np.hypot((X - 67) / 1.2, Y - 72) + (noise(9, 4, 12) - .5) * 9); S = S * (1 - .85 * r2[..., None]) + hexc('#04121f') * .85 * r2[..., None]; S *= (.90 + .2 * noise(30, 4, 13))[..., None]; foam = smooth(.42, .05, np.abs(sea - .28)) * (~L); S = S * (1 - .55 * foam[..., None]) + .8 * .55 * foam[..., None]
IMG = np.where(L[..., None], C, S)
isl = np.zeros((N, N)); shd = np.zeros((N, N)); wob = (noise(34, 4, 14) - .5) * 1.9
for x, y, r in ((70, 7, 3.1), (75.2, 11.4, 1.8), (64.2, 9.6, 1.6), (74.6, 4.2, 1.3), (66.2, 4.0, 1.1), (70.6, 13.4, 1.2), (60.8, 5.6, .8), (77.6, 7.2, .8)): isl = np.maximum(isl, np.hypot(X - x, (Y - y) * 1.25) + wob < r); shd = np.maximum(shd, np.hypot(X - x - 1.3, (Y - y - 2.1) * 1.25) + wob < r * .95)
IMG *= (1 - .55 * gaussian_filter(shd, N / 200))[..., None]; e = edt(isl) / N * K; g = hexc('#7fae6d') * (.7 + .5 * fine[..., None]); g = g * (1 - .7 * trees[..., None]) + hexc('#2f6a45') * .7 * trees[..., None]; g = np.where((e < .32)[..., None], hexc('#6d5b7e') * .8, g); IMG = np.where((isl > 0)[..., None], g * (.8 + .35 * smooth(0, 1.2, e))[..., None], IMG)
out = Image.fromarray((np.clip(IMG, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8)); dr = ImageDraw.Draw(out); r_ = np.random.default_rng(3)
def town(cx, cy, n, s, cols, sp):
    for _ in range(n):
        x, y = cx + r_.normal(0, s), cy + r_.normal(0, s * .8); a = int(np.clip(y * q, 0, N - 1)), int(np.clip(x * q, 0, N - 1))
        if not L[a] or coast[a] < .25: continue
        k = r_.uniform(.6, 1.2) * sp * q; dr.rectangle([x * q + k * .5, y * q + k * .5, x * q + k * 1.6, y * q + k * 1.6], fill=(30, 26, 30)); dr.rectangle([x * q, y * q, x * q + k, y * q + k], fill=cols[r_.integers(len(cols))])
town(43, 65, 330, 2.1, [(206, 96, 62), (232, 182, 92), (240, 226, 196), (150, 60, 52)], .26); town(68, 43, 330, 2.0, [(120, 116, 124), (86, 84, 96), (200, 170, 90), (150, 120, 110)], .28); town(43, 25, 130, 2.4, [(226, 212, 176), (190, 176, 140)], .30); town(39, 54, 40, 2.6, [(240, 226, 196), (206, 96, 62)], .2); town(54, 37, 26, 2.8, [(240, 226, 196), (206, 130, 72)], .2)
out.filter(ImageFilter.UnsharpMask(2, 60, 2)).save(sys.argv[1], quality=86); px = (W['size_km'] / N) ** 2
print('land', round(float(L.sum() * px), 1), 'of', W['size_km'] ** 2, 'sq km;', {r['name']: round(float(((own == k) & L).sum() * px), 1) for k, r in enumerate(land)})
