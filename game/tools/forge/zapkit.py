"""Small helpers for the electric class.

    from zapkit import firm
    wonder(K, ends=[...], ...); firm(K); K.save(...)
"""
import numpy as np
def firm(K, least=4000):
    """The grown skin itself never dissolves. Marks for see-through ends go by place, so a scrap of cloud or a stroke of lightning that touches the body also marked the body, and it got holes.
    Takes the mark off every connected piece of the model with more than `least` corners; loose parts keep it. Call it after wonder(), before K.save()."""
    from wonder import load, store, arr; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components as cc; done = K.done
    def done_(out, *a, **k):
        r = done(out, *a, **k); g, V = load(out)
        for p in g['meshes'][0]['primitives']:
            at = p['attributes']
            if '_WONDER' not in at or g['materials'][p['material']]['name'] != 'skin': continue
            v = arr(g, V, at['POSITION']); f = arr(g, V, p['indices']).reshape(-1, 3).astype(np.int64); w = arr(g, V, at['_WONDER']).copy(); _, i = np.unique(np.round(v / 2e-5).astype(np.int64), axis=0, return_inverse=True); i = i.ravel(); n = i.max() + 1; h = i[f]; e = np.r_[h[:, :2], h[:, 1:]]
            lab = cc(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), (n, n)), False)[1][i]; big = np.bincount(lab)[lab] > least; print('firm:', int((big & (w[:, 0] > .002)).sum()), 'corners of the skin stay whole', flush=True); w[big, 0] = 0; ac = g['accessors'][at['_WONDER']]; V[ac['bufferView']] = w.astype(np.float32).tobytes(); ac['byteOffset'] = 0
        store(out, g, V); return r
    K.done = done_
