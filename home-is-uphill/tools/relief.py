# The four carved pictures in the castle. Shapes are drawn flat, then swollen like carved stone. RG: which way the stone faces. B: how much light gets in.
# python relief.py out.webp [look.png]
import sys, math, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as blur
W, H, S = 512, 400, 2; rng = np.random.default_rng(4)
class Panel:
    def __init__(s): s.h = np.zeros((H * S, W * S))
    def put(s, draw, base, swell, r):      # one layer: base is how far it stands out, r how wide its round edge is
        im = Image.new('L', (W * S, H * S)); d = ImageDraw.Draw(im); draw(d); m = blur(np.asarray(im, float) / 255, 2.2) > .5; e = np.clip(edt(m) / (r * S), 0, 1); s.h = np.where(m, np.maximum(s.h, base + swell * np.sqrt(1 - (1 - e) ** 2)), s.h)
    def cut(s, draw, deep, r=3):
        im = Image.new('L', (W * S, H * S)); d = ImageDraw.Draw(im); draw(d); m = blur(np.asarray(im, float) / 255, 1.6); s.h = s.h - deep * m
P = lambda pts: [(x * S, y * S) for x, y in pts]
def poly(pts): return lambda d: d.polygon(P(pts), fill=255)
def line(pts, w): 
    def f(d): d.line(P(pts), fill=255, width=int(w * S), joint='curve'); [d.ellipse([x * S - w * S / 2, y * S - w * S / 2, x * S + w * S / 2, y * S + w * S / 2], fill=255) for x, y in pts]
    return f
def disc(x, y, r): return lambda d: d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=255)
def cloak(p, x, y, h, turn=1, lamp=False, sit=False, arm=None):      # a person in a long cloak and hood
    w = h * .30; f = turn; b = [(x - w * .62, y), (x - w * .55, y - h * .35), (x - w * .40, y - h * .68), (x - w * .22, y - h * .80), (x + w * .22, y - h * .80), (x + w * .42, y - h * .66), (x + w * .60, y - h * .33), (x + w * .74, y)]
    if sit: b = [(x - w * .7, y), (x - w * .6, y - h * .30), (x - w * .42, y - h * .56), (x - w * .2, y - h * .68), (x + w * .24, y - h * .68), (x + w * .5, y - h * .5), (x + w * 1.05, y - h * .30), (x + w * 1.2, y - h * .24), (x + w * 1.25, y)]
    if f < 0: b = [(2 * x - a, q) for a, q in b]
    top = y - h * (.80 if not sit else .68); p.put(poly(b), 9, 11, 9)
    p.put(poly([(x - f * h * .13, top + h * .06), (x - f * h * .15, top - h * .09), (x - f * h * .05, top - h * .19), (x + f * h * .06, top - h * .17), (x + f * h * .115, top - h * .06), (x + f * h * .10, top + h * .05)]), 12, 11, 7); p.cut(disc(x + f * h * .055, top - h * .055, h * .045), 7)      # hood, and the dark where the face is
    for k in (-.22, .05, .3): p.cut(line([(x + w * k * .5, y - h * .55), (x + w * k * 1.1, y - 3)], 1.6), 3.4)      # folds
    if arm: p.put(line([(x + f * w * .2, top + h * .16), ((x + f * w * .2 + arm[0]) / 2, (top + h * .16 + arm[1]) / 2 + 5), arm], h * .085), 13, 9, 5)
    if lamp: q = arm or (x + f * w, y - h * .45); p.put(disc(q[0], q[1] + h * .085, h * .062), 15, 9, 5); rays(p, q[0], q[1] + h * .085, h * .10, h * .17, 8, 2.2)
def rays(p, x, y, a, b, n, w, base=2, swell=7):
    for i in range(n): t = i / n * 2 * math.pi + .2; c, s = math.cos(t), math.sin(t); l = b if i % 2 else b * .78; p.put(poly([(x + c * a - s * w, y + s * a + c * w), (x + c * a + s * w, y + s * a - c * w), (x + c * l, y + s * l)]), base, swell, max(w, 1.5))
def tower(p, x, y, h, w, lit):
    p.put(poly([(x - w * .62, y), (x - w * .46, y - h), (x + w * .46, y - h), (x + w * .62, y)]), 9, 13, 16); p.put(poly([(x - w * .66, y - h), (x - w * .66, y - h - 13), (x + w * .66, y - h - 13), (x + w * .66, y - h)]), 14, 9, 5)
    for i in range(1, int(h / 17)): yy = y - i * 17; p.cut(line([(x - w * .6, yy), (x + w * .6, yy)], 1.3), 3.5); [p.cut(line([(x + w * (k + (i % 2) * .15), yy), (x + w * (k + (i % 2) * .15), yy + 17)], 1.3), 3) for k in (-.42, -.12, .18, .46)]
    p.cut(poly([(x - 6, y - h * .55), (x - 6, y - h * .72), (x, y - h * .78), (x + 6, y - h * .72), (x + 6, y - h * .55)]), 11)
    t = y - h - 13; p.put(poly([(x - 15, t), (x - 19, t - 14), (x + 19, t - 14), (x + 15, t)]), 14, 8, 5)      # the bowl
    if lit: p.put(poly([(x - 13, t - 13), (x - 15, t - 28), (x - 7, t - 40), (x - 3, t - 58), (x + 7, t - 40), (x + 15, t - 30), (x + 13, t - 13)]), 15, 11, 9); rays(p, x, t - 30, 36, 86, 18, 4.2)
def sea(p, y0, x0=0, x1=W, rows=4):
    for j in range(rows):
        y = y0 + j * 22; pts = [(x, y + 7 * math.sin(x * .085 + j * 1.9) + 2 * math.sin(x * .21 + j)) for x in range(int(x0) - 4, int(x1) + 8, 4)]; p.put(poly(pts + [(x1 + 8, H + 9), (x0 - 4, H + 9)]), 2 + j * 1.6, 5, 9)
def boat(p, x, y, s, f, face):      # f: which way the bow points. face: which way the person looks
    q = lambda a, b: (x + f * a * s, y + b * s); p.put(poly([q(-34, -10), q(-26, 9), q(20, 10), q(40, -17), q(26, -7), q(-20, -6)]), 13, 11, 7); p.cut(line([q(-29, -2), q(29, -4)], 1.6), 4); p.put(line([q(2, -7), q(4, -66)], 3.4), 11, 7, 2); p.put(poly([q(6, -64), q(30, -22), q(7, -15)]), 9, 9, 10); hx, hy = x - f * 13 * s, y - 30 * s; p.put(poly([(hx - 9 * s, y - 6 * s), (hx - 7 * s, hy + 6 * s), (hx + 7 * s, hy + 6 * s), (hx + 9 * s, y - 6 * s)]), 12, 8, 5); p.put(disc(hx, hy, 6.4 * s), 14, 9, 5); p.put(poly([(hx + face * 4 * s, hy - 3 * s), (hx + face * 11 * s, hy + 1 * s), (hx + face * 4 * s, hy + 4 * s)]), 13, 7, 3); p.put(line([(hx, hy + 9 * s), (hx + face * 15 * s, hy + 5 * s)], 4 * s), 14, 7, 2)
def hill(p, pts, base=3): xs = np.linspace(-10, W + 10, 90); ys = np.interp(xs, [q[0] for q in pts], [q[1] for q in pts]); ys = np.convolve(np.pad(ys, 5, 'edge'), np.ones(11) / 11, 'valid'); p.put(poly(list(zip(xs, ys)) + [(W + 10, H + 10), (-10, H + 10)]), base, 7, 22); return lambda x: float(np.interp(x, xs, ys))
def stars(p, L):
    for x, y in L: rays(p, x, y, 0, 8, 8, 1.7, 2, 6)
def moon(p, x, y, r): p.put(disc(x, y, r), 4, 8, 8); p.cut(disc(x + r * .5, y - r * .2, r * .8), 11)
def tree(p, x, y, h):
    p.put(line([(x, y), (x, y - h * .3)], 6), 6, 6, 3)
    for k in range(3): a = y - h * (.13 + k * .26); w = h * (.24 - k * .06); p.put(poly([(x - w, a), (x, a - h * .38), (x + w, a)]), 6 + k * 1.6, 7, 7)
def one(p): sea(p, 262, 0, 330); h = hill(p, [(0, 420), (250, 410), (330, 330), (400, 306), (520, 300)], 8); tower(p, 396, 322, 150, 74, True); cloak(p, 312, 344, 88, 1, arm=(352, 262)); cloak(p, 474, 330, 88, -1, arm=(436, 246)); boat(p, 96, 288, 1.0, -1, 1); moon(p, 60, 62, 24); stars(p, [(128, 44), (180, 92), (226, 40), (120, 128)])
def two(p): h = hill(p, [(0, 300), (120, 262), (230, 300), (330, 322), (420, 300), (520, 306)], 4); tower(p, 432, 318, 156, 74, False); stars(p, [(60, 54), (150, 84), (300, 50), (240, 108)]); g = hill(p, [(0, 372), (160, 340), (300, 366), (520, 372)], 9); [cloak(p, x, y, k, -1, lamp=True, arm=(x - k * .33, y - k * .52)) for x, y, k in ((318, 374, 104), (206, 356, 98), (100, 366, 92))]; [cloak(p, x, h(x) + 6, 44, -1, lamp=True, arm=(x - 15, h(x) - 17)) for x in (152, 60)]
def three(p): h = hill(p, [(0, 236), (110, 212), (230, 244), (300, 300), (520, 420)], 4); tower(p, 74, 262, 128, 62, False); [cloak(p, x, h(x) + 6, 46, f, lamp=True, arm=(x + f * 15, h(x) - 18)) for x, f in ((146, 1), (204, 1), (258, -1))]; sea(p, 292); boat(p, 372, 300, 1.35, 1, 1); moon(p, 452, 62, 26); stars(p, [(200, 66), (300, 42), (372, 116), (270, 128)])
def four(p): h = hill(p, [(0, 402), (180, 398), (250, 330), (330, 300), (520, 296)], 8); sea(p, 288, 0, 236); tower(p, 292, 322, 142, 72, True); cloak(p, 214, 372, 84, 1, sit=True, arm=(248, 316)); boat(p, 88, 300, 1.0, 1, 1); [tree(p, x, y, k) for x, y, k in ((372, 336, 158), (418, 344, 204), (506, 344, 214))]; x = 460; y = 336; p.put(poly([(x - 19, y), (x - 15, y - 104), (x - 10, y - 172), (x + 9, y - 172), (x + 15, y - 104), (x + 19, y)]), 14, 10, 8); p.put(poly([(x - 9, y - 170), (x - 11, y - 196), (x - 20, y - 212), (x + 9, y - 204), (x + 10, y - 170)]), 16, 9, 6); [p.put(line([(x + g * 5, y - 202), (x + g * 15, y - 224), (x + g * 30, y - 236), (x + g * 38, y - 254)], 4.4), 14, 8, 3) for g in (-1, 1)]; p.put(line([(x - 10, y - 138), (x - 30, y - 118), (x - 34, y - 100)], 7), 16, 8, 4); p.put(poly([(x - 40, y - 82), (x - 37, y - 98), (x - 31, y - 98), (x - 27, y - 82)]), 17, 8, 4); stars(p, [(60, 50), (134, 92), (180, 40)])
out = np.zeros((H * 2, W * 2, 3), np.uint8); look = np.zeros((H * 2, W * 2, 3), np.uint8)
def fbm(n, seed): r = np.random.default_rng(seed); return sum(blur(r.normal(size=(H * S, W * S)), q) * q * a for q, a in ((3, .5), (10, .8), (34, 1.4)))
for k, f in enumerate((one, two, three, four)):
    p = Panel(); f(p); h = blur(p.h, 1.7); wear = fbm(1, k + 3); h = h * (1 - .16 * np.clip(wear, 0, 2)) + wear * .8 + blur(rng.normal(size=h.shape), 1.1) * 1.1; c = np.array([rng.random() * W * S, 0.]); a = 1.2 + rng.random()      # a crack
    for _ in range(420): a += rng.normal(0, .16); c += (math.cos(a) * 2.2, abs(math.sin(a)) * 2.2); x, y = int(c[0]), int(c[1]); h[max(0, y - 1):y + 2, max(0, x - 1):x + 2] -= 2.6 if 0 <= x < W * S and y < H * S else 0
    e = np.minimum(np.minimum(np.arange(W * S)[None], W * S - 1 - np.arange(W * S)[None]), np.minimum(np.arange(H * S)[:, None], H * S - 1 - np.arange(H * S)[:, None])); h = blur(h, .8); gx, gy = np.gradient(h, axis=1), np.gradient(h, axis=0); n = np.stack([-gx, gy, np.full_like(h, .62)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); ao = np.clip(1 - .055 * (blur(h, 9) - h) - .05 * (blur(h, 24) - h), .12, 1.15) / 1.15 * np.clip(.5 + e / 24, 0, 1)
    pic = np.stack([n[..., 0] * .5 + .5, n[..., 1] * .5 + .5, ao], -1); pic = np.asarray(Image.fromarray(np.uint8(np.clip(pic, 0, 1) * 255)).resize((W, H), Image.LANCZOS)); y0, x0 = (k // 2) * H, (k % 2) * W; out[y0:y0 + H, x0:x0 + W] = pic; q = pic / 255.; nx, ny = q[..., 0] * 2 - 1, q[..., 1] * 2 - 1; nz = np.sqrt(np.clip(1 - nx ** 2 - ny ** 2, 0, 1)); l = np.clip(nx * -.55 + ny * .5 + nz * .67, 0, 1) * .8 + .25 * q[..., 2]; look[y0:y0 + H, x0:x0 + W] = np.uint8(np.clip((l * q[..., 2])[..., None] * np.array([1, .95, .85]), 0, 1) * 255)
Image.fromarray(out).save(sys.argv[1], quality=90, method=6)
if len(sys.argv) > 2: Image.fromarray(look).save(sys.argv[2])
