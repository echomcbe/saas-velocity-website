"""Second fire kit (creatures fire_06 to fire_12, L1, L2). Everything of firekit, and see-through veils that carry over into the game on their own bones.

    from fire_a_kit import *
    K = Beast('fire_06'); ... ; K.freeze(); F = FireA(K)
    F.stuff('ash', ['#..', ...], glow=(.0, .4), dense=.8)         a kind of veil: colours root to tip, glow root to tip
    F.veil([points root to tip], [half widths], 'ash', 'chest', wide=(0, 1, 0), tip='veilA')    one broad sheet
"""
from firekit import *
import firekit as fk_
_simp = kit_.fs.simplify      # small bodies can have fewer faces than the goal of the draft (kit.finish stops then)
def _few(v, f, target_count=None, **k): return (v, f) if target_count is not None and target_count >= len(f) else _simp(v, f, target_count=target_count, **k)
class _FS:
    simplify = staticmethod(_few)
    def __getattr__(s, n): return getattr(_fs0, n)
_fs0 = kit_.fs; kit_.fs = _FS()
class FireA(Fire):
    def __init__(s, K, seed=31):
        super().__init__(K, seed); s.VE, s.ST = {}, {}; s.hoof = ['#2a1a26', '#5a3a4a', '#c8583a']; old = K._hard
        def _hard(k, P, sv, N, ed):      # hoofs of the body plans come without a colour
            if k == 8: return old(k, P, sv, N, ed)
            t = np.clip(P[:, 1] / max(P[:, 1].max(), 1e-3), 0, 1); return ramp(s.hoof, t), 0 * t, np.full(len(t), .7), ramp(s.hoof, t) * (.5 * smooth(.8, 1., t))[:, None]
        K._hard = _hard
    def stuff(s, name, cols, glow=(.1, .1), dense=.85, streak=1., edge=None, rag=1., root=.10):
        """edge: a hot colour that lines the torn rim. rag: how torn the end is."""
        s.ST[name] = dict(cols=cols, glow=glow, dense=dense, streak=streak, edge=edge, rag=rag, root=root); s.VE[name] = []; s.extra.append(lambda bn, bi, one: s._veils(name, bn, bi)); return name
    def save(s, *a, **k):      # thin feathers must not shiver apart in the game (see leaf_a_kit.calm)
        import sys; r = super().save(*a, **k); from leaf_a_kit import calm; calm(sys.argv[1]); return r
    def lick(s, *a, core=None, **k):      # veils only: the packer chops the thin tips off solid cores, and then they stand in the fire as flat dark boards
        return super().lick(*a, core=False, **k)
    def veil(s, pts, wd, kind, bone, wide=(0, 1, 0), tip=None, ripple=.10, waves=1.6, twist=0., mirror=False, n=16, m=7, phase=None, bow=.0):
        """pts: middle line root to tip; wide: the direction of its breadth; ripple: how far it swings, as a part of its width; tip: bone of the far half."""
        ph = s.r.uniform(0, 6.28) if phase is None else phase; C = catmull([V(*p) for p in pts], n); u = np.linspace(0, 1, n); W = PchipInterpolator(np.linspace(0, 1, len(wd)), wd)(u); T = unit3(np.gradient(C, axis=0)); wv = V(*wide); A = unit3(wv - T * (T @ wv)[:, None]); N = np.cross(T, A); an = twist * u; A, N = A * np.cos(an)[:, None] + N * np.sin(an)[:, None], N * np.cos(an)[:, None] - A * np.sin(an)[:, None]; x = np.linspace(-1, 1, m)
        rp = ripple * W[:, None] * np.sin(u[:, None] * waves * 6.283 + x[None] * 1.7 + ph) * smooth(0, .35, u)[:, None] + bow * W[:, None] * (1 - x[None] ** 2); v = C[:, None] + A[:, None] * (x[None] * W[:, None])[..., None] + N[:, None] * rp[..., None]; col = int(s.r.integers(4)); fl = int(s.r.integers(2))
        for q in ((1, -1) if mirror else (1,)): sw = lambda z: z if z is None or q > 0 or z[-1] != 'R' else z[:-1] + 'L'; s.VE[kind].append((v * V(q, 1, 1), col, fl, sw(bone), sw(tip or bone), q))
    def swept(s, o, d, flow, L_, w, bone, pal, lift=.08, tip=.12, flat=.26, sag=0., curl=0., k0=.03, far=.9, n_=10):
        """One long pointed lock or plate, part of the solid: rooted where the ray o, d leaves the body."""
        K = s.K; p, n = K.hit(V(*o), V(*d), far); f = unit(V(*flow)); n = unit(n - f * (n @ f)); sd = np.cross(f, n); P = [p - n * w * .35 - f * w * .6, p + f * L_ * .22 + n * L_ * lift * .8, p + f * L_ * .50 + n * L_ * lift * 1.1 + sd * curl * L_ * .06, p + f * L_ * .78 + n * L_ * (lift * .9 + tip * .4) + sd * curl * L_ * .16 - V(0, sag * L_ * .4, 0), p + f * L_ + n * L_ * (tip + lift * .5) + sd * curl * L_ * .30 - V(0, sag * L_, 0)]; K.blade(P, np.array([.80, 1., .74, .34, .015]) * w, n, flat, bone, pal, n_=n_, k0=k0, grow=False); return p, n, P[-1]
    def lathe(s, p, axis, prof, pal, bone, mirror=False, seg=20):
        """prof: (distance along the axis, radius), from the start round to the end; it may turn back inside, so it makes barrels, bells and cups. t runs along the profile."""
        R = align(axis); a = np.arange(seg) / seg * 6.283185; Q = np.array(prof, float); n = len(Q); v = (V(*p) + R[:, 1] * Q[:, :1])[:, None] + ((R[:, :1] * np.cos(a) + R[:, 2:] * np.sin(a)).T[None] * Q[:, 1][:, None, None]); I = np.arange(n * seg).reshape(n, seg); o = I[:-1].ravel(); r = np.roll(I, -1, 1)[:-1].ravel(); f = np.vstack([np.c_[o, o + seg, r], np.c_[r, o + seg, r + seg]]); g = np.roll(I, -1, 1); v = v.reshape(-1, 3); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; t = np.repeat(d / d[-1], seg) * .99; s.K.parts.append(((v, f, np.c_[t + 2 * s.K.T(pal), 0 * t]), 8, bone, mirror))
    def solid(s, G, th, pal, bone, mirror=False):
        """A bent plate with thickness. G: grid of points [along, across, 3] of the outer face; th: thickness inwards. t runs along, x is 0 in the middle and 1 on the edge."""
        n, m = G.shape[:2]; N = unit3(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)) + 1e-12); c = G.reshape(-1, 3).mean(0); th = np.asarray(th) * np.ones((n, m)); x = np.abs(np.linspace(-1, 1, m)); prof = (1 - x ** 6)[None] * smooth(0, .06, np.linspace(0, 1, n))[:, None] * smooth(1, .94, np.linspace(0, 1, n))[:, None]; A, C = G + N * (th * prof * .5)[..., None], G - N * (th * prof * .5)[..., None]; I = np.arange(n * m).reshape(n, m); o = I[:-1, :-1].ravel(); f = np.vstack([np.c_[o, o + m, o + 1], np.c_[o + 1, o + m, o + m + 1]]); k = n * m; v = np.vstack([A.reshape(-1, 3), C.reshape(-1, 3)]); e_ = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); w = (e_ * N.reshape(-1, 3)[f[:, 0]]).sum(1).sum() > 0; f = f if w else f[:, ::-1]; t = np.repeat(np.linspace(0, .99, n), m); q = np.tile(x, n); s.K.parts.append(((v, np.vstack([f, f[:, ::-1] + k]), np.c_[np.r_[t, t] + 2 * s.K.T(pal), np.r_[q, q]]), 8, bone, mirror))
    def _veils(s, name, bn, bi, S=768):
        o = s.ST[name]; V_, F_, U_, W_, k = [], [], [], [], 0; A_ = np.vstack([q[0].reshape(-1, 3) for q in s.VE[name]]); ex = .016 * np.ptp(A_, axis=0).max()      # the packer may eat 1.2 % of the size off every tip: let the card run on, unseen, that much further
        for v, col, fl, b0, b1, q in s.VE[name]:
            e_ = unit3(v[-1] - v[-3]); v = np.concatenate([v, (v[-1] + e_ * ex * .5)[None], (v[-1] + e_ * ex)[None]]); n, m = v.shape[:2]; yy = np.r_[np.linspace(0, 1, n - 2), 1, 1]; I = np.arange(n * m).reshape(n, m); a = I[:-1, :-1].ravel(); f = np.vstack([np.c_[a, a + 1, a + m], np.c_[a + 1, a + m + 1, a + m]]); f = f if q > 0 else f[:, ::-1]; u, x = np.meshgrid(yy, np.linspace(0, 1, m), indexing='ij'); x = 1 - x if fl else x; w = np.zeros((n * m, len(bn)), np.float32); z = smooth(.10, .75, u.ravel()); w[:, bi[b0]] += 1 - z; w[:, bi[b1]] += z; V_.append(v.reshape(-1, 3)); F_.append(f + k); U_.append(np.c_[(col + .02 + .96 * x.ravel()) / 4, .003 + .994 * u.ravel()]); W_.append(w); k += n * m
        y, x = np.mgrid[0:S, 0:S] / S; ci = np.minimum((x * 4).astype(int), 3); x = (x * 4 - ci) * 2 - 1; ns = lambda a, b_, z, oc=3: noise3(np.stack([x * a + ci * 9.1, y * b_, 0 * x + z], -1).reshape(-1, 3), 2.4, oc).reshape(S, S) - .5; bend = .30 * ns(.5, 1.0, 11., 2); x2 = x + bend
        ns2 = lambda a, b_, z, oc=3: noise3(np.stack([x2 * a + ci * 9.1, y * b_, 0 * x + z], -1).reshape(-1, 3), 2.4, oc).reshape(S, S) - .5; st, fine, lo = ns2(3.2, .55, 0.), ns2(11., 1.2, 3., 2), ns(1.0, 1.6, 7.)
        d = np.abs(x) + o['rag'] * (.55 * st + .30 * fine) * smooth(0., .7, y); lim = lerp(1.0, .55, smooth(.45, 1., y)); side = smooth(lim, lim - .42, d); end = smooth(1.0, .55, y + o['rag'] * (.75 * st + .35 * fine + .2 * lo)); a = side * end * smooth(0, o['root'], y) * smooth(1., .90, np.abs(x)) * smooth(1., .93, y); a = np.clip(a * o['dense'] * (1 - o['streak'] * .85 * smooth(.02, -.22, st + .4 * fine) * smooth(.1, .6, y)), 0, 1)
        t = np.clip(y + .35 * st + .15 * lo, 0, 1).ravel(); c = ramp(o['cols'], t).reshape(S, S, 3) * (1 + o['streak'] * (.55 * st + .45 * fine))[..., None]; g = lerp(o['glow'][0], o['glow'][1], smooth(0, 1, y))
        if o['edge']: e_ = smooth(.55, .12, a) * smooth(.0, .06, a) * smooth(.1, .4, y); c = mix(c.reshape(-1, 3), X_(o['edge']), e_.ravel() * .8).reshape(S, S, 3); g = lerp(g, .8, e_)
        q = lambda z_: (np.clip(z_, 0, 1) * 255 + .5).astype(np.uint8); v, f = np.vstack(V_), np.vstack(F_); return dict(name='steam_' + name, v=v, n=kit_.normals(v, f), uv=np.vstack(U_), f=f, w=np.vstack(W_), color=Image.fromarray(np.dstack([q(srgb(c.clip(0, 1))), q(a)]), 'RGBA'), emit=Image.fromarray(q(srgb((c * g[..., None]).clip(0, 1)))), rough=.95, double=True)

def nearbone(K, P):
    """The bone (right side) that moves the skin at each place (after earth_a_kit.nearbone)."""
    import forge; bn = [q[0] for q in K.b.bones]; bi = {q: i for i, q in enumerate(bn)}; pr = lambda q, c: bi[q[:-1] + c] if q[-1] in 'LR' and q[:-1] + 'R' in bi else bi[q]; W = forge.skin(K.base, P, len(bn), np.array([[pr(q, 'L'), pr(q, 'R')] for q in bn])); return np.array(bn)[W.argmax(1)]

def fringe(F, K, spots, L_, w, kind, bone, flow, mirror=True, n=9, m=4):      # locks of hair with a drawn strand texture: spots = [(place, direction to the skin)]
    for i, (o, d) in enumerate(spots):
        p, q = K.hit(V(*o), V(*d), .9); f = unit(V(*flow)); l = L_ * F.r.uniform(.8, 1.2); f = unit(f - q * min(0, f @ q)); F.veil([p - q * .03 - f * .02, p + q * l * .10 + f * l * .30, p + q * l * .10 + f * l * .66 - V(0, l * .06, 0), p + q * l * .04 + f * l - V(0, l * .18, 0)], [w * .7, w, w * .8, w * .12], kind, bone(p) if callable(bone) else bone, np.cross(f, q), None, .08, mirror=mirror, bow=.12, n=n, m=m)
def _pelt():      # fairykit.pelt with a longer search for the skin: on big soft blends 9 steps do not arrive and leave bald patches
    import fairykit, inspect; src = inspect.getsource(fairykit.pelt); assert src.count('range(9)') == 1; ns = dict(vars(fairykit)); exec(src.replace('range(9)', 'range(40)').replace("< .035]", "< .06]"), ns); return ns['pelt']
_pelt0 = _pelt(); _soft = {}
def pelt(K, *a, **k):      # the strands get the weights of the skin at their root: a strand on one single bone sinks into the skin as soon as the neck bends
    n0 = len(K.parts); m = k.get('m', 4); P = _pelt0(K, *a, **k)
    for q in K.parts[n0:]: v = q[0][0]; _soft[id(v)] = (K, v, np.arange(len(v)) // (m * 3) * (m * 3) + 1, q[2])
    return P
def soften(K, n0):      # single leaves and feathers that lie on a bending neck or belly: every part since K.parts[n0] moves like the skin at its root
    for q in K.parts[n0:]:
        v = q[0][0]; t = np.asarray(q[0][2]); t = (t[:, 0] if t.ndim > 1 else t) % 2; _soft[id(v)] = (K, v, np.full(len(v), int(np.argmin(t))), q[2])
def along(K, v, names, s):      # one unbroken skin over a chain of bones: s = place of each point along the chain, 0 .. len(names); neighbours share the points round each joint
    _soft[id(v)] = (K, v, None, (names, np.asarray(s, float)))
_Mesh0 = kit_.Mesh
class _SoftMesh(_Mesh0):
    def add(s, v, f, mat, sl=None, w=None):
        if id(v) in _soft and not getattr(s, 'busy', 0): w = s.weights(v)[0]
        return super().add(v, f, mat, sl, w)
    def weights(s, v):
            import forge; K, _, root, bone = _soft[id(v)]; bn = [q[0] for q in K.b.bones]; bi = {q: i for i, q in enumerate(bn)}
            if root is None:
                nm, s_ = bone; W = np.zeros((len(v), len(bn)), np.float32); r = np.arange(len(v)); j = np.clip(np.round(s_).astype(int), 1, len(nm) - 1); z = smooth(-.5, .5, s_ - j); W[r, bi[nm[0]] + 0 * r] = 0
                a = np.array([bi[q] for q in nm]); W[r, a[j - 1]] += 1 - z; W[r, a[j]] += z; return W, W
            pr = lambda q, c: bi[q[:-1] + c] if q[-1] in 'LR' and q[:-1] + 'R' in bi else bi[q]; W = np.array(forge.skin(K.base, np.asarray(v, float)[root], len(bn), np.array([[pr(q, 'L'), pr(q, 'R')] for q in bn])), dtype=np.float32)
            if bone in ('head', 'jaw'): t = W[:, bi['head']] + W[:, bi['jaw']]; W[:, bi['head']] = W[:, bi['jaw']] = 0; W[:, bi[bone]] = t
            return W, W[:, [pr(q, 'R') if q[-1] == 'L' else pr(q, 'L') for q in bn]]
    def mirror(s, v, f, mat, sl, WR, WL):
        if id(v) in _soft: WR, WL = s.weights(v)
        s.busy = 1; q = super().mirror(v, f, mat, sl, WR, WL); s.busy = 0; return q
kit_.Mesh = _SoftMesh

def strand(cols, hot=None, lines=5):      # paint for pelt blades: each blade reads as a lock of fine hairs, dark at the root and between the hairs
    def f(p, t, x, P, N):
        n = noise3(P, 60., 2) - .5; w = np.abs(np.sin(x * lines * 1.5708 + 1.5 * t + 1.2 * n)); c = ramp(cols, np.clip(t + .25 * (w - .5) * (1 - t) + .12 * n, 0, 1)); c = c * (.62 + .38 * smooth(.0, .35, t))[:, None] * (1 - .42 * smooth(.35, .0, w))[:, None]; e = np.zeros((len(t), 3))
        if hot: g = smooth(.70, .98, t + .10 * n); c = mix(c, X_(hot), g); e = c * (g * .5)[:, None]
        return c, .0008 * w, np.full(len(t), .95), e
    return f
