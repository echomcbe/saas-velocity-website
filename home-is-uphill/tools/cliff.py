# Packs two Poly Haven scans (CC0) for the ground: marble_cliff_06 for steep rock and rocky_trail for the path.
# Colour goes in one picture; the other holds the surface direction in red and green and the real depth in blue.
# python3 -I tools/cliff.py <folder with *_Diffuse.jpg, *_nor_gl.jpg, *_Displacement.png, *_AO.jpg> <assets folder>
import sys
import numpy as np
from PIL import Image

src, out = sys.argv[1], sys.argv[2]


def load(n, k, ext):
    return np.asarray(Image.open(f'{src}/{n}_{k}.{ext}')).astype(np.float32)


for n, name, grey, size, nsize in (('marble_cliff_06', 'cliff', .62, 2048, 2048), ('rocky_trail', 'trail', .3, 1536, 1024)):
    c = load(n, 'Diffuse', 'jpg')[..., :3] / 255
    a = load(n, 'AO', 'jpg')
    a = (a if a.ndim == 2 else a[..., 0]) / 255
    d = load(n, 'Displacement', 'png')
    d = d if d.ndim == 2 else d[..., 0]
    lo, hi = np.percentile(d, [.3, 99.7])
    d = np.clip((d - lo) / (hi - lo), 0, 1)
    k = load(n, 'nor_gl', 'jpg')[..., :3] / 255
    g = c @ np.array([.3, .59, .11], np.float32)
    c = c * (1 - grey) + g[..., None] * grey
    c = c * (.45 + .55 * a[..., None])
    Image.fromarray((np.clip(c, 0, 1) * 255).astype(np.uint8)).resize((size, size), Image.LANCZOS).save(f'{out}/{name}.webp', quality=78, method=6)
    Image.fromarray((np.clip(np.dstack([k[..., 0], k[..., 1], d]), 0, 1) * 255).astype(np.uint8)).resize((nsize, nsize), Image.LANCZOS).save(f'{out}/{name}_n.webp', quality=82, method=6)
    print(name, 'mean', c.mean((0, 1)).round(3), 'depth mean', d.mean().round(3))
