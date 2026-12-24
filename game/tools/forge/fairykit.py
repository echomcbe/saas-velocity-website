"""fairykit.py: lets the young stages of the fairy class reuse the functions of the grown one, so that all three are clearly one family.
borrow(globals(), 'fairy_01', 'petal', 'mushroom', ..., change={'petal': [(old, new)]}) runs only the named functions, classes and values of that creature file."""
import ast, os
import numpy as np
from scipy.spatial import cKDTree
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'creatures')
def borrow(g, file, *names, change={}):
    s = open(os.path.join(HERE, file + '.py')).read(); left = set(names)
    for n in ast.parse(s).body:
        own = {n.name} if isinstance(n, (ast.FunctionDef, ast.ClassDef)) else {q.id for t in n.targets for q in ast.walk(t) if isinstance(q, ast.Name)} if isinstance(n, ast.Assign) else set()
        for k in own & left:
            c = ast.get_source_segment(s, n)
            for a, b in change.get(k, ()): assert c.count(a) >= 1, f'borrow {k}: not found: {a}'; c = c.replace(a, b)
            exec(compile(c, f'{file}:{k}', 'exec'), g); left -= own
    assert not left, f'borrow: {file} has no {left}'


def pelt(K, lo, hi, keep, flow, length, gap, bone, pal, lift=.18, width=.20, sag=.10, n0=60000, m=4, seed=77, sway=.16, name='pelt'):
    """Fur as real blades over any part of a frozen body (K.freeze() first). One half is made (x > 0) and mirrored.
    lo, hi: box to look in. Everything else is a function of (P, N) = points and normals and gives one value per point:
    keep -> mask, flow -> direction the fur lies in, length, gap -> distance to the next blade, bone -> names (R side), pal -> palette names. length and gap may be numbers.
    A blade costs (m - 1) * 4 triangles on each side of the body. Returns the points."""
    from forge import field, grads
    unit3 = lambda v: v / (np.linalg.norm(v, axis=1, keepdims=True) + 1e-9); g = np.random.default_rng(seed); lo, hi = np.array(lo, float), np.array(hi, float); val = lambda f, P, N: f(P, N) if callable(f) else np.full(len(P), float(f))
    P = g.uniform(lo, hi, (n0, 3)); P = P[np.abs(field(K.base, P)) < .035]
    for _ in range(9): P = P - grads(K.base, P) * field(K.base, P)[:, None] * .9
    P = P[(np.abs(field(K.base, P)) < .002) & (P[:, 0] > .004)]; N = grads(K.base, P); ok = keep(P, N); P, N = P[ok], N[ok]; r = val(gap, P, N); T_ = cKDTree(P); dead = np.zeros(len(P), bool); kp = []
    for k in range(len(P)):
        if dead[k]: continue
        kp.append(k); dead[T_.query_ball_point(P[k], r[k])] = True
    P, N = P[kp], N[kp]; d = flow(P, N); d = unit3(d - N * (d * N).sum(1, keepdims=True)); d = unit3(d + np.cross(N, d) * g.normal(0, sway, (len(P), 1))); L = val(length, P, N) * g.uniform(.80, 1.25, len(P)); w = L * width * g.uniform(.85, 1.15, len(P)); lf = val(lift, P, N)
    t = np.linspace(0, 1, m); W = np.interp(t, [0, .3, .7, 1], [.75, 1., .62, 0.]); X3 = np.array([-1, 0, 1.]); Bn = np.cross(d, N); vv = np.zeros((len(P), m, 3, 3))
    for k in range(m):
        c = P - N * .004 + d * (L * t[k])[:, None] + N * (.004 + L * lf * t[k] ** 1.8)[:, None] - np.array([0, 1., 0]) * (L * sag * t[k] ** 2)[:, None]; fl = field(K.base, c); c = c - grads(K.base, c) * np.minimum(fl - (.002 + L * .05 * t[k]), 0)[:, None]
        for x in range(3): vv[:, k, x] = c + Bn * (w * W[k] * X3[x])[:, None] + N * (w * W[k] * (.14 if x == 1 else 0.))[:, None]
    F = np.array([z for k in range(m - 1) for x in range(2) for z in ([k * 3 + x, k * 3 + x + 1, k * 3 + x + 3], [k * 3 + x + 1, k * 3 + x + 4, k * 3 + x + 3])]); a0 = vv[0].reshape(-1, 3)[F[0]]; F = F if np.cross(a0[1] - a0[0], a0[2] - a0[0]) @ N[0] > 0 else F[:, ::-1]
    bn, pl = np.asarray(bone(P, N)), np.asarray(pal(P, N)); print(name, len(P), 'blades', len(P) * len(F) * 2, 'tris')
    for q in np.unique(bn):
        for c in np.unique(pl[bn == q]): z = (bn == q) & (pl == c); k = z.sum(); K.parts.append(((vv[z].reshape(-1, 3), (F[None] + np.arange(k)[:, None, None] * m * 3).reshape(-1, 3), np.c_[np.tile(np.repeat(t, 3), k) * .999 + 2 * K.T(str(c)), np.tile(np.abs(X3), k * m)]), 8, str(q), True))
    K.fur_ = getattr(K, 'fur_', []) + [(vv.reshape(len(P), -1, 3), P)]; return P


def stretch(g, file, a, b, change=()):
    """Runs everything between two pieces of text of a grown creature file (a included, b not), with a few words changed."""
    s = open(os.path.join(HERE, file + '.py')).read(); assert s.count(a) >= 1, a; i = s.index(a); j = s.index(b, i); c = s[i:j]
    for p, q in change: assert c.count(p) >= 1, f'stretch: not found: {p}'; c = c.replace(p, q)
    exec(compile('\n' * s[:i].count('\n') + c, f'{file}:{a[:20]}', 'exec'), g)


def gleam(c, e, x, y, at=(-.31, .35), size=(.088, .116), k=.62):
    """A small soft window of light for big eyes of insects and birds: call alive(..., glint=0) first, then this. It fades to all sides, so nothing in the eye looks like plastic."""
    if c.shape[2] == 4: d, e = gleam(c[..., :3], e, x, y, at, size, k); return np.dstack([d, c[..., 3]]), e
    sm = lambda a, b, q: (lambda t: t * t * (3 - 2 * t))(np.clip((q - a) / (b - a), 0, 1)); mx = lambda a, b, w: a + (np.array(b) - a) * w[..., None]
    t = np.radians(-14); p, q = (x - at[0]) * np.cos(t) + (y - at[1]) * np.sin(t), -(x - at[0]) * np.sin(t) + (y - at[1]) * np.cos(t); q = q + .9 * p * p; w, h = size
    box = ((np.abs(p) / w) ** 2.6 + (np.abs(q) / h) ** 2.6) ** (1 / 2.6); win = sm(1.55, .35, box) * (.55 + .45 * sm(-.9, .8, q / h)) * k; halo = np.exp(-(np.hypot(p, q) / .30) ** 2) * .07; echo = np.exp(-((x + at[0] * .95) / .13) ** 2 - ((y + at[1] * 1.15) / .060) ** 2) * .22
    c = mx(mx(mx(c, (.80, .90, 1.), halo), (.93, .97, 1.), win), np.clip(c * 1.6 + .22, 0, 1), echo); return np.clip(c, 0, 1), np.clip(mx(e, (.62, .66, .70), win * .45), 0, 1)


def bend(K, v, w, base):
    """New weights w for all points of pelt() in v: each blade takes those of the skin at its root. base: numbers of the points that are skin."""
    v = np.asarray(v, float); w = np.array(w, np.float32); rest = np.setdiff1d(np.arange(len(v)), base); m = np.array([-1., 1, 1]); V3 = np.concatenate([b.reshape(-1, 3) for b, r in K.fur_]); R3_ = np.concatenate([np.repeat(r, b.shape[1], 0) for b, r in K.fur_]); V3, R3_ = np.vstack([V3, V3 * m]), np.vstack([R3_, R3_ * m])
    d, i = cKDTree(V3).query(v[rest], workers=2); ok = d < 2e-5; ro, wh = np.unique(R3_[i[ok]], axis=0, return_inverse=True); dd, j = cKDTree(v[base]).query(ro, k=3, workers=2); u = 1 / (dd + 1e-4); u /= u.sum(1, keepdims=True); wr = (w[base[j]] * u[..., None]).sum(1); wr[wr < .04] = 0; wr /= wr.sum(1, keepdims=True); w[rest[ok]] = wr[wh.ravel()]
    print('follow', len(ro), 'blades bend with the skin,', int(ok.sum()), 'of', len(rest), 'points'); return w


def follow(K):
    """Fur that bends with the skin: one line `follow(K)` just before K.save (or before wonder). Every blade of pelt() then takes the bone weights of the skin at its own root,
    so that at a bent knee, elbow or neck no row of blades is left hanging in the air. Without it a blade is tied hard to the one bone that pelt() was told."""
    import kit; old = kit.write_glb; K.follow_ = True
    def rooted(path, bones, parts, *a, **k):
        try: q = parts[0]; parts = [dict(q, w=bend(K, q['v'], q['w'], np.unique(K.mesh[1])))] + list(parts[1:])
        except Exception as e: print('follow: left as it was,', repr(e))
        return old(path, bones, parts, *a, **k)
    kit.write_glb = rooted
