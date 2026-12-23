import sys, os, numpy as np
os.environ['OPENCV_IO_ENABLE_OPENEXR'] = '1'
B, OUT = sys.argv[1:3]
import bpy
def rd(p):
    i = bpy.data.images.load(p); i.colorspace_settings.name = 'Non-Color' if False else i.colorspace_settings.name; a = np.empty(i.size[0] * i.size[1] * 4, np.float32); i.pixels.foreach_get(a); return a.reshape(i.size[1], i.size[0], 4)[::-1]
from PIL import Image
def bleed(c, w, n=8):
    lv = [(c * w[..., None], w)]
    while min(lv[-1][1].shape) > 2 and len(lv) < n: p, q = lv[-1]; h, k = q.shape[0] // 2 * 2, q.shape[1] // 2 * 2; f = lambda x: x[0:h:2, 0:k:2] + x[1:h:2, 0:k:2] + x[0:h:2, 1:k:2] + x[1:h:2, 1:k:2]; lv.append((f(p[:h, :k]), f(q[:h, :k])))
    out = lv[-1][0] / np.maximum(lv[-1][1], 1e-6)[..., None]
    for p, q in reversed(lv[:-1]):
        u = np.repeat(np.repeat(out, 2, 0), 2, 1); u = np.pad(u, ((0, max(0, q.shape[0] - u.shape[0])), (0, max(0, q.shape[1] - u.shape[1])), (0, 0)), mode='edge')[:q.shape[0], :q.shape[1]]; m = np.clip(q, 0, 1)[..., None]; out = u * (1 - m) + p / np.maximum(q, 1e-6)[..., None] * m
    return out
rows = []; rn = []; 
for r in range(2):
    rows.append(np.hstack([rd(f'{B}/t{r * 3 + i}_c.exr') for i in range(3)])); rn.append(np.hstack([rd(f'{B}/t{r * 3 + i}_n.exr') for i in range(3)]))
c = np.vstack(rows); n = np.vstack(rn); a = np.clip(c[..., 3], 0, 1); print(c.shape, a.mean(), (c[..., :3][a > .9]).mean(0))
rgb = np.where(a[..., None] > .02, c[..., :3] / np.maximum(a, .02)[..., None], 0); nn = np.where(a[..., None] > .02, n[..., :3] / np.maximum(a, .02)[..., None], 0); wt = np.where(a > .3, a, 0)
rgb = bleed(rgb, wt); nn = bleed(nn, wt); s = np.where(rgb <= .0031308, rgb * 12.92, 1.055 * np.power(np.clip(rgb, 1e-6, 1), 1 / 2.4) - .055)
al = np.clip(a * 1.3, 0, 1); im = np.dstack([np.clip(s, 0, 1), al]); Image.fromarray((im * 255 + .5).astype(np.uint8), 'RGBA').save(OUT + '/pine.webp', quality=84, method=6, exact=True, alpha_quality=88)
H, W = a.shape; Image.fromarray((np.clip(nn, 0, 1) * 255 + .5).astype(np.uint8)).resize((W // 2, H // 2), Image.LANCZOS).save(OUT + '/pine_n.webp', quality=82, method=6)
bg = np.array([.55, .66, .8]); Image.fromarray(((s.clip(0, 1) * al[..., None] + bg * (1 - al[..., None])) * 255).astype(np.uint8)).save(B + '/look.png'); print([os.path.getsize(OUT + f) // 1000 for f in ('/pine.webp', '/pine_n.webp')])
