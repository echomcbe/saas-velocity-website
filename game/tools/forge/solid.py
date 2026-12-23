"""solid.py: the skin of the body never dissolves.
wonder.py asks for every corner of a model which coloured part lies nearest. Where a see-through whisker, puff of cloud or ribbon touches the body,
single corners of the skin got the answer of that part, and the game and the studio then dissolved small holes into the skin (first seen on Finimbus, cheek and breast).
In a creature file, after wonder(K, ...):   from solid import solid; solid(K)
For a finished model, no new build needed:  python tools/forge/solid.py model.glb
Only count, write nothing:                  python tools/forge/solid.py --count model.glb
Packed files of the game (assets/creatures): node tools/solid.mjs [--mend] file.glb
Since 23 Dec, 22:00 wonder.py does this by itself in every new build (wonder(..., solid=False) switches it off); this file is for models built before.
Do not use it for a creature whose own skin shall dissolve or whose fur is painted on the skin and has ends (K.locks)."""
import sys
import numpy as np
from wonder import load, store, arr

def mend(path, write=True):
    import scipy.sparse as sp
    from scipy.sparse.csgraph import connected_components
    g, V = load(path); best = None
    for p in g['meshes'][0]['primitives']:
        if g['materials'][p['material']]['name'] != 'skin' or '_WONDER' not in p['attributes']: continue
        P = arr(g, V, p['attributes']['POSITION']).astype(float); f = arr(g, V, p['indices']).reshape(-1, 3).astype(np.int64)
        _, ix = np.unique(np.round(P * 20000).astype(np.int64), axis=0, return_inverse=True); ix = ix.ravel(); T = ix[f]; n = int(ix.max()) + 1
        _, lab = connected_components(sp.coo_matrix((np.ones(2 * len(T)), (np.r_[T[:, 0], T[:, 1]], np.r_[T[:, 1], T[:, 2]])), (n, n)), False)
        c = lab[T[:, 0]]; big = np.bincount(c).argmax(); body = lab[ix] == big; size = int((c == big).sum())
        if best is None or size > best[0]: best = (size, p, body)
    if best is None: print('solid: nothing here dissolves'); return 0
    _, p, body = best; a = arr(g, V, p['attributes']['_WONDER']).astype(np.float32).copy(); hit = int((body & (a > .002).any(1)).sum()); a[body] = 0.
    if not write: print(f'solid: {hit} corners of the body can dissolve'); return hit
    i = g['accessors'][p['attributes']['_WONDER']]; V[i['bufferView']] = a.tobytes(); i.pop('byteOffset', None); store(path, g, V); print(f'solid: {hit} corners of the body closed again', flush=True); return hit

def solid(K):
    done = getattr(K, 'done', None)
    if done is None: return
    def finished(out, *a, **k): r = done(out, *a, **k); mend(out); return r
    K.done = finished

if __name__ == '__main__': mend(sys.argv[-1], '--count' not in sys.argv) if len(sys.argv) > 1 else sys.exit(__doc__)
