# The old drawings on the cave wall. red = earth colour, green = soot (legs one way), blue = soot (legs the other way).
# python paint.py out.webp
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
W, H, K = 2048, 768, 2; rng = np.random.default_rng(12); red, a, b = [Image.new('L', (W * K, H * K), 0) for _ in range(3)]; dr, da, db = [ImageDraw.Draw(i) for i in (red, a, b)]
def curve(P, n=60): P = np.array(P, float); P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); o = []; [o.extend([.5 * (2 * P[i] + (P[i + 1] - P[i - 1]) * t + (2 * P[i - 1] - 5 * P[i] + 4 * P[i + 1] - P[i + 2]) * t * t + (3 * P[i] - P[i - 1] - 3 * P[i + 1] + P[i + 2]) * t ** 3) for t in np.linspace(0, 1, n // (len(P) - 3) + 2)]) for i in range(1, len(P) - 2)]; return np.array(o)
def stroke(ds, P, w0, w1=None, v=235, wob=.1):      # a finger dipped in paint: uneven, thinner at the end
    c = curve(P) * K; w1 = w0 if w1 is None else w1; f = rng.uniform(.5, 1.5)
    for i, p in enumerate(c):
        t = i / len(c); r = (w0 + (w1 - w0) * t) * K / 2 * (1 + wob * np.sin(i * .9 * f) + rng.normal(0, .06)); q = p + rng.normal(0, .5, 2)
        for d in ds: d.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=v)
def goat(x, y, s, body, dark=235, big=1):      # facing left. x, y: under its belly
    P = lambda *q: [(x + u * s, y - h * s) for u, h in q]; ds = [dr] if body == 'red' else [da, db]
    out = curve(P((-.62, .98), (-.4, 1.0), (-.05, .93), (.35, .98), (.62, .9), (.66, .66), (.5, .5), (.1, .47), (-.32, .5), (-.5, .62), (-.62, .98)), 90) * K
    for d in ds: d.polygon([tuple(p) for p in out], fill=int(dark * .86))
    stroke(ds, P((-.5, .82), (-.72, 1.1), (-.84, 1.28)), s * .2, s * .15, dark); stroke(ds, P((-.82, 1.27), (-1.0, 1.2), (-1.12, 1.1)), s * .15, s * .08, dark); stroke([da, db], P((-1.02, 1.1), (-1.0, .98), (-.96, .9)), s * .05, s * .02, dark)
    h = .62 * big; stroke([da, db], P((-.8, 1.34), (-.74, 1.34 + h * .7), (-.45, 1.34 + h), (-.15, 1.34 + h * .72)), s * .075, s * .025, 240); stroke([da, db], P((-.86, 1.34), (-.86, 1.34 + h * .75), (-.6, 1.34 + h * 1.14), (-.26, 1.34 + h * .95)), s * .06, s * .02, 240); stroke(ds, P((.62, .88), (.76, 1.0), (.8, 1.08)), s * .06, s * .02, dark)
    for d, ph in ((da, 1), (db, -1)):
        for u, k in ((-.42, 1), (-.3, -1), (.44, -1), (.56, 1)): q = k * ph * .17; stroke([d], P((u, .56), (u - q * .55, .3), (u - q * 1.25, .0)), s * .085, s * .045, 235)
def hand(x, y, s, flip, ang):      # blown round a hand held flat on the rock
    n = 5200; r = np.abs(rng.normal(0, 1, n)) * s * .62; t = rng.uniform(0, 6.283, n); X, Y = x + np.cos(t) * r, y + np.sin(t) * r * 1.1; m = Image.new('L', (W * K, H * K), 0); dm = ImageDraw.Draw(m)
    for px, py in zip(X, Y): q = rng.uniform(.8, 3.6) * K; dm.ellipse([px * K - q, py * K - q, px * K + q, py * K + q], fill=int(rng.uniform(90, 215)))
    m = m.filter(ImageFilter.GaussianBlur(2.2 * K)); dm = ImageDraw.Draw(m); c, sn = np.cos(ang), np.sin(ang); R = lambda u, v: ((x + (u * flip * c - v * sn) * s) * K, (y - (u * flip * sn + v * c) * s) * K)
    dm.polygon([R(*p) for p in ((-.2, -.42), (-.24, .02), (-.2, .18), (.2, .18), (.25, -.02), (.18, -.42))], fill=0)
    for u, v, u2, v2, w in ((-.17, .12, -.27, .5, .105), (-.06, .15, -.09, .64, .11), (.06, .15, .08, .62, .11), (.17, .1, .23, .47, .095), (-.2, -.12, -.46, .16, .115)):
        for k in np.linspace(0, 1, 26): p = R(u + (u2 - u) * k, v + (v2 - v) * k); q = w * s * K * (1 - .18 * k) / 2 * 1.15; dm.ellipse([p[0] - q, p[1] - q, p[0] + q, p[1] + q], fill=0)
    red.paste(Image.fromarray(np.maximum(np.asarray(red), np.asarray(m))))
for x, y, s, f, g in ((1880, 560, 84, 1, .15), (1965, 470, 78, -1, -.2), (1790, 640, 72, 1, .5), (120, 600, 80, -1, .1), (60, 480, 66, 1, -.3)): hand(x, y, s, f, g)
herd = [(1000, 500, 84, 'soot', 1.15), (1140, 420, 62, 'red', .9), (1180, 560, 74, 'soot', 1), (1330, 470, 78, 'red', 1.1), (870, 590, 58, 'red', .5), (790, 530, 40, 'soot', .3), (1300, 330, 50, 'soot', .8), (1480, 540, 70, 'soot', 1), (1440, 390, 54, 'red', .8), (1610, 460, 62, 'red', .9), (1020, 330, 46, 'red', .7), (1590, 600, 46, 'soot', .4), (1690, 560, 40, 'red', .3), (760, 400, 52, 'soot', .8)]
for x, y, s, c, big in sorted(herd, key=lambda q: q[1]): goat(x, y, s, c, big=big)
# the tall one with long horns, holding up a round thing
S = [da, db]; X, Y = 560, 640; stroke(S, [(X, Y - 60), (X + 4, Y - 200), (X, Y - 330)], 62, 40, 240); stroke(S, [(X - 26, Y - 70), (X - 34, Y - 30), (X - 36, Y + 14)], 17, 10); stroke(S, [(X + 22, Y - 70), (X + 26, Y - 30), (X + 34, Y + 14)], 17, 10); stroke(S, [(X, Y - 330), (X - 4, Y - 372)], 40, 34); stroke(S, [(X - 16, Y - 384), (X - 52, Y - 440), (X - 40, Y - 520), (X + 8, Y - 566)], 13, 4); stroke(S, [(X + 12, Y - 384), (X + 40, Y - 446), (X + 56, Y - 520), (X + 104, Y - 556)], 13, 4); stroke(S, [(X - 10, Y - 300), (X - 74, Y - 330), (X - 128, Y - 392)], 18, 9); stroke(S, [(X + 14, Y - 296), (X + 54, Y - 220), (X + 48, Y - 150)], 17, 8)
c = [(X - 150 + 46 * np.cos(t), Y - 436 + 46 * np.sin(t)) for t in np.linspace(0, 6.5, 14)]; stroke([dr], c, 13, 12, 245); [stroke([dr], [(X - 150 + 62 * np.cos(t), Y - 436 + 62 * np.sin(t)), (X - 150 + 84 * np.cos(t), Y - 436 + 84 * np.sin(t))], 7, 3, 230) for t in np.linspace(0, 6.283, 12)[:-1]]
# a small boat with one person in it, going the other way
bx, by = 262, 420; hull = curve([(bx - 92, by - 26), (bx - 60, by + 22), (bx, by + 34), (bx + 60, by + 20), (bx + 96, by - 32), (bx + 50, by - 2), (bx, by + 4), (bx - 50, by), (bx - 92, by - 26)], 80) * K; dr.polygon([tuple(p) for p in hull], fill=230); stroke([dr], [(bx + 6, by), (bx + 4, by - 44)], 17, 13, 235); stroke([dr], [(bx + 4, by - 58), (bx + 3, by - 62)], 22, 22, 235); stroke([dr], [(bx + 6, by - 34), (bx - 26, by - 14), (bx - 58, by + 44)], 7, 5, 225); [stroke([da, db], [(bx - 150 + i * 14, by + 54 + i * 16), (bx - 60, by + 44 + i * 16), (bx + 30, by + 56 + i * 16), (bx + 130 - i * 12, by + 46 + i * 16)], 5, 3, 170) for i in range(3)]
# counting marks, row on row. The last row is one short, and somebody has rubbed at it
for r in range(4):
    for i in range(23 if r < 3 else 22): x = 900 + i * 34 + rng.normal(0, 2.5) + (i // 5) * 9; y = 662 + r * 25; stroke([da, db], [(x, y - 9), (x + rng.normal(0, 1.4), y), (x + rng.normal(0, 2), y + 9)], 5.5, 4, 225, .2)
im = [np.asarray(i.resize((W, H), Image.LANCZOS)).astype(float) / 255 for i in (red, a, b)]; yy, xx = np.mgrid[0:H, 0:W]
def nz(c, s): g = np.random.default_rng(s).random((H // c + 3, W // c + 3)); return np.asarray(Image.fromarray(np.uint8(g * 255)).resize((g.shape[1] * c, g.shape[0] * c), Image.BICUBIC)).astype(float)[:H, :W] / 255
wear = np.clip(.42 + .9 * nz(48, 1) * .6 + .5 * nz(9, 2) * .9 + .35 * nz(3, 3) - .28, 0, 1); rub = np.exp(-(((xx - 1716) / 70) ** 2 + ((yy - 737) / 20) ** 2)); o = np.stack([np.clip(i * wear * (1 - .8 * rub), 0, 1) for i in im], 2); o[..., 1:] = np.maximum(o[..., 1:], (rub * .16 * nz(6, 5))[..., None]); Image.fromarray(np.uint8(o * 255)).save(sys.argv[1], quality=82, method=6); Image.fromarray(np.uint8(np.clip(np.stack([.62 - .1 * o[..., 0] - .55 * o[..., 1], .5 - .32 * o[..., 0] - .45 * o[..., 1], .38 - .3 * o[..., 0] - .34 * o[..., 1]], 2), 0, 1) * 255)).save('/tmp/claude-0/s/386481457695/scratchpad/cave/paint.png')
