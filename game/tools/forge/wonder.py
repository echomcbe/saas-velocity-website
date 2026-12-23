"""Marks the magic of a creature, so that the game and the studio picture can bring it to life. How to use it: MAGIC.md, "How to mark magic for the game".

    from wonder import wonder
    wonder(K, sky='night', window=[K.m_region(0, (0, .9, .2), (.25, .2, .3))], ends=['tailtip'], into='mist', flow=['mane'], trace='light')   # just before K.save()

It writes three things into the finished GLB: the window mask (free blue channel of the roughness picture), two numbers for every corner (_WONDER: how much it dissolves, how much it flows) and the words (extras of the node `creature`).
"""
import sys, os, json, struct, io
import numpy as np
from PIL import Image
from scipy.spatial import cKDTree
SKY = 'night galaxy aurora clouds dawn storm sea snow embers amber land grove brew chart facets'.split()
INTO = 'mist smoke snow embers sparks petals leaves bubbles paper stars feathers light'.split()
TRACE = 'blossoms leaves frost embers ripples light stars dust bubbles sparks shadow mist none'.split()
CLS = dict(fire=('#3a0a12', '#d8431a', '#ffc24a'), water=('#06303f', '#1f94b0', '#a6f4ee'), ice=('#12305c', '#5fa8dc', '#e4f8ff'), earth=('#4a2412', '#c07a34', '#ffd88a'), leaf=('#0f3320', '#4f9a3c', '#e2f59a'), magic=('#1c0f45', '#7a3fc4', '#ffb4ec'), sky=('#2c62b0', '#8cc4f0', '#fff4dc'), electric=('#12143f', '#4a55d8', '#ffe45a'), fairy=('#4a2058', '#d86aa8', '#ffe2ec'), dark=('#0e1238', '#5b3fb8', '#7de8f2'), light=('#8a4a18', '#f0a83c', '#fff0b8'), poison=('#24103c', '#6a9a1e', '#dcff6a'))
smooth = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, float) - a) / (b - a), 0, 1))
hexc = lambda h: (lambda c: np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4))(np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) / 255)

def wonder(K, sky=None, window=(), colors=None, heart=None, zoom=1., ends=(), into=None, shed=(), flow=(), trace=None, pulse=1., power=None, reach=None, bring=None, solid=True):
    """window, ends, shed, flow: lists of marks (K.m_region ... only the shape counts) and names of colours made with K.pal ('mane', or ('mane', .3) = from 30 % of its length to the tip).
    solid: the skin of the body dissolves only where your marks or its own painted fur say so, never because a see-through part touches it. solid=False: every part near it may dissolve it too."""
    say = lambda c, m: None if c else sys.exit('wonder: ' + m)
    window, ends, shed, flow = [[q] if isinstance(q, str) or callable(q) else list(q) for q in (window, ends, shed, flow)]
    say(not window or sky in SKY, f'sky must be one of {", ".join(SKY)}'); say(not (ends or shed) or into in INTO, f'into must be one of {", ".join(INTO)}'); say(trace is None or trace in TRACE, f'trace must be one of {", ".join(TRACE)}')
    pals = getattr(K, 'pals', {}); say(power is None or isinstance(power, str) or len(power) == 3, 'power must be the name of a bone, the name of a colour, or a place (x, y, z) in metres'); say(reach is None or .02 < reach < 3, 'reach is in metres')
    for q in window + ends + shed + flow:
        n = q if isinstance(q, str) else q[0] if isinstance(q, tuple) else None; say(n is None or n in pals, f'there is no colour called {n!r}; known: {", ".join(pals)}')
    cls = getattr(K, 'name', 'magic_01').split('_')[0]; w = dict(sky=sky, window=window, colors=list(colors or CLS.get(cls, CLS['magic'])), heart=heart, zoom=zoom, ends=ends, into=into, shed=shed, flow=flow, trace=trace, pulse=pulse, power=power, reach=reach, bring=bring, solid=solid)
    rec = []; done = K.done; names = list(getattr(K, 'pi', {})); keep = lambda n, t_, P, own=False: rec.append((n, np.asarray(t_, float)[::(s := max(1, len(P) // 250000))], np.asarray(P, float)[::s].copy(), own)) if len(P) else None
    def split(sv, P):  # added parts carry 2 * number of the colour + place from root to tip
        i = np.clip(np.floor(sv / 2 + 1e-4), 0, max(0, len(names) - 1)).astype(int)
        for j in np.unique(i): z = i == j; keep(names[j] if names else None, np.clip(sv[z] - 2 * j, 0, 1), P[z])
    def finished(out, tex, skin, hard, sheet=None, *a, **k):
        def skin_(P, N):
            got = [None]; fur = getattr(K, 'furmap', None)
            def furmap(X): m = fur(X); got[0] = m if len(X) == len(P) else got[0]; return m
            if fur and getattr(K, 'locks', None): K.furmap = furmap
            r = skin(P, N); on = np.zeros(len(P), bool)
            if fur and 'furmap' in vars(K): K.furmap = fur
            if got[0] is not None:
                m = got[0]; on = np.asarray(m['on']) > .3; ti = np.asarray(m['tint'])
                for j in np.unique(ti[on]).astype(int): z = on & (ti == j); keep(names[j] if 0 <= j < len(names) else None, np.clip(m['t'][z], 0, 1), P[z], True)
            keep(None, np.zeros(int((~on).sum())), P[~on], True); return r
        def hard_(kind, P, sv, N, ed): split(np.asarray(sv, float), P) if kind == 8 else keep(None, np.zeros(len(P)), P); return hard(kind, P, sv, N, ed)
        def sheet_(r, u, t, n, P):
            for j in np.unique(r): z = r == j; ids = getattr(K, 'sheetids', []); keep(ids[int(j)] if int(j) < len(ids) else None, t[z], P[z])
            return sheet(r, u, t, n, P)
        r = done(out, tex, skin_, hard_, sheet_ if sheet else None, *a, **k); mark(out, w, K, rec); return r
    K.done = finished

# ------------------------------------------------------------ reading and writing GLB files
def load(path):
    b = open(path, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; g = json.loads(b[20:20 + n]); d = b[28 + n:]; return g, [d[v.get('byteOffset', 0):v.get('byteOffset', 0) + v['byteLength']] for v in g['bufferViews']]
def store(path, g, V):
    buf = bytearray()
    for v, b in zip(g['bufferViews'], V):
        while len(buf) % 4: buf.append(0)
        v['byteOffset'] = len(buf); v['byteLength'] = len(b); buf.extend(b)
    while len(buf) % 4: buf.append(0)
    g['buffers'] = [{'byteLength': len(buf)}]; j = json.dumps(g).encode(); j += b' ' * (-len(j) % 4)
    with open(path, 'wb') as f: f.write(struct.pack('<III', 0x46546C67, 2, 28 + len(j) + len(buf)) + struct.pack('<II', len(j), 0x4E4F534A) + j + struct.pack('<II', len(buf), 0x004E4942) + bytes(buf))
TY = {5121: np.uint8, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}; CO = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4, MAT4=16)
def arr(g, V, i): a = g['accessors'][i]; c = CO[a['type']]; return np.frombuffer(V[a['bufferView']], TY[a['componentType']], a['count'] * c, a.get('byteOffset', 0)).reshape(-1, c) if c > 1 else np.frombuffer(V[a['bufferView']], TY[a['componentType']], a['count'], a.get('byteOffset', 0))

# ------------------------------------------------------------ the marks
def mark(path, w, K=None, rec=()):
    import kit
    g, V = load(path); prims = g['meshes'][0]['primitives']; names = [g['nodes'][j]['name'] for j in g['skins'][0]['joints']]; ib = arr(g, V, g['skins'][0]['inverseBindMatrices']); bone = -ib[:, 12:15]
    H = float(getattr(K, 'H', .5)); hc = np.asarray(getattr(K, 'hc', (0, 1, .5)), float); tree = None
    if rec:
        ids = {n: i for i, n in enumerate(sorted({str(q[0]) for q in rec}))}; Q = np.vstack([q[2] for q in rec]); ti = np.concatenate([np.full(len(q[2]), ids[str(q[0])]) for q in rec]); tt = np.concatenate([q[1] for q in rec]); tree = cKDTree(Q); own = np.concatenate([np.full(len(q[2]), len(q) > 3 and q[3], bool) for q in rec])
    def values(items, P, N, near, along):
        o = np.zeros(len(P)); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]
        for q in items:
            if callable(q): o = np.maximum(o, np.clip(q(A, N, (P - hc) / H, P)[0], 0, 1)); continue
            n, a, *b = q if isinstance(q, tuple) else (q, None)
            if near is None or n not in ids: continue
            t = near[1]; m = near[0] == ids[n]; k = np.ones(len(P)) if along is None and a is None else smooth(along if a is None else a, 1. if not b else b[0], t); o = np.maximum(o, m * k)
        return o
    allv = []; found = dict(window=0, ends=0, flow=0)
    for p in prims:
        mat = g['materials'][p['material']]
        if mat['name'].startswith('eye'): continue
        v, n, uv = [arr(g, V, p['attributes'][q]).astype(float) for q in ('POSITION', 'NORMAL', 'TEXCOORD_0')]; f = arr(g, V, p['indices']).reshape(-1, 3).astype(np.int64); J, W = arr(g, V, p['attributes']['JOINTS_0']), arr(g, V, p['attributes']['WEIGHTS_0']); near = None
        def ask(X):
            if tree is None: return None
            d, i = tree.query(np.c_[np.abs(X[:, 0]), X[:, 1:]] if mat['name'] == 'membrane' else X, workers=2, distance_upper_bound=.012); ok = np.isfinite(d); i = np.minimum(i, len(ti) - 1); return np.where(ok, ti[i], -1), np.where(ok, tt[i], 0.)
        near = ask(v)
        if w.get('solid', True) and tree is not None and mat['name'] == 'skin' and own.any() and not own.all(): near = body(v, f, near, Q, own, ti, tt, ids)
        e, fl, sh = values(w['ends'], v, n, near, .35), values(w['flow'], v, n, near, .0), values(w['shed'], v, n, near, .35); pw = values([q for q in w['window'] if not callable(q)], v, n, near, None)
        if w['window'] and 'metallicRoughnessTexture' in mat['pbrMetallicRoughness']:
            im = g['textures'][mat['pbrMetallicRoughness']['metallicRoughnessTexture']['index']]; im = g['images'][im.get('source', im.get('extensions', {}).get('EXT_texture_webp', {}).get('source'))]; vi = im['bufferView']; pic = Image.open(io.BytesIO(V[vi])).convert('RGB'); S = min(pic.size[0], 1024)
            O, MK = kit.raster(uv, f, np.c_[v, n, pw].astype(np.float32), S); m = MK.astype(bool); P, N = O[m][:, :3].astype(float), O[m][:, 3:6].astype(float); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; named = [q for q in w['window'] if not callable(q)]; q = values([q for q in w['window'] if callable(q)], P, N, None, None)
            if named and tree is not None:  # the skin that shows between the locks belongs to the window too, so the sky is one calm surface
                nr = ask(P); on = values(named, P, N, nr, None); full = P[on > .6]
                if len(full) and 'None' in ids: gap = nr[0] == ids['None']; d = cKDTree(full[::max(1, len(full) // 60000)]).query(P[gap], workers=2, distance_upper_bound=.04)[0]; on[gap] = np.maximum(on[gap], smooth(.034, .020, np.minimum(d, 1.)))
                q = np.maximum(q, on)
            else: q = np.maximum(q, O[m][:, 6])
            z = np.zeros((S, S, 3)); z[m] = q[:, None]; z = kit.bleed(z, MK)[..., 0]
            found['window'] += float((q > .4).mean()); r_, g_, _ = pic.split(); b_ = Image.fromarray((np.clip(z, 0, 1) * 255 + .5).astype(np.uint8)).resize(pic.size, Image.BILINEAR); o = io.BytesIO(); Image.merge('RGB', (r_, g_, b_)).save(o, 'WEBP', quality=94, method=4); V[vi] = o.getvalue(); im['mimeType'] = 'image/webp'
            under(g, V, mat, z, uv, w); u = np.clip((uv * S).astype(int), 0, S - 1); pw = np.maximum(pw, z[u[:, 1], u[:, 0]])
        found['ends'] += float((e > .4).mean()); found['flow'] += float((fl > .2).mean())
        if e.any() or fl.any(): a = np.stack([e, fl], 1).astype(np.float32); g['bufferViews'].append({'buffer': 0, 'target': 34962, 'byteLength': 0}); V.append(a.tobytes()); g['accessors'].append({'bufferView': len(V) - 1, 'componentType': 5126, 'count': len(a), 'type': 'VEC2'}); p['attributes']['_WONDER'] = len(g['accessors']) - 1
        allv.append((v, J, W, pw, np.maximum(e, sh)))
    v, J, W, pw, e = [np.concatenate([q[i] for q in allv]) for i in range(5)]; top = J[np.arange(len(v)), W.argmax(1)]; at = lambda P, j: [names[int(j)], *[round(float(x), 4) for x in P - bone[j]]]; win = pw > .5
    c = np.asarray(w['heart'], float) if w['heart'] is not None else v[win].mean(0) if win.any() else bone[names.index('chest')] if 'chest' in names else v.mean(0); core = [i for i, q in enumerate(names) if not (q[-1] in 'LR' and len(q) > 2) and not q.startswith(('jaw', 'orb', 'ring', 'veil', 'perch'))]; hb = min(core, key=lambda i: np.linalg.norm(bone[i] - c)); size = float(max(np.ptp(v[:, 1]), np.ptp(v[:, 2]))); span = float(np.quantile(np.linalg.norm(v[win] - c, axis=1), .92)) * 1.5 if win.any() else size
    spots = []; hot = np.flatnonzero(e > .62)
    if len(hot):  # places as far from each other as possible
        d = np.full(len(hot), 1e9); k = hot[int(e[hot].argmax())]
        for _ in range(12):
            spots.append(at(v[k], top[k])); d = np.minimum(d, np.linalg.norm(v[hot] - v[k], axis=1)); j = int(d.argmax()); k = hot[j]
            if d[j] < size * .05: break
    src = source(w, names, bone, size, Q, ti, ids) if rec else source(w, names, bone, size)
    words = dict(v=1, sky=w['sky'] if w['window'] else None, colors=w['colors'], heart=at(c, hb), span=round(span / w['zoom'], 4), size=round(size, 3), into=w['into'], ends=bool(w['ends']), flow=bool(w['flow']), trace=w['trace'], pulse=w['pulse'], spots=spots, **({'power': src} if src else {}), **({'bring': w['bring']} if w.get('bring') else {})); node = next(q for q in g['nodes'] if 'mesh' in q); node['extras'] = {**node.get('extras', {}), 'wonder': words}; store(path, g, V)
    print('wonder:', *[f'{k} {found[k] * 100:.1f}%' for k in found if w[k]], f'spots {len(spots)}' if spots else '', f'power at {src[0]}' if src else '(no power= yet)', flush=True)
    for k in found:
        if w[k] and found[k] <= 0: print(f'wonder: WARNING nothing was marked for {k}, look at the place and size of your marks', flush=True)
def body(v, f, near, Q, own, ti, tt, ids):
    """The skin of the body listens only to itself. Parts lie in the same mesh and touch it, and the nearest sample of a corner of the skin can belong to a see-through whisker or cloud: small holes in the skin came from that."""
    import scipy.sparse as sp
    from scipy.sparse.csgraph import connected_components
    _, ix = np.unique(np.round(v * 20000).astype(np.int64), axis=0, return_inverse=True); ix = ix.ravel(); T = ix[f]; n = int(ix.max()) + 1
    lab = connected_components(sp.coo_matrix((np.ones(2 * len(T)), (np.r_[T[:, 0], T[:, 1]], np.r_[T[:, 1], T[:, 2]])), (n, n)), False)[1][ix]   # the closed pieces of the mesh
    io_ = np.flatnonzero(own); a, i = cKDTree(Q[io_]).query(v, workers=2); b = cKDTree(Q[~own]).query(v, workers=2)[0]; skin = (np.bincount(lab, a < b) > .5 * np.bincount(lab))[lab]   # a piece is skin when most of its corners lie on skin
    nm, t = near[0].copy(), near[1].copy(); far = a > .012; nm[skin] = np.where(far, -1, ti[io_[i]])[skin]; t[skin] = np.where(far, 0., tt[io_[i]])[skin]; none = ids.get('None', -1); held = int((skin & (near[0] != nm) & (near[0] != none) & (near[0] >= 0)).sum()); print(f'wonder: skin {skin.mean() * 100:.0f}% of the corners, {held} of them kept solid', flush=True); return nm, t
def source(w, names, bone, size, Q=None, ti=None, ids=None):
    """The place where the power of the creature gathers: [bone, x, y, z, reach / size]. A name that is wrong only gives a warning, a long build is never lost."""
    p = w['power']; k = round(float(w['reach'] / size if w['reach'] else .13), 4)
    if p is None: return None
    if isinstance(p, str):
        if p in names: return [p, 0., 0., 0., k]
        if ids and p in ids: m = Q[ti == ids[p]]; c = np.median(m, axis=0); c[0] *= abs(m[:, 0].min() + m[:, 0].max()) > .3 * np.ptp(m[:, 0])  # on both sides: the middle
        else: print(f'wonder: WARNING power: there is no bone and no colour called {p!r}; bones: {", ".join(names)}', flush=True); return None
    else: c = np.asarray(p, float)
    free = [i for i, q in enumerate(names) if not q.startswith(('orb', 'ring', 'veil', 'perch', 'prop', 'jaw'))]; b = min(free, key=lambda i: np.linalg.norm(bone[i] - c)); return [names[b], *[round(float(x), 4) for x in c - bone[b]], k]
def under(g, V, mat, z, uv, w):
    """The painted skin below a window gets the colours of its sky, for the far model and for anything that does not know about windows."""
    a, b, c = [hexc(q) for q in w['colors']]
    for key, k in ((mat['pbrMetallicRoughness'].get('baseColorTexture'), 1.), (mat.get('emissiveTexture'), .45)):
        if not key: continue
        im = g['textures'][key['index']]; im = g['images'][im.get('source', im.get('extensions', {}).get('EXT_texture_webp', {}).get('source'))]; pic = Image.open(io.BytesIO(V[im['bufferView']])); alpha = pic.getchannel('A') if pic.mode == 'RGBA' else None; p = np.asarray(pic.convert('RGB'), float) / 255; m = np.asarray(Image.fromarray((z * 255).astype(np.uint8)).resize(pic.size, Image.BILINEAR), float) / 255; m = smooth(.3, .52, m)[..., None]
        t = (a * .55 + b * .42 + c * .06) * k; t = np.where(t <= .0031308, t * 12.92, 1.055 * np.maximum(t, 1e-9) ** (1 / 2.4) - .055); q = Image.fromarray(((p * (1 - m) + t * m).clip(0, 1) * 255 + .5).astype(np.uint8)); q.putalpha(alpha) if alpha else None; o = io.BytesIO(); q.save(o, 'WEBP', quality=90, method=4); V[im['bufferView']] = o.getvalue(); im['mimeType'] = 'image/webp'

if __name__ == '__main__':  # python3 tools/forge/wonder.py model.glb power=horn | power=0,1.2,.4 [reach=.3] : sets or moves the source of power in a finished model, no new build needed
    a = dict(q.split('=', 1) for q in sys.argv[2:]); sys.exit(__doc__) if len(sys.argv) < 3 or 'power' not in a else None; g, V = load(sys.argv[1]); node = next(q for q in g['nodes'] if 'mesh' in q); names = [g['nodes'][j]['name'] for j in g['skins'][0]['joints']]; bone = -arr(g, V, g['skins'][0]['inverseBindMatrices'])[:, 12:15]
    v = np.concatenate([arr(g, V, p['attributes']['POSITION']) for p in g['meshes'][0]['primitives']]); size = float(max(np.ptp(v[:, 1]), np.ptp(v[:, 2]))); old = node.setdefault('extras', {}).setdefault('wonder', dict(v=1, sky=None, size=round(size, 3), into=None, ends=False, flow=False, trace=None, pulse=1, spots=[]))
    src = source(dict(power=tuple(float(x) for x in a['power'].split(',')) if ',' in a['power'] else a['power'], reach=float(a['reach']) if 'reach' in a else None), names, bone, old.get('size') or size)
    if src: old['power'] = src; store(sys.argv[1], g, V); print('wonder: power', *src)
