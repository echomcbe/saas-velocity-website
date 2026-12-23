# Cuts single flower heads out of three Poly Haven plant scans (CC0) and lays them out as one small picture:
# gold, lilac, daisy, pink / blue, pale star, cotton grass, leaf green.
# python3 -I tools/bloom.py <folder of scans with *_rgba.png> <assets folder>
import sys
import numpy as np
from PIL import Image, ImageFilter

src, out = sys.argv[1], sys.argv[2]
C = 192


def cut(name, box, m=1.04):
    im = Image.open(f'{src}/{name}/textures/{name}_rgba.png').convert('RGBA').crop(box)
    a = np.asarray(im).astype(np.float32)
    # only the piece in the middle: drop neighbours that reach into the frame
    h, w = a.shape[:2]
    y, x = np.mgrid[0:h, 0:w]
    r = np.hypot((x - w / 2) / (w / 2), (y - h / 2) / (h / 2))
    a[..., 3] *= r < m
    keep = np.zeros((h, w), bool)
    solid = a[..., 3] > 90
    keep[h // 2 - 6:h // 2 + 6, w // 2 - 6:w // 2 + 6] = True
    for _ in range(400):
        n = keep.copy()
        for d in (1, -1):
            n |= np.roll(keep, d, 0) | np.roll(keep, d, 1)
        n &= solid
        if (n == keep).all():
            break
        keep = n
    soft = np.asarray(Image.fromarray((keep * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)))
    a[..., 3] *= soft > 0
    return Image.fromarray(a.astype(np.uint8), 'RGBA').resize((C - 8, C - 8), Image.LANCZOS)


def hsv(im, f):
    a = np.asarray(im)
    h = np.asarray(Image.fromarray(a[..., :3], 'RGB').convert('HSV')).astype(np.float32)
    h = np.clip(f(h.copy()), 0, 255).astype(np.uint8)
    return Image.fromarray(np.dstack([np.asarray(Image.fromarray(h, 'HSV').convert('RGB')), a[..., 3]]), 'RGBA')


gold = cut('flower_gazania', (18, 674, 350, 1006))
aster = cut('flower_ursinia', (483, 179, 799, 495))
pink = cut('periwinkle_plant', (292, 246, 540, 502))
star = cut('flower_empodium', (587, 531, 775, 719))


def eye(im, k=.27):
    a = np.asarray(im).astype(np.float32).copy()
    n = a.shape[0]
    y, x = np.mgrid[0:n, 0:n].astype(np.float32) / n * 2 - 1
    r = np.hypot(x, y)
    g = np.asarray(im.convert('L')).astype(np.float32)[..., None] / 255
    t = np.clip((k - r) / .06, 0, 1)[..., None]
    a[..., :3] = a[..., :3] * (1 - t) + np.array([236, 178, 34], np.float32) * (.62 + .5 * g) * t
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA')


def white(h):
    p = (h[..., 0] > 120) & (h[..., 0] < 230)
    h[..., 1] = np.where(p, h[..., 1] * .12, h[..., 1])
    h[..., 2] = np.where(p, np.minimum(252, h[..., 2] * 1.05 + 18), h[..., 2])
    c = ~p
    h[..., 0] = np.where(c, 30, h[..., 0])
    h[..., 1] = np.where(c, 200, h[..., 1])
    h[..., 2] = np.where(c, np.minimum(240, h[..., 2] * 1.7 + 50), h[..., 2])
    return h


def blue(h):
    p = h[..., 1] > 60
    h[..., 0] = np.where(p, 168, h[..., 0])
    h[..., 1] = np.where(p, np.minimum(255, h[..., 1] * 1.55), h[..., 1])
    h[..., 2] = np.where(p, h[..., 2] * .86, h[..., 2])
    return h


y, x = np.mgrid[0:C - 8, 0:C - 8].astype(np.float32) / (C - 8) * 2 - 1
r, a = np.hypot(x, y), np.arctan2(y, x)
rng = np.random.default_rng(4)
wisp = sum(np.sin(a * k + p) for k, p in zip((17, 29, 43, 61), rng.uniform(0, 6.28, 4))) / 4
al = np.clip((.82 + wisp * .3 - r) * 5, 0, 1)
sh = np.clip(.8 + .2 * (1 - r) + wisp * .08, 0, 1)
cotton = Image.fromarray((np.dstack([sh * .97, sh * .96, sh * .9, al]) * 255).clip(0, 255).astype(np.uint8), 'RGBA')
g = np.clip(.55 + .35 * np.abs(x) + .1 * np.sin(x * 23), 0, 1)
leaf = Image.fromarray((np.dstack([g * .36, g * .47, g * .16, np.ones_like(g)]) * 255).astype(np.uint8), 'RGBA')

o = Image.new('RGBA', (C * 4, C * 2))
for i, im in enumerate([gold, eye(aster), eye(hsv(aster, white)), pink, hsv(pink, blue), star, cotton, leaf.resize((C, C))]):
    o.paste(im, (i % 4 * C + (0 if i == 7 else 4), i // 4 * C + (0 if i == 7 else 4)))
# let colour run outwards under the cut-out edge
p = np.asarray(o).astype(np.float32)
m = p[..., 3:] / 255
acc, w = p[..., :3] * m, m.copy()
fill = p[..., :3].copy()
for q in (1, 3, 7, 15):
    b = np.dstack([np.asarray(Image.fromarray(np.clip(acc[..., i], 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(q))) for i in range(3)]).astype(np.float32)
    bw = np.asarray(Image.fromarray((m[..., 0] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(q))).astype(np.float32)[..., None] / 255
    k = (w < .6) & (bw > .03)
    fill = np.where(k, b / np.maximum(bw, .03), fill)
    w = np.where(k, 1, w)
o = Image.fromarray(np.dstack([np.clip(fill, 0, 255), p[..., 3]]).astype(np.uint8), 'RGBA')
o.save(f'{out}/bloom.webp', quality=88, method=6, exact=True)
bg = Image.new('RGBA', o.size, (60, 80, 40, 255))
bg.alpha_composite(o)
bg.convert('RGB').save(sys.argv[3])
