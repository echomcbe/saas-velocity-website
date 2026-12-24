"""ice_a_kit.py: shared tools of the ice creatures 06 to 12, L1 and L2.
Frost: a Beast with fine feathers (quill, hug, curl), real eyeballs in sockets (both from sky_02) and see-through painted sheets (snow, breath, glass, frost).

    from ice_a_kit import *
    K = Frost('ice_08'); S = K.film                       # S collects painted sheets
    S.tex('stream', 1024, 256, paint)                     # paint(t, x) -> colour, alpha, glow; t 0..1 along, x -1..1 across
    S.ribbon('stream', C, up, w, bone)                    # a band along the line C
    S.card('flake', p, r, bone)                           # a small picture that stands free, three quarter towards the camera
"""
from plans import *
import kit as kit_, hero as hero_
from fairykit import borrow, pelt
from eyes import alive
from PIL import Image
from scipy.ndimage import gaussian_filter
G_ = globals(); PI = np.pi; TAU = 2 * PI; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float)); rad = np.radians; X_ = V(1, 0, 0); Y_ = V(0, 1, 0); CAM = unit(V(.52, .10, .85))
borrow(G_, 'sky_02', 'PROF', 'along', 'Plume')
PROF.update(shard=pch([0, .10, .42, .74, .90, 1], [.40, .74, 1., .80, .40, .01]), wisp=pch([0, .10, .35, .65, .88, 1], [.34, .66, 1., .66, .24, .01]), lobe=pch([0, .12, .40, .72, .90, .97, 1], [.36, .62, .94, 1., .74, .42, .06]), strand=pch([0, .06, .5, .85, 1], [.55, .85, 1., .62, .04]))
def bump(d, w): return np.exp(-(d / w) ** 2)
def nz(t, x, ft, fx, seed=0., o=4): return noise3(np.c_[(x * fx).ravel(), (t * ft).ravel(), np.full(t.size, seed * 7.31)], 1., o).reshape(t.shape)
def R3(cs, t): return ramp(cs, np.clip(t, 0, 1).ravel()).reshape(*t.shape, 3)
def turn(a, c):
    """The rotation that brings direction a onto c."""
    a, c = unit(a), unit(c); v = np.cross(a, c); s_, k = np.linalg.norm(v), a @ c; X = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + X + X @ X * ((1 - k) / (s_ * s_ + 1e-12))
def line(pts, n): return catmull([V(*p) for p in pts], n)

class Film:
    """Painted see-through sheets that are added to the model beside the solid body."""
    def __init__(s, K): s.K, s.tx, s.q = K, {}, []
    def tex(s, name, h, w, paint, blend=True, rough=.75): s.tx[name] = dict(h=h, w=w, paint=paint, blend=blend, rough=rough)
    def grid(s, name, P, N, t, x, wt, mirror=False):
        """P, N: (m, n, 3); t down, x across, both 0..1; wt: a bone or [(bone, weights (m, n))]."""
        m, n = t.shape; i, j = [q.ravel() for q in np.meshgrid(np.arange(m - 1), np.arange(n - 1), indexing='ij')]; a = i * n + j; f = np.concatenate([np.c_[a, a + n, a + 1], np.c_[a + 1, a + n, a + n + 1]]); v = P.reshape(-1, 3); nn = unit3(N.reshape(-1, 3)); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * nn[f[:, 0]]).sum() > 0 else f[:, ::-1]
        wt = [(wt, np.ones_like(t))] if isinstance(wt, str) else wt; W = [(q, np.broadcast_to(w, t.shape).ravel()) for q, w in wt]; uv = np.c_[x.ravel(), t.ravel()]; s.q.append((name, v, nn, uv, f, W))
        if mirror: M_ = V(-1, 1, 1); s.q.append((name, v * M_, nn * M_, uv, f[:, ::-1], [(q[:-1] + 'L' if q[-1] == 'R' else q, w) for q, w in W]))
    def ribbon(s, name, C, up, w, wt, mirror=False, n=5, cup=0., wave=0., ph=0., rep=1., t0=0., t1=1.):
        """A band along C (m, 3). up: which way its breadth points (one or one per point). w: half width, number or list along it. cup: bends across, wave: ripples."""
        m = len(C); T = unit3(np.gradient(C, axis=0)); up = np.broadcast_to(np.asarray(up, float), (m, 3)); U = unit3(up - T * (T * up).sum(1)[:, None]); N = np.cross(T, U); w = np.interp(np.linspace(0, 1, m), np.linspace(0, 1, np.size(w)), np.atleast_1d(w)); X = np.linspace(-1, 1, n); tt = np.linspace(0, 1, m)
        off = cup * w[:, None] * (X ** 2 - .35)[None] + wave * w[:, None] * np.sin(ph + 11 * tt[:, None] + 1.6 * X[None]) * smooth(0, .3, tt)[:, None]; P = C[:, None] + U[:, None] * (w[:, None] * X[None])[..., None] + N[:, None] * off[..., None]; Nn = np.broadcast_to(N[:, None], P.shape); s.grid(name, P, Nn, np.tile(lerp(t0, t1, tt)[:, None], (1, n)), np.tile(X[None] * .5 + .5, (m, 1)), wt, mirror)
    def card(s, name, p, r, bone, face=CAM, roll=0., mirror=False, cross=False, sq=1.):
        for d in ((unit(face), unit(np.cross(face, Y_))) if cross else (unit(face),)): e1 = unit(np.cross(Y_ if abs(d[1]) < .95 else V(0, 0, 1), d)); e2 = np.cross(d, e1); c, n = np.cos(roll), np.sin(roll); a, q = e1 * c + e2 * n, e2 * c - e1 * n; t, x = np.mgrid[0:2, 0:2] / 1.; s.grid(name, np.asarray(p, float) + (a * (x[..., None] * 2 - 1) * sq + q * (1 - 2 * t[..., None])) * r, np.tile(d, (2, 2, 1)), t, x, bone, mirror)
    def disc(s, name, c, nrm, r, bone, seg=36, k=4, sq=1.):
        R = align(unit(V(*nrm))); a = np.linspace(0, TAU, seg + 1); q = np.linspace(0, 1, k)[:, None]; P = V(*c) + (R[:, 0] * np.cos(a)[None, :, None] * sq + R[:, 2] * np.sin(a)[None, :, None]) * (q * r)[..., None]; s.grid(name, P, np.tile(R[:, 1], (k, seg + 1, 1)), .5 + .5 * q * np.sin(a)[None], .5 + .5 * q * np.cos(a)[None], bone)
    def shell(s, name, c, r, bone, n=16, m=28, R=None, mirror=False):
        """A closed bubble, painted from its top (t 0) to its foot (t 1)."""
        t, x = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m + 1), indexing='ij'); N = np.stack([np.sin(PI * t) * np.sin(TAU * x), np.cos(PI * t), np.sin(PI * t) * np.cos(TAU * x)], -1); r = V(*r) if np.ndim(r) else V(r, r, r); P = N * r; N = unit3(N / r); P, N = (P, N) if R is None else (P @ R.T, N @ R.T); s.grid(name, V(*c) + P, N, t, x, bone, mirror)
    def parts(s, bn, bi):
        out = []; names = list(dict.fromkeys(q[0] for q in s.q))
        for name in names:
            d = s.tx[name]; h, w = d['h'], d['w']; t, x = np.mgrid[0:h, 0:w]; c, a, e = d['paint']((t + .5) / h, (x + .5) / w * 2 - 1); U8 = lambda z: (srgb(np.clip(z, 0, 1)) * 255 + .5).astype(np.uint8); a8 = (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8); o, F, W, z = 0, [], [], [q for q in s.q if q[0] == name]
            for _, v, nn, uv, f, wt in z:
                F.append(f + o); o += len(v); k_ = np.zeros((len(v), len(bn)), np.float32)
                for q, k in wt: k_[:, bi[q]] += k
                W.append(k_ / np.maximum(k_.sum(1, keepdims=True), 1e-6))
            out.append(dict(name='veil_' + name, v=np.vstack([q[1] for q in z]), n=np.vstack([q[2] for q in z]), uv=np.clip(np.vstack([q[3] for q in z]), 1.5 / min(h, w), 1 - 1.5 / min(h, w)), f=np.vstack(F), w=np.vstack(W), color=Image.fromarray(np.dstack([U8(c), a8]), 'RGBA'), emit=Image.fromarray(U8(e)), rough=d['rough'], double=True, blend=d['blend']))
        return out
class Frost(Plume):
    def __init__(s, name):
        super().__init__(name); s.hugs = []; s.film = Film(s); s.shade = (.62, .62, .86); s.alive = .06; wg = kit_.write_glb
        def write(path, bones, parts, quality=90):
            bn = [q[0] for q in bones]; ex = s.film.parts(bn, {q: i for i, q in enumerate(bn)}); print('films', sum(len(q['f']) for q in ex), 'tris'); wg(path, bones, parts + ex, quality); d = open(path, 'rb').read(); l = struct_.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
            for m in j['materials']:
                if m['name'].startswith('veil_') and s.film.tx[m['name'][5:]]['blend']: m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
            j = json.dumps(j, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct_.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct_.pack('<II', len(j), 0x4E4F534A) + j + r)
        kit_.write_glb = write
    joint = .022        # how wide the skin passes from one bone to the next, in metres; giants need more, or single triangles turn over at the shoulder
    lean = 0; flat = False      # lean: feathers and scales get only this many points along their length (few triangles, so the pack does not melt their points); flat: no back side
    def grid(s, G, S, X, n, pal, bone, mirror=True, back=True, th=.003):
        if s.lean and 20 > len(S) > s.lean: i = np.unique(np.r_[np.linspace(0, len(S) - 4, s.lean - 1).round().astype(int), len(S) - 1]); G, S = G[:, i], np.asarray(S)[i]
        super().grid(G, S, X, n, pal, bone, mirror, back and not s.flat, th)
        if 20 > len(S) and not (bone[0] == 'w' and bone[-1] in 'LR'): v = s.parts[-1][0][0]; s.__dict__.setdefault('fur_', []).append((v[None], v[len(X) // 2 * len(S)][None]))      # for fairykit.follow: every feather and scale remembers its root
    def save(s, *a, **k):
        tl = {}; inv = {v: q for q, v in s.pi.items()} if hasattr(s, 'pi') else {}
        for p in s.parts: q = inv.get(int(p[0][2][0, 0] // 2), '?'); tl[q] = tl.get(q, 0) + len(p[0][1]) * (2 if p[-1] else 1)
        print('parts', dict(sorted(tl.items(), key=lambda q: -q[1])))
        import kit; skin0 = kit.skin
        def skin(A, P, nb, side):
            W = skin0(A, P, nb, side)
            if s.joint <= .022: return W
            hd = [i for i, b in enumerate(s.b.bones) if b[0] in ('head', 'jaw')]; m = smooth(.30, .05, W[:, hd].sum(1))[:, None]; U = W.astype(float) ** (.022 / s.joint); U /= U.sum(1, keepdims=True); o = np.argsort(-U, axis=1)[:, 4:]; np.put_along_axis(U, o, 0., 1); U /= U.sum(1, keepdims=True); return (W * (1 - m) + U * m).astype(np.float32)
        kit.skin = skin
        try: super().save(*a, **k)
        finally: kit.skin = skin0
    def _skin(s, P, N): return Beast._skin(s, P, N)
    def done(s, out, tex, skin, hard, sheet=None, res=.0066, tris=88000, head_tex=2.8):
        if os.environ.get('DRAFT'): res, tris = max(res, .0085), min(tris, 14000 if tris <= 20000 else 26000)      # small bodies have fewer triangles than the usual draft asks for
        s.eyes = [1] if s.dec else []; s.finish(out, skin, hard, sheet, {}, tex, res=res, tris=tris, head_tex=head_tex); json.dump(dict(H=float(s.H), hc=[float(q) for q in s.hc], **getattr(s, 'extra', {})), open(out + '.json', 'w'))
    def _eyes(s, iris, one, S=1024): return Plume._eyes(s, iris, one, S) if isinstance(s.ball, dict) else Beast._eyes(s, iris, one, S // 2)
    def tint(s, name, c, bars=None, under=0., tip=None, vane=0, edgec=None, lead=0., **k): s.pal(name, c, **k); s.pals[name].update(bars=bars, under=under, tip=tip, vane=vane, edgec=edgec, lead=lead); return name
    def lids(s, shape, pal, bone='head', k=1.075, out=1.17, n=6):
        """Smooth lids over the ball that K.eyeball made (call after freeze): from the opening `shape` out to where the ball sinks into the head. pal runs from the edge outward."""
        e = s.ball; k = e['R'] / e['z'] * k; L = catmull(np.array([(x, y, 0) for x, y in list(shape) + list(shape[:1])]), 41)[:, :2]; o = np.array([out * unit(V(x, y + .12, 0))[:2] for x, y in L]); G = np.stack([(lambda q: e['c'] + (e['u'] * q[:, :1] + e['v'] * q[:, 1:] + e['d'] * np.sqrt(np.clip(k * k - (q ** 2).sum(1), .001, None))[:, None]) * e['z'])(lerp(L, o, t)) for t in np.linspace(0, 1, n)])
        s.grid(G, np.full(41, .5), np.linspace(0, 1, n), e['d'], pal, bone, True, False, 0.); (v, f, _), *w = s.parts[-1]; s.parts[-1] = ((v, f, np.c_[2 * s.T(pal) + np.repeat(np.linspace(0, .98, n), 41), np.zeros(len(v))]), *w)
    def rays(s, O, U, far=.5, m=140):
        """Where many rays leave the body: points and normals."""
        O, U = np.atleast_2d(O), unit3(np.atleast_2d(U)); t = np.linspace(0, far, m); f = field(s.base, (O[:, None] + U[:, None] * t[None, :, None]).reshape(-1, 3)).reshape(len(O), m); i = np.maximum(np.where((f > 0).any(1), np.argmax(f > 0, 1), m - 1), 1); r = np.arange(len(O)); a, c = f[r, i - 1], f[r, i]; P = O + U * (t[i - 1] + t[1] * np.clip(-a / (c - a + 1e-9), 0, 1))[:, None]; return P, grads(s.base, P)
    def snug(s, q, k=3):
        q = np.atleast_2d(q) * 1.
        for _ in range(k): q = q - grads(s.base, q) * field(s.base, q)[:, None]
        return q, grads(s.base, q)
    def rope(s, C, r, pal, bone, seg=8, up=None, t=None, mirror=False, flat=1.):
        n = len(C); T = unit3(np.gradient(C, axis=0)); up = np.broadcast_to(np.asarray(s._up(list(C)) if up is None else up, float), (n, 3)); O = unit3(np.cross(T, up)); X = np.cross(T, O); a = np.arange(seg) / seg * TAU; r = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, np.size(r)), np.atleast_1d(r)); v = (C[:, None] + (O[:, None] * np.cos(a)[None, :, None] + X[:, None] * np.sin(a)[None, :, None] * flat) * r.reshape(-1, 1, 1)).reshape(-1, 3); i, j = [q.ravel() for q in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; p, q, u, w = i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg; f = np.concatenate([np.c_[p, q, u], np.c_[q, w, u]]); c = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if c @ (v[f[0]].mean(0) - C[0]) > 0 else f[:, ::-1]; t = np.linspace(0, 1, n) if t is None else np.asarray(t); s.parts.append(((v, f, np.c_[np.repeat(t, seg) * .9995 + 2 * s.T(pal), np.tile(np.abs(np.sin(a)), n)]), 8, bone, mirror))
import json, struct as struct_
def flake(col='#ffffff', edge='#cfe6ff', glow=.5):
    """Painter: a large snow crystal with six straight feathered arms, soft at the rim."""
    def paint(t, x):
        y = 1 - 2 * t; a = np.arctan2(y, x); r = np.hypot(x, y); q = (a / (PI / 3)) % 1; q = np.abs(np.where(q > .5, q - 1, q)) * PI / 3; u, v = r * np.cos(q), r * np.sin(q); m = smooth(.050, .022, v) * smooth(.94, .88, u)
        for k, L in ((.30, .20), (.50, .26), (.70, .17)): d = np.abs((u - k) * np.sin(PI / 3) - v * np.cos(PI / 3)); l = (u - k) * np.cos(PI / 3) + v * np.sin(PI / 3); m = np.maximum(m, smooth(.036, .016, d) * smooth(L, L - .04, l) * (l > 0))
        m = np.maximum(m, smooth(.045, .020, np.abs(u * 1.0 - .20)) * (r < .5)); s = np.exp(-(r / .42) ** 2) * .30 * smooth(1, .7, r); c = mix(np.broadcast_to(hexc(edge), (*r.shape, 3)), hexc(col), m); return c, np.maximum(m * .96, s), c * (glow * m)[..., None]
    return paint
def snowstream(cs, seed=3., grain=1., glow=.12, dens=.85):
    """Painter: driven snow, long threads that thin out into single flakes."""
    def paint(t, x):
        ax = np.abs(x); th = nz(t, x, 2.2, 7., seed, 4); fi = nz(t, x, 5., 26., seed + 2, 3); b = smooth(1., .30, ax + .55 * (nz(t, x, 3., 1.5, seed + 5, 2) - .5)) * smooth(0, .12, t) * smooth(1., .55, t); s = smooth(.40, .66, th * .6 + fi * .4 + .10 * (1 - ax)); h, w = t.shape; rg = np.random.default_rng(int(seed * 10)); g = gaussian_filter((rg.random((h, w)) > .9965).astype(float), (1.3, 1.3 * w / 256)); g = np.clip(g / g.max() * 2.2, 0, 1) * smooth(1., .6, ax) * smooth(0, .15, t) * smooth(1., .85, t) * grain
        c = R3(cs, .12 + .62 * t + .5 * (fi - .5) + .22 * ax); c = mix(c, V(1, 1, 1), np.clip(g, 0, 1)); al = np.clip(np.maximum(b * (.18 + .82 * s) * dens, g), 0, 1); return c, al, c * (al * glow)[..., None]
    return paint
def halo(c0, c1, g=1., w=.42):
    """Painter: a soft pool of light."""
    def paint(t, x): r = np.hypot(x, 1 - 2 * t); a = np.exp(-(r / w) ** 2) * smooth(1., .7, r); c = mix(np.broadcast_to(hexc(c1), (*r.shape, 3)), hexc(c0), np.exp(-(r / (w * .7)) ** 2)); return c, a * .9, c * (a * g)[..., None]
    return paint
def torn(cs, seed=3., solid=.55, glow=.10, frag=1., lit='#ffffff'):
    """Painter for a sheet of driven snow with a cut-out edge (blend=False): whole at its root, then torn into threads, then single flakes. solid: how much of the length stays whole."""
    def paint(t, x):
        h, w = t.shape; ax = np.abs(x); lo = nz(t, x, 2.0, 3.2, seed, 3) - .5; th = nz(t, x, 3.4, 15., seed + 2, 3) - .5; fi = nz(t, x, 7., 42., seed + 4, 2) - .5; rg = np.random.default_rng(int(seed * 100)); gr = gaussian_filter(rg.random((h, w)), (2.6, 2.6 * w / 384)); gr = (gr - gr.mean()) / gr.std()
        q = smooth(solid - .30, 1.02, t + .35 * lo); ed = smooth(.55, 1.08, ax + .55 * lo + .30 * th * (.4 + t)); d = .86 - 1.12 * q - 1.05 * ed + (1.30 * th + 1.0 * fi) * (.80 + .7 * q) + .17 * gr * frag * (.25 + q); al = smooth(.02, .12, d) * smooth(1., .97, t) * smooth(1., .97, ax)
        v = .5 + 1.15 * th + .7 * fi; c = R3(cs, .10 + .62 * t + .80 * (.5 - v) + .12 * ax); c = mix(c, hexc(lit), np.clip(smooth(.60, .92, v) * .65 + smooth(.26, .02, d) * .55, 0, 1)); return c, al, c * glow
    return paint
def comb(cs, seed=3., solid=.55, glow=.10, lit='#ffffff', n=5):
    """Painter like torn(), but made for the game: a few broad strands side by side, each runs out to its own clean point. No flakes, no threads thinner than a pixel."""
    def paint(t, x):
        g = np.random.default_rng(int(seed * 100)); al = np.zeros(t.shape); id_ = np.zeros(t.shape); mid = np.zeros(t.shape); wv = .10 * np.sin(5.2 * t + seed) * smooth(.15, .9, t)
        for k in range(n):
            c_ = -1 + (2 * k + 1) / n; end = lerp(.80, .99, g.random()) - .16 * abs(c_) ** 2; s0 = solid * g.uniform(.45, .95); q = np.clip((t - s0) / (end - s0), 0, 1); hw = (1.22 / n) * (1 - q ** 1.5) * (t < end); cx = c_ * .86 + (wv + g.normal(0, .05) * t) * smooth(0, .5, t); d = hw - np.abs(x - cx); a_ = smooth(0., .022, d); z = a_ > al; id_ = np.where(z, g.random(), id_); mid = np.where(z, np.clip(np.abs(x - cx) / np.maximum(hw, 1e-3), 0, 1), mid); al = np.maximum(al, a_)
        al = al * smooth(1.0, .93, np.abs(x)); fi = nz(t, x, 2.2, 26., seed + 4, 2) - .5; c = R3(cs, .06 + .66 * t + .42 * (id_ - .5) + .30 * fi + .16 * mid ** 2); c = mix(c, hexc(lit), np.clip(smooth(.55, .0, mid) * .45 * (id_ > .35) + smooth(.1, .4, fi) * .4, 0, 1)); return c, al, c * glow
    return paint
def euler(R): return [float(np.arctan2(R[2, 1], R[2, 2])), float(-np.arcsin(np.clip(R[2, 0], -1, 1))), float(np.arctan2(R[1, 0], R[0, 0]))]
def eulerm(p, y, r): return rot(0, 0, np.degrees(r)) @ rot(0, np.degrees(y), 0) @ rot(np.degrees(p), 0, 0)
def aim_chain(K, names, J, dirs, G0=None):
    """Pose a limb: names of its bones, its joints J in the unposed body (one more than bones), and where each piece shall point. G0: turn already given by the parents (eulerm(*pose)). Put parents into K.pose first."""
    G = np.eye(3) if G0 is None else G0; J = [np.asarray(q, float) for q in J]
    for k, d in enumerate(dirs): R = turn(G @ (J[k + 1] - J[k]), V(*d)); K.pose[names[k]] = euler(R); G = R @ G
    return G
def bristle(cs, ink=None, seed=4., glow=.03, n=60.):
    """Painter for a tube (t along, x round): a loaded brush. cs: colours root to tip. ink: (start, end) where black runs up between the bristles."""
    def paint(t, x):
        a = x * PI; u, v = np.cos(a), np.sin(a); st = noise3(np.c_[(u * 5).ravel(), (v * 5).ravel(), (t * 3 + seed).ravel()], 1., 3).reshape(t.shape) - .5; fi = noise3(np.c_[(u * 16).ravel(), (v * 16).ravel(), (t * 5 + seed).ravel()], 1., 3).reshape(t.shape) - .5; s = st + .8 * fi; c = R3(cs, t + .06 * s) * (1 + .55 * s)[..., None]
        if ink: k = smooth(ink[0], ink[1], t + .16 * fi + .10 * st); c = mix(c, mix(np.broadcast_to(hexc('#4a2fb0'), c.shape), hexc('#0b0a14'), smooth(.25, .8, k)), smooth(.0, .35, k)); c = mix(c, hexc('#8d86c8'), smooth(.16, .30, fi) * k * .45)
        return c, np.ones(t.shape), c * glow
    return paint
def tube(K, name, C, r, bones, n=15, up=None, flat=1.):
    """A closed tube along C whose skin is a painted film. r: radii along it. bones: names in order along it (weights blend)."""
    m = len(C); T = unit3(np.gradient(C, axis=0)); U = np.empty_like(C); q = V(0, 1, .2) if up is None else V(*up)
    for i in range(m): q = unit(q - T[i] * (q @ T[i])); U[i] = q
    W = np.cross(T, U); a = np.linspace(-PI, PI, n); R = pch(np.linspace(0, 1, len(r)), r)(np.linspace(0, 1, m)); N = U[:, None] * np.cos(a)[None, :, None] + W[:, None] * np.sin(a)[None, :, None] * flat; k = len(bones); u = np.linspace(0, k - 1, m); wt = [(b_, np.tile(np.clip(1 - np.abs(u - i), 0, 1)[:, None], (1, n))) for i, b_ in enumerate(bones)]; tt, xx = np.meshgrid(np.linspace(0, 1, m), np.linspace(0, 1, n), indexing='ij'); K.film.grid(name, C[:, None] + N * R[:, None, None], N, tt, xx, wt); return T, U, W, R
def orb(K, at, look, z, cs, pupil=.42, top=.46, tilt=4, lid='lid', tall=1., iris=1., opn=1., lit=1., sink=.002, deep=None):
    """A living round eye in a real socket with a heavy upper lid; freezes the body. cs: iris colours from the pupil outward."""
    def paint(x, y):
        dx, dy = x, y + .06; r = np.hypot(dx, dy) / (1.0 * iris); a = np.arctan2(dy, dx); fi = nz(np.cos(a) * .5, np.sin(a), 9, 9, 3) - .5; c = R3(cs, smooth(pupil, 1., r) + .22 * fi + .22 * smooth(-.6, .6, y)); c = mix(c, hexc('#0a0816'), smooth(pupil + .03, pupil - .03, r)); return alive(c, c * (.30 * smooth(pupil, pupil + .15, r) * smooth(.4, -.7, y) + (lit - 1) * smooth(pupil, pupil + .2, r))[..., None], x, y, iris=(.0, -.06, iris), pupil=(pupil * iris, pupil * iris), calm=.5, shadow=.8, top=top, light=(-.28, .22))
    L_ = [(-1.02, -.08), (-.72, .22), (-.20, .40), (.36, .46), (.84, .32), (1.05, -.04), (.88, -.44), (.44, -.72 * tall), (-.10, -.80 * tall), (-.62, -.64), (-.95, -.38)]; L_ = [(x_, y_ * opn if y_ > 0 else y_) for x_, y_ in L_]; K.eyeball(at, look, tilt, z, 1.24, L_, sink=sink, hollow=(1.25, 1.25, .45), lift=.28, rim=(.0035, .0055), paint=paint, **(dict(deep=deep) if deep else {})); K.freeze(); K.lids(L_, lid, k=1.06, out=1.12)
def fern(c, up, nrm, L, col, glow=.5, f=9., wide=.42, deep=.25):
    """Mark for K.coat: one frost fern growing from c along `up` on the side that looks along nrm. Uses real x, so it stands on one side only."""
    c, up, nrm = V(*c), unit(V(*up)), unit(V(*nrm)); sd = np.cross(up, nrm)
    def m(A, N, q, P):
        d = P - c; u, v, w = d @ up / L, d @ sd / L, d @ nrm / L; v = v - .10 * np.sin(u * 3.2); av = np.abs(v); env = wide * np.clip(u, 0, 1) ** .35 * np.clip(1 - u, 0, 1) ** .8 * 1.35; k = np.abs(((u - .62 * av) * f) % 1 - .5) * 2; br = smooth(.72, .94, k) * smooth(env, env * .75, av); k2 = np.abs(((u + 1.4 * av) * f * 2.4) % 1 - .5) * 2; tw = smooth(.70, .95, k2) * smooth(.45, .75, k) * smooth(env, env * .8, av) * .6; st = smooth(.022, .008, av) * (u < 1); return np.maximum(np.maximum(br, tw), st) * (u > 0) * (u < 1) * smooth(-deep, -deep + .08, w) * smooth(.0, .25, N @ nrm), col, glow
    return m
