# Makes the pictures for the boat and the storm sea: paint and grain, oiled wood, the patched sail, sea foam and spray.
# python boat_tex.py <folder with the free source pictures> <out folder>
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True); R = np.random.default_rng(11)
def pic(n, k, s=1024):
    for e in ('jpg', 'png'):
        f = f'{SRC}/{n}/{k}.{e}'
        if os.path.exists(f):
            m = Image.open(f); m = m.convert('RGB') if m.mode not in ('I;16', 'I') else Image.fromarray((np.asarray(m).astype(float) / 257).astype(np.uint8)).convert('RGB'); return np.asarray(m.resize((s, s), Image.LANCZOS)).astype(float) / 255
    raise SystemExit('missing ' + n + ' ' + k)
def save(a, n, q=82, exact=False): a = np.clip(a, 0, 1); Image.fromarray((a * 255 + .5).astype(np.uint8)).save(f'{OUT}/{n}.webp', quality=q, method=6); print(n, os.path.getsize(f'{OUT}/{n}.webp') // 1024, 'KB')
def fblur(a, s): # a blur that wraps round, so tiles stay seamless
    n, m = a.shape[:2]; fy, fx = np.fft.fftfreq(n)[:, None], np.fft.fftfreq(m)[None]; g = np.exp(-2 * np.pi ** 2 * s * s * (fx * fx + fy * fy)); return np.real(np.fft.ifft2(np.fft.fft2(a) * g))
def noise(n, s, sx=None): a = R.normal(0, 1, (n, n)); fy, fx = np.fft.fftfreq(n)[:, None], np.fft.fftfreq(n)[None]; g = np.exp(-2 * np.pi ** 2 * ((fx * (sx or s)) ** 2 + (fy * s) ** 2)); a = np.real(np.fft.ifft2(np.fft.fft2(a) * g)); return a / a.std()
def tonorm(h, k): dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * k; dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * k; return dx, dy
rank = lambda a: np.argsort(np.argsort(a.ravel())).reshape(a.shape) / a.size
# --- paint: red, green: bumps. blue: where paint gives up first (high goes first)
c = pic('wood_peeling_paint_weathered', 'col'); n = pic('wood_peeling_paint_weathered', 'nor'); bare = c[..., 0] - c[..., 2] * .55; k = fblur(bare, 1.1) + fblur(bare, 7) * .7; save(np.stack([n[..., 0], n[..., 1], rank(k)], -1), 'paint', 80)
# --- oiled wood with grey, salty patches. Colour is relative: the boat brings its own tint. alpha is not used.
a = pic('wood_table_worn', 'col'); b = pic('rough_wood', 'col').transpose(1, 0, 2); f = np.clip(.5 + noise(1024, 60, 160) * .4, 0, 1)[..., None] * .55; a = a / a.mean((0, 1)); b = b / b.mean((0, 1)); g = a * (1 - f) + b * f; lum = g.mean(-1, keepdims=True); g = lum + (g - lum) * .8; save(g * .5, 'wood', 78)
# --- the sail. u runs from the front edge to the back edge, the picture's bottom row is the foot.
N = 1024; yy, xx = np.mgrid[0:N, 0:N] / N; v = 1 - yy; u = xx; weave = pic('rough_linen', 'col').mean(-1); weave = weave / weave.mean(); tan = np.array([.60, .47, .31]); h = np.zeros((N, N)); thick = np.ones((N, N)); col = np.ones((N, N, 3)) * tan
P = 7; pan = np.floor(u * P); col *= (1 + np.array([.03, -.05, .02, .06, -.03, .015, -.06])[np.clip(pan, 0, 6).astype(int)])[..., None]
def line(d, w): return np.clip(1 - np.abs(d) / w, 0, 1)
d = (u * P + .5) % 1 - .5; d = d / P; d = np.where((u > .5 / P) & (u < 1 - .5 / P), d, 1); seam = (np.abs(d) < .006); thick += seam * .9; h += seam * 1.; col *= (1 - .10 * seam)[..., None]
stitch = lambda a, along, per=70: line(a, .0012) * ((along * per) % 1 < .62)
for o in (-.0045, .0045): s_ = stitch(d - o, v); col = col * (1 - .28 * s_[..., None]) ; h -= s_ * 1.4
hem = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)); H_ = hem < .020; thick += H_ * 1.3; h += H_ * 1.3; col *= (1 - .10 * H_)[..., None]; s_ = line(hem - .017, .0013) * (((u + v) * 60) % 1 < .6); col *= (1 - .3 * s_)[..., None]
for y0 in (.21, .40): B = np.abs(v - y0) < .014; thick += B * .9; h += B * 1.; col *= (1 - .07 * B)[..., None]; [col.__imul__((1 - .3 * (line(v - y0 - o, .0013) * ((u * 70) % 1 < .6)))[..., None]) for o in (-.012, .012)]
corner = np.zeros((N, N), bool)
for cu, cv, r in ((0, 0, .13), (1, 0, .14), (0, 1, .12), (1, 1, .12)): q = (np.abs(u - cu) + np.abs(v - cv)); corner |= q < r; s_ = line(q - r + .006, .0015); col *= (1 - .28 * s_)[..., None]
thick += corner * 1.2; h += corner * 1.1; col *= (1 - .08 * corner)[..., None]
def patch(cx, cy, w, hh, ang, tint, stripe=0): # a square of other cloth, sewn on by hand
    global col, h, thick
    ca, sa = np.cos(ang), np.sin(ang); a, b = (u - cx) * ca + (v - cy) * sa, -(u - cx) * sa + (v - cy) * ca; e = np.minimum(w - np.abs(a), hh - np.abs(b)) + noise(N, 9) * .0012; m = np.clip(e / .0015, 0, 1)[..., None]; t = np.array(tint) * np.ones((N, N, 1))
    if stripe: t = t * np.where(((a * stripe) % 1 < .32)[..., None], np.array([.45, .55, .72]), 1)
    col = col * (1 - m) + t * m; h += m[..., 0] * 1.4; thick += m[..., 0] * 1.1; along = np.where(w - np.abs(a) < hh - np.abs(b), b, a); s_ = np.where((e > .002) & (e < .012), ((along * 62) % 1 < .3), 0); col = col * (1 - .42 * s_[..., None]); h -= s_ * 1.2; col *= (1 - .3 * np.clip(1 - np.abs(e) / .002, 0, 1))[..., None]
patch(.36, .60, .075, .062, .09, (.71, .62, .45)); patch(.67, .30, .058, .080, -.06, (.52, .36, .24)); patch(.43, .535, .038, .036, -.2, (.62, .56, .46), 46); patch(.78, .72, .066, .05, .13, (.66, .58, .42)); patch(.17, .31, .045, .052, .05, (.68, .60, .47)); patch(.55, .86, .05, .034, -.08, (.50, .36, .25))
for i in range(12): # reef points: short ends of line hanging down
    for y0 in (.21, .40):
        x0 = .06 + i * .08; wob = np.sin((y0 - v) * 60 + i) * .0016; m = line(u - x0 - wob - (y0 - v) * .04 * (i % 3 - 1), .0024) * ((v < y0 + .004) & (v > y0 - .085 - .012 * (i % 4))); col = col * (1 - m[..., None]) + np.array([.70, .60, .43]) * m[..., None] * (.85 + .15 * np.sin((v * 900)))[..., None]; h += m * 2.2; thick += m * 1.; sh = line(u - x0 - wob - .0045, .004) * ((v < y0) & (v > y0 - .09)) * (1 - m); col *= (1 - .22 * sh)[..., None]
st = np.clip(noise(N, 40, 26) * .5 + .1, 0, 1); col *= (1 - .16 * st)[..., None]; run = np.clip(noise(N, 70, 5) - .5, 0, 2) * np.clip(1.1 - v * .8, 0, 1); col *= 1 - run[..., None] * .10 * np.array([.7, 1, 1.25]); tide = np.clip(1 - np.abs(v - .10 - noise(N, 60, 60) * .018) / .008, 0, 1); col *= (1 + tide * .10)[..., None]; col *= (1 - .20 * np.clip((.12 - v + noise(N, 50) * .02) / .1, 0, 1))[..., None]
sp = (noise(N, 2.2) > 2.75) & (noise(N, 60) > .2); sp = fblur(sp.astype(float), 1.2); col *= (1 - .55 * np.clip(sp * 1.6, 0, 1))[..., None]; W_ = weave - fblur(weave, 6); col *= (1 + W_ * 1.6)[..., None]; h += W_ * 3 + noise(N, 10, 14) * .5 + noise(N, 24, 34) * 1.1; h = fblur(h, .7); dx, dy = tonorm(h, .34); save(col ** .92, 'sail', 80); save(np.stack([.5 - dx * .5, .5 + dy * .5, np.clip(thick / 4, 0, 1)], -1), 'sail_n', 74)
# --- foam: red: lace (holes between bubbles, high goes first when foam is thin). green: small froth. blue: long wind streaks
def cells(n, k): # distance to the nearest and second nearest of n random points, wrapping
    p = R.random((n, 2)); g = np.mgrid[0:k, 0:k].transpose(1, 2, 0) / k; from scipy.spatial import cKDTree; q = np.concatenate([p + [i, j] for i in (-1, 0, 1) for j in (-1, 0, 1)]); d, _ = cKDTree(q).query(g.reshape(-1, 2), 2); return d[:, 0].reshape(k, k) * n ** .5, d[:, 1].reshape(k, k) * n ** .5
k = 512; wx, wy = noise(k, 16) * 7, noise(k, 16) * 7; ii, jj = np.mgrid[0:k, 0:k]
def warp(a, s=1.): return a[(ii + wy * s).astype(int) % k, (jj + wx * s).astype(int) % k]
lace = np.zeros((k, k))
for n, w in ((26, 1.), (90, .8), (340, .55)): a, b = cells(n, k); lace = np.maximum(lace, warp(np.clip(1 - (b - a) / .34, 0, 1)) * w)
lace = rank(lace + noise(k, 26) * .22 + noise(k, 2) * .05); a, b = cells(2600, k); fr = np.clip(1 - (b - a) / .5, 0, 1) * .5 + np.clip(noise(k, 3) * .25 + .4, 0, 1) * .5; streak = rank(noise(k, 2.2, 46) + noise(k, 5, 90) * .9); save(np.stack([lace, fr, streak], -1), 'foam', 80)
# --- spray: four little pictures side by side: thrown drops, a sheet breaking up, fine mist, one drop
k = 256; out = np.zeros((k, k * 4))
def drops(n, rs, sp, st=0): 
    im = Image.new('L', (k * 2, k * 2)); D = ImageDraw.Draw(im)
    for _ in range(n): r = rs * R.pareto(2.2) + .8; r = min(r, 11); a = R.random() * 6.28; d = abs(R.normal(0, sp)) * k; x, y = k + np.cos(a) * d, k + np.sin(a) * d * (1 + st); D.ellipse([x - r, y - r * (1 + st), x + r, y + r * (1 + st)], fill=int(120 + 135 * R.random()))
    return np.asarray(im.resize((k, k), Image.LANCZOS)).astype(float) / 255
rr = np.hypot(*(np.mgrid[0:k, 0:k] / k - .5)) * 2; soft = np.clip(1 - rr, 0, 1); out[:, :k] = np.clip(drops(420, 1.2, .34) + np.clip(noise(k, 9) * .3 + .2, 0, 1) * soft ** 1.5 * .55, 0, 1) * np.clip(soft * 3, 0, 1)
a, b = cells(60, k); web = np.clip(1 - (b - a) / .22, 0, 1); web2 = np.clip(noise(k, 7) * .6 + .1, 0, 1); out[:, k:2 * k] = np.clip((web * web2 * 1.5 + web2 * .35) * soft ** .7 + drops(300, 1.3, .4), 0, 1) * np.clip(soft * 3, 0, 1)
m = np.clip(.62 + noise(k, 14) * .3 + noise(k, 6) * .12, 0, 1); out[:, 2 * k:3 * k] = m * np.clip(soft, 0, 1) ** 1.6 * (1.35 - .5 * soft); out[:, 3 * k:] = np.clip((1 - rr / .5) * 3, 0, 1); save(np.repeat(out[..., None], 3, -1), 'spray', 82)
