# Packs the cave for the game: surface in pieces (raw .glb, to be squeezed by cave.mjs), floor as a picture, points as numbers.
# python caveout.py cave.npz workdir outdir
import sys, json, struct, base64, numpy as np
from PIL import Image
from scipy import ndimage as nd
q = np.load(sys.argv[1]); W, O = sys.argv[2], sys.argv[3]; L = np.load(W + '/lit.npz'); w = np.load(W + '/worms.npz'); lo, C = q['lo'], float(q['C']); v, n, t = L['v'], L['n'], L['t']; re = np.full(int(L['use'].max()) + 1, -1, np.int64); re[L['use']] = np.arange(len(L['use'])); tl = re[np.fromfile(W + '/low.bin', np.uint32).reshape(-1, 3)]; assert (tl >= 0).all()
MAX = { 'shaft': 12., 'worms': 6., 'day': 12. }; b8 = lambda x: np.uint8(np.clip(x, 0, 1) * 255 + .5); bake = np.stack([b8(np.sqrt(np.clip(L[k] / m, 0, 1))) for k, m in MAX.items()] + [b8(L['ao'])], 1)
at = lambda a, x, z: a[np.clip(((x - lo[0]) / C).astype(int), 0, a.shape[0] - 1), np.clip(((z - lo[2]) / C).astype(int), 0, a.shape[1] - 1)]
calc = np.exp(-np.maximum(L['calc'], 0) / .22); g = at(q['G'], v[:, 0], v[:, 2]); mud = np.clip(1.1 - (v[:, 1] - g) / .3, 0, 1) * np.clip((n[:, 1] - .45) / .35, 0, 1); way = at(q['way'], v[:, 0], v[:, 2]); hgt = np.clip((v[:, 1] - g) / 12, 0, 1)
mat = np.stack([b8(calc), b8(mud), b8(np.exp(-(way / 1.1) ** 2)), b8(hgt)], 1)
def glb(name, T, size):
    c = v[T].mean(1); key = (np.floor((c[:, 0] - lo[0]) / size) * 100 + np.floor((c[:, 2] - lo[2]) / size)).astype(int); B = b''; J = { 'asset': { 'version': '2.0' }, 'scene': 0, 'scenes': [{ 'nodes': [] }], 'nodes': [], 'meshes': [], 'accessors': [], 'bufferViews': [] }
    def add(a, ty, ct, target, mm=False, norm=False):
        nonlocal B; B += b'\0' * (-len(B) % 4); J['bufferViews'].append({ 'buffer': 0, 'byteOffset': len(B), 'byteLength': a.nbytes, 'target': target }); B += a.tobytes(); d = { 'bufferView': len(J['bufferViews']) - 1, 'componentType': ct, 'count': len(a), 'type': ty }
        if mm: d['min'], d['max'] = a.min(0).tolist(), a.max(0).tolist()
        if norm: d['normalized'] = True
        J['accessors'].append(d); return len(J['accessors']) - 1
    for k in np.unique(key):
        f = T[key == k]; u, i = np.unique(f, return_inverse=True); p = add(np.float32(v[u]), 'VEC3', 5126, 34962, True); a = { 'POSITION': p, 'NORMAL': add(np.float32(n[u]), 'VEC3', 5126, 34962), '_BAKE': add(bake[u], 'VEC4', 5121, 34962, norm=True), '_MAT': add(mat[u], 'VEC4', 5121, 34962, norm=True) }; ix = add(np.uint32(i.reshape(-1)), 'SCALAR', 5125, 34963); J['meshes'].append({ 'primitives': [{ 'attributes': a, 'indices': ix }] }); J['nodes'].append({ 'mesh': len(J['meshes']) - 1, 'name': 'c%d' % k }); J['scenes'][0]['nodes'].append(len(J['nodes']) - 1)
    B += b'\0' * (-len(B) % 4); J['buffers'] = [{ 'byteLength': len(B) }]; j = json.dumps(J).encode(); j += b' ' * (-len(j) % 4); open(f'{W}/{name}.glb', 'wb').write(struct.pack('<4sIIII', b'glTF', 2, 28 + len(j) + len(B), len(j), 0x4E4F534A) + j + struct.pack('<II', len(B), 0x004E4942) + B); print(name, len(J['nodes']), 'pieces')
glb('cave', t, 14.); glb('cave_low', tl, 22.)
# floor: 25 cm squares. red and green = height, blue = headroom, open = where he can walk
fc = .25; H, M, top = q['H'], q['M'] > 0, q['top']; s = float(q['fc']) / fc; H = np.where(H < -60, np.nan, H); H = np.where(np.isnan(H), -30, H); er = nd.binary_erosion(M, iterations=1) & nd.binary_erosion(M, np.ones((3, 3))); nx, nz = int(H.shape[0] * s), int(H.shape[1] * s); gx, gz = np.meshgrid((np.arange(nx) + .5) / s - .5, (np.arange(nz) + .5) / s - .5, indexing='ij'); S = lambda a, o=1: nd.map_coordinates(np.float32(a), [gx, gz], order=o, mode='nearest'); wx, wz = lo[0] + (np.arange(nx) + .5) * fc, lo[2] + (np.arange(nz) + .5) * fc; way2 = at(q['way'], *np.meshgrid(wx, wz, indexing='ij')); slot = (wx > 43.5) & (wx < 57.5); ok = (S(er) > .6) | ((way2 < .3) & slot[:, None] & (S(M) > .4)); h = S(H); tp = np.clip(S(top, 0), 0, 25.4)
hi = np.clip((h + 30) / 60 * 65535, 0, 65535).astype(np.uint32); im = np.stack([hi >> 8, hi & 255, np.uint8(tp * 5) // 1 * 2 + ok], 2).astype(np.uint8); Image.fromarray(im.transpose(1, 0, 2)).save(O + '/floor.png', optimize=True)
enc = lambda a: base64.b64encode(np.int16(np.clip(np.round(a), -32767, 32767)).tobytes()).decode()
ceil = (n[:, 1] < -.55) & (L['calc'] > .35) & (v[:, 0] > 22) & (v[:, 0] < 46) & (v[:, 1] > -.4); r = np.random.default_rng(5); ci = np.flatnonzero(ceil); ci = r.choice(ci, min(900, len(ci)), replace=False, p=(lambda d: d / d.sum())((.5 + .5 * np.sin(v[ci, 0] * 1.4 + 2 * np.sin(v[ci, 2] * 1.1))) ** 2 + .02)); straw = np.c_[v[ci], np.minimum(r.gamma(2, .16, len(ci)), 1.1)]
dr = q['drip'][:, :4]; json.dump({ 'lo': [float(lo[0]), float(lo[2])], 'cell': fc, 'n': [nx, nz], 'max': MAX, 'A': q['A'][:, :5].round(2).tolist(), 'B': q['B'][:, :5].round(2).tolist(), 'stones': q['stones'].round(2).tolist(), 'worms': enc(np.c_[w['p'] * 100, w['b'] * 1000]), 'drips': enc(dr * 100), 'straws': enc(straw * 100) }, open(O + '/cave.json', 'w'), separators=(',', ':')); print('floor', nx, nz, 'straws', len(straw), 'worms', len(w['b']), { k: [float(np.percentile(L[k], p).round(3)) for p in (50, 90, 99, 99.9)] for k in ('shaft', 'worms', 'day', 'ao') })
