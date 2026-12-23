"""Water kit of the creatures 06 to 12, L1 and L2: flowing sheets with foam edges, solid tubes, small shoals and falls.

    from water_a_kit import *
    K = Sea('water_07'); W = K.W                       # a Beast with room for painted parts of its own
    W.sheet(P, paint, bones)                           # P: grid (n along, m across, 3); paint(t, q, X) -> colour, alpha, glow
    W.tube(line, radii, paint, bones)                  # solid round part that bends over several bones
    K.rel / K.lit                                      # set by your own coat mark: relief in metres, glow (N, 3)
    W.done()  before wonder(...) and K.save()
bones: a name | a list along t | 'root' (each column moves like the skin it is rooted in) | 'skin' (every point like the skin under it)
"""
from plans import *
import kit, hero
from eyes import alive
from scipy.interpolate import PchipInterpolator as PI
from scipy.spatial import cKDTree as KD
X = hexc; TAU = 6.283185
FOAM = X('#f4fdfb')
gauss = lambda x, w: np.exp(-(x / w) ** 2)
def polyline(pts, n):
    """evenly spaced points on a smooth curve"""
    P = catmull([V(*p) for p in pts], 400); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; f = np.linspace(0, L[-1], n); return np.stack([np.interp(f, L, P[:, i]) for i in range(3)], 1)
def carry(T, u0):
    """a side direction that travels along a curve without twisting"""
    u = unit(V(*u0) - T[0] * (V(*u0) @ T[0])); U = [u]
    for c in T[1:]: u = unit(u - c * (u @ c)); U.append(u)
    return np.array(U)
def ribbon(line, width, side, n=60, m=9, twist=0., cup=0., ruffle=0., waves=5., ph=0.):
    """grid of a flowing band. width: list along it (half width); side: direction across at the root; twist in turns; cup: hollow; ruffle: height of the waves at both edges"""
    C = polyline(line, n); T = unit3(np.gradient(C, axis=0)); S = carry(T, side); N = np.cross(T, S); t = np.linspace(0, 1, n); a = t * twist * TAU; S, N = S * np.cos(a)[:, None] + N * np.sin(a)[:, None], N * np.cos(a)[:, None] - S * np.sin(a)[:, None]
    w = PI(np.linspace(0, 1, len(width)), width)(t); q = np.linspace(-1, 1, m); G = C[:, None] + S[:, None] * (q[None, :] * w[:, None])[..., None] + N[:, None] * (w[:, None] * (cup * q[None] ** 2) + ruffle * np.abs(q[None]) ** 1.5 * np.sin(t[:, None] * waves * TAU + ph + q[None] * 1.1) * smooth(0, .15, t)[:, None])[..., None]; return G
def lace(d, Xp, w=.05, cell=.022, seed=3):
    """foam at an edge. d: metres inside the edge. Closed froth outside, further in only the thin walls of bubbles, then nothing."""
    n = noise3(Xp + seed, .55 / cell * .35, 3) - .5; u = np.clip(1 - (d + n * w * 1.1) / (w * 2.4), 0, 1); o = np.zeros(len(d)); k = u > 0
    if k.any():
        a = cracks(Xp[k], cell, seed, .45)[2]; b = cracks(Xp[k] + 5., cell * .48, seed + 4, .45)[2]; th = .06 + .95 * u[k] ** 1.6; o[k] = np.maximum(smooth(th, th - .16, a) * smooth(0, .35, u[k]), smooth(th, th - .20, b) * smooth(.3, .7, u[k]))
    return o
def water(cols=('#0b4a78', '#1592b4', '#7fe6e4'), alpha=(.80, .55), foam=.045, cell=.020, seed=1., glow=.22, wd=.2, ln=1., ends=(0., .9), run=1.2, streak=.55, sides=1.):
    """a paint for ribbon sheets: runs along t, darker in the middle, light threads that follow the stream, froth at both edges and where it ends"""
    def fn(t, q, P):
        w1 = noise3(np.c_[q * 1.4, t * ln * run, np.full(len(t), seed)], 1.6, 3) - .5; f = q * 1. + .35 * w1; s1 = noise3(np.c_[f * 5.5, t * ln * run * .8, np.full(len(t), seed + 3)], 1.5, 3); s2 = noise3(np.c_[f * 13, t * ln * run * 1.3, np.full(len(t), seed + 8)], 1.5, 2)
        c = ramp(cols, np.clip(.12 + .55 * np.abs(q) ** 1.6 + .9 * (s1 - .5) + .25 * t, 0, 1)); th = smooth(.60, .72, s1) * .55 + smooth(.60, .74, s2) * .35; c = mix(c, X('#d9fbf7'), th * streak)
        edge = 1 - np.abs(q) - .10 * smooth(.35, .75, s2) - .06; wob = .5 + .9 * noise3(np.c_[t * ln * 4, np.sign(q) * 3., np.full(len(t), seed)], 1.7, 3); d = np.minimum(edge * wd * sides + (1 - sides) * 9, (1 - t) * ln + .10 * (s1 - .75)); fo = lace(d - foam * .25 * wob, P, foam * wob, cell, int(seed) + 3); al = lerp(alpha[0], alpha[1], np.clip(t * .7 + .4 * (1 - s1), 0, 1)) + .25 * th; al = np.maximum(al * smooth(-.004, .012, d), fo * smooth(-.012, .004, d)); al = al * smooth(0, ends[0] + 1e-3, t) if ends[0] else al
        c = mix(c, FOAM, fo * .92); return c, np.clip(al, 0, 1), c * (glow * (1 + .5 * fo))[:, None]
    return fn
# clean creases: the shared build asks one point for its normal, so in a sharp valley it jumps to the neighbour's and the skin turns black there. For whole skins the mean of nine near points is taken, and the mesh is thinned less hastily (fewer folded triangles)
_g1 = kit.grads
def _gmean(A, P, *a):
    if len(P) < 3000: return _g1(A, P, *a)
    e = float(os.environ.get('CREASE', .010)); n = _g1(A, P) * 1.5
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1): n = n + _g1(A, P + V(sx, sy, sz) * e)
    return n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-9)
kit.grads = _gmean
class _Fs:
    def simplify(s, v, f, target_count, agg=3):
        for g in (1, 1, 1, 2, 3):      # gentle passes first; one gentle pass alone stops far above a small budget
            if len(f) <= target_count * 1.04: break
            v, f = _fs.simplify(v, f, target_count=target_count, agg=g)
        return v, f
_fs = kit.fs; kit.fs = _Fs()
def soften(v, f, w, width):
    """the shared build lets bones blend over 2 cm, whatever the size: on a giant that is a hard edge and the skin creases there. Spreads the weights along the skin over `width` metres"""
    import scipy.sparse as sp
    _, ix = np.unique(np.round(v * 20000).astype(np.int64), axis=0, return_inverse=True); ix = ix.ravel(); n = int(ix.max()) + 1; t = ix[np.asarray(f, np.int64)]; e = np.vstack([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]); q = np.zeros((n, 3)); q[ix] = v; W_ = np.zeros((n, w.shape[1])); W_[ix] = w; l = float(np.sqrt((np.linalg.norm(q[e[:, 0]] - q[e[:, 1]], axis=1) ** 2).mean())); A = sp.coo_matrix((np.ones(2 * len(e)), (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), (n, n)).tocsr(); A.data[:] = 1.; D = sp.diags(1 / np.maximum(np.asarray(A.sum(1)).ravel(), 1)); M = sp.identity(n) * .4 + D @ A * .6
    for _ in range(int(np.clip((width / l) ** 2 * 1.7, 1, 400))): W_ = M @ W_
    k = np.argsort(-W_, 1)[:, 4:]; np.put_along_axis(W_, k, 0., 1); W_ /= W_.sum(1, keepdims=True); return W_[ix].astype(np.float32)
def fangs(K, deg, L_, pal='tooth', fat=.27):
    """teeth that lie outside over the shut lower jaw, as on a crocodile: closed, curved, the root deep in the upper lip. deg: angles from the front, L_: lengths in head units. After freeze"""
    H = K.H; zc = K.hc[2] + H * lerp(K.mz[0], K.mz[1], .42)
    for a, l in zip(np.radians(deg), L_):
        d = V(np.sin(a), 0, np.cos(a)); y = K.my(V(0, 0, zc)[None])[0]
        for _ in range(3): p, nn = K.hit(V(0, y + .030 * H, zc), d, .9 * H + .2); y = K.my(p[None])[0]
        pl, _n = K.hit(V(0, y - .022 * H, zc), d, .9 * H + .2); nn = unit(nn * V(1, 0, 1)); out = max(0., float((pl - p) @ nn)); l = H * l; r = l * fat; root = p - nn * r * 1.5; root[1] = y + .036 * H; lip = p + nn * r * .25; lip[1] = y + .008 * H; bk = V(0, 0, 1) * l; low = p + nn * (out * .7 + r * .35) - bk * .10; low[1] = y - l * .55; tip = p + nn * (out * .8 - r * .1) - bk * .34; tip[1] = y - l; K.hard2([root, lip, low, tip], [r * 1.05, r, r * .62, r * .05], pal, 'head', n=12, seg=9)
class Waters:
    def __init__(s, K): s.K, s.g = K, {}
    def add(s, v, f, uv, t, paint, w, group, px, solid): s.g.setdefault(group, dict(solid=solid, q=[]))['q'].append(dict(v=v, f=f, uv=uv, paint=paint, w=w, px=px, t=t))
    def sheet(s, P, paint, bones, group='water', px=128, mirror=False, solid=False, wide=1.):
        n, m = P.shape[:2]; i, j = np.meshgrid(np.arange(n - 1), np.arange(m - 1), indexing='ij'); a = (i * m + j).ravel(); f = np.concatenate([np.c_[a, a + m, a + 1], np.c_[a + m, a + m + 1, a + 1]]); t, q = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m), indexing='ij'); v = P.reshape(-1, 3); uv = np.c_[t.ravel(), q.ravel() * .5 + .5]
        s.add(v, f, uv, (n, m), paint, bones, group, px, solid)
        if mirror: sw = lambda b: b[:-1] + ('L' if b[-1] == 'R' else 'R') if isinstance(b, str) and b[-1] in 'LR' else b; s.g[group]['q'].append(dict(v=v * V(-1, 1, 1), f=f[:, ::-1], uv=uv, paint=None, w=[sw(b) for b in bones] if isinstance(bones, (list, tuple)) else sw(bones), px=0, t=(n, m)))
    def tube(s, line, rad, paint, bones, group='solid', seg=12, n=40, px=96, flat=1., up=(0, 1, 0), mirror=False):
        C = polyline(line, n); T = unit3(np.gradient(C, axis=0)); S = carry(T, up); N = np.cross(T, S); r = PI(np.linspace(0, 1, len(rad)), rad)(np.linspace(0, 1, n)); a = np.linspace(0, TAU, seg + 1); P = C[:, None] + (S[:, None] * np.cos(a)[None, :, None] + N[:, None] * np.sin(a)[None, :, None] * flat) * r[:, None, None]; s.sheet(P[:, ::-1], paint, bones, group, px, mirror, True)
    def blobs(s, V_, F_, UV, paint, bones, group='bits', px=128, solid=True): s.add(V_, F_, UV, None, paint, bones, group, px, solid)
    def done(s):
        wg = kit.write_glb; me = s
        def write(path, bones, parts, *a, **k):
            sw_ = getattr(me.K, 'soft', .06 * me.K.H if me.K.H > 1.2 else 0.)
            if sw_: parts[0]['w'] = soften(np.asarray(parts[0]['v'], float), parts[0]['f'], np.asarray(parts[0]['w']), sw_)
            bn = [b[0] for b in bones]; bi = {q: i for i, q in enumerate(bn)}; T = KD(parts[0]['v'][::1]); SW = parts[0]['w']; ex, see = [], set()
            for name, G in me.g.items():
                Q = G['q']; own = [q for q in Q if q['paint'] is not None]; H = sum(q['px'] + 8 for q in own); WD = 1024 if not os.environ.get('DRAFT') else 512; k_ = 1 if WD == 1024 else .5; hs = [max(8, int(q['px'] * k_)) for q in own]; pad = 3; Hp = sum(h + 2 * pad for h in hs); C, A, E = np.zeros((Hp, WD, 3)), np.zeros((Hp, WD)), np.zeros((Hp, WD, 3)); y0 = 0; VV, NN, UU, FF, WW, o = [], [], [], [], [], 0
                for q in Q:
                    if q['paint'] is not None:
                        h = hs[own.index(q)] if False else hs[[id(z) for z in own].index(id(q))]; yy, xx = np.mgrid[0:h + 2 * pad, 0:WD]; t_ = (xx.ravel() / (WD - 1)); r_ = np.clip((yy.ravel() - pad) / (h - 1), 0, 1)
                        if q['t']: n, m = q['t']; P = q['v'].reshape(n, m, 3); fx, fy = t_ * (n - 1), r_ * (m - 1); ix, iy = np.minimum(fx.astype(int), n - 2), np.minimum(fy.astype(int), m - 2); gx, gy = (fx - ix)[:, None], (fy - iy)[:, None]; Xp = (P[ix, iy] * (1 - gx) + P[ix + 1, iy] * gx) * (1 - gy) + (P[ix, iy + 1] * (1 - gx) + P[ix + 1, iy + 1] * gx) * gy
                        else: Xp = np.c_[t_, r_, 0 * t_]
                        c, a_, e = q['paint'](t_, r_ * 2 - 1, Xp); sl = slice(y0, y0 + h + 2 * pad); C[sl] = np.asarray(c).reshape(-1, WD, 3); A[sl] = (np.ones(len(t_)) * a_).reshape(-1, WD); E[sl] = (np.asarray(e) * np.ones((len(t_), 3))).reshape(-1, WD, 3); q['row'] = (y0 + pad, h); last = q; y0 += h + 2 * pad
                    else: q['row'] = last['row']
                    v = q['v']; r0, h = q['row']; uv = np.c_[(q['uv'][:, 0] * (WD - 1) + .5) / WD, (r0 + q['uv'][:, 1] * (h - 1) + .5) / Hp]; b = q['w']
                    if isinstance(b, str) and b == 'skin': w = SW[T.query(v)[1]]
                    elif isinstance(b, str) and b == 'root': n, m = q['t']; w = np.tile(SW[T.query(v[:m])[1]], (n, 1))
                    elif isinstance(b, str): w = np.zeros((len(v), len(bn)), np.float32); w[:, bi[b]] = 1
                    elif isinstance(b, dict): w = SW[T.query(b['at'])[1]]      # {'at': points}: moves with the skin next to those points, one for every corner
                    elif isinstance(b, np.ndarray): w = b
                    else: n, m = q['t']; x = np.repeat(np.linspace(0, len(b) - 1, n), m); i = np.minimum(x.astype(int), max(0, len(b) - 2)); g = x - i; w = np.zeros((len(v), len(bn)), np.float32); r = np.arange(len(v)); ids = np.array([bi[z] for z in b] + [bi[b[-1]]]); np.add.at(w, (r, ids[i]), 1 - g); np.add.at(w, (r, ids[i + 1]), g)
                    VV.append(v); nn_ = normals(v, q['f']); nn_[np.linalg.norm(nn_, axis=1) < .5] = V(0, 1, 0); NN.append(nn_); UU.append(uv); FF.append(q['f'] + o); WW.append(w.astype(np.float32)); o += len(v)
                im = lambda a: (a.clip(0, 1) * 255 + .5).astype(np.uint8); d = dict(name=name, v=np.vstack(VV), n=np.vstack(NN), uv=np.vstack(UU), f=np.vstack(FF), w=np.vstack(WW), color=Image.fromarray(im(srgb(C))) if G['solid'] else Image.fromarray(np.dstack([im(srgb(C)), im(A)]), 'RGBA'), emit=Image.fromarray(im(srgb(E))), rough=getattr(me, 'rough', {}).get(name, .62 if G['solid'] else .38), double=not G['solid']); ex.append(d); see.add(name) if not G['solid'] else None
            if getattr(me.K, 'glass', None):      # part of the skin is clear: the same picture with an own see-through material
                p = parts[0]; S = p['color'].size[0]; O, MK = raster(p['uv'], p['f'].astype(np.int64), np.concatenate([p['v'], p['n']], 1).astype(np.float32), S); z = MK.astype(bool); al = np.ones((S, S)); al[z] = me.K.glass(O[z][:, :3].astype(float), unit3(O[z][:, 3:6].astype(float))); va = me.K.glass(p['v'], p['n']); cl = (va[p['f']] < .985).any(1); rgba = Image.fromarray(np.dstack([np.asarray(p['color'].convert('RGB')), (al.clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'); g_ = dict(p, name='glass', f=p['f'][cl], color=rgba); parts = [dict(p, f=p['f'][~cl])] + parts[1:]; ex.append(g_); see.add('glass')
            wg(path, bones, parts + ex, *a, **k); d = open(path, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20 + n])
            for m in J['materials']:
                if m['name'] in see: m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
                if m['name'].startswith('eye'): m['pbrMetallicRoughness']['roughnessFactor'] = .85
            j = json.dumps(J).encode(); j += b' ' * (-len(j) % 4); r = d[20 + n:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r); print('waters', {n: sum(len(q['f']) for q in G['q']) for n, G in me.g.items()})
        kit.write_glb = write
import struct, json
class Sea(Beast):
    def __init__(s, name): super().__init__(name); s.W = Waters(s); s.rel = s.lit = 0.; s.wet = None; s.alive = .45
    def _pal(s, p, t, x, P, N, wob=0.): return p['fn'](t, x, P, N) if p.get('fn') else super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): c, hm, ro, em = super()._skin(P, N); return c, hm + s.rel, ro if s.wet is None else s.wet, em + s.lit
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .8; m = len(e['v']) // (2 * len(s.dec)); [e['v'].__setitem__(slice((2 * i + j) * m, (2 * i + j + 1) * m), e['v'][(2 * i + j) * m:(2 * i + j + 1) * m] + q['d'] * V(1 - 2 * j, 1, 1) * getattr(s, 'eyeout', 0.)) for i, q in enumerate(s.dec) for j in (0, 1)]; return e
    def fold(s, r0=.010, r1=.011, up=.13, bone='head', k=.016):
        """the upper lid of the last K.look(lid=0) as one smooth fold. Returns its line"""
        D = s.dec[-1]; tp = D['shape'][:int(np.argmax(D['shape'][:, 0])) + 1]; lc = catmull(np.c_[tp, tp[:, 0] * 0], 24)[:, :2] + np.array([0, up]); q = D['o'] + (D['u'] * lc[:, :1] + D['v'] * lc[:, 1:]) * D['z']; d = (s.drop(s.b.arrays(), q, D['d']) - q) @ D['d']; t = np.linspace(-1, 1, 24); c = np.polyfit(t, d, 2); c = np.polyfit(t, np.maximum(d, np.polyval(c, t)), 2); L = q + D['d'] * np.polyval(c, t)[:, None]
        for i in range(23): s.b.cap(bone, L[i] - D['d'] * r0 * .6, L[i + 1] - D['d'] * r0 * .6, r0 + r1 * np.sin(np.pi * i / 23), r0 + r1 * np.sin(np.pi * (i + 1) / 23), k)
        return L
    def done(s, out, tex, skin, hard, sheet=None, res=.0066, tris=88000, head_tex=2.8):      # as in hero.py, but a draft of a giant keeps a grid that fits its size (hero.done always takes 9 mm, 26 m of whale do not fit into memory)
        if os.environ.get('DRAFT'): res, tris = max(.0092, res * 1.3), 44000
        s.eyes = [1] if s.dec else []; s.finish(out, skin, hard, sheet, {}, tex, res=res, tris=tris, head_tex=head_tex); json.dump(dict(H=float(s.H), hc=[float(q) for q in getattr(s, 'facecam', s.hc)], **({'whole': True} if getattr(s, 'glass', None) or getattr(s, 'whole', False) else {})), open(out + '.json', 'w'))      # whole: pack.mjs keeps a clear body in the far model
    def paint(s, fn, **k):
        """fn(A, N, q, P, n) -> colour, relief, glow (N, 3): the whole skin in one function. A: x made positive, q: head units"""
        def mk(A, N, q, P): c, s.rel, s.lit = fn(A, N, q, P, N * np.where(P[:, :1] < 0, V(-1, 1, 1), V(1, 1, 1))); return np.ones(len(P)), c, 0.
        k.setdefault('tex', 'matte' if 'rough' in k else 'slick');      # 'slick' in plans.py pins the gloss at .40 and never reads rough=
        k.setdefault('size', .05); k.setdefault('relief', .3); k.setdefault('tone', 0.); s.coat('#445566', '#445566', '#445566', marks=[mk], **k)
def rays(A, o, d, far=.9, n=90, inner=False):
    """for many points at once: how far along d the skin is met from outside (inner: from inside). Misses give nan"""
    d = np.broadcast_to(np.asarray(d, float), o.shape); t = np.linspace(0, far, n); f = np.stack([field(A, o + d * q) for q in t], 1); ins = (f > 0) if inner else (f < 0); hit = ins.any(1); i = np.maximum(np.argmax(ins, 1), 1); f0, f1 = f[np.arange(len(o)), i - 1], f[np.arange(len(o)), i]; g = t[i - 1] + (t[i] - t[i - 1]) * np.clip(f0 / (f0 - f1 + 1e-9), 0, 1); return np.where(hit, g, np.nan)
def fish(C, D, L, up=(0, 1, 0), bend=0.):
    """one tiny fish as points and faces: C middle, D direction, L length"""
    d = unit(D); s = unit(np.cross(V(*up), d)); u = np.cross(d, s); xs = np.array([.5, .30, .05, -.22, -.36, -.5]); hy = np.array([.0, .13, .17, .08, .03, .16]); hx = np.array([.0, .07, .09, .04, .012, .004]); v, uv = [], []
    for i, (x, h_, w_) in enumerate(zip(xs, hy, hx)):
        for a in np.arange(6) / 6 * TAU: v.append(V(*C) + d * x * L + u * np.cos(a) * h_ * L + s * (np.sin(a) * w_ + bend * (x - .1) ** 2 * (x < .1)) * L); uv.append((.5 - x, np.cos(a) * .5 + .5))
    f = [z for i in range(5) for j in range(6) for z in ([i * 6 + j, (i + 1) * 6 + j, i * 6 + (j + 1) % 6], [i * 6 + (j + 1) % 6, (i + 1) * 6 + j, (i + 1) * 6 + (j + 1) % 6])]; f = np.array(f); v = np.array(v); g = np.cross(v[f[12, 1]] - v[f[12, 0]], v[f[12, 2]] - v[f[12, 0]]); f = f if g @ (v[f[12]].mean(0) - (V(*C) + d * .15 * L)) > 0 else f[:, ::-1]; return v, f, np.array(uv)
def pupil(o, x, y, at, r, col='#04070d', soft=.10):
    """a clear dark pupil over the finished eye picture (c, e); light spots stay"""
    c, e = o; c, e = np.array(c, float), np.array(e, float); m = smooth(1. + soft, 1. - soft, np.hypot((x - at[0]) / r[0], (y - at[1]) / r[1])); m = m * smooth(.85, .60, c[..., :3].min(-1)); c[..., :3] = mix(c[..., :3], X(col), m); e[..., :3] = e[..., :3] * (1 - m)[..., None]; return c, e
def filament(C, r, m=5):
    """one fine thread along the points C, radius r[0] to r[1]. For W.blobs, uv = (along, round)"""
    n = len(C); T = unit3(np.gradient(C, axis=0)); S = carry(T, (0, 1, 0) if abs(T[0][1]) < .9 else (1, 0, 0)); N = np.cross(T, S); R = np.linspace(0, 1, n); a = np.arange(m) / m * TAU; w = lerp(r[0], r[1], R); v = (C[:, None] + (S[:, None] * np.cos(a)[None, :, None] + N[:, None] * np.sin(a)[None, :, None]) * w[:, None, None]).reshape(-1, 3); f = np.array([z for i in range(n - 1) for j in range(m) for z in ([i * m + j, i * m + (j + 1) % m, (i + 1) * m + j], [i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j])]); g = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if g @ (v[f[0]].mean(0) - C[0]) > 0 else f[:, ::-1]; return v, f, np.c_[np.repeat(R, m), np.tile(.5 + .5 * np.cos(a), n)]
def thread(C, R, m=4):
    """like filament, but with one radius for every point, so few corners still give a round closed tip"""
    C = np.asarray(C, float); v, f, u = filament(C, (1., 1.), m); v = (C[:, None] + (v.reshape(len(C), m, 3) - C[:, None]) * np.asarray(R, float)[:, None, None]).reshape(-1, 3); return v, f, u
def orb(c, r, n=12, m=16):
    """a ball for W.blobs. uv = (round, height)"""
    a, b = np.linspace(-np.pi / 2, np.pi / 2, n), np.linspace(0, TAU, m + 1); v = np.stack([np.outer(np.cos(a), np.sin(b)), np.outer(np.sin(a), np.ones(m + 1)), np.outer(np.cos(a), np.cos(b))], 2).reshape(-1, 3); w = m + 1; f = np.array([z for i in range(n - 1) for j in range(m) for z in (([[i * w + j, i * w + j + 1, (i + 1) * w + j]] if i else []) + ([[i * w + j + 1, (i + 1) * w + j + 1, (i + 1) * w + j]] if i < n - 2 else []))]); return v * r + V(*c), f, np.c_[np.tile(np.linspace(0, 1, m + 1), n), np.repeat(np.linspace(0, 1, n), m + 1)]
def shoal(items): V_, F_, U_, o = [], [], [], 0; [(V_.append(v), F_.append(f), U_.append(u)) for v, f, u in items]; k = np.cumsum([0] + [len(v) for v in V_[:-1]]); return np.vstack(V_), np.vstack([f + q for f, q in zip(F_, k)]), np.vstack(U_)
