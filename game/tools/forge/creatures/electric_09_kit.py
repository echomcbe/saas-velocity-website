"""Brushes of the one bird in three stages, electric_09_s1, _s2 and electric_09 (Tempeep, Tempaddle, Tempetrel): kind eye with real lids, small bill, one feathered wing whose tips turn into clear lightning."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from electric_a_kit import *
from wonder import wonder
from scipy.interpolate import PchipInterpolator
def bones(name, blue, Y, body, pitch, neck, head, H):
    K = Beast(name); F = Volt(K, blue); K.bird(ht=Y, body=body, pitch=pitch, neck=neck, head=head, H=H, legs=0, nr=[.1] * (len(neck) + 1)); K.b.p.clear(); K.alive = .5; return K, F      # the bones of the standard bird, the body itself is modelled in the file
def grid_out(v, f, c):   # turns the faces away from c
    m = f[len(f) // 2]; return f if np.cross(v[m[1]] - v[m[0]], v[m[2]] - v[m[0]]) @ (v[m[0]] - c) > 0 else f[:, ::-1]
def kind_eye(K, F, start, gaze, r, iris, lid=('#1a2050', '#2f47b0', '#3f63d8'), hi=36, lo=30, tilt=7, sink=.52, rim='#0a0c24', glow=.25, pupil=.62, look=None, box=None, iris_=1.02):
    """Large, dark, wet, with one clear light in it; the upper lid falls a little towards the bill: proud, not angry."""
    EG = unit(V(*gaze)); EC = seat(K, start, EG, r, sink); box.update(c=EC) if box is not None else None; ball_eye(F, 'eye_', EC, unit(V(*look)) if look else EG, r, iris, rim=rim, white='#10122c', pupil=(pupil, pupil), size=iris_, glow=glow)
    F.fn('lid', lambda p, t, x, P, N: (ramp(list(lid), np.clip(t * 1.6, 0, 1)), 0 * t, 0 * t + .55, np.zeros((len(t), 3)))); ex = unit(np.cross(V(0, 1, 0), EG)); ex = ex if ex[0] > 0 else -ex; ey = unit(np.cross(EG, ex)); ey = ey if ey[1] > 0 else -ey
    for sg, op_ in ((1, hi), (-1, lo)):
        u = np.linspace(-1, 1, 27); a = u * 100; op = np.clip(1 - (a / 74) ** 2, 0, 1) ** .6; ed = np.radians(sg * op_ * op + tilt * np.clip(a / 74, -1.2, 1.2)); w = np.linspace(0, 1, 8)[:, None]; el = ed[None] + (np.radians(sg * 88) - ed[None]) * w; R_ = r * (1.015 + .045 * np.clip(w * 5, 0, 1)); az = np.radians(a)
        v = (EC + ((np.cos(el) * np.sin(az)[None])[..., None] * ex + (np.cos(el) * np.cos(az)[None])[..., None] * EG + np.sin(el)[..., None] * ey) * R_[..., None]).reshape(-1, 3); F.mesh(v, grid_out(v, gridf(8, 27), EC), 'lid', np.repeat(w.ravel(), 27), np.tile(u * .5 + .5, 8), 'head', True)
    return EC, EG
def bill(K, F, top, w, pal, low=None, flat=.8):   # top, low: (y, z) in head units
    C = [K.h(0, *q) for q in top]; F.tube(C, np.array([1., .92, .62, .05]) * w, pal, 'head', seg=16, m=20, up=(0, 1, 0), flat=flat); low = low or [(top[0][0] - .035, top[0][1]), (top[1][0] - .040, top[1][1] * .97), (top[2][0] - .030, top[2][1] * .95)]; F.tube([K.h(0, *q) for q in low], np.array([.85, .70, .05]) * w, pal, 'jaw', seg=14, m=14, up=(0, 1, 0), flat=flat * .7)
def tip_paint(col='#4f8cff', hot='#ffffff', edge='#2f5cf0', seed=1, a0=.42):   # the end of a flight feather as clear lightning: shaft and barbs are light, the vane is glass
    r = np.random.default_rng(seed); k = np.linspace(0, 1, 9); wob = np.r_[0, r.uniform(-1, 1, 7), 0] * .10; br = [(t, s * r.uniform(.8, 1.1), r.uniform(.14, .24)) for t in np.linspace(.12, .80, 7) for s in (1, -1)]
    def f(u, v):
        x = u * 2 - 1; c0 = np.interp(v, k, wob); prof = np.interp(v, [0, .3, .7, .9, 1], [.92, .92, .62, .30, .02]); ins = smooth(1.02, .94, np.abs(x) / np.maximum(prof, .02)); core = smooth(1.3, .5, np.abs(x - c0) / (.085 * (1 - .75 * v) + .012)); near = np.exp(-(np.abs(x - c0) / .26) ** 2)
        for t, s, l in br: q = (v - t) / l; on = (q > 0) & (q < 1); y = np.interp(t, k, wob) + s * np.maximum(q, 0) ** .8 * .62 + .05 * np.sin(q * 9 + t * 30) * np.clip(q, 0, 1); d = np.abs(x - y); core = np.maximum(core, on * smooth(1.3, .5, d / (.050 * (1 - .8 * np.clip(q, 0, 1)) + .008))); near = np.maximum(near, on * np.exp(-(d / .14) ** 2) * .8)
        rim = np.exp(-((np.abs(x) / np.maximum(prof, .02) - .93) / .07) ** 2) * ins; core = core * ins; near = near * ins; c = mix(mix(np.tile(hexc(col), (len(u), 1)), hexc(edge), rim), hexc(hot), np.maximum(core, near * .5)); a = np.max([ins * a0 * (1 - .55 * v), rim * .75, near * .55, core], 0) * smooth(0, .22, v); return c, hexc(col)[None] * (.25 * ins)[:, None] + hexc(hot)[None] * np.maximum(core, near * .4)[:, None], a
    return f
def wing(K, F, A, E, W, T, nrm, bk, ot, Lp, Ls, w, pals, np_=9, ns=8, arm=.05, tips=None, parent='chest', cov=3, point=.5, long_=1.30, sweep=.10, start=.52, soft=None, w2=None, away=0., hand=0.):
    """One pair of real wings. A shoulder, E elbow, W wrist, T hand tip. The outermost feathers are the longest (point: length of the innermost as part of it), so that the wing ends in a point."""
    A, E, W, T = map(lambda q: V(*q), (A, E, W, T)); K.pair('wa', parent, A); K.pair('wb', 'wa', E); K.pair('wc', 'wb', W + V(0, 0, hand)); n = unit(V(*nrm)); bk, ot = unit(V(*bk)), unit(V(*ot))
    for p, q, r0, r1, bn in ((A, E, 1.5, 1.0, 'waR'), (E, W, 1.0, .75, 'wbR'), (W, T, .75, .28, 'wcR')): K.b.slab(bn, p, q, arm * r0, arm * r1, n, .55, .02)
    for i in range(np_):
        t = i / (np_ - 1); d = unit(bk * (1 - t) ** 1.1 + ot * t ** .8); L = Lp * (point + (1 - point) * t ** .9) * (.94 if i == np_ - 1 else 1); q = np.cross(d, unit(n - d * (n @ d))); sd = sweep * (1 if q @ bk > 0 else -1) * t; p = lerp(W, T, t * .96) - n * .0045 * i; K.leaf(p, d, n, L, w * (1 - .22 * t), pals[0], 'wcR', 'feather', .03, sd, .10, thick=.004, m=12, grow=False)
        if tips:
            nn = unit(n - d * (n @ d)); s_ = np.linspace(start, long_, 13); C = p + d * (s_ * L)[:, None] + nn * (.03 * L * s_ ** 2)[:, None] + q * (sd * L * s_ ** 2)[:, None] + n * .001; X = np.linspace(-1, 1, 5); F.pane(tips if isinstance(tips, str) else tips[i % len(tips)], C[:, None] + q * (X[None] * w * (1 - .22 * t) * 1.02)[..., None], None, {k_: np.full(65, q_) for k_, q_ in soft(p).items() if q_ > 0} if soft else 'wcR', True)
    at = lambda t: (lerp(A, E, t * 2), 'waR') if t < .5 else (lerp(E, W, t * 2 - 1), 'wbR') if t < 1 else (lerp(W, T, min(1., (t - 1) / .45)), 'wcR')
    for i in range(ns): t = (i + .2) / ns; p, bn = at(t); K.leaf(p + n * .003, unit(bk + ot * .12 * t + V(away * max(0, 1 - 2 * t), 0, 0)), n, Ls * (1.02 - .12 * t) * (lerp(.48, 1, smooth(.0, .34, t)) if away else 1), (w2 or w) * 1.15, pals[1], bn, 'feather', .03, 0, .10, thick=.004, m=10, grow=False)
    m = ns + np_ - 1; w = w2 or w
    for r in range(cov):
        for i in range(m):
            t = (i + .5 * (r % 2)) / (m - .5) * 1.42; p, bn = at(t); d = unit(bk + ot * (.12 * t if t < 1 else .12 + 1.5 * (t - 1) / .42) + V(away * max(0, 1 - 2 * t), 0, 0)); l = Ls * (.66 - .17 * r) * (1 - .22 * t) * (lerp(.62, 1, smooth(.0, .34, t)) if away else 1)
            for sg in (1, -1)[:1 if r > 2 else 2]: K.leaf(p - bk * arm * (.25 + .35 * r) + n * sg * (.012 + .011 * r), d, n * sg, l, w * (1.05 - .13 * r), pals[2], bn, 'feather', .012, .04 * (-1) ** i, .10, thick=.0022, m=6, grow=False)
def feather(cs, edge=None, shaft=None, glow=0., g0=.6, barb=.07):   # colour along a feather, a paler hem, a fine shaft
    def f(p, t, x, P, N):
        a = np.clip(x, 0, 1); c = ramp(list(cs), t); br = .5 + .5 * np.cos((t * 34 - a * 6) * 2 * np.pi); c = c * (1 - barb + barb * br)[:, None] * (1 - (barb > .1) * .35 * smooth(.45, .0, t))[:, None]; e = np.zeros((len(t), 3))
        if edge: h_ = np.maximum(smooth(.80, .97, a), smooth(.90, .98, t)) * smooth(.05, .3, t); c = mix(c, hexc(edge), h_ * .75); e = e + hexc(edge) * (h_ * glow)[:, None]
        if shaft: q = smooth(.10, .03, a) * smooth(1, .85, t); c = mix(c, hexc(shaft), q * .7)
        return c, .0006 * br, 0 * t + .6, e + ramp(list(cs), t) * (glow * .5 * smooth(g0, 1., t))[:, None]
    return f
def feet(K, F, hip, ank, toe, pal, r=.018, spread=(-34, 0, 34), web=None, knee=.05):
    hip, ank = V(*hip), V(*ank); kn = lerp(hip, ank, .45) + V(0, 0, knee); K.pair('ba', 'hips', hip); K.pair('bb', 'ba', kn); K.pair('bc', 'bb', ank)
    for a, b_, bn, q in ((hip, kn, 'baR', 1.3), (kn, ank, 'bbR', 1.)): F.tube(np.linspace(a, b_, 6), np.linspace(r * q * 1.1, r * q, 6), pal, bn, seg=10, mirror=True, raw=True)
    K.ball(kn, r * 1.12, pal, 'bbR', True); K.ball(ank, r * 1.2, pal, 'bcR', True); E_ = []
    for a in spread: a_ = np.radians(a + 8); d = V(np.sin(a_), 0, np.cos(a_)); e = V(ank[0], r * .5, ank[2]) + d * toe; E_.append(e); F.tube([ank, V(ank[0], r * .8, ank[2]) + d * toe * .45, e], [r, r * .85, r * .25], pal, 'bcR', seg=9, m=9, mirror=True)
    F.tube([ank, V(ank[0], r * .5, ank[2]) - V(0, 0, toe * .45)], [r * .9, r * .2], pal, 'bcR', seg=8, m=5, mirror=True)
    if web:
        for a, b_ in zip(E_[:-1], E_[1:]): q = np.linspace(0, 1, 7); O = V(ank[0], r * .7, ank[2]); K.leaf(O, unit((a + b_) / 2 - O), (0, 1, 0), toe * .92, np.linalg.norm(a - b_) * .5, web, 'bcR', 'fan', 0, 0, 0, thick=.003, grow=False)

# ------------------------------------------------------------ lightning as a drawing: one strong bolt, few forks that thin out. Lines of (x, y, half width)
def jag(a, b, amp, r, n=90, kn=9):
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; l = np.hypot(*d); q = np.array([-d[1], d[0]]) / l; s_ = np.linspace(0, 1, n); k = np.r_[0, np.sort(r.uniform(.04, .96, kn - 2)), 1]; o = np.interp(s_, k, np.r_[0, r.uniform(-1, 1, kn - 2), 0]) + .30 * np.interp(s_, np.linspace(0, 1, kn * 3), np.r_[0, r.uniform(-1, 1, kn * 3 - 2), 0]); return a + d * s_[:, None] + q * (o * amp * l)[:, None]
def storm_tree(seed, a, b, w, forks=5, amp=.07, fork=.42, deep=1, lean=0.):
    r = np.random.default_rng(seed); out = []
    def go(a, b, w, nf, dp, end):
        C = jag(a, b, amp, r); s_ = np.linspace(0, 1, len(C)); out.append(np.c_[C, w * lerp(1, end, s_ ** .8)]); L = np.hypot(*(np.asarray(b) - a)); sg = r.choice([-1, 1])
        for i in range(nf):
            t = (i + r.uniform(.25, .75)) / nf * .78 + .10; j = int(t * (len(C) - 1)); d = np.asarray(b) - a; an = np.arctan2(d[1], d[0]) + sg * np.radians(r.uniform(24, 50)) + lean; sg = -sg if r.random() < .8 else sg; l = L * fork * r.uniform(.6, 1.15) * (1 - .45 * t); go(C[j], C[j] + l * np.array([np.cos(an), np.sin(an)]), w * lerp(1, end, t) * .52, 2 if dp else 0, dp - 1 if dp else 0, .12)
    go(np.asarray(a, float), np.asarray(b, float), w, forks, deep, .22); return out
def light_of(lines, step=.0012):   # -> f(points n x 2): core 0..1, distance to the next bolt, its width
    o = []
    for q in lines: l = np.r_[0, np.cumsum(np.hypot(*np.diff(q[:, :2], axis=0).T))]; m = max(3, int(l[-1] / step)); z = np.linspace(0, l[-1], m); o.append(np.stack([np.interp(z, l, q[:, i]) for i in range(q.shape[1])], 1))
    Q = np.vstack(o); T = cKDTree(Q[:, :2])
    def f(P): d, j = T.query(P, k=4, workers=2); w = Q[j, 2]; return np.max(smooth(1.25, .55, d / w), 1), d[:, 0], w[:, 0]
    return f
def bolt_tip(seed, col='#4f8cff', edge='#7fb4ff', a0=.30, asp=.30, fade=False):   # the last third of a flight feather: clear vane, one real bolt in it. v: 0 where it leaves the plumage
    L = light_of(storm_tree(seed, (0., -.02), (.01, .97), .0125, 5, .055, .34, 1), .002)
    def f(u, v):
        x = (u * 2 - 1); prof = np.interp(v, [0, .35, .7, .9, 1], [1., .96, .70, .36, .03]); r_ = np.abs(x) / np.maximum(prof, .02); ins = smooth(1.0, .93, r_); core, d, w = L(np.c_[x * asp * .5, v]); near = np.exp(-(d / .022) ** 1.2) * ins; core = core * ins; rim = np.exp(-((r_ - .94) / .05) ** 2) * ins; film = smooth(.62, .10, v) * smooth(1., .55, r_) if fade else 1.; rim = rim * (smooth(.40, .05, v) if fade else 1.)
        c = mix(np.tile(hexc(col), (len(u), 1)), hexc(edge), rim); c = mix(c, hexc('#2a62ff' if fade else '#eaf4ff'), near * .7); c = mix(c, hexc('#ffffff'), core); a = np.max([ins * a0 * (1 - .4 * v) * film, rim * .55, near * (.85 if fade else .62), core], 0) * smooth(0, .16, v); return c, hexc(col)[None] * (.22 * ins * film)[:, None] + hexc('#d8eaff')[None] * np.maximum(core, near * (.12 if fade else .45))[:, None], a
    return f
def tip(K, F, name, p, d, n, L, w, bone, a=.62, b=1.25, bend=.03, side=0., mirror=True):   # the clear end on a K.leaf with the same numbers
    d = unit(V(*d)); n = np.asarray(n, float); n = unit(n - d * (d @ n)); q = np.cross(d, n); s_ = np.linspace(a, b, 11); C = np.asarray(p, float) + d * (s_ * L)[:, None] + n * (bend * L * s_ ** 2)[:, None] + q * (side * L * s_ ** 2)[:, None] + n * .0015; X = np.linspace(-1, 1, 5); F.pane(name, C[:, None] + q * (X[None] * w)[..., None], None, bone, mirror)

# ------------------------------------------------------------ a living coat: small lying feathers with a soft point, 8 or 12 triangles each, sorted by bone. x carries a shade of its own for every feather (whole part) and the way across (rest)
n_ = len
COAT = []
def soften():
    """The small lying feathers take their joints from the skin right under them, not from one hard bone: no crack between head, neck and breast when the bird turns."""
    import electric_a_kit as E
    wg = E.kit_.write_glb
    def write(path, bones, parts, *a, **k):
        q = parts[0]; v, w = np.asarray(q['v']), np.array(q['w'], np.float32); C = np.vstack(COAT); mine = cKDTree(C).query(v, workers=2)[0] < 2e-5; sv, sf = SKIN_K[0].mesh[:2]; ix = np.unique(np.asarray(sf)); ix = ix[~mine[ix]]; d, j = cKDTree(np.asarray(sv)[ix]).query(v[mine], k=4, workers=2); u = 1 / (d + .004); u /= u.sum(1, keepdims=True); W = (w[ix[j]] * u[..., None]).sum(1); top = np.sort(W, 1)[:, -4][:, None]; W = np.where(W >= top, W, 0); w[mine] = W / W.sum(1, keepdims=True); [h_(v, w, {b_[0]: i for i, b_ in enumerate(bones)}) for h_ in HOOKS]; q['w'] = w; print('soft feathers', int(mine.sum())); return wg(path, bones, parts, *a, **k)
    E.kit_.write_glb = write
SKIN_K = []
HOOKS = []      # further changes of the joints, called with (points, weights, name -> bone)
def arm_soft(K, C, trunk):
    """Wing feathers hang on the arm like a fan: every whole feather takes a mix of the two bones next to its root, so nothing breaks at elbow and wrist; what grows on or in the trunk (trunk(P) < 1) belongs to the breast. C: shoulder, elbow, wrist, hand tip."""
    C = [V(*c) for c in C]; NB = ('chest', 'waR', 'wbR', 'wcR')
    def place(p):
        best = (9, 0)
        for i in range(3): d = C[i + 1] - C[i]; t = np.clip((p - C[i]) @ d / (d @ d), 0, 1); best = min(best, (np.linalg.norm(p - C[i] - d * t), i + t))
        return best[1]
    def mix4(u, k=0.): a, b_ = smooth(.62, 1.38, u), smooth(1.62, 2.38, u); W = np.array([0, 1 - a, a * (1 - b_), a * b_]); k = max(k, smooth(.34, .08, u)); return W * (1 - k) + np.array([k, 0, 0, 0])
    def hook(v, w, bi):
        PV, PW = [], []
        for (g, mat, bn, mir) in K.parts:
            if bn not in NB[1:] or len(g[0]) > 400: continue
            P = np.asarray(g[0]); t = np.asarray(g[2])[:, 0] % 2; r = P[t < t.min() + .08].mean(0); u = place(r); PV.append(P); PW.append(np.tile(mix4(u, float(u < .36 and trunk(P).min() < 1.)), (len(P), 1)))
        PV, PW = np.vstack(PV), np.vstack(PW)
        for sg, sd in ((1, 'R'), (-1, 'L')):
            d, j = cKDTree(PV * V(sg, 1, 1)).query(v, workers=2); m = d < 2e-5; ix = [bi['chest']] + [bi[n[:-1] + sd] for n in NB[1:]]; w[m] = 0; w[np.ix_(m, ix)] = PW[j[m]]
            k = smooth(1.35, 1.06, trunk(v * V(sg, 1, 1))) * ~m; q = w[:, bi['wa' + sd]] * k; w[:, bi['wa' + sd]] -= q; w[:, bi['chest']] += q
        print('fan of the wing', len(PV))
    HOOKS.append(hook); return lambda p: dict(zip(NB, mix4(place(V(*p)))))
def lay(K, F, P, N, flow, size, pal, bone, seed=1, lift=.035, wide=.44, mirror=True, lean=False, eye=None, sit=.035, camber=.10, flat=None):
    if not n_(P): return 0
    if eye is not None:      # no feather may lie over the eye
        D = np.array([flow(p) for p in P]); D = unit3(D - N * (D * N).sum(1)[:, None]); L = np.array([size(p) for p in P]); ok = np.min([np.linalg.norm(P + D * (L * q)[:, None] - eye[0], axis=1) for q in (0, .35, .7, 1.05)], 0) > eye[1] * 1.42; P, N = P[ok], N[ok]
    g = np.random.default_rng(seed); n = len(P); D = np.array([flow(p) for p in P]); D = unit3(D - N * (D * N).sum(1)[:, None] + g.normal(0, .10, (n, 3))); D = unit3(D - N * (D * N).sum(1)[:, None]); Q = np.cross(D, N); L = np.array([size(p) for p in P]) * g.uniform(.85, 1.15, n); t, W = (np.array([0, .60, 1.]), np.array([.85, 1., .22])) if lean else (np.array([0, .42, .80, 1.]), np.array([.74, 1., .84, .16])); m_ = len(t); E_ = 1 + g.uniform(-.07, .07, (n, m_, 3)); S_ = g.uniform(-.10, .10, n); x = np.array([-1., 0, 1]); sh = g.integers(0, 8, n)
    v = P[:, None, None] + D[:, None, None] * (t[None, :, None] * L[:, None, None])[..., None] + Q[:, None, None] * (W[None, :, None] * x[None, None] * E_ * (L * wide)[:, None, None] + (S_ * L)[:, None, None] * t[None, :, None] ** 2)[..., None] + N[:, None, None] * ((lift * t[None, :, None] + sit - camber * np.abs(x)[None, None] * W[None, :, None]) * (L * (1 - .8 * np.array([flat(p) for p in P]) if flat else L))[:, None, None])[..., None]
    f = gridf(m_, 3); e = v[0].reshape(-1, 3)[f[1]]; f = f if np.cross(e[1] - e[0], e[2] - e[0]) @ N[0] > 0 else f[:, ::-1]; bn = np.array([bone(p) for p in P])
    COAT.append(v.reshape(-1, 3)); COAT.append(v.reshape(-1, 3) * V(-1, 1, 1)); SKIN_K[:] or (SKIN_K.append(K), soften())
    for b_ in np.unique(bn): i = np.nonzero(bn == b_)[0]; m = len(i); F.mesh(v[i].reshape(-1, 3), (f[None] + np.arange(m)[:, None, None] * 3 * m_).reshape(-1, 3), pal, np.tile(np.repeat(t, 3), m), (sh[i][:, None, None] + .999 * np.abs(x)[None, None] * np.ones((1, m_, 1))).reshape(-1), str(b_), mirror)
    return n
def living(base, hem=.16, root=.24, glow=None):   # colour of a lay() coat: base(P) -> colour, each feather a little different, darker at the root, soft pale hem, fine barbs
    def f(p, t, x, P, N):
        sh, a = np.floor(x + 1e-4), np.clip(x - np.floor(x + 1e-4), 0, 1); c = base(P) * (.93 + .14 * ((sh * 3) % 8) / 7)[:, None]; c = c * (1 - root * smooth(.55, .0, t))[:, None]; h_ = np.maximum(smooth(.80, 1., a) * .5, smooth(.90, 1., t)) * smooth(.3, .8, t); c = np.clip(c + hem * h_[:, None] * (1.1 - c), 0, 1); br = .5 + .5 * np.cos((t * 9 - a * 2.4) * 2 * np.pi); c = c * (.965 + .035 * br)[:, None]; return c, .0004 * br, 0 * t + .68, glow(P, t, a) if glow else np.zeros((len(t), 3))
    return f
def talons(K, F, knee, hock, ank, toe, r=.016, skin=('#e8942a', '#ffb23a', '#ffdf98'), claw=('#2a2650', '#4a4a86', '#9fb0e8'), par='hips', grip=1.):
    """A bird of prey's foot: bare shank with plates, three long toes forward, one back, knuckles, curved claws that hold on."""
    knee, hock, ank = V(*knee), V(*hock), V(*ank); K.pair('ba', par, knee); K.pair('bb', 'ba', hock); K.pair('bc', 'bb', ank); F.fn('shank', lambda p, t, x, P, N: (lambda q: (ramp(list(skin), np.clip(.35 + .5 * N[:, 1] + .25 * q, 0, 1)), .0012 * q, 0 * t + .5, ramp(list(skin), t) * .06))(smooth(.0, .35, np.abs(((P[:, 1] * 62 + P[:, 2] * 40) % 1) - .5) * 2))); F.fn('claw', lambda p, t, x, P, N: (ramp(list(claw), t), 0 * t, 0 * t + .22, ramp(list(claw), t) * .1 * t[:, None]))
    F.tube([knee, lerp(knee, hock, .5), hock], [r * 1.9, r * 1.6, r * 1.25], 'shank', 'baR', seg=10, m=6, mirror=True); F.tube([hock, lerp(hock, ank, .5) - V(0, 0, .006), ank], [r * 1.3, r * .92, r * 1.25], 'shank', 'bbR', seg=12, m=10, mirror=True); K.ball(hock, r * 1.32, 'shank', 'bbR', True); K.ball(ank, r * 1.45, 'shank', 'bcR', True, (1, .8, 1))
    for a, l in ((-30, .92), (4, 1.10), (36, .95), (180, .62)):
        a_ = np.radians(a); d = V(np.sin(a_), 0, np.cos(a_)); L = toe * l; q = np.linspace(0, 1, 15); arch = r * .8 + (ank[1] - r * .8) * (1 - q) ** 2 + .30 * L * np.sin(np.pi * q) * .5 * grip * (.6 if a == 180 else 1); C = V(ank[0], 0, ank[2]) + d * (q * L)[:, None] + V(0, 1, 0) * arch[:, None]; R_ = r * lerp(1.0, .66, q) * (1 + .16 * np.cos(q * 2 * np.pi * 3)); F.tube(C, R_, 'shank', 'bcR', seg=9, mirror=True, raw=True)
        c0 = C[-1]; F.tube([c0 - d * r * .4 + V(0, r * .25, 0), c0 + d * L * .16 + V(0, r * .55, 0), c0 + d * L * .30 - V(0, r * .10, 0), c0 + d * L * .34 - V(0, r * .75, 0)], [r * .62, r * .55, r * .34, r * .04], 'claw', 'bcR', seg=9, m=10, mirror=True)
def storm_eye(F, look, size=1.02, pupil=.5, seed=3, col='#5f9cff'):   # call before kind_eye: puts a far glimmer of the storm into the pupil
    fn0 = F.fn; z = unit(V(*look)); x = unit(np.cross(V(0, 1, 0), z)); y = np.cross(z, x); L = light_of(storm_tree(seed, (-.34, .36), (.10, -.34), .020, 3, .09, .5, 0), .01); box = {}
    def fn(name, f):
        if name != 'eye_': return fn0(name, f)
        def h_(p, t, X, P, N):
            c, a, b_, e = f(p, t, X, P, N); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d = unit3(A - box['c']); r_ = np.arccos(np.clip(d @ z, -1, 1)) / size; th = np.arctan2(d @ y, d @ x); u, v = r_ * np.cos(th), r_ * np.sin(th); on = smooth(pupil, pupil * .8, r_) * (np.max(c, 1) < .5); core, ds, w = L(np.c_[u, v]); fog = smooth(.0, -.45, v) * .30 + np.exp(-(ds / .10) ** 1.2) * .5; k = np.clip(on * np.maximum(core * .9, fog), 0, 1); q = mix(np.tile(hexc(col), (len(t), 1)), hexc('#ffffff'), core); return mix(c, q, k), a, b_, e + q * (k * .6)[:, None]
        return fn0(name, h_)
    F.fn = fn; return box
def drops(K, F, at, r=.016, parent='root'):   # rain that hangs in the air round him: few solid drops, each on a veil bone of its own, so that they drift
    F.fn('drop', lambda p, t, x, P, N: (lambda up, rim: (mix(ramp(['#e6f2ff', '#8fbaff', '#3f6ce0'], np.clip(.55 - .5 * up, 0, 1)), hexc('#ffffff'), smooth(.80, .95, N @ unit(V(.45, .75, .48)))), 0 * t, 0 * t + .10, hexc('#6fa4ff')[None] * (.18 + .55 * smooth(-.2, -.9, up))[:, None]))(N[:, 1], 0)); u = np.array([0, .12, .32, .55, .78, 1.]); w = np.array([.02, .62, 1., .80, .36, .02])
    for i, (x, y, z, k) in enumerate(at): n = f'veil{i + 1}'; K.b.bone(n, parent, V(x, y, z)); q = r * k; F.tube(V(x, y - q, z) + V(0, 1, 0) * (u * q * 3.0)[:, None], np.maximum(w * q, 1e-4), 'drop', n, seg=9, raw=True, cap=False)
def cloud_paint(seed, tree, w=1., h=1., tone=('#1c1f74', '#3440a8', '#5f74dc', '#a9bcff'), a0=.8, hot='#ffffff', dim=1.):   # a torn piece of thundercloud with light in it, for under a wing
    L = light_of(tree, .002)
    def f(u, v):
        x, y = u * w, v * h; o = 0 * x + seed; wx = noise3(np.stack([x * 6, y * 6, o], 1), 1., 3) - .5; n = noise3(np.stack([x * 7 + wx * 2.4, y * 8 - wx * 2, o + 3], 1), 1., 5); n2 = noise3(np.stack([x * 7 + wx * 2.4 + .1, y * 8 - wx * 2 - .2, o + 3], 1), 1., 5); lit = np.clip(.5 + (n - n2) * 5, 0, 1); core, d, _ = L(np.c_[x, y]); gl = np.exp(-d / .05); near = np.exp(-(d / .010) ** 1.2); c = ramp(list(tone), np.clip(.15 + .5 * n + .5 * (lit - .5), 0, 1)); c = mix(c, hexc('#b4d2ff'), np.clip(gl * (.25 + .6 * lit) * dim, 0, 1)); c = mix(c, hexc(hot), np.maximum(core, near * .6)); ed_ = np.minimum(np.minimum(u, 1 - u) * 5, np.minimum(v * 9, (1 - v) * 3)); a = smooth(.10, .55, ed_ + (n - .5) * 1.6) * smooth(0, .12, ed_)
        return c, c * (.20 + .5 * gl * dim)[:, None] + np.maximum(core, near * .5)[:, None] * .6 * hexc(hot), np.clip(a * a0 + core * smooth(0, .2, ed_), 0, 1)
    return f
