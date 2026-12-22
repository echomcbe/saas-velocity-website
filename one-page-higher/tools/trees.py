# Packs the baked fir pictures. Colours are bled into the empty parts so the needles have no dark edge when seen from far away.
# python3 -I tools/trees.py BAKE_FOLDER ASSETS_FOLDER
import sys, json, os, numpy as np
from PIL import Image
B, OUT = sys.argv[1] + '/', sys.argv[2] + '/'
def bleed(c, a, n=7):
    c = c.astype(np.float32); w = (a > 8).astype(np.float32); lv = [(c * w[..., None], w)]
    while min(lv[-1][1].shape) > 2 and len(lv) < n: p, q = lv[-1]; h, k = q.shape[0] // 2 * 2, q.shape[1] // 2 * 2; f = lambda x: x[0:h:2, 0:k:2] + x[1:h:2, 0:k:2] + x[0:h:2, 1:k:2] + x[1:h:2, 1:k:2]; lv.append((f(p[:h, :k]), f(q[:h, :k])))
    out = lv[-1][0] / np.maximum(lv[-1][1], 1e-6)[..., None]
    for p, q in reversed(lv[:-1]):
        u = np.repeat(np.repeat(out, 2, 0), 2, 1); u = np.pad(u, ((0, max(0, q.shape[0] - u.shape[0])), (0, max(0, q.shape[1] - u.shape[1])), (0, 0)), mode='edge')[:q.shape[0], :q.shape[1]]; m = np.clip(q, 0, 1)[..., None]; out = u * (1 - m) + p / np.maximum(q, 1e-6)[..., None] * m
    return out.clip(0, 255).astype(np.uint8)
size = 0
for k in ('far', 'near'):
    o = json.load(open(B + k + '.json')); H, W = o['H'], o['W']; c = np.fromfile(B + k + '_c.raw', np.uint8).reshape(H, W, 4); n = np.fromfile(B + k + '_n.raw', np.uint8).reshape(H, W, 4); a = c[..., 3]; al = np.clip(a.astype(np.float32) * 1.35, 0, 255).astype(np.uint8)
    im = np.dstack([bleed(c[..., :3], a), al]); Image.fromarray(im, 'RGBA').save(OUT + f'fir_{k}.webp', quality=82, method=6, exact=True, alpha_quality=88); Image.fromarray(bleed(n[..., :3], a)).resize((W // 2, H // 2), Image.LANCZOS).save(OUT + f'fir_{k}_n.webp', quality=80, method=6); size += os.path.getsize(OUT + f'fir_{k}.webp') + os.path.getsize(OUT + f'fir_{k}_n.webp')
near = json.load(open(B + 'near.json')); far = json.load(open(B + 'far.json')); json.dump(dict(far=far['info'], cols=near['cols'], rows=near['rows'], cards=near['cards']), open(OUT + 'fir.json', 'w')); print(size // 1000, 'KB')
