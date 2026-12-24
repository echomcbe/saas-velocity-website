"""Shared brushes of electric 06 to 12 and L1, L2 (session creatures-a). Built on firekit.Fire (own colours, floor pictures, living eyes, see-through parts).

    from electric_a_kit import *
    K = Beast('electric_12'); F = Volt(K)
    F.fn('name', f)                      a colour of its own: f(p, t, x, P, N) -> colour, relief, roughness, glow
    F.mesh(v, f, 'pal', t, x, 'bone')    any mesh. F.tube(points, radii, 'pal', 'bone') a clean tube without twist, x runs once round it
    F.glass('name', paint); F.pane(...)  see-through sheets. paint(u, v) -> colour, glow, alpha
    F.bolt(a, b, width, 'bone', ...)     lightning: white core, blue breath of light round it, few forks that thin out
    R = Rig(K); R.leg('fR', place, ...)  puts a foot on a point of the ground after the rest of the pose is set
"""
from firekit import *
from scipy.optimize import least_squares
from scipy.ndimage import gaussian_filter
UP = V(0, 1, 0); Rx = lambda a: rot(np.degrees(a)); euler3 = lambda e: rot(*np.degrees(e))
def eul(R): return [float(np.arctan2(R[2, 1], R[2, 2])), float(-np.arcsin(np.clip(R[2, 0], -1, 1))), float(np.arctan2(R[1, 0], R[0, 0]))]
def even(C, m):
    C = np.asarray(C, float); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; q = np.linspace(0, l[-1], m); return np.stack([np.interp(q, l, C[:, k]) for k in range(3)], 1)
def frames(C, up=None):
    """Tangent, side and normal along a curve, carried along without twist."""
    T = unit3(np.gradient(C, axis=0)); n = np.zeros_like(T); u = V(*up) if up is not None else np.eye(3)[np.argmin(np.abs(T[0]))]; n[0] = unit(u - T[0] * (u @ T[0]))
    for i in range(1, len(C)): q = n[i - 1] - T[i] * (n[i - 1] @ T[i]); n[i] = unit(q)
    return T, np.cross(T, n), n
def gridf(n, m): i, j = np.meshgrid(np.arange(n - 1), np.arange(m - 1), indexing='ij'); o = (i * m + j).ravel(); return np.stack([o, o + 1, o + m, o + 1, o + m + 1, o + m], 1).reshape(-1, 3)
class Rig:
    """Where every bone is after the pose. The pose is written parent first, as the studio reads it."""
    def __init__(s, K): s.K = K; s.B = K.b.bones; s.at = {q[0]: q[2] for q in s.B}; s.par = {q[0]: q[1] for q in s.B}
    def world(s, n):
        if n is None: return np.eye(3), V(0, 0, 0)
        G, p = s.world(s.par[n]); a = s.par[n]; q = p + G @ (s.at[n] - (s.at[a] if a else 0.)); r = s.K.pose.get(n); return (euler3(r) @ G if r is not None else G), q
    def place(s, n, P): G, p = s.world(n); return p + (np.asarray(P, float) - s.at[n]) @ G.T
    def dir(s, n, d): return s.world(n)[0] @ V(*d)
    def rest(s, n, P): G, p = s.world(n); return s.at[n] + (np.asarray(P, float) - p) @ G
    def leg(s, bones, tip, goal, turn=None, guess=(0, 0, 0, 0), stiff=.03):
        """bones: three names from the body down. tip: resting point of the sole. goal: where it goes. turn: [pitch, yaw, roll] of the foot in the world (None: as at rest)."""
        a, b, c = bones; K = s.K; Rf = euler3(turn) if turn is not None else np.eye(3); goal = V(*goal); heel = goal - Rf @ (V(*tip) - s.at[c]); g = np.array(guess, float)
        def f(q): K.pose[a] = [q[0], q[1], q[2]]; K.pose[b] = [q[3], 0, 0]; return np.r_[(s.world(c)[1] - heel) * 8, (q - g) * stiff]
        r = least_squares(f, g); f(r.x); K.pose[c] = eul(Rf @ s.world(b)[0].T); e = np.linalg.norm(s.world(c)[1] - heel); print('leg', a, 'miss', round(float(e), 3), np.round(r.x, 2)); return e
    def sort(s): s.K.pose = {q[0]: s.K.pose[q[0]] for q in s.B if q[0] in s.K.pose}
def p_core(p, t, x, P, N): w = np.clip(1 - .55 * t, 0, 1)[:, None]; c = hexc('#8fd4ff') * (1 - w) + hexc('#f6fcff') * w; return c, 0 * t, np.full(len(t), .8), c * 1.
def halo(col='#3f8cff', hot='#c4e8ff', a=.62):
    def f(u, v): d = np.abs(u * 2 - 1); g = np.exp(-(d / .34) ** 2) * smooth(1., .80, d); c = mix(np.tile(hexc(col), (len(u), 1)), hexc(hot), np.exp(-(d / .16) ** 2)); return c, c * .9, g * a * smooth(0, .03, v) * smooth(1, .93, v)
    return f
class Volt(Fire):
    def __init__(s, K, blue=('#3f8cff', '#c4e8ff')): super().__init__(K); s.GL = {}; s.fn('vcore', p_core); s.glass('halo', halo(*blue), 256); s.extra.append(s._panes); s.seed = 0
    # ------------------------------------------------------------ solid parts
    def mesh(s, v, f, pal, t, x, bone, mirror=False): s.K.parts.append(((np.asarray(v, float), np.asarray(f), np.c_[np.clip(t, 0, 1) * .999 + 2 * s.K.T(pal), x]), 8, bone, mirror))
    def tube(s, C, rad, pal, bone, seg=12, m=None, mirror=False, up=None, flat=1., t=(0, 1), cap=True, raw=False):
        """rad: numbers along the way or one per point (raw). x runs once round the tube, with an open seam, so pictures can go round it."""
        C = np.asarray(C, float); C = C if raw else even(catmull(C, 200), m or 32); m = len(C); rad = np.atleast_1d(np.asarray(rad, float)); rad = rad if len(rad) == m else np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(rad)), rad); T, B, n = frames(C, up); a = np.linspace(0, 2 * np.pi, seg + 1)
        v = (C[:, None] + (B[:, None] * np.cos(a)[None, :, None] + n[:, None] * np.sin(a)[None, :, None] * flat) * rad[:, None, None]).reshape(-1, 3); f = gridf(m, seg + 1); tt = np.repeat(np.linspace(t[0], t[1], m), seg + 1); xx = np.tile(np.linspace(0, 1, seg + 1), m)
        if cap:
            k = len(v); v = np.vstack([v, C[0], C[-1]]); j = np.arange(seg); f = np.vstack([f, np.stack([j * 0 + k, j + 1, j], 1), np.stack([j * 0 + k + 1, (m - 1) * (seg + 1) + j, (m - 1) * (seg + 1) + j + 1], 1)]); tt = np.r_[tt, t]; xx = np.r_[xx, .5, .5]
        q = v[f[seg]]; o = np.cross(q[1] - q[0], q[2] - q[0]) @ (q.mean(0) - C[0]); f = f if o > 0 else f[:, ::-1]; s.mesh(v, f, pal, tt, xx, bone, mirror); return C
    # ------------------------------------------------------------ see-through parts
    def glass(s, name, paint, S=512, rough=.9, cull=.003): s.GL[name] = dict(paint=paint, S=S, g=[], rough=rough, cull=cull); return name
    def pane(s, name, G, U=None, bone='chest', mirror=False):
        """G: points (n, m, 3). U: places in the picture (n, m, 2), left out: 0..1 across m, 0..1 along n."""
        n, m = G.shape[:2]; U = np.stack(np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m), indexing='ij')[::-1], -1) if U is None else U; s.GL[name]['g'].append((G.reshape(-1, 3), gridf(n, m), U.reshape(-1, 2), bone))
        if mirror: s.GL[name]['g'].append((G.reshape(-1, 3) * V(-1, 1, 1), gridf(n, m)[:, ::-1], U.reshape(-1, 2), {(q[:-1] + 'L' if q[-1] == 'R' else q): w_ for q, w_ in bone.items()} if isinstance(bone, dict) else bone[:-1] + 'L' if bone[-1] == 'R' else bone))      # bone may be a dict name -> weight for each point: a soft joint
    def ribbon(s, name, C, w, bone, up=None, cross=1, v=(0, 1), mirror=False):
        """A flat see-through band along a curve; cross=2: a second one at right angles, so that it has body from every side."""
        C = np.asarray(C, float); T, B, n = frames(C, up); w = np.interp(np.linspace(0, 1, len(C)), np.linspace(0, 1, len(w)), w) if np.ndim(w) else np.full(len(C), w); x = np.linspace(-1, 1, 3); U = np.stack(np.meshgrid(np.linspace(v[0], v[1], len(C)), x * .5 + .5, indexing='ij')[::-1], -1)
        for A in (B, n)[:cross]: s.pane(name, C[:, None] + A[:, None] * (x[None] * w[:, None])[..., None], U, bone, mirror)
    def _panes(s, bn, bi, one):
        out = []
        for name, q in s.GL.items():
            if not q['g']: continue
            S = q['S']; y, x = np.mgrid[0:S, 0:S]; c, e, a = q['paint']((x.ravel() + .5) / S, (y.ravel() + .5) / S); im = lambda z, k: (np.clip(z, 0, 1).reshape(S, S, k) * 255 + .5).astype(np.uint8); v, f, u, w, k = [], [], [], [], 0
            II = np.pad(np.clip(a, 0, 1).reshape(S, S), ((1, 0), (1, 0))).cumsum(0).cumsum(1)      # cut away the empty parts of the sheet: no boards in the shadow, nor in the far model
            for V_, F_, U_, b in q['g']:
                lo, hi = np.clip(np.floor(U_[F_].min(1) * S).astype(int), 0, S - 1), np.clip(np.ceil(U_[F_].max(1) * S).astype(int), 1, S); hi = np.maximum(hi, lo + 1); mean = (II[hi[:, 1], hi[:, 0]] - II[lo[:, 1], hi[:, 0]] - II[hi[:, 1], lo[:, 0]] + II[lo[:, 1], lo[:, 0]]) / ((hi - lo).prod(1)); F_ = F_[mean > q['cull']]
                if not len(F_): continue
                us, inv = np.unique(F_, return_inverse=True); V_, U_, F_ = V_[us], U_[us], inv.reshape(F_.shape); v.append(V_); f.append(F_ + k); u.append(np.clip(U_, .002, .998)); w.append(one(len(V_), b) if isinstance(b, str) else sum(one(len(V_), q_) * np.asarray(w_, np.float32)[us][:, None] for q_, w_ in b.items())); k += len(V_)
            v, f = np.vstack(v), np.vstack(f); out.append(dict(name='steam_' + name, v=v, n=kit_.normals(v, f), uv=np.vstack(u), f=f, w=np.vstack(w), color=Image.fromarray(np.dstack([im(srgb(np.clip(c, 0, 1)), 3), im(np.asarray(a), 1)]), 'RGBA'), emit=Image.fromarray(im(srgb(np.clip(e, 0, 1)), 3)), rough=q['rough'], double=True))
        return out[0] if len(out) == 1 else out
    # ------------------------------------------------------------ lightning
    def zig(s, a, b, amp=.13, seed=0, lev=5, bow=(0, 0, 0)):
        g = np.random.default_rng(seed); P = [V(*a), V(*b)]; k = amp; L = np.linalg.norm(P[1] - P[0])
        for l in range(lev):
            Q = [P[0]]
            for p, q in zip(P[:-1], P[1:]): d = q - p; r = g.normal(size=3); r = unit(r - unit(d) * (r @ unit(d))); u = g.uniform(.38, .62); Q += [p + d * u + r * np.linalg.norm(d) * k * g.uniform(.6, 1.25) + (V(*bow) * L if l == 0 else 0), q]
            P = Q; k *= .86
        return np.array(P)
    def bolt(s, a, b, w, bone, forks=3, amp=.13, seed=1, bow=(0, 0, 0), fork=.38, thin=.45, glow=5., mirror=False, deep=1, pts=None, sag=None, end=None):
        """w: radius of the white core. forks: how many side branches; each has at most `deep` smaller ones. thin: how thin it is at its end (0: a point)."""
        P = np.asarray(pts, float) if pts is not None else s.zig(a, b, amp, seed, 5 if np.linalg.norm(V(*b) - V(*a)) > .35 else 4, bow); m = len(P); g = np.random.default_rng(seed + 99); R = w * np.interp(np.linspace(0, 1, m), [0, .15, 1], [1, 1, thin]); s.tube(P, R, 'vcore', bone, seg=5, mirror=mirror, raw=True, t=(0, 1 - thin)); s.ribbon('halo', P, R * glow, bone, cross=2, mirror=mirror); L = np.linalg.norm(P[-1] - P[0])
        for i in range(forks):
            j = int(m * (.16 + .66 * (i + g.uniform(.2, .8)) / max(1, forks))); d = unit(P[min(m - 1, j + 3)] - P[j]); r = g.normal(size=3); r = unit(r - d * (r @ d)); l = L * fork * g.uniform(.65, 1.15) * (1 - .45 * j / m); e = P[j] + unit(d + r * g.uniform(.6, 1.05)) * l + (V(*sag) * l if sag is not None else 0); s.bolt(P[j], e, R[j] * .58, bone, forks=2 if deep > 0 else 0, amp=amp, seed=seed * 7 + i + 1, fork=.42, thin=0.02, glow=glow, mirror=mirror, deep=deep - 1, sag=sag)
        return P
    def save(s, **k):  # _panes may hand over several materials at once
        K = s.K; fin = K.finish; sim = kit_.fs.simplify; R_, N_ = k.get('res', .0070), k.get('tris', 90000)
        def finish(*a, **q): q.update(res=R_ * 1.3, tris=int(N_ * .6)) if os.environ.get('DRAFT') else None; return fin(*a, **q)   # drafts follow the size of the creature
        def simplify(v, f, *a, **q): return (v, f) if q.get('target_count', 0) >= len(f) - 2 else sim(v, f, *a, **q)
        K.finish = finish; kit_.fs.simplify = simplify; wg = kit_.write_glb; ex = s.extra + ([s._card] if s.TON else []); s.extra = []; s.TON = []; Rig(K).sort()
        def write_glb(path, bones, parts, *a, **kw):
            bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); E = []
            for g in ex: q = g(bn, bi, one); E += q if isinstance(q, list) else [q]
            print(*[(q['name'], len(q['f'])) for q in parts + E]); wg(path, bones, parts + E, *a, **kw); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
            for m in j['materials']:
                if m['name'][:5] == 'steam': m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
            j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
        kit_.write_glb = write_glb; K.save(**k)
def scatter_skin(K, n, lo, hi, gap, keep=None, seed=5):
    """Even points on one half of the frozen body (x > 0): places and normals. gap: distance between them, a number or f(points)."""
    g = np.random.default_rng(seed); P = g.uniform(lo, hi, (n, 3)); f = field(K.base, P)
    for _ in range(5): N = grads(K.base, P); P = P - N * f[:, None]; f = field(K.base, P)
    ok = (np.abs(f) < .004) & (P > np.array(lo) - .02).all(1) & (P < np.array(hi) + .02).all(1); P = P[ok]; N = grads(K.base, P); 
    if keep is not None: k = keep(P, N); P, N = P[k], N[k]
    G = gap(P) if callable(gap) else np.full(len(P), gap); on, T = [], []
    grid = {}
    for i in np.argsort(g.random(len(P))):
        c = tuple((P[i] / .05).astype(int)); r = int(np.ceil(G[i] / .05)); bad = False
        for a in range(-r, r + 1):
            for b in range(-r, r + 1):
                for d in range(-r, r + 1):
                    for j in grid.get((c[0] + a, c[1] + b, c[2] + d), ()):
                        if np.linalg.norm(P[i] - P[j]) < G[i]: bad = True; break
                    if bad: break
                if bad: break
            if bad: break
        if not bad: grid.setdefault(c, []).append(i); on.append(i)
    return P[on], N[on]


# ------------------------------------------------------------ painted storm: a cloud picture for a curved sheet
def seg2(X, Y, a, b, r0, r1):
    dx, dy = b[0] - a[0], b[1] - a[1]; t = np.clip(((X - a[0]) * dx + (Y - a[1]) * dy) / (dx * dx + dy * dy + 1e-9), 0, 1); return np.hypot(X - a[0] - t * dx, Y - a[1] - t * dy) - (r0 + t * (r1 - r0))
def cumulus(segs, W, Hh, pal=('#15143a', '#2c2a66', '#4f4a9a', '#8f88d0', '#dcd6ff'), seed=1, n=7, warp=.09, soft=(.045, .055), bolts=(), hot='#5aa0ff', core=.0085, full=.95, sun=(-.25, .9), line=1., heads=(.55, .24, .50), grain=1., rain=0., lean=.0, gone=None, tone=.42):
    """Boiling cloud as a painter sees it, for Volt.glass. The sheet is W wide and Hh high (metres), u runs along W, v upwards.
    segs: ((x, y), (x, y), r0, r1) capsules that make the outline; its rim boils and goes over into air. bolts: polylines (n, 2) of light inside the cloud. rain: how strong it rains out of the foot, lean: how far the wind blows it.
    gone(x, y) -> 0..1: takes away more of it. n: heads per capsule."""
    rr = np.random.default_rng(seed); CC = []; sd = seed * 7.3; Q = np.vstack([q for q in bolts]) if len(bolts) else None; T = cKDTree(Q[:, :2]) if Q is not None else None
    for a, b, r0, r1 in segs:
        for t in rr.uniform(0, 1, n): r = lerp(r0, r1, t); an = rr.uniform(0, 2 * np.pi); CC.append((lerp(a[0], b[0], t) + np.cos(an) * r * .65, lerp(a[1], b[1], t) + np.sin(an) * r * .65, max(.12 * r0, r * rr.uniform(.42, .85))))
    def paint(u, v):
        X, Y = u * W, v * Hh; f = lambda k, o, c: noise3(np.stack([X + sd, Y + o, 0 * X], 1), k, c) - .5; w1, w2, w3, w4 = f(4.5, 0., 3), f(14., 7., 3), f(4.5, 19., 3), f(14., 23., 3); x, y = X + warp * (1.1 * w1 + .40 * w2), Y + warp * (1.1 * w3 + .40 * w4); d = np.min([seg2(x, y, *q) for q in segs], 0); z = 0. * X; nx, ny = 0 * z, 0 * z
        k_ = heads[0] * np.median([q[2] for q in CC]); W_ = 1e-6 + 0 * z; mz = 0 * z
        for cx, cy, r in CC: dx, dy = x - cx, y - cy; q = r * r - dx * dx - dy * dy; zz = np.sqrt(np.maximum(q, 0)) + r * .3; w_ = np.where(q > 0, np.exp(np.minimum(zz / k_, 40)), 0); W_ += w_; nx += w_ * dx / r; ny += w_ * dy / r
        nx, ny = nx / W_, ny / W_; m_ = np.mean([q[2] for q in CC]); bl = lambda k, o, c: 1 - np.abs(f(k / m_ / grain, o, c)) * 5.   # billows: round heads, dark creases
        b1, b2, b3 = bl(.55, 31., 2), bl(1.25, 47., 2), bl(2.8, 61., 2); u1, u2 = (bl(.55, 31. - .22 * m_ * grain, 2) - b1), (bl(1.25, 47. - .10 * m_ * grain, 2) - b2); top = -np.abs(u1) * 0 + (u1 * .55 + u2 * .45) * sun[1]
        lit = np.clip(tone + .10 * smooth(-.05, -.0, d) * np.maximum(ny, 0) + heads[1] * (nx * sun[0] + ny * sun[1]) + .26 * (v - .5) + .30 * w1 + heads[2] * top - .10 * (1 - b2) * .5 - .06 * (1 - b3) * .5, 0, 1); c = ramp(list(pal), lit); al = smooth(soft[0], -soft[1], d + .035 * m_ / .1 * (b3 - .5) * -.5) * full; e = c * .08
        if T is not None: db, j = T.query(np.c_[X, Y], workers=2); g_ = Q[j, 2] if Q.shape[1] > 2 else 1.; wide = np.exp(-(db / (core * 14)) ** 2) * g_; co = smooth(1.15, .55, db / (core * np.maximum(g_, .05))); co = co * line; c = mix(mix(c, hexc(hot), wide * .62), hexc('#f4fbff'), co); e = e + hexc(hot) * (wide * .42)[:, None] + hexc('#e8f6ff') * co[:, None]
        if rain: st_ = smooth(.60, .78, noise3(np.stack([(X + lean * (Hh - Y)) * 42 + sd, Y * .45, 0 * X], 1), 1., 2)); un_ = np.max([smooth(max(q[0][0], q[1][0]) + q[2], max(q[0][0], q[1][0]) + q[2] * .3, X) * smooth(min(q[0][0], q[1][0]) - q[2], min(q[0][0], q[1][0]) - q[2] * .3, X) * (max(q[0][1], q[1][1]) > Y) for q in segs], 0); ra = st_ * smooth(.0, .12, d) * rain * un_ * smooth(0, .30, v); c = mix(c, hexc('#a9c4ff'), ra * (al < .5)); al = np.maximum(al, ra); e = np.maximum(e, hexc('#7fa8ff') * (ra * .35)[:, None])
        if gone is not None: al = al * (1 - np.clip(gone(X, Y), 0, 1))
        ed = smooth(0, .02, u) * smooth(1, .98, u) * smooth(0, .02, v) * smooth(1, .98, v); return c, e, np.clip(al, 0, 1) * ed
    return paint
def flash(a, b, amp=.2, seed=1, m=260, bow=0.):
    """One bolt for cumulus(): thick in the middle, thin at both ends."""
    r = np.random.default_rng(seed); d = V(b[0] - a[0], b[1] - a[1]); L_ = np.hypot(*d); q = V(-d[1], d[0]) / L_; t = np.linspace(0, 1, 7); o = r.uniform(-1, 1, 7) * amp * np.array([0, .7, 1, 1, 1, .7, 0]) + bow * np.sin(np.pi * t); t2 = np.sort(np.r_[t, (t[1:] + t[:-1]) / 2 + r.uniform(-.03, .03, 6)]); o2 = np.interp(t2, t, o); o2[1:-1] += r.uniform(-.28, .28, 11) * amp; s_ = np.linspace(0, 1, m); os_ = np.interp(s_, t2, o2)
    return np.stack([a[0] + d[0] * s_ + q[0] * os_ * L_, a[1] + d[1] * s_ + q[1] * os_ * L_, .20 + .80 * np.sin(np.pi * np.clip(s_, .03, .97)) ** .7], 1)
def flashes(a, b, amp=.2, seed=1, forks=2):
    """A bolt with thinner forks, for cumulus(bolts=)."""
    r = np.random.default_rng(seed + 90); Q = flash(a, b, amp, seed); out = [Q]; L_ = np.hypot(b[0] - a[0], b[1] - a[1]); d = V(b[0] - a[0], b[1] - a[1]) / L_
    for i in range(forks): p = Q[int(r.uniform(.25, .7) * (len(Q) - 1))]; an = np.radians(r.uniform(28, 55)) * (1 if i % 2 else -1); e = V(d[0] * np.cos(an) - d[1] * np.sin(an), d[0] * np.sin(an) + d[1] * np.cos(an)) * L_ * r.uniform(.28, .45); f = flash(p[:2], p[:2] + e, amp, seed + 7 * i + 3); f[:, 2] = np.linspace(.50, .08, len(f)); out.append(f)
    return np.vstack(out)
def sail(C, U, h, bow=0., nv=9, N=None):
    """Grid for a cloud sheet: root line C (m, 3), direction U each point grows in, height h (m,), bow: how far it bulges along N."""
    v = np.linspace(0, 1, nv); G = C[:, None] + (U * h[:, None])[:, None] * v[None, :, None]; return G if N is None else G + (N[:, None] if np.ndim(N) == 2 else N[None, None]) * (bow * np.sin(np.pi * v) * 1.)[None, :, None]
def boil(P, N, size=.10, sun=(.25, .9, .35)):
    """Painted cumulus for a solid cloud: round heads and soft creases in three sizes, lit from above. Gives light (about -.5 .. .5) and relief (about -1 .. 1). size: metres of a large head."""
    L = unit(V(*sun)); f = lambda k, o, c, D=0.: 1 - np.abs(noise3(P + o + D, k / size, c) - .5) * 5.; b1, b2, b3 = f(.42, 3., 2), f(.95, 17., 2), f(2.1, 41., 2); u1, u2 = b1 - f(.42, 3., 2, L * size * .22), b2 - f(.95, 17., 2, L * size * .10); return .42 * u1 + .30 * u2 + .16 * (b2 - .4) + .10 * (b3 - .4), .55 * b1 + .32 * b2 + .13 * b3 - .5
def near(LN, A, N, deep=.07):
    """Distance to a line, measured along the skin only, so that a bolt runs unbroken over a bumpy cloud. LN: (n, 3 or 4)."""
    T = cKDTree(LN[:, :3]); d, j = T.query(A, workers=2); q = A - LN[j, :3]; q = q - N * (q * N).sum(1, keepdims=True); return np.where(d < deep, np.linalg.norm(q, axis=1), 9.), j

def headhair(K, base, blaze=None, cols=None, tone=.55, reach=.56, along=2, fk=1.):
    """Wrap a skin: short hair on the head that runs along the head (along: 0 x, 1 y, 2 z) instead of the kit's scale-like locks. blaze: a mark that is painted in hair colours cols (dark to light)."""
    def skin(P, N):
        c, hm, ro, em = base(P, N); q = K.hp(P); hd = smooth(reach + .06, reach - .06, np.linalg.norm(P - K.hc, axis=1) / K.H) * (np.linalg.norm(em, axis=1) < .02); w_ = noise3(q, 5., 2) - .5; Q_ = q + .020 * w_[:, None]; Q_[:, along] = q[:, along] * .10
        st = np.clip((.55 * noise3(Q_, 46. * fk, 1) + .45 * noise3(Q_ + 7., 21. * fk, 1) - .5) * 1.5 + .5, 0, 1); bz = blaze(np.c_[np.abs(P[:, 0]), P[:, 1:]], N, q, P)[0] * hd if blaze else 0 * hd; bz = np.clip(bz + (st - .5) * 6 * bz * (1 - bz), 0, 1) * (bz > .02)
        if blaze: c = mix(c, ramp(list(cols), st), bz * .97)
        return c * (1 + tone * (st - .5) * hd * (1 - bz))[:, None], hm * (1 - .9 * np.maximum(bz, .7 * hd)) + .0012 * (st - .5) * hd, ro, em
    return skin

def curls(pal, seed=1, hot='#8fb0ff', n=30, light=.5, sun=(-.30, .95)):
    """A tuft of fleece for Volt.glass: curled locks, each a coil of fine strands rolled up on itself, longer downwards. In the gaps between them stands the light of the storm."""
    r = np.random.default_rng(seed); C = []
    while len(C) < n:
        a, q = r.uniform(0, 2 * np.pi), .38 * r.uniform(0, 1) ** .55; c = (.5 + q * np.cos(a), .52 + q * np.sin(a)); R_ = r.uniform(.080, .150) * (1 - .30 * (q > .30))
        if all(np.hypot(c[0] - o[0], c[1] - o[1]) > .50 * (R_ + o[2]) for o in C) or r.random() < .015: C.append((*c, R_, r.choice([-1, 1]), r.uniform(0, 6.3), r.uniform(-.35, .35), r.uniform(-.18, .18), r.uniform(1.35, 1.9)))
    C.sort(key=lambda o: -o[1] + .1 * o[4] / 6.3)      # lower ones lie on top, like tiles... the wool falls down
    def paint(u, v):
        nz = noise3(np.stack([u * 7 + seed, v * 7, 0 * u], 1), 1., 3) - .5; n2 = noise3(np.stack([u * 7 + seed + 9, v * 7, 0 * u], 1), 1., 3) - .5; x0, y0 = u + .030 * nz, v + .030 * n2; best = np.full(len(u), -9.); W = [np.zeros(len(u)) for _ in range(5)]
        for i, (cx, cy, R_, s_, ph, tl, tn, tr) in enumerate(C):
            dx, dy = x0 - cx, y0 - cy; dx, dy = dx * np.cos(tl) + dy * np.sin(tl), dy * np.cos(tl) - dx * np.sin(tl); dy = np.where(dy < 0, dy / 1.45, dy); dx = dx * (1 + .9 * np.clip(-dy / R_, 0, 1)) ; ro = np.hypot(dx, dy) / R_; h = 1 - ro ** 2.2 + .28 * (i % 3); ok = (ro < 1) & (h > best); th = np.arctan2(dy, dx)
            for w, val in zip(W, (ro, th, ro * tr + s_ * th / (2 * np.pi) + ph, tn + 0 * ro, R_ + 0 * ro)): w[ok] = val[ok]
            best = np.where(ok, h, best)
        ro, th, w, tn_, R_ = W; on = best > -5; b = w % 1; x = b * 2 - 1; nx, ny = np.cos(th) * (.45 * ro + .75 * x * smooth(.10, .35, ro)), np.sin(th) * (.45 * ro + .75 * x * smooth(.10, .35, ro)); hair = .5 + .5 * np.sin(b * 2 * np.pi * 8 + 9 * nz + 3 * n2) * (.6 + .8 * (n2 + .5)); groove = np.abs(x) ** 3
        lit = np.clip(.46 + tn_ + .34 * (nx * sun[0] + ny * sun[1]) + .17 * (hair - .5) - .15 * groove - .12 * ro ** 3 + .16 * (v - .5), 0, 1); c = ramp(list(pal), lit); gap = np.where(on, smooth(.80, 1.0, ro), 1.); g_ = gap * light; c = mix(c * (1 - .22 * groove)[:, None], hexc(hot), np.clip(g_ * 1.1, 0, 1)); e = c * .05 + hexc(hot) * (g_ * .9)[:, None]
        rr = np.hypot(u - .5, v - .5); fill = smooth(.40, .30, rr + .06 * nz); al = np.where(on, smooth(1.0, .93, ro), 0.); al = np.maximum(al, fill * .95) * smooth(.50, .46, np.maximum(np.abs(u - .5), np.abs(v - .5))); return c, e, al
    return paint

class Fleece:
    """A coat of cloud for a solid body: each tuft is a painted cumulus on a small dome that wraps the skin, with a second sheet standing up in it, so that the outline breaks into air too.
    Fl = Fleece(F, {'top': palette, 'low': palette, 'lit': palette}); Fl.tuft(p, n, up, size, 'top', bone); the picture names get two seeds each. 'lit' ones carry light inside."""
    def __init__(s, F, pals, size=.34, hot='#7fa8ff', warp=.10, S=512, grain=1.7, wool=0.):
        s.F = F; s.g = np.random.default_rng(3); s.n = []
        for i, (k, pal) in enumerate(pals.items()):
            for j in (0, 1):
                r = np.random.default_rng(10 * i + j + 1); segs = [((.34, .44), (.66, .46), .17, .17)] + [((.5 + .22 * np.cos(a), .47 + .16 * np.sin(a)), (.5 + .33 * np.cos(a + .3), .48 + .30 * np.sin(a + .3)), .12 * r.uniform(.8, 1.2), .06 * r.uniform(.5, 1.2)) for a in np.linspace(0, 2 * np.pi, 8)[:-1] + r.uniform(0, 1)]
                if wool: F.glass(f'fl_{k}{j}', curls(pal, 31 + 10 * i + j, hot, light=wool * (1. if k == 'lit' else .42)), S); continue
                F.glass(f'fl_{k}{j}', cumulus(segs, 1., 1., pal, 31 + 10 * i + j, 3, .07, soft=(.03, .10), grain=grain, heads=(.34, .46, .38), bolts=[flash((.30, .62), (.68, .36), .2, 3 + j)] if k == 'lit' else (), hot=hot, core=.013, line=0., tone=.47), S)
    def tuft(s, p, n, up, size, pal, bone, mirror=True, dome=.30, stand=.75, wide=1.25, lift=0.):
        n = unit(n); u = unit(V(*up) - n * (V(*up) @ n)); sd = np.cross(u, n); a = s.g.uniform(-.35, .35); u, sd = u * np.cos(a) + sd * np.sin(a), sd * np.cos(a) - u * np.sin(a); j = int(s.g.integers(2)); flip = s.g.random() < .5; X, Y = np.meshgrid(np.linspace(-1, 1, 7), np.linspace(-1, 1, 7), indexing='ij'); h = size / 2; nm = f'fl_{pal}{j}'; U = np.stack([(-X if flip else X) * .5 + .5, Y * .5 + .5], -1)
        if dome: s.F.pane(nm, p + n * lift + sd * (X * h * wide)[..., None] + u * (Y * h)[..., None] + n * (size * dome * (1 - .8 * X ** 2 - .8 * Y ** 2) - size * .04)[..., None], U, bone, mirror)
        if stand:
            e = unit(n + u * .45); f = s.g.random() < .5; b_ = sd if f else unit(np.cross(sd, e)); Q, R = np.meshgrid(np.linspace(-1, 1, 5), np.linspace(0, 1, 5), indexing='ij'); s.F.pane(nm, p + b_ * (Q * h * wide)[..., None] + e * (size * stand * R - size * .22)[..., None] + n * lift, np.stack([Q * .5 + .5, .30 + .70 * R], -1), bone, mirror)
def socket(K, bone, c, gaze, r, almond=(1.02, .60), up=(0, 1, 0), roll=0., lid=1.20, k=.012, brow=.0):
    """Real lids for a round eye, before K.freeze(): a swelling round the ball that opens in an almond towards gaze. Then ball_eye() with the same numbers."""
    z = unit(V(*gaze)); x = unit(np.cross(V(*up), z)); y = np.cross(z, x); R = np.stack([x, y, z], 1) @ rot(0, 0, roll); K.b.ell(bone, V(*c), V(1, 1, 1) * r * lid, k); K.b.cut(bone, V(*c) + z * r * .95, V(almond[0], almond[1], .85) * r, r * .10, R); return R
def ball_eye(F, name, c, gaze, r, iris=('#7a3a06', '#f0a020', '#ffe9a0'), rim='#1a0c06', white='#241a2c', pupil=(.34, .15), size=.62, glow=.4, bone='head', mirror=True, up=(0, 1, 0)):
    """A real wet eyeball with a deep iris. pupil: half width and half height in parts of the iris (wide and low: goat and horse), size: iris angle in radians."""
    z = unit(V(*gaze)); x = unit(np.cross(V(*up), z)); y = np.cross(z, x); c = V(*c)
    def f(p, t, X, P, N):
        A = P.copy(); A[:, 0] = np.where((P @ x) * 0 + P[:, 0] * np.sign(c[0]) < 0, -P[:, 0], P[:, 0]) if mirror else P[:, 0]; d = unit3(A - c); a = np.arccos(np.clip(d @ z, -1, 1)) / size; th = np.arctan2(d @ y, d @ x); u_, v_ = a * np.cos(th), a * np.sin(th); fib = .5 + .5 * np.sin(th * 34 + 3 * np.sin(th * 5)); q = np.clip(.95 - .75 * a + .18 * fib - .30 * v_, 0, 1); col = ramp(list(iris), q); col = mix(col, hexc(rim), smooth(.80, 1.0, a)); pu = smooth(1.12, .90, np.hypot(u_ / pupil[0], v_ / pupil[1])); col = mix(col, hexc('#07060c'), pu); out = smooth(.98, 1.06, a); col = mix(col, hexc(white), out); gl = smooth(.17, .11, np.hypot(u_ + .36, v_ - .42)); col = mix(col, hexc('#ffffff'), gl); return col, 0 * a, np.full(len(a), .16), col * (glow * (1 - out) * (1 - pu) * (.5 + .5 * q) + gl * .8)[:, None]
    F.fn(name, f); th, ph = np.linspace(0, np.pi, 18), np.linspace(0, 2 * np.pi, 27); v = c + r * (np.sin(th)[:, None, None] * (np.cos(ph)[None, :, None] * x + np.sin(ph)[None, :, None] * y) + np.cos(th)[:, None, None] * z); f_ = gridf(18, 27); w = v.reshape(-1, 3); m = 27 * 5; f_ = f_ if np.cross(w[f_[m, 1]] - w[f_[m, 0]], w[f_[m, 2]] - w[f_[m, 0]]) @ (w[f_[m, 0]] - c) > 0 else f_[:, ::-1]; F.mesh(w, f_, name, np.repeat(np.linspace(0, 1, 18), 27), np.tile(np.linspace(0, 1, 27), 18), bone, mirror)
def seat(K, start, gaze, r, sink=.45):
    """Centre for a round eye: looks from start (inside the head) along gaze for the skin. Call K.freeze() before."""
    return K.hit(V(*start), unit(V(*gaze)), .6)[0] - unit(V(*gaze)) * r * sink
def shell_limb(F, bone, caps, pal, tone, res=.012, tris=1500, k=.03):
    """A smooth piece of an added leg: caps ((a, b, ra, rb), ...). tone(points) -> 0 .. 1 along the palette, so that pieces on different bones run into each other."""
    F.K.shell(lambda Q: [Q.cap('x', V(*a), V(*b), ra, rb, k) for a, b, ra, rb in caps], bone, mat=8, res=res, gap=-9., tris=tris); v, f = F.K.parts.pop()[0][:2]; v, f = np.asarray(v, float), np.asarray(f); F.mesh(v, f, pal, tone(v), np.zeros(len(v)), bone, True)
def softcloud(segs, W, Hh, pal=('#15143a', '#2c2a66', '#4f4a9a', '#8f88d0', '#dcd6ff'), seed=1, px=1400, puff=.17, sun=(-.42, .78, .46), foot=.35, rain=0., n=1., torn=0., inner=None):
    """Cloud for Volt.glass that is soft all over: puffs of three sizes are heaped up along the capsules, the heap is lit as ONE body (light from above left, dark where puffs meet), its rim melts, and the lower it hangs the more it dissolves.
    segs as in cumulus(). puff: size of the big ones in metres. foot: height (share of Hh) below which it thins out. inner(X, Y) -> colour light added inside."""
    from scipy.ndimage import gaussian_filter as Gf, map_coordinates as mc
    r_ = np.random.default_rng(seed); nx = px; ny = int(px * Hh / W); m = W / nx; X, Y = np.meshgrid((np.arange(nx) + .5) * m, (np.arange(ny) + .5) * m); q = lambda k, o, c: (noise3(np.stack([X.ravel() * k + o, Y.ravel() * k + seed * 3.1, 0 * X.ravel()], 1), 1., c) - .5).reshape(X.shape)
    sd = lambda x, y: np.min([seg2(x, y, *s_) for s_ in segs], 0); D = sd(X.ravel() + .10 * q(3.2, 0., 3).ravel(), Y.ravel() + .10 * q(3.2, 9., 3).ravel()).reshape(X.shape); Z = np.zeros_like(X); area = float((D < 0).sum()) * m * m
    for k, num, dep, lift in ((1., 1.6, .50, .0), (.55, 2.6, .55, .30), (.30, 3.6, .55, .42), (.17, 2.8, .55, .46)):   # big, middle, small: the small ones sit on and round the big ones
        R0 = puff * k; band = np.argwhere((D < -R0 * dep * .5) & (D > -R0 * (dep + (3. if k > .5 else 1.9 if k > .2 else 3.4)))); band = band if len(band) else np.argwhere(D < 0); cnt = int(n * num * area / (R0 * R0 * 1.6))
        for j, i in band[r_.integers(0, len(band), cnt)]:
            loc = -D[j, i]; r = min(R0 * r_.uniform(.65, 1.2), loc * 1.6 + R0 * .25); a = int(r / m) + 2; j0, j1, i0, i1 = max(0, j - a), min(ny, j + a), max(0, i - a), min(nx, i + a); h = r * r - (X[j0:j1, i0:i1] - X[j, i]) ** 2 - (Y[j0:j1, i0:i1] - Y[j, i]) ** 2; h = np.where(h > 0, np.sqrt(np.maximum(h, 0)) + lift * puff * min(1, loc / puff) + r_.uniform(0, .25) * r, 0); Z[j0:j1, i0:i1] = np.maximum(Z[j0:j1, i0:i1], h)
    I, J = np.meshgrid(np.arange(nx), np.arange(ny)); w = .030 / m; Z = mc(Z, [J + w * 2 * q(11., 3., 3), I + w * 2 * q(11., 17., 3)], order=1, mode='nearest'); g = lambda a, s_: Gf(a, s_ / m)
    lit = 0
    for s_, k in ((.005, .26), (.016, .34), (.060, .40)): h = g(Z, s_); gy, gx = np.gradient(h, m); L = np.array(sun) / np.linalg.norm(sun); lit = lit + k * ((-gx * L[0] - gy * L[1] + L[2]) / np.sqrt(1 + gx * gx + gy * gy))
    ao = np.clip((Z - g(Z, .045)) / (puff * .55), -1, 1); lit = np.clip(.30 + .52 * lit + .34 * ao + .22 * (Y / Hh - .55) + .30 * q(6., 40., 4) + .16 * q(26., 70., 3), 0, 1); lit = g(lit, .0030)
    M = (Z > 0) * 1.; low = np.clip((foot * Hh * 1.6 - Y) / max(foot * Hh * 1.6, 1e-6), 0, 1) * (foot > 0); tn = q(9., 60., 5); al = lerp(smooth(.18, .88, g(M, .026) + .55 * tn), smooth(.25, .98, g(M, .065) + .7 * tn), np.clip(low * 1.6 + .5 * smooth(.02, .20, q(2.2, 80., 2)), 0, 1)); al = al * (1 - .45 * low ** 1.5)
    if torn:   # the underside is torn into curtains that hang and thin out
        sk_ = smooth(.40, .66, noise3(np.stack([X.ravel() * 15 + seed * 5., Y.ravel() * 1.1 + 2 * q(2., 3., 2).ravel(), 0 * X.ravel()], 1), 1., 3)).reshape(X.shape); a0, l0 = al.copy(), lit.copy(); ln = torn * (.55 + .9 * noise3(np.stack([X.ravel() * 9, 0 * X.ravel(), 0 * X.ravel() + seed], 1), 1., 2)).reshape(X.shape)
        for k in range(1, 25): h_ = int(k / 24 * torn * 1.45 / m); a_ = np.zeros_like(al); a_[:ny - h_] = a0[h_:]; l_ = np.zeros_like(al); l_[:ny - h_] = l0[h_:]; f_ = np.clip(1 - k / 24 * torn * 1.45 / np.maximum(ln, 1e-3), 0, 1) ** .8 * sk_ * .8 * a_; up_ = f_ > al; al = np.where(up_, f_, al); lit = np.where(up_, l_ * .80, lit)
        al, lit = g(al, .006), g(lit, .004)
    if rain: st_ = smooth(.60, .80, q(1., 5., 1) * 0 + (noise3(np.stack([X.ravel() * 40 + seed, Y.ravel() * .4, 0 * X.ravel()], 1), 1., 2)).reshape(X.shape)); top = np.maximum.accumulate((al > .5)[::-1], 0)[::-1]; ra = st_ * np.minimum(top, g(top * 1., .05)) * rain * smooth(0, .30, Y / Hh) * (1 - al)
    c = ramp(list(pal), lit.ravel()).reshape(ny, nx, 3); e = c * .10
    if rain: c = mix(c.reshape(-1, 3), hexc('#a9c4ff'), (ra * (al < .5)).ravel()).reshape(c.shape); e = np.maximum(e, hexc('#7fa8ff')[None, None] * (ra * .35)[..., None]); al = np.maximum(al, ra)
    if inner is not None: e = e + inner(X, Y) * smooth(.2, .8, al)[..., None]; c = np.clip(c + inner(X, Y) * .6, 0, 1)
    al = al * smooth(0, .02, X / W) * smooth(1, .98, X / W) * smooth(0, .02, Y / Hh) * smooth(1, .98, Y / Hh)
    def paint(u, v): p = [np.clip(v, 0, 1) * ny - .5, np.clip(u, 0, 1) * nx - .5]; at_ = lambda a: mc(a, p, order=1, mode='nearest'); return np.stack([at_(c[..., i]) for i in range(3)], 1), np.stack([at_(e[..., i]) for i in range(3)], 1), np.clip(at_(al), 0, 1)
    return paint
def veins(bolts, hot='#5aa0ff', core=.008):
    """inner= for softcloud(): light of bolts that lie inside the cloud."""
    Q = np.vstack(bolts); T = cKDTree(Q[:, :2])
    def f(X, Y): d, j = T.query(np.c_[X.ravel(), Y.ravel()], workers=2); g_ = Q[j, 2] if Q.shape[1] > 2 else 1.; e = hexc(hot)[None] * (np.exp(-(d / (core * 13)) ** 2) * g_ * .55)[:, None] + hexc('#eef6ff')[None] * (smooth(1.2, .5, d / (core * np.maximum(g_, .05))) * 1.)[:, None]; return e.reshape(X.shape + (3,))
    return f
