# Packs every item picture into one file and paints the wood, leather and paper behind them.
# python tools/ui.py <folder with item pictures> <folder with clothes pictures>
import sys, os, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
here = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(here, '..', 'assets', 'ui'); os.makedirs(out, exist_ok=True)
rng = np.random.default_rng(7)
# ---------- the pictures
S = 176; files = []
for d in sys.argv[1:3]:
    for f in sorted(os.listdir(d)):
        if f.endswith('.png'): files.append((f[:-4], os.path.join(d, f)))
seen = {}; files = [q for q in files if not (q[0] in seen or seen.setdefault(q[0], 1) is None)]
N = int(np.ceil(np.sqrt(len(files)))); sheet = Image.new('RGBA', (N * S, N * S)); at = {}
for i, (k, p) in enumerate(files):
    im = Image.open(p).convert('RGBA'); a = np.asarray(im).astype(float); al = a[..., 3:] / 255
    # Lift dark things a little so they can be read on paper and on wood.
    rgb = a[..., :3] / 255; lum = (rgb * [.3, .59, .11]).sum(-1); m = lum[al[..., 0] > .5]; mean = m.mean() if m.size else .5; g = np.clip(np.log(.40) / np.log(max(mean, .02)), .62, 1) if mean < .40 else 1
    rgb = rgb ** g; im = Image.fromarray(np.dstack([rgb * 255, a[..., 3]]).clip(0, 255).astype('uint8'), 'RGBA'); box = im.getbbox(); im = im.crop(box); s = (S - 14) / max(im.size); im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    sheet.paste(im, ((i % N) * S + (S - im.width) // 2, (i // N) * S + (S - im.height) // 2)); at[k] = i
sheet.save(os.path.join(out, 'pics.webp'), quality=84, method=6, alpha_quality=90)
open(os.path.join(here, '..', 'js', 'pics.js'), 'w').write('// Where each picture sits in assets/ui/pics.webp. Written by tools/ui.py.\nexport const N = ' + str(N) + ', AT = ' + json.dumps(at, separators=(',', ':')) + ';\n// A small picture of a thing: a piece of clothing, gear, food or anything from the bag.\nexport function pic(k, c = \'\') { const e = document.createElement(\'i\'), i = AT[k]; e.className = \'pic \' + c; e.setAttribute(\'aria-hidden\', \'true\'); if (i === undefined) { e.classList.add(\'none\'); return e; } e.style.backgroundPosition = (i % N) / (N - 1) * 100 + \'% \' + Math.floor(i / N) / (N - 1) * 100 + \'%\'; e.style.backgroundSize = N * 100 + \'%\'; return e; }\n')
# ---------- noise that repeats without a seam
def noise(n, beta, seed):
    r = np.random.default_rng(seed); f = np.fft.fft2(r.standard_normal((n, n))); k = np.hypot(*np.meshgrid(np.fft.fftfreq(n), np.fft.fftfreq(n))); k[0, 0] = 1; x = np.fft.ifft2(f / k ** beta).real; x -= x.mean(); return x / x.std()
def cells(n, m, seed):
    r = np.random.default_rng(seed); P = r.random((m, 2)) * n; y, x = np.mgrid[0:n, 0:n]; a = np.full((n, n), 1e9); b = a.copy()
    for px, py in P:
        dx = np.abs(x - px); dy = np.abs(y - py); d = np.hypot(np.minimum(dx, n - dx), np.minimum(dy, n - dy)); b = np.where(d < a, a, np.minimum(b, d)); a = np.minimum(a, d)
    return b - a
def light(h, k):
    gx = np.roll(h, -1, 1) - np.roll(h, 1, 1); gy = np.roll(h, -1, 0) - np.roll(h, 1, 0); return np.clip(1 + (gx + gy) * k, .3, 1.8)
save = lambda a, f, q=80: Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8')).save(os.path.join(out, f), quality=q, method=6)
# leather: small pebbles, creases and worn places
n = 384; h = np.clip(cells(n, 2600, 3), 0, 3.2) / 3.2 * 1.2 + noise(n, 1.4, 5) * .25; big = noise(n, 1.9, 9); L = light(h, .32)[..., None]; base = np.array([.235, .135, .075]); hide = base * L * (1 + .20 * big[..., None]) + np.array([.10, .055, .025]) * np.clip(big - .7, 0, 2)[..., None]; save(hide, 'hide.webp')
# dark wood, from the planks of the houses
w = np.asarray(Image.open(os.path.join(here, '..', 'assets', 'b_plank.webp')).convert('RGB').resize((768, 768), Image.LANCZOS)).astype(float) / 255; g = w.mean(-1, keepdims=True); w = (g * .55 + w * .45); w = w / w.mean() * .155; w = w ** 1.12 * 1.25 * np.array([1.12, .96, .80]); s = noise(768, 1.8, 21)[..., None]; save(w * (1 + .16 * s), 'wood.webp', 78)
# paper: a torn, stained card used as a frame, so any size keeps its ragged edges
n = 512; f = noise(n, 1.7, 31); fine = noise(n, .6, 33); y, x = np.mgrid[0:n, 0:n]; e = np.minimum(np.minimum(x, n - 1 - x), np.minimum(y, n - 1 - y)).astype(float); rag = noise(n, 1.15, 37) * 3.2 + noise(n, .7, 39) * 1.1; ed = e - 9 - rag; al = np.clip(ed / 1.6, 0, 1); col = np.array([.875, .775, .60]) * (1 + .045 * f + .022 * fine)[..., None]; st = np.clip(1 - ed / 46, 0, 1)[..., None]; col = col * (1 - st ** 2.2 * np.array([.34, .43, .55])); burn = np.clip(1 - ed / 7, 0, 1)[..., None]; col = col * (1 - .55 * burn)
for i in range(16):
    cx, cy, r = rng.random() * n, rng.random() * n, 2 + rng.random() * 9; d = np.hypot(x - cx, y - cy); col = col * (1 - (.10 * np.clip(1.4 - np.abs(d - r) / 2.2, 0, 1) + .05 * (d < r))[..., None])
for i in range(9): # creases
    t = rng.random() * 3.1416; c = rng.random() * n; d = np.abs((x - n / 2) * np.cos(t) + (y - n / 2) * np.sin(t) - (c - n / 2) * .8 + noise(n, 1.9, 50 + i) * 5); col = col * (1 + (.09 * np.clip(1 - np.abs(d - 1.6) / 1.5, 0, 1) - .12 * np.clip(1 - d / 1.4, 0, 1))[..., None])
Image.fromarray((np.dstack([np.clip(col, 0, 1), al]) * 255).astype('uint8'), 'RGBA').save(os.path.join(out, 'paper.webp'), quality=82, method=6)
# the frame of the board: a stitched leather edge with iron corners
n = 384; b = 60; hd = np.asarray(Image.open(os.path.join(out, 'hide.webp')).convert('RGB')).astype(float) / 255; e = np.minimum(np.minimum(*[(lambda y, x: x)(*np.mgrid[0:n, 0:n]), n - 1 - np.mgrid[0:n, 0:n][1]]), np.minimum(np.mgrid[0:n, 0:n][0], n - 1 - np.mgrid[0:n, 0:n][0])).astype(float)
rn = noise(n, 1.4, 61) * 1.1; ed = e + rn; a = np.clip((ed - 2) / 1.5, 0, 1) * np.clip((b - 6 - ed) / 1.5, 0, 1); shade = np.clip(np.minimum(ed - 2, b - 6 - ed) / 9, 0, 1); col = hd * (.45 + .85 * shade)[..., None]; im = Image.fromarray((np.dstack([np.clip(col, 0, 1), a]) * 255).astype('uint8'), 'RGBA')
sh = Image.new('RGBA', (n, n)); d = ImageDraw.Draw(sh); step = 24; m = b // 2 - 1
for side in range(4):
    for q in range(m + 40, n - m - 40, step):
        for o, c, wd in ((1.6, (12, 6, 3, 190), 7), (0, (214, 184, 132, 255), 5), (-.8, (244, 222, 178, 210), 2)):
            p = [(q, m + o), (q + 14, m + o)]; p = [(xx, yy) if side == 0 else (xx, n - 1 - yy) if side == 1 else (yy, xx) if side == 2 else (n - 1 - yy, xx) for xx, yy in p]; d.line(p, fill=c, width=wd)
im = Image.alpha_composite(im, sh)
def iron():
    r = 92; k = noise(r * 2, 1.2, 77)[:r, :r]; yy, xx = np.mgrid[0:r, 0:r].astype(float); shape = (xx + yy < r * 1.12) & (np.minimum(xx, yy) < b - 4); ee = np.minimum(np.minimum(np.minimum(xx, yy), (r * 1.12 - xx - yy) / 1.414), b - 4 - np.minimum(xx, yy)); al = np.clip(ee / 1.4, 0, 1); lit = light(k * .5, .22) * (.72 + .5 * np.clip(ee / 4, 0, 1)); c = np.array([.215, .205, .20]) * lit[..., None] + np.array([.13, .055, .02]) * np.clip(noise(r * 2, 1.7, 78)[:r, :r] - .3, 0, 1.6)[..., None]; c = c * (1 + .8 * np.clip(1 - np.abs(ee - 2.2) / 1.4, 0, 1))[..., None]; g = Image.fromarray((np.dstack([np.clip(c, 0, 1), al]) * 255).astype('uint8'), 'RGBA')
    q = Image.new('RGBA', (r * 4, r * 4)); dd = ImageDraw.Draw(q)
    for px, py in ((24, 24), (24, 66), (66, 24)):
        for o, c, s in ((3, (8, 7, 7, 200), 8.6), (0, (92, 86, 80, 255), 7.8), (-1.6, (150, 142, 132, 255), 5), (-2.6, (205, 198, 186, 255), 2.2)): dd.ellipse([(px + o * .5 - s) * 4, (py + o * .6 - s) * 4, (px + o * .5 + s) * 4, (py + o * .6 + s) * 4], fill=c)
    return Image.alpha_composite(g, q.resize((r, r), Image.LANCZOS))
c = iron(); r = c.width
for i, t in enumerate((None, Image.FLIP_LEFT_RIGHT, Image.FLIP_TOP_BOTTOM, Image.ROTATE_180)):
    k = c if t is None else c.transpose(t); p = ((0, 0), (n - r, 0), (0, n - r), (n - r, n - r))[i]; im.alpha_composite(k, p)
im.save(os.path.join(out, 'frame.webp'), quality=86, method=6)
for f in sorted(os.listdir(out)): print(f, os.path.getsize(os.path.join(out, f)) // 1024, 'KB')
print(len(files), 'pictures', N, 'by', N)
