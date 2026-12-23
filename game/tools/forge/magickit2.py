"""magickit2.py: tools for the magic class, creatures 06 to 12, L1, L2.

    from magickit2 import *
    posed(K)                          where every bone stands in the pose of the picture: name -> 4 x 4 matrix
    follow(K, names, rest, target)    turns a chain of bones so that it lies along a line in the picture
    unpose(K, bone, P)                a point of the picture, put back into the resting body (for K.ball, K.leaf ... on one bone)
    smoothchain(K, names, joints)     soft skin over a long chain (back, neck, tail), so that it bends without kinks
    C = Cloth(K); C.pic(name, w, h, paint); C.sheet(name, P, t, x, weights, ...)   thin painted sheets with real see-through pictures: silk, water, light, glass
    ribbon(...), disc(...), globe(...)   grids of points for C.sheet
Sheets may be drawn where they stand in the picture (posed=True); the kit works out where that is in the resting body."""
import json, struct
import kit as kit_, hero as hero_, forge as forge_
from plans import *
from PIL import Image
TAU, PI = 2 * np.pi, np.pi; D2R = np.radians
gauss = lambda x, c, w: np.exp(-((x - c) / w) ** 2)

# ------------------------------------------------------------ the pose, as stage.py reads it
def eulerm(r): return _em(r)
def _em(r):
    cx, sx, cy, sy, cz, sz = np.cos(r[0]), np.sin(r[0]), np.cos(r[1]), np.sin(r[1]), np.cos(r[2]), np.sin(r[2]); return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
def euler(R): return [float(np.arctan2(R[2, 1], R[2, 2])), float(-np.arcsin(np.clip(R[2, 0], -1, 1))), float(np.arctan2(R[1, 0], R[0, 0]))]
def turn(a, c):
    a, c = unit(a), unit(c); v = np.cross(a, c); s_, k = np.linalg.norm(v), a @ c; X = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + X + X @ X * ((1 - k) / (s_ * s_ + 1e-12))
def frame(f, u):
    """Turn that puts +z on f and +y as near to u as it goes."""
    f = unit(f); x = unit(np.cross(V(*u), f)); return np.stack([x, np.cross(f, x), f], 1)
def posed(K, pose=None):
    pose = K.pose if pose is None else pose; par = {n: p for n, p, _ in K.b.bones}; at = {n: np.asarray(a, float) for n, _, a in K.b.bones}; M = {n: np.eye(4) for n in par}
    def under(q, n):
        while q is not None:
            if q == n: return True
            q = par.get(q)
        return False
    for n, r in pose.items():
        if n not in M: continue
        p = (M[n] @ np.r_[at[n], 1])[:3]; D = np.eye(4); D[:3, :3] = _em(r); D[:3, 3] = p - D[:3, :3] @ p
        for q in par:
            if under(q, n): M[q] = D @ M[q]
    return M
def follow(K, names, rest, target):
    """rest: joints of the chain in the resting body, one more than names. target: the same joints in the picture; only directions count."""
    for i, n in enumerate(names):
        K.pose.pop(n, None); M = posed(K); K.pose[n] = euler(turn(M[n][:3, :3] @ (V(*rest[i + 1]) - V(*rest[i])), V(*target[i + 1]) - V(*target[i])))
def face(K, n, f, u=(0, 1, 0)):
    """Turns bone n so that its front (+z of the resting body) looks along f with its crown near u."""
    K.pose.pop(n, None); M = posed(K); K.pose[n] = euler(frame(V(*f), V(*u)) @ M[n][:3, :3].T)
def unpose(K, bone, P, M=None): M = posed(K) if M is None else M; P = np.asarray(P, float); return (P - M[bone][:3, 3]) @ M[bone][:3, :3]
def swing(K, n, axis, a):
    """One more turn of bone n by a radians round an axis of the picture."""
    ax = unit(V(*axis)); X = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); R = np.eye(3) + np.sin(a) * X + (1 - np.cos(a)) * X @ X; K.pose[n] = euler(R @ _em(K.pose.get(n, [0, 0, 0])))
def onto(K, bone, P, M=None): M = posed(K) if M is None else M; P = np.asarray(P, float); return P @ M[bone][:3, :3].T + M[bone][:3, 3]

# ------------------------------------------------------------ soft weights along a chain
def hats(names, joints, soft, u):
    """names: bones along u (growing), joints: place where each bone starts. Returns (len(u), len(names))."""
    k = np.asarray(joints, float); s_ = np.broadcast_to(np.asarray(soft, float), k.shape); o = np.zeros((len(u), len(names)))
    for i in range(len(names)): a = np.ones(len(u)) if i == 0 else smooth(k[i] - s_[i], k[i] + s_[i], u); c = np.zeros(len(u)) if i == len(names) - 1 else smooth(k[i + 1] - s_[i + 1], k[i + 1] + s_[i + 1], u); o[:, i] = a * (1 - c)
    return o / np.maximum(o.sum(1, keepdims=True), 1e-9)
def smoothchain(K, names, joints, soft, along):
    """along: f(P) -> place on the chain. The part of the skin that belongs to the chain is shared out anew, softly."""
    old = kit_.skin
    def skin(A, P, nb, side):
        W = old(A, P, nb, side); i = [K.b.names[n] for n in names]; m = W[:, i].sum(1); W[:, i] = (hats(names, joints, soft, along(P)) * m[:, None]).astype(W.dtype); return W
    kit_.skin = skin

def rod(ax, a):
    ax = unit(V(*ax)); X = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); return np.eye(3) + np.sin(a) * X + (1 - np.cos(a)) * X @ X
def solid(draw, res=.01, tris=3000):
    """A soft shape of its own, not part of the body: draw(b) puts caps, slabs and balls into a fresh Body with one bone 'x' (shapes stand at x > 0). Returns points, triangles and the field f(P)."""
    b = forge_.Body(); b.bone('x', None, (0, 0, 0)); draw(b); A = b.arrays(); lo = np.min([np.minimum(q[2:5], q[5:8]) - .16 if q[0] != 1 else np.array(q[2:5]) - np.array(q[5:8]) - .06 for q in b.p], 0); hi = np.max([np.maximum(q[2:5], q[5:8]) + .16 if q[0] != 1 else np.array(q[2:5]) + np.array(q[5:8]) + .06 for q in b.p], 0); v, f = forge_.polygonise(A, lo, hi, res); v, f = kit_.fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=min(tris, len(f) - 1), agg=3); v = v.astype(float); n = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f[:, ::-1] if (n * forge_.grads(A, v[f].mean(1))).sum() < 0 else f; return v, f, lambda P: field(A, np.asarray(P, float))

# ------------------------------------------------------------ sheets
def ribbon(C, W, nrm, m=40, nx=9, cup=0., ruf=0., waves=4., twist=0., seed=0., roll=None, spread=None):
    """A long sheet along C. W: half widths along it (number, list or array of m). nrm: way its face looks (one or one per point of C). ruf: depth of the ruffles at the edges, twist: turns of the face along the way (radians), roll: list of angles instead. Returns P, t, x."""
    C = np.asarray(C, float); nrm = np.asarray(nrm, float); u0 = np.linspace(0, 1, len(C)); t = np.linspace(0, 1, m)
    if len(C) != m: nrm = nrm if nrm.ndim == 1 else np.stack([np.interp(t, u0, nrm[:, k]) for k in range(3)], 1); C = catmull(C, m)
    T = unit3(np.gradient(C, axis=0)); N = np.tile(nrm, (m, 1)) if nrm.ndim == 1 else nrm; N = unit3(N - T * (T * N).sum(1)[:, None]); S = np.cross(T, N)
    a = np.interp(t, np.linspace(0, 1, len(roll)), roll) if roll is not None else twist * t; S, N = S * np.cos(a)[:, None] + N * np.sin(a)[:, None], N * np.cos(a)[:, None] - S * np.sin(a)[:, None]
    w = np.full(m, float(W)) if np.isscalar(W) else np.asarray(W, float) if len(W) == m else PchipInterpolator(np.linspace(0, 1, len(W)), W)(t); X = np.linspace(-1, 1, nx)
    r = np.sin(t[:, None] * waves * TAU + np.sign(X)[None] * .9 + seed + X[None] * 1.1) * np.abs(X)[None] ** 1.8 * smooth(.03, .30, t)[:, None]
    P = C[:, None] + S[:, None] * (w[:, None] * X[None])[..., None] + N[:, None] * (w[:, None] * (cup * X[None] ** 2 + ruf * r))[..., None]; return P, np.tile(t[:, None], (1, nx)), np.tile(X * .5 + .5, (m, 1))
def disc(c, n, r, seg=36, k=4, u=(0, 1, 0), dome=0.):
    """Flat round picture. t down and x across run 0..1 over its square."""
    n = unit(V(*n)); e1 = np.cross(V(*u), n); e1 = unit(e1) if np.linalg.norm(e1) > 1e-3 else V(1, 0, 0); e2 = np.cross(n, e1); a = np.linspace(0, TAU, seg + 1); q = np.linspace(.001, 1, k)[:, None]; P = V(*c) + ((e1 * np.cos(a)[None, :, None] + e2 * np.sin(a)[None, :, None]) * (q * r)[..., None]) + n * (dome * r * (1 - q ** 2))[..., None]; return P, .5 - .5 * q * np.sin(a)[None], .5 + .5 * q * np.cos(a)[None]
def globe(c, r, axis=(0, 0, 1), up=(0, 1, 0), a0=0., a1=180., n=17, seg=32, inside=False):
    """Part of a ball round `axis`, from a0 to a1 degrees away from it. The picture is looked at along the axis: middle = pole, rim = a1."""
    ax = unit(V(*axis)); e1 = unit(np.cross(V(*up), ax)); e2 = np.cross(ax, e1); th, ph = np.meshgrid(D2R(np.linspace(a0, a1, n)), np.linspace(0, TAU, seg + 1), indexing='ij'); d = ax * np.cos(th)[..., None] + (e1 * np.cos(ph)[..., None] + e2 * np.sin(ph)[..., None]) * np.sin(th)[..., None]
    q = np.sin(th) if a1 - a0 <= 91 else (th - D2R(a0)) / D2R(a1 - a0); return V(*c) + d * r, .5 - .5 * q * np.sin(ph), .5 + .5 * q * np.cos(ph)
def nz(t, x, ft, fx, seed=0., o=4): return noise3(np.c_[(np.asarray(x) * fx).ravel(), (np.asarray(t) * ft).ravel(), np.full(np.size(t), seed * 7.31)], 1., o).reshape(np.shape(t))
def R3(cs, t): t = np.asarray(t); return ramp(cs, np.clip(t, 0, 1).ravel()).reshape(*t.shape, 3)
def star(dx, dy, r):
    """One soft star: a round heart and four fine straight rays."""
    a, c = np.abs(dx) / r, np.abs(dy) / r; return np.clip(np.exp(-(a ** 2 + c ** 2) * 22) * 1.2 + .8 * np.exp(-a * 3.2 - (c * 16) ** 1.1) + .8 * np.exp(-c * 3.2 - (a * 16) ** 1.1) + .16 * np.exp(-(a ** 2 + c ** 2) * 1.6), 0, 1)

def eyefold(K, _d, D, pts, up, r, out, H, n=17, k=.014, ends=.14):
    """A fold of skin along a row of points of the drawn eye. up: how far above the row (eye units), r: thickness in heads, out: how far it stands off."""
    c_ = catmull(np.c_[pts, pts[:, 0] * 0], n)[:, :2] + V(0, up); q_ = K.drop(D, _d['o'] + (_d['u'] * c_[:, :1] + _d['v'] * c_[:, 1:]) * _d['z'], _d['d']) + _d['d'] * out * H; t_ = np.linspace(0, 1, n); R_ = r * H * (ends + (1 - ends) * np.sin(PI * np.clip(t_ * .9 + .06, 0, 1)) ** .6)
    for i in range(n - 1): K.b.cap('head', q_[i], q_[i + 1], R_[i], R_[i + 1], k * H)
def seated(K, c, r):
    """The painted eye lies exactly on the round eyeball (middle c, radius r) and not in front of it."""
    ey = K._eyes
    def f(iris, one, S=512): p = ey(iris, one, S); v = p['v']; c_ = c * np.where(v[:, :1] < 0, [[-1, 1, 1]], [[1, 1, 1]]); d = unit3(v - c_); p['n'] = d; p['v'] = c_ + d * (r + .0018); p['rough'] = .85; return p
    K._eyes = f
def iris_paint(cols, pupil=.44, shape='round', tall=.8, edge=.06, light=(-.30, .28), glint=.4, flecks=0, glow=.24, start=None, extra=None):
    """One way of painting eyes for the whole class: colours from the pupil to the rim, fine threads, a soft pupil, light through eyes.alive."""
    from eyes import alive
    ep = hero_.eye_paint; st_ = pupil if start is None else start
    def paint(x, y, shp, **k):
        ix, iy, ir = k['iris']; c, _ = ep(x, y, shp, **{**k, 'slit': 0, 'spark': 0., 'edge': edge}); a_ = c[..., 3]; ins = smooth(.012, -.012, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shp, shp[:1]]), np.zeros(len(shp) + 1)], 90)[:-1, :2]).reshape(x.shape) + .02); u, v = (x - ix) / ir, (y - iy) / ir; r = np.hypot(u, v); an = np.arctan2(u, v)
        g = R3(cols, (r - st_) / (1.02 - st_)); g = g * (1 - .20 * (.5 + .5 * np.cos(an * 44 + 2.5 * np.sin(an * 5))) * smooth(st_, st_ + .2, r))[..., None]; rg = np.random.default_rng(3)
        for _ in range(flecks): a0, r0, w0 = rg.uniform(-PI, PI), rg.uniform(st_ + .1, .92), rg.uniform(.014, .034); g = mix(g, X1('#fff0b8'), .85 * np.exp(-(((u - r0 * np.sin(a0)) ** 2 + (v - r0 * np.cos(a0)) ** 2) / w0 ** 2)))
        p = r - pupil if shape == 'round' else np.hypot(u / pupil, v / tall) * pupil - pupil; g = mix(g, X1(k['pupil']), smooth(.03, -.03, p)); g = extra(u, v, g) if extra else g; q = mix(c[..., :3], g, ins); return alive(np.dstack([q, a_]), g * glow * ins[..., None], x, y, iris=(ix, iy, ir), calm=1, light=light, edge=edge, glint=glint)
    hero_.eye_paint = paint
X1 = lambda h_: hexc(h_)
def edge_of_eye(K, _d, c, r):
    """f(A) -> distance to the drawn edge of the eye and the height on it (-1 low .. 1 high): for a thin dark lid line in the skin."""
    SH = _d['shape']; o = catmull(np.c_[np.vstack([SH, SH[:1]]), np.zeros(len(SH) + 1)], 200)[:, :2]; q = _d['o'] + (_d['u'] * o[:, :1] + _d['v'] * o[:, 1:]) * _d['z']; T = cKDTree(c + unit3(q - c) * r); return lambda A: (lambda d, i: (d, o[i, 1]))(*T.query(A))
def stilljaw(K):
    """The mouth is one closed line: the jaw bone hardly moves the skin."""
    sk = kit_.skin
    def still(A, P, nb, side): W = sk(A, P, nb, side); j, hd = K.b.names['jaw'], K.b.names['head']; W[:, hd] += W[:, j] * .94; W[:, j] *= .06; return W
    kit_.skin = still

class Cloth:
    def __init__(s, K):
        s.K, s.pics, s.q = K, {}, []; wg = kit_.write_glb
        def write(path, bones, parts, quality=90):
            ex = s.build([b[0] for b in bones]); wg(path, bones, parts + ex, quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
            for m in j['materials']:
                if m['name'] in s.pics and s.pics[m['name']]['blend'] and not s.pics[m['name']]['cut']: m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
            j = json.dumps(j, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
        kit_.write_glb = write
    def pic(s, name, w, h, paint, blend=True, double=True, rough=.6, cut=False, bump=1.):
        """paint(t, x) -> colour (h, w, 3) in linear light, alpha (h, w) or 1, glow (h, w, 3). t runs down 0..1, x across 0..1."""
        s.pics[name] = dict(size=(w, h), paint=paint, blend=blend, double=double, rough=rough, cut=cut, bump=bump)   # cut: hard outline instead of see-through. paint may return a 4th array: relief (1 = as deep as a pixel is wide), rough may be a number
    def atlas(s, name, w, h, parts, **k):
        """Several pictures on one sheet of paper. parts: key -> (x0, t0, x1, t1, paint), places 0..1. Afterwards C.sheet(key, ...) finds its own part."""
        s.at = getattr(s, 'at', {}); s.at.update({q: (name, v[:4]) for q, v in parts.items()})
        def paint(t, x):
            c, a, e, hh = np.zeros((h, w, 3)), np.zeros((h, w)), np.zeros((h, w, 3)), np.zeros((h, w))
            for x0, t0, x1, t1, fn in parts.values(): i0, i1, j0, j1 = int(t0 * h), int(t1 * h), int(x0 * w), int(x1 * w); tt, xx = np.mgrid[0:i1 - i0, 0:j1 - j0]; q = fn((tt + .5) / (i1 - i0), (xx + .5) / (j1 - j0)); c[i0:i1, j0:j1], a[i0:i1, j0:j1], e[i0:i1, j0:j1] = q[:3]; hh[i0:i1, j0:j1] = q[3] if len(q) > 3 else 0
            return c, a, e, hh
        s.pic(name, w, h, paint, **k)
    def sheet(s, name, P, t, x, w, mirror=False, posed=False, flip=False, box=(0, 0, 1, 1)):
        """P: (m, n, 3) points. w: name of a bone, or list of (bone, array of the grid's shape or number), or f(P flat) -> the same list. box: part of the picture (x0, t0, x1, t1)."""
        if name in getattr(s, 'at', {}): name, box = s.at[name]
        P = np.asarray(P, float); m, n = P.shape[:2]; t, x = np.broadcast_to(t, (m, n)), np.broadcast_to(x, (m, n)); i, j = [q.ravel() for q in np.meshgrid(np.arange(m - 1), np.arange(n - 1), indexing='ij')]; a = i * n + j; f = np.concatenate([np.c_[a, a + 1, a + n], np.c_[a + 1, a + n + 1, a + n]]); f = f[:, ::-1] if flip else f; v = P.reshape(-1, 3)
        w = w(v) if callable(w) else [(w, 1.)] if isinstance(w, str) else w; w = [(b, np.broadcast_to(np.asarray(q, float).ravel() if np.size(q) > 1 else q, (len(v),)).copy()) for b, q in w]; w_, h_ = s.pics[name]['size']; px, pt = 1. / w_, 1. / h_; uv = np.c_[lerp(box[0] + px, box[2] - px, x.ravel()), lerp(box[1] + pt, box[3] - pt, t.ravel())]; s.q.append((name, v, f, uv, w, posed))
        if mirror: s.q.append((name, v * V(-1, 1, 1), f[:, ::-1], uv, [(b[:-1] + 'L' if b[-1] == 'R' and b[:-1] + 'L' in s.K.b.names else b, q) for b, q in w], posed))
    def mesh(s, name, v, f, t, x, w, posed=False, mirror=False):
        """Any triangles. t, x: place in the picture for every point."""
        box = (0, 0, 1, 1)
        if name in getattr(s, 'at', {}): name, box = s.at[name]
        v = np.asarray(v, float); uv = np.c_[lerp(box[0], box[2], np.clip(x, .003, .997)), lerp(box[1], box[3], np.clip(t, .003, .997))]; w = [(w, 1.)] if isinstance(w, str) else w; w = [(b, np.broadcast_to(np.asarray(q, float), (len(v),)).copy()) for b, q in w]; s.q.append((name, v, f, uv, w, posed))
        if mirror: s.q.append((name, v * V(-1, 1, 1), f[:, ::-1], uv, [(b[:-1] + 'L' if b[-1] == 'R' and b[:-1] + 'L' in s.K.b.names else b, q) for b, q in w], posed))
    def build(s, bn):
        bi = {b: i for i, b in enumerate(bn)}; M = posed(s.K); MM = np.stack([M[b] for b in bn]); out = []
        for name, p in s.pics.items():
            z = [q for q in s.q if q[0] == name]
            if not z: continue
            vv, nn, uu, ff, ww, o = [], [], [], [], [], 0
            for _, v, f, uv, w, po in z:
                W = np.zeros((len(v), len(bn)), np.float32)
                for b, k in w: W[:, bi[b]] += k
                if (W > 1e-4).sum(1).max() > 4: k_ = np.sort(W, 1)[:, -4][:, None]; W = np.where(W >= k_, W, 0)
                W = W / np.maximum(W.sum(1, keepdims=True), 1e-6)
                if po: I = np.linalg.inv(np.einsum('ij,jkl->ikl', W, MM)); v = np.einsum('ikl,il->ik', I[:, :3, :3], v) + I[:, :3, 3]
                vv.append(v); v0 = z[len(nn)][1]; nn.append(s.force[id(v0)] if id(v0) in getattr(s, 'force', {}) else kit_.normals(v, f)); uu.append(uv); ff.append(f + o); ww.append(W); o += len(v)
            w_, h_ = p['size']; t, x = np.mgrid[0:h_, 0:w_]; q_ = p['paint']((t + .5) / h_, (x + .5) / w_); c, a, e = q_[:3]; u8 = lambda q: (srgb(np.clip(q, 0, 1)) * 255 + .5).astype(np.uint8); col = Image.fromarray(np.dstack([u8(c), (np.clip(np.broadcast_to(a, (h_, w_)), 0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA') if p['blend'] else Image.fromarray(u8(c)); f = np.vstack(ff); print('cloth', name, len(f), 'tris')
            out.append(dict(name=name, v=np.vstack(vv), n=np.vstack(nn), uv=np.vstack(uu), f=f, w=np.vstack(ww), color=col, emit=Image.fromarray(u8(np.broadcast_to(e, (h_, w_, 3)))), rough=p['rough'], double=p['double'], blend=p['blend']))
            if len(q_) > 3 and np.ptp(q_[3]) > 0: g_ = q_[3] * p['bump']; dy, dx = np.gradient(g_); N_ = unit3(np.dstack([-dx, dy, np.ones(g_.shape)]).reshape(-1, 3)).reshape(h_, w_, 3); out[-1]['normal'] = Image.fromarray(((N_ * .5 + .5) * 255 + .5).astype(np.uint8))
        return out

# ------------------------------------------------------------ real fur: many small see-through brushes that hug the body
def p_locks(root, mid, tip, seed=1, n=9, glow=.0, broad=1., cut=.55, var=.35):
    """One brushful of hair for C.atlas: n fine locks, each runs out in its own point. Colours from the root to the tips."""
    def fn(t, x):
        g = np.random.default_rng(seed); A = np.zeros(t.shape); c = np.zeros(t.shape + (3,)); u = 2 * x - 1; H_ = np.zeros(t.shape); order = g.permutation(n)
        for i in order:
            x0 = (-1 + 2 * (i + .5) / n) * .80; k = g.uniform(-.16, .16); L_ = g.uniform(cut, 1.) * (1 - .30 * abs(x0)); q = t / L_; mx = x0 + k * t ** 1.6 + .035 * np.sin(t * 7 + i * 2.1); w_ = broad * 1.55 / n * np.interp(q, [0, .25, .6, .88, 1, 1.01], [.85, 1., .78, .34, .02, 0]); d = np.abs(u - mx) / np.maximum(w_, 1e-4); a = smooth(1.05, .62, d) * (q < 1) * (w_ > .002); b_ = 1 + g.uniform(-var, var); st_ = .5 + .5 * np.sin((u - mx) / np.maximum(w_, .01) * 5 + i); cc = R3([root, mid, tip], np.clip(q * .95 + .06 * b_ - .05, 0, 1)) * (b_ * (.88 + .12 * st_) * (.80 + .20 * smooth(1., .3, d)))[..., None]; c = np.where((A < .02)[..., None], cc, mix(c, cc, a)); H_ = np.where(a > .5, (1 - np.minimum(d, 1) ** 2) * 2, H_); A = np.maximum(A, a)
        A = A * smooth(0, .16, t); return c, np.clip(A, 0, 1), c * glow, H_
    return fn
def coatof(K, C, A, size, rule, seed=5, res=.012, stand=.0, bow=.35, fade=None, m=4, nx=3, order=None, base=.003):
    """A coat of fur cards over the finished body. A: arrays of the body. size(P) -> distance between two brushes. rule(P, n) -> dict(L, w, d (N, 3), lift, key (N names of pictures)); L <= 0: bald there. Every card hugs the skin and takes the skin's light, so that no dark backs show."""
    b = K.b; pos = [q for q in b.p if q[-1] > 0]; lo = np.min([np.minimum(q[2:5], q[5:8]) - .22 if q[0] != 1 else np.array(q[2:5]) - max(q[5:8]) - .05 for q in pos], 0); hi = np.max([np.maximum(q[2:5], q[5:8]) + .22 if q[0] != 1 else np.array(q[2:5]) + max(q[5:8]) + .05 for q in pos], 0); lo[0] = -.03; v, f = forge_.polygonise(A, lo, hi, res); v = v.astype(float); ce = v[f].mean(1); f = f[ce[:, 0] > .001]; P, S = kit_.scatter(v, f, size, seed); g = forge_.grads(A, P); P = P - g * field(A, P)[:, None]; R = rule(P, g); ok = R['L'] > .004; P, g = P[ok], g[ok]; L, w, d, lift, key = [np.asarray(R[k])[ok] for k in ('L', 'w', 'd', 'lift', 'key')]; rg = np.random.default_rng(seed)
    d = d - g * (d * g).sum(1)[:, None]; d = unit3(d + 1e-6); sd = np.cross(g, d); d = unit3(d + sd * rg.normal(0, .10, len(d))[:, None]); sd = np.cross(g, d); L = L * rg.uniform(.82, 1.18, len(L)); T = np.linspace(0, 1, m); X = np.linspace(-1, 1, nx); G = np.zeros((len(P), m, nx, 3))
    for i, t in enumerate(T):
        q = P + d * (L * (t - .10))[:, None]
        if i:
            for _ in range(2): h_ = field(A, q); gq = forge_.grads(A, q); want = (lift * L) * t ** 1.3 + base; q = q - gq * np.clip(h_ - want, -1, .10)[:, None] * (1. if t < .8 else .8)
        else: q = q - g * (.008 - base)
        for j, x in enumerate(X): G[:, i, j] = q + sd * (w * x)[:, None] - g * (bow * w * x * x)[:, None]
    bn = [q[0] for q in b.bones]; bi = {q: i for i, q in enumerate(bn)}; pr = lambda q, c_: bi[q[:-1] + c_] if q[-1] in 'LR' and q[:-1] + 'R' in bi else bi[q]; W = forge_.skin(A, P, len(bn), np.array([[pr(q, 'L'), pr(q, 'R')] for q in bn])); o = order(P) if order else P[:, 1]; o = np.argsort(o); C.force = getattr(C, 'force', {}); a = np.arange(m * nx).reshape(m, nx); q0 = np.concatenate([np.c_[a[:-1, :-1].ravel(), a[1:, :-1].ravel(), a[:-1, 1:].ravel()], np.c_[a[:-1, 1:].ravel(), a[1:, :-1].ravel(), a[1:, 1:].ravel()]])
    v_ = G[o].reshape(-1, 3); n_ = np.repeat(g[o], m * nx, 0) + np.tile(np.tile(X, m), len(o))[:, None] * np.repeat(sd[o], m * nx, 0) * .30; n_ = unit3(n_); F = (np.arange(len(o))[:, None, None] * m * nx + q0[None]).reshape(-1, 3); uu = np.zeros((len(o), m * nx, 2)); w_, h_ = 0, 0
    for i, k in enumerate(o): bx = C.at[key[k]][1]; pic = C.at[key[k]][0]; uu[i] = np.c_[lerp(bx[0], bx[2], np.tile(.02 + .96 * (X + 1) / 2, m)), lerp(bx[1], bx[3], np.repeat(.004 + .990 * T, nx))]
    g3 = v_[F]; flip = (np.cross(g3[:, 1] - g3[:, 0], g3[:, 2] - g3[:, 0]) * n_[F[:, 0]]).sum(1).mean() < 0; F = F[:, ::-1] if flip else F; Wv = np.repeat(W[o], m * nx, 0); wl = [(bn[k], Wv[:, k]) for k in range(len(bn)) if Wv[:, k].max() > .01]; C.q.append((pic, v_, F, uu.reshape(-1, 2), wl, False)); C.force[id(v_)] = n_
    v2 = v_ * V(-1, 1, 1); C.q.append((pic, v2, F[:, ::-1], uu.reshape(-1, 2), [(k[:-1] + 'L' if k[-1] == 'R' and k[:-1] + 'L' in b.names else k, q) for k, q in wl], False)); C.force[id(v2)] = n_ * V(-1, 1, 1); print('fur', len(o) * 2, 'brushes', len(F) * 2, 'tris'); return P
def leafcard(C, key, p, d, n, L, w, bone, bend=.1, side=0., cup=.3, m=4, nx=3, mirror=False, tipbone=None):
    """One painted leaf or feather on a thin curved sheet, 12 triangles."""
    d = unit(V(*d)); n = unit(V(*n) - d * (V(*n) @ d)); q = np.cross(d, n); t = np.linspace(0, 1, m); x = np.linspace(-1, 1, nx); c = V(*p) + d * (t * L)[:, None] + n * (bend * L * t ** 2)[:, None] + q * (side * L * t ** 2)[:, None]; P = c[:, None] + q * (w * x)[None, :, None] - n * (cup * w * (x ** 2))[None, :, None]; wt = bone if tipbone is None else [(bone, np.repeat((1 - t ** 1.2)[:, None], nx, 1)), (tipbone, np.repeat((t ** 1.2)[:, None], nx, 1))]; C.sheet(key, P, t[:, None], (x[None] + 1) / 2, wt, mirror)
def p_leaf(cols, rim, rib, glow=.0, prof=([0, .15, .40, .70, 1], [.10, .66, 1., .62, .02]), rimglow=0.):
    def fn(t, x): u = 2 * x - 1; W = np.interp(t, *prof) * .93; d = np.abs(u) / np.maximum(W, .02); a = smooth(1.02, .96, d) * (t < .995); c = R3(cols, t); st_ = np.sin((np.abs(u) * 2.2 - t * 5) * 9); c = c * (1 + .16 * st_)[..., None]; r_ = smooth(.70, .97, d); b = np.exp(-(u / .07) ** 2) * smooth(1., .7, t); c = mix(c, X1(rib), .8 * b); c = mix(c, X1(rim), .75 * r_); return c, a, c * (glow * t + rimglow * r_)[..., None], 2.2 * (1 - d ** 2) + 2. * b + .5 * st_
    return fn
