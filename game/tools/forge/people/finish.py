"""finish.py K.pkl OUT.glb [OUT_kit.glb] : last touches on a built person, without building again.
cling()  belts, straps, buckles and buttons take the bone weights of the cloth they lie on, so that they never sink in when the body moves.
outward()  pieces that were built inside out are turned (the game draws front faces only).
close()  a hand that touched the edge of its box gets its missing patch back."""
import sys, os, re, json, pickle, numpy as np
from scipy.spatial import cKDTree
from people import Person, unitn, smooth, pieces, outward
BIG = 640; SWING = re.compile(r'^(scarf|hair|cape|strap|ribbon|braid)', re.I)
def closest(P, A, B, C):
    """Closest point on triangles, as barycentric weights (Ericson)."""
    ab, ac, ap = B - A, C - A, P - A; d = lambda a, b: (a * b).sum(-1); d1, d2 = d(ab, ap), d(ac, ap); bp = P - B; d3, d4 = d(ab, bp), d(ac, bp); cp = P - C; d5, d6 = d(ab, cp), d(ac, cp); vc, vb, va = d1 * d4 - d3 * d2, d5 * d2 - d1 * d6, d3 * d6 - d5 * d4; q = lambda a, b: a / np.where(np.abs(b) < 1e-14, 1e-14, b); den = va + vb + vc; v, w = q(vb, den), q(vc, den)
    r = [(((va <= 0) & (d4 - d3 >= 0) & (d5 - d6 >= 0)), 0, q(d4 - d3, (d4 - d3) + (d5 - d6))), ((vb <= 0) & (d2 >= 0) & (d6 <= 0), 1, q(d2, d2 - d6)), ((d6 >= 0) & (d5 <= d6), 2, 0), ((vc <= 0) & (d1 >= 0) & (d3 <= 0), 3, q(d1, d1 - d3)), ((d3 >= 0) & (d4 <= d3), 4, 0), ((d1 <= 0) & (d2 <= 0), 5, 0)]
    for m, k, t in r: v, w = np.where(m, (1 - t, 0, 0, t, 1, 0)[k], v), np.where(m, (t, t, 1, 0, 0, 0)[k], w)
    return np.stack([1 - v - w, v, w], -1)
def cling(prims, bones):
    nm = [b[0] for b in bones]; sw = np.array([bool(SWING.match(n)) for n in nm]); L = {}; T, N, W = [], [], []
    for i, p in enumerate(prims):
        if p['mat'] not in ('cloth', 'gear'): continue
        L[i] = u, l, c = pieces(p); hang = np.array([p['w'][l == k][:, sw].sum() > .5 * max((l == k).sum(), 1) if c[k] >= BIG else True for k in range(len(c))])
        if p['node'] == 'body': k = ~hang[l[p['f'][:, 0]]]; f = p['f'][k]; T.append(p['v'][f]); N.append(p['n'][f].mean(1)); W.append(p['w'][f])
    if not T: return 0
    T, N, W = np.vstack(T), np.vstack(N), np.vstack(W); tree = cKDTree(T.mean(1)); done = 0
    for i, (u, l, c) in L.items():
        p = prims[i]; p['w'] = p['w'].copy()
        for k in np.where((c < BIG) & (c > 0))[0]:
            m = np.where(l == k)[0]; v = p['v'][m]; own = p['w'][m]
            if own[:, sw].sum() > .15 * len(m): continue
            small = np.ptp(v, axis=0).max() < .062; q = v.mean(0)[None] if small else v; _, j = tree.query(q, 24); b = closest(q[:, None], T[j][:, :, 0], T[j][:, :, 1], T[j][:, :, 2]); s = (b[..., None] * T[j]).sum(2); d = np.linalg.norm(q[:, None] - s, axis=-1); under = ((q[:, None] - s) * N[j]).sum(-1) < -.004; g = (d + .02 * under).argmin(1); r = np.arange(len(q)); w = (b[r, g][..., None] * W[j[r, g]]).sum(1); a = smooth(.030, .016, d[r, g])[:, None]
            if small: w, a = np.repeat(w, len(m), 0), np.repeat(a, len(m), 0)
            p['w'][m] = own * (1 - a) + w * a; done += a.mean() > .5
        p['w'] /= np.maximum(p['w'].sum(1, keepdims=True), 1e-9)
    return done
def close(prims, bones):
    at = {b[0]: b[2] for b in bones}; n = 0
    for p in prims:
        if p['mat'] not in ('skin', 'cloth'): continue
        u, l, c = pieces(p); f = u[p['f']]; e = np.vstack([p['f'][:, [0, 1]], p['f'][:, [1, 2]], p['f'][:, [2, 0]]]); k = np.sort(np.vstack([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), 1); _, inv, cnt = np.unique(k, axis=0, return_inverse=True, return_counts=True); op = (cnt[inv.ravel()] == 1) & (k[:, 0] != k[:, 1]); e = e[op]; mid = p['v'][e].mean(1)
        for sg, b in ((1, 'fcR'), (-1, 'fcL')):
            h = (p['v'][:, 0] * sg > at[b][0] * sg - .03) & (p['v'][:, 1] < at[b][1] + .02)
            if not h.any(): continue
            x = (p['v'][h][:, 0] * sg).max(); m = (np.abs(mid[:, 0] * sg - x) < .0012) & (mid[:, 1] < at[b][1])
            if m.sum() < 3: continue
            q = e[m]; ce = p['v'][q].mean((0, 1)) + np.array([sg * .0035, 0, 0]); o = len(p['v']); r = len(q); add = lambda key, a: p.__setitem__(key, np.vstack([p[key], a.astype(p[key].dtype)]))
            add('v', np.repeat(ce[None], r, 0)); add('n', np.repeat(np.array([[sg * 1., 0, 0]]), r, 0)); add('uv', p['uv'][q].mean(1)); add('w', np.repeat(p['w'][q].mean((0, 1))[None], r, 0)); p['f'] = np.vstack([p['f'], np.stack([q[:, 1], q[:, 0], o + np.arange(r)], 1)])
            if p.get('col') is not None: add('col', p['col'][q].mean(1))
            t = p['f'][-r:]; g = np.cross(p['v'][t[:, 1]] - p['v'][t[:, 0]], p['v'][t[:, 2]] - p['v'][t[:, 0]])[:, 0] * sg < 0; p['f'][-r:][g] = t[g][:, ::-1]
            j = np.unique(q); p['n'][j] = unitn(p['n'][j] + np.array([sg * .8, 0, 0])); n += 1
    return n
def hatted(prims, bones):
    """No skull or hair through the crown of a hat."""
    hd = [b[0] for b in bones].index('head'); H = []
    for p in prims:
        if p['mat'] != 'cloth' or p['node'] != 'body': continue
        u, l, c = pieces(p)
        for k in range(len(c)):
            m = l == k; v = p['v'][m]
            if c[k] >= 100 and p['w'][m][:, hd].min() > .95 and np.ptp(v[:, 0]) > .15 and np.ptp(v[:, 1]) > .05 and v[:, 1].max() > 1.62: H.append((v, p['v'][p['f'][l[p['f'][:, 0]] == k]]))
    if not H: return 0
    v = np.vstack([a for a, _ in H]); T = np.vstack([b for _, b in H]); r = np.hypot(v[:, 0], v[:, 2]); tree = cKDTree(T.mean(1)); N = unitn(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])); n = 0
    if np.ptp(v[:, 0]) > .26: rim = v[r > np.percentile(r, 80)]; pl = np.linalg.lstsq(np.c_[rim[:, [0, 2]], np.ones(len(rim))], rim[:, 1], rcond=None)[0]; lift = .012  # a brim: what is above its plane is in the crown
    else: pl = np.array([0, 0, np.percentile(v[:, 1], 12)]); lift = .030
    for p in prims:
        if p['mat'] not in ('skin', 'hair') or not len(p['f']): continue
        q = p['v']; up = q[:, 1] - np.c_[q[:, [0, 2]], np.ones(len(q))] @ pl; m = (up > lift) & (p['w'][:, hd] > .5); d = np.full(len(q), 9.)
        if m.any(): _, j = tree.query(q[m], 16); b = closest(q[m][:, None], T[j][:, :, 0], T[j][:, :, 1], T[j][:, :, 2]); o = q[m][:, None] - (b[..., None] * T[j]).sum(2); e = np.linalg.norm(o, axis=-1); g = e.argmin(1); r_ = np.arange(len(g)); d[m] = np.where((N[j[r_, g], 1] > .25) & (o[r_, g, 1] > 0), e[r_, g], e[r_, g] + .028)  # above the crown, or just under its skin
        k = (d[p['f']] < .045).all(1); n += int(k.sum()); p['f'] = p['f'][~k]
    return n
if __name__ == '__main__':
    K = Person('x'); K.prims, K.mats, K.bones, K.info, K.pose = pickle.load(open(sys.argv[1], 'rb')); K.prims = [dict(p) for p in K.prims]; o = sum(outward(p) for p in K.prims); a = close(K.prims, K.bones); b = cling(K.prims, K.bones); h = hatted(K.prims, K.bones); print(sys.argv[1].split('/')[-2], 'turned', o, 'patched hands', a, 'clinging pieces', b, 'under the hat', h)
    if len(sys.argv) > 3:
        al = K.prims; own = dict(hero='tousled', hero_fem='bob')[os.path.basename(sys.argv[2])[:-4]]; K.prims = [p for p in al if not p['node'].startswith(('hair_', 'pack_')) or p['node'] in ('hair_' + own, 'pack_0')]; K.write(sys.argv[2]); q = K.prims; K.prims = [p for p in al if p['node'].startswith(('hair_', 'pack_'))]; K.write(sys.argv[3]); K.prims = q
    else: K.write(sys.argv[2])
    pickle.dump((K.prims, K.mats, K.bones, K.info, K.pose), open(os.path.dirname(sys.argv[1]) + '/F.pkl', 'wb'))
