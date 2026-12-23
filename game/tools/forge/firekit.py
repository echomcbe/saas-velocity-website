"""Fire kit of the fire class: real see-through flames, a glow on the floor without an edge, eyes that lie clean in the face. Use it freely, please do not edit it.

    from firekit import *
    K = Beast('fire_01_s1'); ... ; K.freeze(); F = Fire(K)
    F.tongue([points root to tip], width, 'head')      one tongue of fire: a small solid heart and clear sheets round it
    F.lick(p, d, length, width, 'head', sway)          the same, but you only give root, direction and length
    F.floor(c, r, paint)                               flat picture on the floor (bone perch, hidden in the game). paint(P, r) -> colour, glow, alpha
    F.eyes(pupil=...)                                  living eyes from eyes.py, laid a touch in front of the skin
    eyeball(K, 'teen', at, look, size, tilt, k, ...)   instead of K.look, BEFORE K.freeze(): a round ball in a hollow under real lids (after light's eyeball), colours as in K.look
    F.fn('name', f)                                    a colour of your own: f(p, t, x, P, N) -> colour, height, roughness, glow
    F.save(tris=...)                                   instead of K.save
"""
from plans import *
import hero as hero_, kit as kit_, struct, json, os
from eyes import alive
X_ = hexc
FIRE = ['#ffe89a', '#ffcf3e', '#ff9c16', '#ff6a08', '#ea4004', '#c21a06', '#8a1006']
def p_fire(p, t, x, P, N):
    """The heart of a tongue of fire: white gold at the root, orange, red tip. No drawn lines."""
    n1 = noise3(P * V(2.2, .8, 2.2), 5., 3) - .5; tt = np.clip(t * 1.08 + .24 * n1 + .16 * (np.abs(x - .5) - .15), 0, 1); c = ramp(FIRE, tt) * .84; return c, 0 * t, np.full(len(t), .72), c * lerp(.42, .26, smooth(0, .9, tt))[:, None]
def eyeball(K, kind, at, look, size, tilt=0., k=1.3, hollow=(1.42, 1.10, .70), lift=.40, sink=-.004, rim=(.0055, .0150), **paint):
    """A real eyeball: hollow, ball, lids. kind: outline in EYES. k: radius of the ball in half-widths of the eye, a little more than the farthest point of the outline. rim: thickness of the lower and of the upper lid."""
    b, H = K.b, K.H; d = unit(V(*look)); u = unit(np.cross(V(0, 1, 0), d)); v = np.cross(d, u); c, n = np.cos(np.radians(tilt)), np.sin(np.radians(tilt)); u, v = u * c + v * n, v * c - u * n; z = size * H; R = k * z; L = catmull(np.array([(x, y, 0) for x, y in EYES[kind] + EYES[kind][:1]]), 36)[:-1, :2]; far = np.hypot(*L.T).max()
    if far > .98 * k: raise ValueError(f'eyeball: k must be at least {far / .98:.3f}')
    o = K.drop(b.arrays(), K.h(*at)[None], d)[0]; c0 = o - d * (R + sink * H); b.cut('head', o + d * lift * z, np.array(hollow) * z, .020 * H, np.stack([u, v, d], 1)); b.ell('head', c0, [R - .003] * 3, .012 * H)
    P = np.array([c0 + u * x * z + v * y * z + d * np.sqrt(R * R - (x * x + y * y) * z * z) for x, y in L]); r = lambda y: lerp(*rim, float(smooth(-.20, .40, y))) * H
    for i in range(len(P)): j = (i + 1) % len(P); b.cap('head', P[i], P[j], r(L[i, 1]), r(L[j, 1]), .009 * H)
    K.dec.append(dict(o=c0 + d * R, d=d, u=u, v=v, z=z * 1.1, shape=L, paint=paint, bone='head'))
    def _eyes(iris, one, S=1024):
        nx, ny = 61, 45; X, Y = [q.ravel() for q in np.meshgrid(np.linspace(-1.5, 1.5, nx), np.linspace(-1.1, 1.1, ny))]; Z = np.sqrt(np.clip(k * k - X * X - Y * Y, .02, None)); D = u * X[:, None] + v * Y[:, None] + d * Z[:, None]; p = c0 + D * z; n = unit3(D); ok = kit_.poly(X, Y, L) < .065
        g = np.array([t for j in range(ny - 1) for i in range(nx - 1) for t in ([j * nx + i, j * nx + i + 1, (j + 1) * nx + i], [j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i])]); g = g[ok[g].all(1)]; ix, g = np.unique(g, return_inverse=True); g = g.reshape(-1, 3); p, n = p[ix], n[ix]; uv = np.c_[X[ix] / 3 + .5, .5 - Y[ix] / 2.2]; q = np.cross(p[g[:, 1]] - p[g[:, 0]], p[g[:, 2]] - p[g[:, 0]]).sum(0); g = g if q @ d > 0 else g[:, ::-1]
        y, x = np.mgrid[0:S, 0:S] / (S - 1); C, E = hero_.eye_paint((x - .5) * 3, (.5 - y) * 2.2, L * 1.06, **paint); q8 = lambda a: (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8); m = V(-1, 1, 1)
        return dict(name='eye', v=np.vstack([p, p * m]), n=np.vstack([n, n * m]), uv=np.vstack([uv, uv]), f=np.vstack([g, g[:, ::-1] + len(p)]), w=one(2 * len(p), 'head'), color=Image.fromarray(q8(np.dstack([srgb(np.clip(C[..., :3], 0, 1)), np.ones((S, S))])), 'RGBA'), emit=Image.fromarray(q8(srgb(np.clip(E[..., :3], 0, 1)))), rough=.6)
    K._eyes = _eyes; K.ball = dict(c=c0, R=R, z=z, u=u, v=v, d=d, shape=L)
class Fire:
    def __init__(s, K, seed=31):
        s.K, s.TON, s.extra, s.fns, s.r = K, [], [], {}, np.random.default_rng(seed); s.fn('fire', p_fire); old = K._pal; name = lambda p: next((n for n, q in K.pals.items() if q is p), None)
        def _pal(p, t, x, P, N, wob=0.): f = s.fns.get(name(p)); return f(p, t, x, P, N) if f else old(p, t, x, P, N, wob)
        K._pal = _pal
    def fn(s, name, f):
        if name not in s.K.pals: s.K.pal(name, ['#ffffff'])
        s.fns[name] = f; return name
    def tongue(s, pts, w, bone, mirror=False, core=True, more=1, face=None, st=1., tipbone=None):
        """pts: root to tip. w: half width at the widest place. more: how many loose sheets burn beside it. tipbone: bone that carries the tip of the clear sheets."""
        P = catmull([V(*p) for p in pts], 14); wd = np.interp(np.linspace(0, 1, 14), [0, .14, .30, .45, .60, .74, .88, 1], [.62, 1., .98, .68, .46, .33, .20, .02]) * w; nr = unit3(P - (V(*face) if face is not None else V(0, P[0][1], -.10)) + 1e-6)
        if core: s.K.hard2(P[[0, 2, 4, 6, 8, 10, 11, 12]], wd[[0, 2, 4, 6, 8, 10, 11, 13]] * .66, 'fire', bone, mirror, flat=.62, n=14, seg=9)
        for m in ((1, -1) if mirror else (1,)):
            q, bn = P * V(m, 1, 1), [(z[:-1] + 'L') if m < 0 and z[-1] == 'R' else z for z in (bone, tipbone or bone)]; s.TON.append((q, wd, bn, nr * V(m, 1, 1), .95 * st))
            for i in range(more): sd = unit(np.cross(P[6] - P[0], nr[6]) + 1e-6) * (1 if (i + len(s.TON)) % 2 else -1); s.TON.append(((P + (sd * w * .95 + V(0, w * .5, 0)) * np.linspace(1, .4, 14)[:, None]) * V(m, 1, 1), wd * s.r.uniform(.60, .80), bn, nr * V(m, 1, 1), .75 * st))
    def lick(s, p, d, L_, w, bone, sway=.12, up=.6, phase=None, **k):
        """A tongue that starts in direction d, bends upwards and swings once on its way."""
        d, p = unit(V(*d)), np.asarray(p, float); sd = unit(np.cross(d, V(.13, .2, 1.))); ph = s.r.uniform(0, 6.28) if phase is None else phase; C = [p - d * w * .4]
        for i in range(7): u = (i + 1) / 7; g = unit(d * (1 - .55 * u) + V(0, up * u, 0) + sd * sway * 3.2 * np.sin(u * 5.2 + ph)); C.append(C[-1] + g * L_ / 7)
        s.tongue(C, w, bone, **k)
    # ------------------------------------------------------------ sheets
    def _card(s, bn, bi, one, S=512):
        V_, F_, U_, W_ = [], [], [], []; k = 0; Z_ = np.random.default_rng(31)
        for P, wd, bs, nr, st in s.TON:
            C = catmull(np.vstack([P, P[-1:] + (P[-1:] - P[-3:-2]) * 1.4]), 16); n = len(C); u = np.linspace(0, 1, n); T = unit3(np.gradient(C, axis=0)); w9 = np.maximum(np.interp(u, np.linspace(0, 1, len(wd)), wd), wd.max() * .40) * 1.62; N0 = np.array([np.interp(u, np.linspace(0, 1, len(nr)), nr[:, i]) for i in range(3)]).T; A0 = unit3(np.cross(T, N0) + 1e-6); N0 = np.cross(A0, T); x = np.linspace(-1, 1, 5); co, fl = Z_.integers(4), Z_.integers(2)
            for a9, bow in ((0., .62), (1.35, .20)):      # two crossed sheets, so the flame has body from every side
                A9, N9 = A0 * np.cos(a9) + N0 * np.sin(a9), N0 * np.cos(a9) - A0 * np.sin(a9); v = (C[:, None] + A9[:, None] * (x[None] * w9[:, None])[..., None] + N9[:, None] * ((bow * (1 - x[None] ** 2) - .12 * bow) * w9[:, None] * .8)[..., None]).reshape(-1, 3); f = np.array([t for i in range(n - 1) for j in range(4) for o in [i * 5 + j] for t in ([o, o + 1, o + 5], [o + 1, o + 6, o + 5])]); xx = np.tile((1 - x if fl else x + 1) / 2, n); t9 = np.repeat(u, 5); w = np.zeros((len(v), len(bn)), np.float32); q = smooth(.10, .80, t9); w[:, bi[bs[0]]] += 1 - q; w[:, bi[bs[1]]] += q
                V_.append(v); F_.append(f + k); U_.append(np.c_[(co + .02 + .96 * xx) / 4, .003 + .994 * t9]); W_.append(w); k += len(v); co = (co + 1) % 4
        y, x = np.mgrid[0:S, 0:S] / S; ci = np.minimum((x * 4).astype(int), 3); x = (x * 4 - ci) * 2 - 1; ph = np.array([.3, 2.1, 4.0, 5.2])[ci]; fq = np.array([1.1, 1.4, 1.2, .9])[ci]; ns = lambda a, b_, o: noise3(np.stack([x * a + ci * 7.3, y * b_, 0 * x + o], -1).reshape(-1, 3), 2.4, 3).reshape(S, S) - .5
        n1, n2 = ns(1.4, 2.4, 0.), ns(4.5, 1.8, 3.); c0 = .22 * np.sin(y * 6.283 * fq + ph) * y + .18 * n1; w0 = .86 * np.clip(y / .12, 0, 1) ** .4 * np.clip(1 - y, 0, 1) ** .60 + .004; d = np.abs(x - c0) / w0; w2 = .42 * smooth(.35, .50, y) * np.clip((.90 - y) / .4, 0, 1) ** .7 + .003; d2 = np.abs(x - c0 - (.36 + .5 * (y - .4)) * np.where(ci % 2 == 0, 1, -1)) / w2; d = np.minimum(d, d2) + .75 * n2 * smooth(.05, .5, y)
        c = ramp(['#ffeeb0', '#ffd24a', '#ff9e1a', '#ff6c08', '#ec4204', '#c41c06', '#9a1206'], np.clip(y * 1.06 + .36 * np.clip(d, 0, 1) - .07, 0, 1).ravel()).reshape(S, S, 3); a = smooth(1.0, .30, d) * smooth(.02, .22, y) * smooth(1., .62, y) * smooth(1., .84, np.abs(x)) * lerp(.80, .92, y); q = lambda z_: (np.clip(z_, 0, 1) * 255 + .5).astype(np.uint8); v, f = np.vstack(V_), np.vstack(F_)
        return dict(name='steam_fire', v=v, n=kit_.normals(v, f), uv=np.vstack(U_), f=f, w=np.vstack(W_), color=Image.fromarray(np.dstack([q(srgb(c * .24)), q(a)]), 'RGBA'), emit=Image.fromarray(q(srgb(c * .60))), rough=.9, double=True)
    def floor(s, c, r, paint, S=640, m=9):
        """paint(P, r) with P in metres on the floor and r = 0 in the middle, 1 at the edge -> colour, glow, alpha. The alpha must be 0 at the edge."""
        if not os.environ.get('FLOOR'): return      # studio floors stay empty: only what the game shows belongs in the picture
        C = V(*c)
        def card(bn, bi, one):
            x, z = np.meshgrid(np.linspace(-1, 1, S), np.linspace(-1, 1, S)); P = np.stack([C[0] + x * r, 0 * x, C[2] + z * r], -1).reshape(-1, 3); col, e, a = paint(P, np.hypot(x, z).ravel()); g = np.linspace(-1, 1, m); gx, gz = np.meshgrid(g, g); v = np.stack([C[0] + gx * r, 0 * gx + .004, C[2] + gz * r], -1).reshape(-1, 3); f = np.array([t for i in range(m - 1) for j in range(m - 1) for o in [i * m + j] for t in ([o, o + m, o + 1], [o + 1, o + m, o + m + 1])]); uv = np.stack([(gx + 1) / 2, (gz + 1) / 2], -1).reshape(-1, 2); q = lambda z_: (np.clip(z_, 0, 1).reshape(S, S, -1) * 255 + .5).astype(np.uint8)
            return dict(name='steam_ground', v=v, n=np.tile(V(0, 1, 0), (len(v), 1)), uv=uv, f=f, w=one(len(v), 'perch'), color=Image.fromarray(q(np.c_[srgb(np.clip(col, 0, 1)), a]), 'RGBA'), emit=Image.fromarray(q(srgb(np.clip(e * a[:, None], 0, 1)))), rough=.9, double=False)
        s.extra.append(card)
    # ------------------------------------------------------------ eyes
    def eyes(s, off=.0055, **al):
        """al goes to eyes.alive (glow, calm, fibre, pupil ...); the iris is taken from K.look."""
        ep, K = hero_.eye_paint, s.K
        def eye_paint(x, y, shape, **k): c, g = ep(x, y, shape, **{**k, 'spark': 0.}); return alive(c, g, x, y, **{**dict(iris=k.get('iris', (.12, .05, .62)), pupil=(k.get('slit', .2), k.get('tall', .62)), glow=.45), **al})
        hero_.eye_paint = eye_paint; oe = K._eyes; K._eyes = lambda *a, **k: (lambda q: {**q, 'v': q['v'] + q['n'] * off * K.H})(oe(*a, **k))
    # ------------------------------------------------------------ write it
    def save(s, **k):
        wg = kit_.write_glb; s.K.extra = s.extra + ([s._card] if s.TON else [])
        def write_glb(path, bones, parts, *a, **kw):
            bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); ex = [g(bn, bi, one) for g in s.K.extra]; [print(q['name'], len(q['f']), 'tris') for q in ex]; wg(path, bones, parts + ex, *a, **kw); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
            for m in j['materials']:
                if m['name'][:5] in ('steam', 'film_', 'fall_'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
            j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
        kit_.write_glb = write_glb; s.K.save(**k)
